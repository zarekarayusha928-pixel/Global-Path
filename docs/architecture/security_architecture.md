# GlobalPath — Security, Auth & Private Storage Architecture

> **Phase:** Phase 3 — System Architecture  
> **Status:** Design complete for review  
> **Last updated:** 24 Dec 2026  
> **Compliance anchor:** India **DPDP Act 2023**, OWASP ASVS / Top 10 hygiene, WCAG-friendly safe error recovery

---

## 1. Trust Zones & Security Boundaries

| Zone | Components | Allowed Access |
|---|---|---|
| **Zone 0 — Untrusted Internet** | User browsers, mobile clients, external links | HTTPS only into Edge Proxy. Zero direct access to DB, Redis, object storage, or AI APIs. |
| **Zone 1 — Public Edge** | CDN / Reverse Proxy serving static Vite SPA + forwarding `/api/v1` | Terminates TLS, applies security headers, request size caps, and basic edge throttling. |
| **Zone 2 — Application Boundary** | FastAPI modular monolith (+ optional worker) | Validates auth/RBAC/CSRF/Pydantic schemas; only component allowed to reach Zone 3 and Zone 4. |
| **Zone 3 — Private Data Plane** | PostgreSQL (+ `pgvector`), Redis, Private S3-compatible bucket | Private VPC/internal network only; zero public bucket ACLs; encrypted at rest & in transit. |
| **Zone 4 — External APIs** | FX feed, Transactional Email, LLM/Embedding API | Outbound backend-only calls using env-injected secrets with strict timeouts & no private document leakage. |

---

## 2. Authentication & Session Design

- **Password storage:** `Argon2id` (via `argon2-cffi` or equivalent) with safe tuned cost parameters.
- **Session mechanism:** **Opaque DB-backed session OR short-lived access token + rotating revocable refresh token** stored in **`HttpOnly`, `Secure` (prod), `SameSite=Lax` cookies** — *NOT* `localStorage` (minimizes XSS token theft).
  - *Trade-off:* Cookie auth requires CSRF protection (`Double Submit` token or strict custom header + `Origin`/`Referer` check) on state-changing requests — worth it for materially stronger XSS safety on student accounts holding sensitive plans/documents.
- **Age gate (`FR-AUTH-002`):** Registration requires confirming age `18+` (default DPDP Act MVP rule; extensible if verifiable parental consent is added later).
- **Email verification:** Time-limited, single-use random token (stored **SHA-256 hashed** in DB). Unverified users cannot access sensitive document/mentorship actions.
- **Password reset:** Single-use expiring hashed token; generic response prevents email enumeration (*"If an account exists for that email, we sent a reset link."*).
- **Account deletion & revocation:** Immediately deletes/invalidates all active sessions in DB, revokes tokens, and clears active access.

### Authentication Flow Diagram

```mermaid
sequenceDiagram
    participant B as React Browser (SPA)
    participant API as FastAPI Auth Router
    participant Sec as Security Service (Argon2id + Tokens)
    participant DB as PostgreSQL (users + sessions)
    participant Mail as Email Adapter

    Note over B,Mail: Registration + Email Verification
    B->>API: POST /api/v1/auth/register (email, password, age_confirmed_18_plus)
    API->>API: Validate schema, age gate, rate limit
    API->>Sec: Hash password with Argon2id
    API->>DB: Insert user (role=student, is_verified=false) + hashed verify token
    API->>Mail: Send verification link (no sensitive data)
    API-->>B: 201 Safe generic confirmation

    Note over B,DB: Sign In + Authenticated Request
    B->>API: POST /api/v1/auth/login (email, password)
    API->>API: Rate-limit check
    API->>DB: Fetch user by normalized email
    API->>Sec: Constant-time Argon2id verify
    alt Valid Credentials
        API->>Sec: Generate random session/refresh + CSRF token
        API->>DB: Store hashed session (expiry, revoked=false)
        API-->>B: 200 Set-Cookie (HttpOnly, Secure, SameSite=Lax) + CSRF token
    else Invalid
        API-->>B: 401 Generic invalid-credentials error (no enumeration)
    end

    B->>API: GET /api/v1/profile (Cookie sent automatically)
    API->>DB: Validate active session + load user & roles
    API-->>B: 200 Own profile DTO (never password hash)
```

---

## 3. Authorization (RBAC + Ownership)

