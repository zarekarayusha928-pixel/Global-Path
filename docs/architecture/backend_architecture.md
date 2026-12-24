# GlobalPath — Backend Architecture (FastAPI Modular Monolith)

> **Phase:** Phase 3 — System Architecture  
> **Stack:** Python 3.12+, FastAPI, SQLAlchemy 2.x, Alembic migrations, Pydantic v2, PostgreSQL (+ `pgvector`), optional Redis + worker  
> **Status:** Design complete for review  
> **Last updated:** 24 Dec 2026

---

## 1. Layered Modular Structure

Every feature module lives under `backend/app/modules/<module_name>/` and follows **strict directional dependencies**:

`router.py` (HTTP/auth/validation) → `service.py` (business rules & orchestration) → `repository.py` (SQLAlchemy queries) → `models.py` (ORM tables).

Pure calculation/matching rules (e.g., financial math, Reality Checker pillars, scholarship matching) live in **`engine.py` / `domain.py`** with **zero FastAPI or DB imports**, making them trivial to unit-test!

```text
backend/
├── alembic/                      # Versioned DB migrations (single chain)
├── app/
│   ├── main.py                   # FastAPI app factory, middleware, exception handlers, /health, /ready
│   ├── core/
│   │   ├── config.py             # Pydantic BaseSettings (env vars; fail fast on missing prod secrets)
│   │   ├── database.py           # Engine, SessionLocal/async_session, Base
│   │   ├── security.py           # Argon2id hashing, token/cookie helpers, CSRF check
│   │   ├── permissions.py        # FastAPI RBAC & ownership dependencies
│   │   ├── rate_limit.py         # Redis-backed limiter (in-memory fallback for single-node dev)
│   │   ├── errors.py             # Domain exceptions & unified safe JSON error envelope
│   │   ├── logging.py            # Structured JSON logger with PII/secret redaction filter
│   │   ├── storage.py            # StorageProvider interface + S3 adapter + dev private-dir adapter
│   │   └── decimal_utils.py      # Safe Decimal rounding & currency formatting helpers
│   ├── modules/
│   │   ├── auth/                 # Signup (age gate), verify email, login, logout, reset, sessions
│   │   ├── profile/              # Student profile, privacy defaults, notification prefs, account delete
│   │   ├── provenance/           # DataSource registry, review queue, stale-date rules, AuditLog writer
│   │   ├── catalog/              # Countries, universities, courses, scholarships, exams, saved/compare
│   │   ├── finance/              # FX rates, proof-of-funds rules, FinancialPlanner + Decimal engine
│   │   ├── reality_check/        # 5-pillar deterministic engine + optional snapshot history
│   │   ├── applications/         # Applications, checklists, SOP/LOR trackers, deadline calendar
│   │   ├── documents/            # Private Document Vault (upload, validate, signed download, delete)
│   │   ├── visa/                 # Country visa guides, checklist templates, student progress
│   │   ├── community/            # P2: Mentors, opt-in requests, chat, discussions, report, block
│   │   ├── ai/                   # P1: RAG retrieval (pgvector), citations, fallback, guardrails
│   │   ├── notifications/        # In-app alerts, reminder scheduler, email adapter
│   │   └── admin/                # RBAC-protected console APIs (content CRUD, verification, mod, roles)
│   └── workers/
│       └── tasks.py              # Optional background worker (reminders, stale sweep, FX, RAG sync)
├── tests/
│   ├── unit/                     # Pure domain engines (finance, matching, reality_check, provenance)
│   ├── integration/              # FastAPI TestClient/AsyncClient + test PostgreSQL (AuthZ, uploads)
│   └── fixtures/                 # Clearly labeled test-only sample fixtures (never prod facts)
├── .env.example
└── pyproject.toml
```

### Module Communication Rule
- Modules **may** call another module's public `service.py` (or read-only query helper) via explicit dependency injection — **never** reach into another module's internal `repository.py` or mutate another module's tables directly.
- Example: When `admin` verifies a university tuition row, `admin` calls `provenance.service.verify_entity(...)`, which checks `source_id`, updates status, and inserts the immutable `AuditLog` record inside the **same database transaction**.

---

## 2. Independent Functional Modules & Key API Surface (`/api/v1`)

| Module | Base Prefix | Core Responsibilities | Auth Level |
|---|---|---|---|
| **Health** | `/health`, `/ready` | Liveness & DB readiness (no secrets/versions leaked) | Public |
| **Auth** | `/api/v1/auth` | Register (with age gate), verify email, login, refresh/logout, forgot/reset password, `me` | Public / Authenticated |
| **Profile** | `/api/v1/profile` | Profile CRUD, privacy settings, notification prefs, exam records, account deletion | `student`+ (Own) |
| **Catalog** | `/api/v1/countries`, `/universities`, `/courses`, `/scholarships`, `/exams`, `/saved` | Public search/filter/sort/paginate/compare + student save/unsave | Public read / Auth write |
| **Finance** | `/api/v1/finance` | Proof-of-funds rules, dated FX rates, Financial Plan CRUD, deterministic `calculate` endpoint | Public rules / Auth plans |
| **Reality Checker** | `/api/v1/reality-check` | Stateless `/preview` (flag-controlled), saved check CRUD, `/add-gap-task`, optional `/explain` (AI) | Preview public / Saved own |
| **Applications** | `/api/v1/applications` | Application CRUD, checklists, tasks, SOP/LOR status, consolidated deadline timeline | Auth (Own) |
| **Documents** | `/api/v1/documents` | Private upload, metadata list, tag-to-app, short-lived authorized download, delete | Auth (Own) |
| **Visa** | `/api/v1/visa` | Country visa guides (public, official links), personal checklist progress | Public guides / Auth checklist |
| **Community (P2)** | `/api/v1/community`, `/mentors`, `/messages` | Mentor directory, opt-in requests, participant-only threads, posts/replies, report, block | Mixed (strict AuthZ) |
| **AI Assistant (P1)** | `/api/v1/ai` | Conversations, RAG chat (`answer` + `citations[]` + fallback), inaccuracy report | Auth (Own, rate-limited) |
| **Notifications** | `/api/v1/notifications` | In-app notification list, mark read, unread count, reminder preferences | Auth (Own) |
| **Admin** | `/api/v1/admin` | DataSource CRUD, content CRUD, Review Queue, CSV/JSON import, mentor verification, reports/mod, audit logs, roles | `reviewer` / `moderator` / `admin` |

