# GlobalPath — Non-Functional Requirements Specification

> **Phase:** Phase 2 — Product Requirements Document  
> **ID Convention:** `NFR-<CAT>-<NNN>`  
> **Last updated:** 24 Dec 2026

---

## 1. Security Requirements (`SEC`)

| ID | Requirement | Verification Method |
|---|---|---|
| `NFR-SEC-001` | **Password hashing:** Store passwords using a strong adaptive algorithm (Argon2id or bcrypt with appropriate cost factor). Never store plaintext or reversible passwords. | Unit/code review + auth test |
| `NFR-SEC-002` | **Authentication & session security:** Use cryptographically random tokens/sessions, `HttpOnly`, `Secure` (prod), `SameSite=Lax/Strict` cookies (or hardened token lifecycle with short-lived access + revocable refresh), and CSRF defense for cookie-auth state-changing routes. | Security/integration test |
| `NFR-SEC-003` | **Server-side RBAC & IDOR prevention:** Every protected API endpoint verifies both authentication and resource ownership or explicit role permission (`student`, `mentor`, `reviewer`, `moderator`, `admin`). UI hiding alone is forbidden. | Automated negative AuthZ tests (401/403) |
| `NFR-SEC-004` | **Input validation & injection defense:** Validate all request payloads via typed Pydantic schemas in FastAPI; use parameterized SQLAlchemy queries exclusively; escape/sanitize rendered user-generated content against XSS. | API tests + SAST/review |
| `NFR-SEC-005` | **Private file storage security:** Store uploaded documents outside public web roots/buckets. Enforce server-side MIME/magic-byte check, extension allowlist, size limit (e.g., max 10 MB per file — confirm exact cap in Phase 3), randomized object keys, and short-lived authorized download access. | Upload security & cross-user tests |
| `NFR-SEC-006` | **Rate limiting & abuse protection:** Apply rate limits on auth, password reset, AI assistant, file upload, mentorship request, and report endpoints (Redis-backed when scaled). | Integration test + config audit |
| `NFR-SEC-007` | **Secrets & config hygiene:** Zero API keys, DB credentials, or signing secrets in frontend code or Git history. Keep `.env` gitignored; maintain `.env.example` with placeholders only. | Repo secret scan + CI check |
| `NFR-SEC-008` | **Transport & HTTP hardening:** Enforce HTTPS in production; configure strict CORS allowlist and security headers (`CSP`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `X-Frame-Options` / `frame-ancestors`, `HSTS`). | Deployment header check |
| `NFR-SEC-009` | **Safe error handling & logging:** Never expose stack traces, SQL queries, or internal paths in API responses. Never log passwords, tokens, OTPs, PII documents, or private message bodies. | Log review + error-handler tests |
| `NFR-SEC-010` | **Credential prohibition:** Application forms must **never** request bank passwords, ATM PINs, OTPs, CVVs, or online banking logins. | Manual QA + code review |
| `NFR-SEC-011` | **Dependency hygiene:** Run dependency vulnerability scans (frontend `npm audit` / backend `pip-audit` or equivalent) before launch and on CI schedule. | CI / Phase 18 audit |

---

## 2. Privacy & Compliance Requirements (`PRIV`)