Implemented as composable FastAPI dependencies in `core/permissions.py`:
- `require_auth` → Rejects unauthenticated (`401`) or suspended accounts (`403`).
- `require_verified_email` → Gates sensitive actions (uploads, mentorship, AI chat).
- `require_role(*allowed_roles)` → Rejects non-matching roles (`403`) on all `/api/v1/admin/*` endpoints.
- **Resource ownership check:** Every query on `financial_plans`, `applications`, `private_documents`, `student_visa_checklists`, `ai_conversations`, `reality_check_runs` includes `WHERE user_id = current_user.id`. Return `404` for missing/non-owned private IDs to avoid ID enumeration.
- **Mentor/community isolation:**
  - `user_blocks` checked server-side on every mentorship request & message send.
  - `conversations` & `messages` strictly verify `current_user.id IN (student_id, mentor_id)`.
  - Private profile fields are copied **only** when explicitly checked in the opt-in request payload.

---

## 4. Private Document Upload & Storage Architecture

- **Zero public disk / zero public bucket ACLs.**
- **Storage interface (`core/storage.py`):**
  - **Production / Staging:** Private S3-compatible bucket (e.g., AWS S3, Cloudflare R2, or self-hosted MinIO) with SSE encryption enabled at rest and Block Public Access ON.
  - **Local Dev:** Non-public local directory **outside** frontend/static serving paths (`./.private_storage/` gitignored), sharing the exact same interface so tests exercise real validation and ownership logic.
- **Server-side validation pipeline:**
  1. Authenticate & authorize user (`require_verified_email`).
  2. Enforce max size (e.g., **10 MB** per file — configurable in `config.py`).
  3. Allowlist extensions & MIME types (e.g., `.pdf`, `.docx`, `.png`, `.jpg`/`.jpeg`) **plus magic-byte inspection** (do not trust client `Content-Type` header alone!).
  4. Generate random UUID object key (`users/{user_uuid}/docs/{doc_uuid}.{ext}`) — never use raw user filename as storage path (prevents path traversal!).
  5. Store sanitized original filename & metadata only in PostgreSQL `private_documents`.
  6. Optional production antivirus scan hook (e.g., ClamAV worker) noted for P1/launch hardening.
- **Download:**
  - Never expose raw bucket URL permanently.
  - `GET /api/v1/documents/{doc_id}/download` verifies `doc.user_id == current_user.id` → generates **short-lived signed URL (e.g., 60–120 seconds)** with `Content-Disposition: attachment` and `X-Content-Type-Options: nosniff` (or streams via backend with same headers).

### Document Upload & Download Flow Diagram

```mermaid
sequenceDiagram
    participant U as Authenticated Student
    participant FE as React Vault UI
    participant API as FastAPI /api/v1/documents
    participant Val as File Validator (Size + Magic Bytes + Allowlist)
    participant Obj as Private Encrypted Object Store
    participant DB as PostgreSQL (private_documents)

    Note over U,DB: Upload Flow
    U->>FE: Select file (e.g., transcript.pdf)
    FE->>API: POST /api/v1/documents (multipart/form-data + Cookie + CSRF)
    API->>API: Verify auth, verified email, quota & rate limit
    API->>Val: Check size <= 10MB, extension allowlist & magic bytes
    alt Invalid File
        Val-->>API: Reject (400 / 413)
        API-->>FE: Safe error + accepted formats list
    else Valid File
        API->>Obj: PutObject (random UUID key, private ACL, SSE encryption)
        Obj-->>API: Upload OK (etag / checksum)
        API->>DB: Save metadata row (owner=user_id, random key, sanitized display name)
        API-->>FE: 201 Document metadata DTO (NO permanent storage URL)
    end

    Note over U,DB: Authorized Download Flow
    U->>FE: Click Download
    FE->>API: GET /api/v1/documents/{doc_id}/download
    API->>DB: SELECT WHERE id=doc_id AND user_id=current_user.id
    alt Not Owner / Missing
        API-->>FE: 404 Not Found
    else Owner Verified
        API->>Obj: Generate short-lived signed GET URL (60-120s, attachment)
        Obj-->>API: Signed URL
        API-->>FE: 200 { download_url, expires_in } (Cache-Control: no-store)
    end
```

---

## 5. Additional Hardening Checklist

- **HTTP security headers:** `Strict-Transport-Security`, `Content-Security-Policy` (no unsafe inline scripts in prod), `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy`.
- **CORS:** Strict origin allowlist from `ALLOWED_ORIGINS` env var (`allow_credentials=True` never combined with `*`).
- **No sensitive credentials collected:** Zero fields for bank passwords, OTPs, PINs, or account logins anywhere in app.
- **No secrets in Git / frontend:** `.env` gitignored; `.env.example` contains placeholder keys only; only `VITE_API_BASE_URL` (public non-secret) exposed to Vite bundle.
- **Audit logging:** Append-only `audit_logs` records actor, role, timestamp, action, entity, and sanitized reason/diff for every verification, moderation, mentor approval, and role mutation.