### Standard API Conventions
- **Versioning:** Prefix all app endpoints with `/api/v1`.
- **Pagination:** Standard cursor or `page`/`page_size` (default `20`, max `100`) returning `{ items, total, page, page_size }`.
- **Filters:** Explicit typed query parameters synchronized with React URL state.
- **Provenance envelope:** Factual DTOs always carry a standardized `provenance` block:
  ```json
  {
    "label": "official_source",
    "source_url": "https://www.gov.uk/student-visa",
    "source_title": "GOV.UK — Student visa",
    "country_code": "GB",
    "intake": "2026-27",
    "last_checked_at": "2026-12-24",
    "needs_review": false
  }
  ```
- **Decimal precision:** Return monetary amounts as exact decimal strings (or integer minor units + currency code, e.g., `{ "amount": "11904.00", "currency": "EUR", "period": "per_year" }`) — **never** imprecise binary floats.

---

## 3. Unified Error Handling & Structured Logging

### Standard Error Response Envelope
Never leak Python tracebacks, SQL errors, or internal paths:
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Enter a positive funding amount.",
    "field_errors": { "available_funding": "Must be greater than or equal to 0." },
    "request_id": "req_01j..."
  }
}
```

Standard mapping:
- `400` / `422` — Domain rule violation / Pydantic validation error
- `401` — Unauthenticated
- `403` — Authenticated without required role/permission
- `404` — Missing resource (also used where returning `403` would leak whether another user's private ID exists)
- `409` — Conflict (e.g., duplicate saved item, last-admin removal attempt)
- `413` — File upload exceeds max size
- `429` — Rate limit exceeded (with `Retry-After`)
- `500` — Safe generic error (*"Something went wrong. Please try again."*) + `request_id`

### Structured Logging Rules
- Every request attaches a correlation `request_id` (response header `X-Request-ID`).
- JSON log fields: `timestamp`, `level`, `request_id`, `method`, `path`, `status_code`, `latency_ms`, `user_id` *(pseudonymous UUID only when needed, never email/name)*, `event`.
- **Mandatory redaction filter** strips keys matching `password`, `token`, `authorization`, `cookie`, `secret`, `api_key`, `otp`, `file_content`, `message_body`.

---

## 4. Notifications & Reminders Architecture

Use an **adapter + transactional DB table** pattern so MVP works without over-engineering, and Redis/worker plugs in smoothly when traffic/reminders grow:

```mermaid
flowchart LR
    Src["Trigger Events (Deadline Approaching, Saved Source Stale, Mentor Request/Reply, Report Action)"]
    Svc["Notifications Service"]
    DB[("PostgreSQL: notifications + scheduled_reminders + delivery_logs")]
    Job["Worker / Periodic Job (Cron or Redis Queue — When Required)"]
    InApp["In-App Notification Center (GET /api/v1/notifications)"]
    Pref{"User Opted Into Email?"}
    Mail["Email Adapter (SMTP / SES / Resend)"]
    Skip["In-App Only (No Email Sent)"]

    Src --> Svc
    Svc --> DB
    DB --> InApp
    DB --> Job
    Job --> Pref
    Pref -->|"Yes (Idempotency Key Checked)"| Mail
    Pref -->|"No"| Skip
    Mail -->|"Record sent/failed status"| DB
```

### Notification Safety Rules
- **No sensitive content in emails:** Emails say *"You have an upcoming application deadline in 7 days — sign in to view details"* (never include GPA, bank amounts, loan letters, or private message text).
- **Idempotency keys:** `(user_id, reminder_type, entity_id, window)` prevents duplicate reminder emails on worker retries.
- **Unsubscribe / opt-out:** One-click preference toggle in Profile (`FR-PROF-004`).
- **Stale-source alerts:** Periodic job checks `next_review_due_at < now()` and creates in-app notices for students who saved the affected university/scholarship/visa guide.

---

## 5. When Redis & Background Jobs Are Justified

| Workload | MVP Default (No Redis Needed) | Enable Redis + Worker When |
|---|---|---|
| Rate limiting | Lightweight in-process limiter (single instance dev/alpha) | Multi-instance prod deployment or heavy AI traffic |
| Deadline / stale-source sweep | Simple scheduled CLI/cron command invoking `workers/tasks.py` | High user volume needing distributed locking |
| Email sending | Direct async call with timeout / DB retry queue | High email volume / retries under load |
| RAG chunk embedding (Phase 16) | Admin-triggered job | Frequent large catalog updates needing async queue |

*Trade-off:* Avoids forcing local developers or initial free/low-cost staging deploys to operate Redis on Day 1 while preserving clean plug-in interfaces.