| ID | Requirement | Notes |
|---|---|---|
| `NFR-PRIV-001` | **Data minimization:** Collect only fields strictly required for the feature the student uses. Allow skipping non-essential profile fields during onboarding. | Aligned with `05_UX_FLOWS.md` |
| `NFR-PRIV-002` | **Private-by-default profile:** Academic scores, budgets, financial plans, Reality Checker runs, applications, visa checklists, and uploaded documents are private to the owning user unless explicitly shared per action. | Verified in `AUTH`/`COMM` tests |
| `NFR-PRIV-003` | **India DPDP Act 2023 alignment:** Provide clear plain-language privacy notice, purpose-specific consent, data access/correction/erasure workflows, breach-response readiness, and **under-18 safeguard** (block self-signup <18 or require verifiable parental consent — see PRD Open Decision #1). No behavioral tracking or targeted ads. | Legal review required before public launch |
| `NFR-PRIV-004` | **No third-party lead selling:** Never sell, rent, or transfer student emails, phone numbers, or profiles to study-abroad agencies, lenders, or partner universities. | Core trust commitment |
| `NFR-PRIV-005` | **AI data boundary:** Never transmit private uploaded documents (passports, bank statements, transcripts) to external LLM APIs without explicit, informed per-action consent. | Enforced in AI backend service |
| `NFR-PRIV-006` | **Data retention & deletion:** Deleted accounts and documents must be removed from active access immediately and purged from storage/backups per documented retention schedule (Phase 3). | Verified via deletion tests |

---

## 3. Accessibility Requirements (`A11Y` — Target: WCAG 2.2 AA)

| ID | Requirement |
|---|---|
| `NFR-A11Y-001` | **Keyboard accessibility:** 100% of interactive controls, filters, drawers, dialogs, tabs, and menus operable via keyboard alone (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, arrow keys where standard) with logical focus order and dialog focus trapping. |
| `NFR-A11Y-002` | **Visible focus indicators:** Distinct, high-contrast `:focus-visible` indicator on every interactive element (never `outline: none` without replacement). |
| `NFR-A11Y-003` | **Contrast compliance:** Meet WCAG 2.2 AA — ≥ **4.5:1** for normal text, ≥ **3:1** for large text (`≥ 24 px` or `≥ 18.66 px` bold) and UI components/borders communicating state. Audit all proposed tokens from `02_VISUAL_DESIGN_SYSTEM.md` (`DOC-007`). |
| `NFR-A11Y-004` | **Non-color state communication:** Never rely on color alone to signal status, errors, or reliability labels — always pair with text label and/or consistent Lucide icon. |
| `NFR-A11Y-005` | **Semantics & ARIA:** Proper heading hierarchy (`h1`–`h4`), landmark regions (`header`, `nav`, `main`, `footer`), table `<caption>` + `<th scope>`, visible `<label>` tied to every input, `aria-describedby` for hints/errors, `aria-live` announcements for async loading/errors/toasts. |
| `NFR-A11Y-006` | **Zoom & reflow:** Fully usable at **200% browser zoom** and `320 px` CSS width without overlapping text or forced horizontal scrolling (except intentional wide data tables with scroll affordance). |
| `NFR-A11Y-007` | **Touch targets:** Aim for minimum **44 × 44 CSS px** interactive hit areas on mobile/touch viewports (`06_RESPONSIVE_AND_ACCESSIBILITY.md`). |
| `NFR-A11Y-008` | **Motion & media:** Respect `prefers-reduced-motion: reduce`; zero auto-playing audio/video; meaningful `alt` text on informative images and `alt=""` on decorative imagery. |

---

## 4. Responsive & Internationalization Requirements (`RESP` / `I18N`)

| ID | Requirement |
|---|---|
| `NFR-RESP-001` | Support all 5 documented breakpoints cleanly: Small mobile (`≤ 479 px`), Mobile (`480–767 px`), Tablet (`768–1023 px`), Desktop (`1024–1279 px`), Wide desktop (`≥ 1280 px`). |
| `NFR-RESP-002` | Mobile: single-column cards, full-width form controls (no cramped multi-column forms), accessible drawer nav, viewport-fitting scrollable modals, card-stacked or intentionally scrollable tables. |
| `NFR-RESP-003` | Desktop: centered content container (`1200–1280 px`), long-form reading measure (`680–760 px`), stable authenticated sidebar. |
| `NFR-I18N-001` | Use simple international English (`07_CONTENT_AND_MICROCOPY.md`), avoid idioms, keep layouts resilient to longer text strings. |
| `NFR-I18N-002` | Always show **ISO currency codes** (`EUR 1,200`, `INR 1,20,000`, `USD 25,000`), never ambiguous bare symbols (`$`, `₹`). |
| `NFR-I18N-003` | Display **unambiguous dates** (`24 Dec 2026`) with explicit timezone for live deadlines/cutoffs where relevant. |
| `NFR-I18N-004` | Avoid hard-coding physical left/right styling assumptions where logical CSS properties keep future RTL support feasible. |

---

## 5. Performance & Scalability Requirements (`PERF`)

*(Initial sensible engineering budgets for a modular monolith on modest hosting — tune with real telemetry post-launch.)*

| ID | Requirement | Target Budget |
|---|---|---|
| `NFR-PERF-001` | Public page load performance (mobile 4G simulation) | Target LCP ≤ 2.5 s, CLS ≤ 0.1, INP ≤ 200 ms |
| `NFR-PERF-002` | Standard read API latency (filtered discovery, checklists, plans) | Target p95 ≤ 400 ms (server processing, excluding external LLM/network calls) |
| `NFR-PERF-003` | Deterministic Student Reality Checker endpoint latency | Target p95 ≤ 500 ms (without optional AI explanation) |
| `NFR-PERF-004` | AI Assistant response handling | Show immediate streaming/busy state; enforce configurable timeout & graceful retry/error |
| `NFR-PERF-005` | Pagination & indexing | Paginate all list endpoints (default ≤ 20–25 items, max 100); index foreign keys, filter columns, `status`, and `last_checked_at` |
| `NFR-PERF-006` | Modular scalability | Stateless FastAPI app instances behind standard load balancing; Redis/background workers introduced only when justified (reminders, rate limits, async RAG indexing) |

---

## 6. Reliability, Maintainability & Observability (`REL` / `MAINT`)

| ID | Requirement |
|---|---|
| `NFR-REL-001` | **Graceful degradation:** If optional external services (LLM API, FX feed, email provider) are temporarily down, core platform browsing, checklists, saved plans, and deterministic Reality Checker continue working using last-known dated FX + clear outage/stale notice. |
| `NFR-REL-002` | **Backups & recovery:** Automated daily PostgreSQL backups + point-in-time/object storage versioning in production, with a documented and tested restore drill before launch (Phase 18). |
| `NFR-REL-003` | **Health & readiness probes:** Expose `/health` (liveness) and `/ready` (DB connectivity) endpoints without leaking sensitive config. |
| `NFR-REL-004` | **Structured observability:** Request IDs, latency, error rates, and audit logs structured cleanly (zero PII/secrets/document contents in logs). |
| `NFR-MAINT-001` | **Modular monolith discipline:** Clean separation across `frontend` (`components`, `features`, `services/api`, `types`, `tokens`) and `backend` (`api/routers`, `schemas`, `domain/services`, `models`, `db/migrations`, `core`). No business logic inside UI components. |
| `NFR-MAINT-002` | **Schema migrations:** All database changes managed strictly via versioned migrations (e.g., Alembic); zero untracked manual production DDL. |
| `NFR-MAINT-003` | **Automated testing:** Unit tests required for all deterministic financial/FX/gap calculations, scholarship matching logic, and Reality Checker pillars; integration tests for AuthZ/RBAC/uploads/provenance; E2E + axe checks on core journeys. |
| `NFR-MAINT-004` | **Data-honesty CI/QA check:** Pre-release checklist (`08_DESIGN_QA_CHECKLIST.md`) ensures zero placeholder facts, zero dead links, and accurate provenance badges before any release. |
| `NFR-MAINT-005` | **Browser compatibility:** Support latest 2 major versions of Chrome, Firefox, Safari, and Edge on desktop + mobile Safari/Chrome. |
| `NFR-MAINT-006` | **Light mode first:** Do not add dark mode until light theme is completely consistent and verified across all screens. |
