# GlobalPath — Development Progress Tracker

> **Companion master plan:** [GLOBALPATH_MASTER_PLAN.md](./GLOBALPATH_MASTER_PLAN.md)  
> **Rule:** Update this file after every meaningful development session. Never delete prior history. Never mark a phase `COMPLETED` without passing the checklist in Section 11 and verifying actual implementation/tests.

---

## 1. Current Project Status

- **Current phase:** **User Phase 08 — Public Website and Student Dashboard** (`IN REVIEW`) — *(Master Plan Phase 6 Public Website & Student Dashboard shell)*
- **Current task:** User installs/starts local PostgreSQL 16 (or Docker) to run migrations + seed + live end-to-end browser verification (`ENV-001`); awaiting sign-off before Phase 9
- **Overall progress:** **0 / 18 phases completed (0%)** *(Master Plan Phases 1–7 + User Phases 06–08 DB/Auth/Website/Dashboard are `IN REVIEW` pending explicit user sign-off, live PostgreSQL run, and manual browser check; counted strictly when `COMPLETED`)*
- **Last updated date:** 26 Dec 2026
- **Current development status:** `IN REVIEW` — Complete public website (`Home`, `About`, `How It Works`, `Features`, `Contact & Feedback`), backend `/api/v1/dashboard/summary` & `/api/v1/feedback` (`0003_feedback_messages`), reusable dashboard widgets, auth-aware nav, backend 20/20 & frontend 19/19 tests + build all pass.

---

## 2. Phase Status Table

| Phase | Phase Name | Status | Start Date | Completion Date | Audit Status | Important Notes |
|---|---|---|---|---|---|---|
| 1 | Research and Problem Validation | `IN REVIEW` | 24 Dec 2026 | — | Self-audited; pending user sign-off | 6 research docs created; real interviews/survey still open (`R-01`) |
| 2 | Product Requirements, Scope & MVP Definition | `IN REVIEW` | 24 Dec 2026 | — | Self-audited; pending user sign-off | 6 PRD docs created; 4 open decisions surfaced for user |
| 3 | Technical Architecture, Data Model & Trust Framework | `IN REVIEW` | 24 Dec 2026 | — | Self-audited; pending user sign-off | 6 architecture docs + 7 Mermaid diagrams created; column-level ER/Alembic in Phase 4 |
| 4 | Repository Setup, Infrastructure & Dev Environment | `IN REVIEW` | 24 Dec 2026 | — | Frontend & backend pass; Postgres & CI pending | User Phase 05 initialized FastAPI/SQLAlchemy/Alembic/API client/ErrorBoundary/READMEs; live `/health` `200`, `/ready` `503` (no local Postgres) |
| 5 | Design System, Tokens & Reusable Component Library | `IN REVIEW` | 24 Dec 2026 | — | Automated checks passed; manual browser check pending | Executed as User Phase 04; tokens, UI library, layouts, `/design-system`, 10/10 tests & build pass |
| 6 | Public Website & Marketing Pages | `IN REVIEW` | 26 Dec 2026 | — | Automated tests & build passed; manual browser check pending | User Phase 08 built Home, About, How It Works, Features, Contact & Feedback (DB-backed) |
| 7 | Authentication, Authorization, Privacy Controls & Student Profile | `IN REVIEW` | 25 Dec 2026 | — | Automated security & UI tests passed; live Postgres & browser check pending | Full auth/profile APIs, `0002_profile_fields`, 8 React pages, 17/17 BE + 16/16 FE tests pass |
| 8 | Data Source Registry, Ingestion Pipeline & Admin Content Foundation | `NOT STARTED` | — | — | Not audited | Depends on Phases 3, 7 |
| 9 | University & Course Discovery Module | `NOT STARTED` | — | — | Not audited | Depends on Phases 5, 8 |
| 10 | Scholarship Discovery & Potential Matching Module | `NOT STARTED` | — | — | Not audited | Depends on Phases 7, 8 |
| 11 | Exam Guide & Preparation Module | `NOT STARTED` | — | — | Not audited | Depends on Phases 5, 8 |
| 12 | Financial Planner & Proof-of-Funds Guidance | `NOT STARTED` | — | — | Not audited | Depends on Phases 7, 9, 10 |
| 13 | Application Manager & Private Document Vault | `NOT STARTED` | — | — | Not audited | Depends on Phases 7, 9 |
| 14 | Visa Assistant & Country Readiness Checklists | `NOT STARTED` | — | — | Not audited | Depends on Phases 7, 8, 13 |
| 15 | Student Community & Peer Mentorship | `NOT STARTED` | — | — | Not audited | Depends on Phases 7, 8 |
| 16 | Source-Grounded AI Assistant | `NOT STARTED` | — | — | Not audited | Depends on Phases 8, 9, 10, 11, 14 |
| 17 | Full Admin Portal, Audit Logs, Moderation & Governance | `NOT STARTED` | — | — | Not audited | Depends on Phases 8, 15, 16 |
| 18 | End-to-End QA, Accessibility, Security Hardening, Launch & Handover | `NOT STARTED` | — | — | Not audited | Depends on Phases 6, 12–17 |

---

## 3. Current Development Session

### Session 010 — 26 Dec 2026 (User Phase 08 — Public Website and Student Dashboard)

- **Date:** 26 Dec 2026
- **Phase:** User Phase 08 / Master Plan Phase 6 — Public Website & Authenticated Student Dashboard
- **Objective:** Build the calm, honest public website (`Home`, `About`, `How It Works`, `Features`, `Contact & Feedback`) and the authenticated Student Dashboard powered strictly by real backend APIs and reusable widgets, with meaningful empty states and zero fabricated user progress or statistics — without starting Phase 9.
- **Work performed:**
  - Added backend `dashboard` module (`models.py`, `schemas.py`, `service.py`, `router.py`) exposing `GET /api/v1/dashboard/summary` (strictly owner-scoped: real profile completion, saved universities/scholarships counts, upcoming deadlines, application progress, pending document tasks, financial plan/budget summary, rule-driven recommended next steps) and rate-limited `POST /api/v1/feedback`.
  - Added Alembic migration `0003_feedback_messages.py` (43 total ORM tables) and registered `FeedbackMessage` in `app/db/models.py`; wired routers into `app/main.py`.
  - Built 5 public React pages: `HomePage` (`/`), `AboutPage` (`/about`), `HowItWorksPage` (`/how-it-works`), `FeaturesPage` (`/features` with honest `Live now` vs. `Planned` labels), and `ContactPage` (`/contact`).
  - Built reusable dashboard widgets (`frontend/src/components/dashboard/DashboardWidgets.tsx`) and `DashboardPage` (`/dashboard`) with loading skeletons, recoverable error retry, and honest empty states for new students.
  - Updated `PublicHeader` (auth-aware right-hand buttons + clean nav), `Footer`, and `App.tsx`.
  - Added `backend/tests/test_dashboard_feedback.py` and `frontend/src/tests/homeDashboard.test.tsx`; updated `test_database.py` (43 tables) and wrapped `AuthProvider` in `designSystem.test.tsx`.
  - Increased Vitest `testTimeout` to `15000` in `vite.config.ts` to avoid parallel `jsdom` timeouts on Windows.
- **Files created:**
  - `backend/app/modules/dashboard/{models.py,schemas.py,service.py,router.py}`
  - `backend/alembic/versions/0003_feedback_messages.py`
  - `backend/tests/test_dashboard_feedback.py`
  - `frontend/src/services/dashboardApi.ts`
  - `frontend/src/components/dashboard/DashboardWidgets.tsx`
  - `frontend/src/pages/{HomePage.tsx,AboutPage.tsx,HowItWorksPage.tsx,FeaturesPage.tsx,ContactPage.tsx,DashboardPage.tsx}`
  - `frontend/src/tests/homeDashboard.test.tsx`
- **Files modified:** `backend/app/db/models.py`, `backend/app/main.py`, `backend/tests/test_database.py`, `frontend/src/components/layout/{PublicHeader.tsx,Footer.tsx}`, `frontend/src/App.tsx`, `frontend/src/tests/designSystem.test.tsx`, `frontend/vite.config.ts`, `GLOBALPATH_PROGRESS.md`
- **Database changes:** Added `feedback_messages` table via migration `0003_feedback_messages` (43 total ORM tables).
- **API changes:** Added `GET /api/v1/dashboard/summary` and `POST /api/v1/feedback`.
- **Tests executed:** Backend `ruff check`, `ruff format --check`, `alembic heads`, `pytest`; Frontend `npm run typecheck`, `npm test`, `npm run build`.
- **Test results:** Backend `pytest` **20/20 PASS**, `ruff` **0 errors**, **50 files formatted**, `alembic heads` **`0003_feedback_messages (head)`**; Frontend `typecheck` **PASS**, `vitest` **19/19 PASS**, `tsc -b && vite build` **PASS** (14.59s).
- **Remaining issues:** Live PostgreSQL 16 verification still open (`ENV-001`); manual browser check on `375px / 768px / 1440px` pending. Did **not** proceed to Phase 9.

### Session 009 — 25 Dec 2026 (User Phase 07 — Authentication and Student Profile Module)

- **Date:** 25 Dec 2026
- **Phase:** User Phase 07 / Master Plan Phase 7 — Authentication, Authorization, Privacy Controls & Student Profile
- **Objective:** Implement secure authentication (register, login, logout, salted password hashing, email verification, password reset, opaque `HttpOnly` cookie + CSRF sessions, rate limiting, RBAC), student profile & academic records APIs with private-by-default visibility controls, React UX pages, and security/isolation tests — without starting Phase 8.
- **Work performed:**
  - Added backend security core: `security.py` (salted memory-hard `scrypt`, SHA-256 token hashing, timing-safe comparisons), `rate_limit.py` (sliding-window limiter returning `429` + `Retry-After`), `email.py` (`DevOutboxEmailProvider` adapter — never logs raw tokens), and `permissions.py` (`require_auth`, `require_csrf`, `require_verified_email`, `require_role`).
  - Added migration `0002_profile_fields.py` extending `student_profiles` with `phone_number`, `current_education_level`, `approx_budget_max_amount`, `english_exam_status`, and `application_progress_stage` + CHECK constraints (keeping `0001_initial_schema.py` immutable).
  - Built `auth` module (`/api/v1/auth`: `/register`, `/login`, `/logout`, `/me`, `/verify-email`, `/resend-verification`, `/forgot-password`, `/reset-password`, `/admin-check`). Zero email enumeration on login/forgot-password; revokes all sessions on password reset.
  - Built `profile` module (`/api/v1/profile`: `GET`/`PUT`, `/privacy`, `/countries`, `/academics` CRUD). Owner-scoped SQL filtering returns `404` on cross-user record IDs.
  - Updated `frontend/src/services/apiClient.ts` with in-memory CSRF token attachment (never `localStorage`), created `authApi.ts`, `profileApi.ts`, `AuthContext.tsx`, `RequireAuth.tsx`, and `ProfileFormSections.tsx`.
  - Created React pages: `RegisterPage` (`/sign-up`), `LoginPage` (`/sign-in`), `ForgotPasswordPage` (`/forgot-password`), `ResetPasswordPage` (`/reset-password`), `VerifyEmailPage` (`/verify-email`), `ProfileSetupWizardPage` (`/profile/setup`), `ProfileOverviewPage` (`/profile`), `ProfileEditPage` (`/profile/edit`); wired into `App.tsx`.
  - Fixed `Button` prop mismatches (`isLoading` → `loading`, `variant="ghost"` → `variant="tertiary"`) and replaced provenance badge misuse on email verification pill with neutral status pill.
  - Added `backend/tests/test_auth_profile.py` (5 security/isolation tests) and `frontend/src/tests/authProfile.test.tsx` (3 frontend tests).
- **Files created:**
  - `backend/app/core/{security.py,rate_limit.py,email.py,permissions.py}`
  - `backend/alembic/versions/0002_profile_fields.py`
  - `backend/app/modules/auth/{schemas.py,service.py,router.py}`
  - `backend/app/modules/profile/{schemas.py,service.py,router.py}`
  - `backend/tests/test_auth_profile.py`
  - `frontend/src/services/{authApi.ts,profileApi.ts}`, `frontend/src/context/AuthContext.tsx`
  - `frontend/src/components/{RequireAuth.tsx,ProfileFormSections.tsx}`
  - `frontend/src/pages/{RegisterPage.tsx,LoginPage.tsx,ForgotPasswordPage.tsx,ResetPasswordPage.tsx,VerifyEmailPage.tsx,ProfileSetupWizardPage.tsx,ProfileOverviewPage.tsx,ProfileEditPage.tsx}`
  - `frontend/src/tests/authProfile.test.tsx`
- **Files modified:** `backend/app/core/config.py`, `backend/app/modules/profile/models.py`, `backend/app/main.py`, `frontend/src/services/apiClient.ts`, `frontend/src/App.tsx`, `GLOBALPATH_PROGRESS.md`
- **Database changes:** Added migration `0002_profile_fields` (5 nullable/defaulted columns + 4 CHECK constraints on `student_profiles`). Verified via clean SQLite migration + offline PostgreSQL DDL.
- **API changes:** Added `/api/v1/auth/*` (9 endpoints) and `/api/v1/profile/*` (7 endpoints).
- **Tests executed:** Backend `ruff check`, `ruff format --check`, `alembic heads`, `pytest`, offline PG DDL for `0002_profile_fields`; Frontend `npm run typecheck`, `npm test`, `npm run build`.
- **Test results:** Backend `pytest` **17/17 PASS**, `ruff` **0 errors**, **44 files formatted**, `alembic heads` **`0002_profile_fields (head)`**; Frontend `typecheck` **PASS**, `vitest` **16/16 PASS**, `tsc -b && vite build` **PASS** (19.99s).
- **Remaining issues:** Production transactional SMTP/SES/Resend email adapter not yet wired (dev outbox adapter active in `development`/`test`); live PostgreSQL 16 verification still pending (`ENV-001`); manual browser click-through pending. Did **not** proceed to Phase 8.

### Session 008 — 25 Dec 2026 (User Phase 06 — Database Design and Implementation)

- **Date:** 25 Dec 2026
- **Phase:** User Phase 06 — GlobalPath Database Design and Implementation *(builds the relational PostgreSQL foundation underneath Master Plan Phases 4/7–15; does not start Master Plan Phase 6 Public Website or User Phase 07)*
- **Objective:** Design and implement the normalized PostgreSQL schema covering all requested entities (users, RBAC, profiles, academics, countries/cities, universities, courses, intakes, scholarships/eligibility, exams/requirements, applications, documents, tasks, finance, visa, mentors, mentorship requests, conversations/messages, blocks/reports, notifications, data sources, verification history, admin audit logs), Alembic initial migration, safe idempotent seed data, tests, and DB documentation.
- **Work performed:**
  - Confirmed `docker`, `psql`, `pg_isready`, `postgres`, and `C:\Program Files\PostgreSQL` are still absent on this workstation (`ENV-001`).
  - Wrote [ERD.md](./docs/database/ERD.md) (5 domain Mermaid ER diagrams) and [schema.md](./docs/database/schema.md) (normalization decisions, deferred tables, PK/FK/constraints/indexes/cascades, sensitive data handling, privacy isolation rules, and seed/migration commands).
  - Updated `backend/app/core/database.py` with deterministic `NAMING_CONVENTION` and dialect-safe `connect_args`; added `backend/app/core/db_types.py` (`JSONType` → native PostgreSQL `JSONB` / SQLite `JSON`, timestamp & UUID mixins, default-private JSON constants).
  - Created 42 normalized SQLAlchemy 2.x ORM tables across 10 modules (`auth`, `provenance`, `catalog`, `profile`, `finance`, `applications`, `documents`, `visa`, `community`, `notifications`) plus central registry `backend/app/db/models.py`.
  - Created idempotent seed script `backend/app/db/seed.py` (5 roles, 7 permissions + mappings, 7 countries, 7 exam structures with `NULL` fees, 9 official URLs honestly seeded as `needs_review` with `reviewed_by_id=NULL`). Zero fabricated university/scholarship/fee facts.
  - Created initial Alembic migration `backend/alembic/versions/0001_initial_schema.py` (42 tables + 1 deferred FK `fk_countries_portal_source_data_sources` using `batch_alter_table`).
  - Caught and fixed two subtle generator issues during offline PostgreSQL DDL inspection: double-prefixed constraint names (fixed via `op.f(...)`) and `sa.Text` matching `sa.String` subclass check (fixed by checking `sa.Text` before `sa.String`).
  - Added `path_separator = os` in `backend/alembic.ini` and `E501` ignore for `alembic/**` in `backend/pyproject.toml`.
  - Created `backend/tests/test_database.py` exercising full clean migration round-trip (`upgrade head` → `downgrade base` → `upgrade head`), ORM parity (42 tables), PostgreSQL native DDL compilation (`UUID`, `JSONB`, `NUMERIC`, `TIMESTAMPTZ`, named CHECKs), idempotent honest seeding, non-decorative verified `DataSource` CHECK, `ExamRequirement` XOR CHECK, doc size cap (`10 MB`), FX pair CHECK, user isolation, cascade deletion vs. append-only audit retention (`SET NULL`).
- **Files created:**
  - `docs/database/ERD.md`, `docs/database/schema.md`
  - `backend/app/core/db_types.py`, `backend/app/db/__init__.py`, `backend/app/db/models.py`, `backend/app/db/seed.py`
  - `backend/app/modules/{auth,provenance,catalog,profile,finance,applications,documents,visa,community,notifications}/models.py`
  - `backend/alembic/versions/0001_initial_schema.py`
  - `backend/tests/test_database.py`
- **Files modified:** `backend/app/core/database.py`, `backend/alembic/env.py`, `backend/alembic.ini`, `backend/pyproject.toml`, `GLOBALPATH_PROGRESS.md`
- **Database changes:** Initial schema migration `0001_initial_schema` (42 tables) created and verified via offline PostgreSQL DDL + clean SQLite migration round-trip. Not yet applied to a live PostgreSQL server (`ENV-001`).
- **API changes:** None (schema/models/migration only).
- **Tests executed:** `pytest` (12 tests), `ruff check .`, `ruff format --check .`, `alembic heads`, offline PostgreSQL `alembic upgrade head --sql` & `alembic downgrade 0001_initial_schema:base --sql`.
- **Test results:** `pytest` **12/12 PASS** (8.18s; 1 pre-existing Starlette `httpx` warning); `ruff check` **0 errors**; `ruff format --check` **32 files formatted**; `alembic heads` **`0001_initial_schema (head)`**; offline PostgreSQL upgrade & downgrade SQL **PASS** (clean `UUID`, `TEXT`, `JSONB`, `NUMERIC`, `TIMESTAMPTZ`, single-prefixed constraint names).
- **Bugs discovered & fixed:** Fixed `char_length` → `length` for cross-dialect ASCII ISO checks; fixed double-prefixed constraint names in generated migration via `op.f(...)`; fixed `sa.Text` subclass check ordering in generator.
- **Remaining issues:** Live PostgreSQL 16 (+ `pgvector`) execution (`alembic upgrade head` + `python -m app.db.seed` against real Postgres) still blocked by missing local PostgreSQL/Docker (`ENV-001`). Did **not** proceed to Phase 7.

### Session 007 — 24 Dec 2026 (User Phase 05 — Project Initialization / Master Plan Phase 4 Completion)

- **Date:** 24 Dec 2026
- **Phase:** User Phase 05 — Project Initialization *(Master Plan Phase 4 — Repository Setup, Infrastructure & Dev Environment)*
- **Objective:** Initialize the modular-monolith FastAPI + SQLAlchemy + Alembic + PostgreSQL backend, add frontend API client / ErrorBoundary / live health-check widget, add linting/formatting/tests/READMEs/dev script, and test live frontend-to-backend connectivity — zero fake business functionality.
- **Work performed:**
  - Verified Python `3.13.9` installed; confirmed `docker` and `psql` are **not** installed/on `PATH` on this machine.
  - Created isolated Python virtual environment `backend/.venv` and installed `requirements-dev.txt` (`fastapi`, `uvicorn`, `pydantic-settings`, `sqlalchemy`, `alembic`, `psycopg[binary]`, `pytest`, `httpx`, `ruff`).
  - Built modular backend core: typed `config.py`, SQLAlchemy `database.py` (with fast `connect_timeout=3` probe caught during live test!), JSON `logging.py` with secret/PII redaction, unified safe `errors.py`, `main.py` factory with CORS + request-ID + security headers, `modules/health/router.py` (`/health`, `/ready`, `/api/v1/health`, `/api/v1/ready`), and `alembic` setup.
  - Added optional root `docker-compose.yml` (`pgvector/pgvector:pg16`), `scripts/dev-check.ps1`, `backend/README.md`, `frontend/README.md`, `backend/.env.example`.
  - Added frontend `apiClient.ts`, `healthApi.ts`, `ErrorBoundary.tsx` (wired in `main.tsx`), real `SystemStatusCheck.tsx` widget on Home (replaced `verified` badge with neutral success badge for honesty), and `apiClient.test.ts`.
  - Fixed minor `ruff` S105 false positive in tests and formatting in `logging.py`; caught and fixed slow `/ready` hang by adding `connect_timeout=3`.
- **Files created:**
  - `docker-compose.yml`, `scripts/dev-check.ps1`
  - `backend/pyproject.toml`, `backend/requirements.txt`, `backend/requirements-dev.txt`, `backend/.env.example`, `backend/README.md`, `backend/alembic.ini`, `backend/alembic/env.py`, `backend/alembic/script.py.mako`, `backend/alembic/versions/.gitkeep`
  - `backend/app/__init__.py`, `backend/app/main.py`, `backend/app/core/*` (`config.py`, `database.py`, `errors.py`, `logging.py`), `backend/app/modules/*` (`health/router.py`, `README.md`), `backend/tests/test_health.py`
  - `frontend/README.md`, `frontend/src/services/apiClient.ts`, `frontend/src/services/healthApi.ts`, `frontend/src/components/ErrorBoundary.tsx`, `frontend/src/components/SystemStatusCheck.tsx`, `frontend/src/tests/apiClient.test.ts`
- **Files modified:** `frontend/src/main.tsx`, `frontend/src/pages/FoundationHomePage.tsx`, `GLOBALPATH_MASTER_PLAN.md`, `GLOBALPATH_PROGRESS.md`
- **Database changes:** SQLAlchemy & Alembic configured; zero tables/migrations generated yet (no domain models in Phase 05).
- **API changes:** Added `GET /health`, `GET /api/v1/health`, `GET /ready`, `GET /api/v1/ready`.
- **Tests executed:** Backend `ruff check .`, `ruff format --check .`, `pytest`, `alembic heads`, live `uvicorn` HTTP + CORS probe (`/api/v1/health` & `/api/v1/ready`); Frontend `npm run typecheck`, `npm test`, `npm run build`.
- **Test results:** Backend `ruff` **0 errors**, `ruff format` **15 files formatted**, `pytest` **5/5 PASS**, `alembic heads` exit `0`, live `/api/v1/health` **`200`** with `Access-Control-Allow-Origin: http://localhost:5173`, live `/api/v1/ready` **`503`** (`database: unavailable` — honest fail-fast when Postgres offline); Frontend `typecheck` **PASS**, `vitest` **13/13 PASS**, `vite build` **PASS** (8.45s).
- **Bugs discovered:** `/api/v1/ready` hung past 4s when PostgreSQL wasn't running locally; initial `ruff` flagged S105 on test assertion literal & 1-line formatting in `logging.py`.
- **Bugs fixed:** Added `connect_args={"connect_timeout": 3}` in `database.py`; scoped `S105`/`S106` ignore to `tests/**`; formatted `logging.py`.
- **Remaining issues:** PostgreSQL/Docker is not installed locally (required before running Alembic migrations in upcoming DB/Auth phase); CI workflow file (`.github/workflows/ci.yml`) not yet added; `SEC-001` frontend `npm audit` triage still pending online; manual browser click-through of Frontend ↔ Backend button pending.

### Session 006 — 24 Dec 2026 (User Phase 04 — UI/UX Design Implementation / Master Plan Phases 4[FE]+5)

- **Date:** 24 Dec 2026
- **Phase:** User Phase 04 — UI/UX Design Implementation *(covers Master Plan Phase 4 frontend scaffold + Phase 5 Design System & Component Library)*
- **Objective:** Scaffold the React + Vite + TypeScript + Tailwind CSS v4 frontend and implement GlobalPath's exact documented design tokens, reusable accessible component library, global layouts, responsive navigation, temporary design showcase, tests, and design-system docs — without implementing business features or starting Phase 5.
- **Work performed:**
  - Checked Node (`v24.21.0`) and npm (`11.19.0`); confirmed no prior frontend code existed.
  - Added root `.gitignore` and scaffolded `frontend/` (`package.json`, `vite.config.ts`, `tsconfig*.json`, `index.html`, `.env.example`, `src/vite-env.d.ts`).
  - Installed packages (`react`, `react-dom`, `react-router-dom`, `lucide-react`, `@fontsource/inter`, `tailwindcss` v4, `vite`, `typescript`, `vitest`, `@testing-library/*`, `jsdom`).
  - Ran programmatic WCAG 2.2 AA contrast audit on all documented colors; preserved exact hex values verbatim in `tokens.css` and added accessible text companions `teal-700` (`#116B64`, `6.34:1`) and `warning-text` (`#8A530F`, `6.32:1`).
  - Built full reusable UI library (`Button`, `StatusBadge`, `Card`, `InlineAlert`, `Skeleton`/`CardSkeleton`, `EmptyState`, `ErrorState`, `SuccessState`, `ToastProvider`/`useToast`, `FormField`, `TextInput`, `PasswordInput`, `TextArea`, `Select`, `CurrencyInput`, `Checkbox`, `RadioGroup`, `FileUploadControl`, `Modal`, `ConfirmDialog`, `Drawer`, `Breadcrumbs`, `Tabs`, `Pagination`, `SearchFilterBar`, `DataTable`, `ProgressBar`, `Stepper`, `Checklist`, `Timeline`).
  - Built layout shells (`PublicLayout`, `DashboardLayout`, `PublicHeader`, `SidebarNavList`, `PageHeader`, `ContentContainer`, `Footer`) and domain cards (`ProvenanceBanner`, `UniversityCard`, `ScholarshipCard`, `ExamCard`, `MentorCard`, `TaskCard`).
  - Built honest `FoundationHomePage`, temporary `/design-system` interactive showcase (labeled *specimen text only*), and transparent `ModuleNotImplementedPage` stubs (zero fake features or dead links).
  - Created `docs/design/component_documentation.md` and `docs/design/design_system_verification_checklist.md`.
- **Files created:**
  - `.gitignore`
  - `frontend/package.json`, `frontend/package-lock.json`, `frontend/vite.config.ts`, `frontend/tsconfig.json`, `frontend/tsconfig.app.json`, `frontend/tsconfig.node.json`, `frontend/index.html`, `frontend/.env.example`, `frontend/src/vite-env.d.ts`
  - `frontend/src/styles/tokens.css`, `frontend/src/styles/globals.css`, `frontend/src/utils/format.ts`
  - `frontend/src/components/ui/*` (11 files)
  - `frontend/src/components/layout/*` (7 files)
  - `frontend/src/components/domain/DomainCards.tsx`
  - `frontend/src/pages/FoundationHomePage.tsx`, `frontend/src/pages/DesignSystemPage.tsx`, `frontend/src/pages/ModuleNotImplementedPage.tsx`
  - `frontend/src/App.tsx`, `frontend/src/main.tsx`
  - `frontend/src/tests/setup.ts`, `frontend/src/tests/designSystem.test.tsx`
  - `docs/design/component_documentation.md`, `docs/design/design_system_verification_checklist.md`
- **Files modified:** `GLOBALPATH_MASTER_PLAN.md`, `GLOBALPATH_PROGRESS.md`
- **Database changes:** None (backend not started yet)
- **API changes:** None (backend not started yet)
- **Tests executed:** WCAG contrast Node calculation, `npm run typecheck`, `npm test` (`vitest run`), `npm run build` (`tsc -b && vite build`), `npm audit --omit=dev` (failed offline inside sandbox).
- **Test results:** Contrast check DONE; `typecheck` PASS; `vitest run` **10/10 PASS**; `tsc -b && vite build` **PASS** (12.55s; initial CSS import TS2307 fixed by adding `src/vite-env.d.ts`).
- **Bugs discovered:** Initial `tsc -b` reported `TS2307` on CSS side-effect imports; `npm install` reported 5 audit notices (1 moderate, 2 high, 2 critical — unable to inspect runtime vs. dev online in offline sandbox) and `esbuild` allowScripts notice.
- **Bugs fixed:** Added `frontend/src/vite-env.d.ts` (`/// <reference types="vite/client" />`); `tsc -b && vite build` now passes cleanly.
- **Remaining issues:** Run `npm audit` online to triage dev vs. runtime vulnerability notices; perform manual real-browser visual + screen-reader + `375px / 768px / 1440px` check on `/design-system`; backend FastAPI/PostgreSQL/Alembic/CI setup remains open (Master Plan Phase 4).

### Session 005 — 24 Dec 2026 (Phase 3 — GlobalPath System Architecture)

- **Date:** 24 Dec 2026
- **Phase:** Phase 3 — Technical Architecture, Data Model & Trust Framework
- **Objective:** Design the complete modular-monolith technical architecture for GlobalPath (React/Vite/Tailwind + FastAPI/SQLAlchemy + PostgreSQL/pgvector + optional Redis/worker) with 7 Mermaid diagrams and explicit trade-offs, without starting Phase 4.
- **Work performed:**
  - Created all 6 requested architecture deliverables under `docs/architecture/`.
  - Included all 7 required Mermaid diagrams: high-level system architecture, student application journey, frontend/backend communication, notification flow, AI RAG flow, authentication flow, and document upload/download flow.
  - Defined 13 clean backend modules (modular monolith — zero unnecessary microservices), strict layered boundaries (`router → service → repository → models`, pure `engine.py` for deterministic math/rules), React + Vite + Tailwind structure, WCAG contrast flag on `teal-600`/`warning` (`DOC-007`), Vite SEO phased plan (`DOC-008`), cookie+CSRF auth, private storage interface, AI citation-verification gate, CI/CD, and backup/recovery strategy.
- **Files created:**
  - `docs/architecture/system_architecture.md`
  - `docs/architecture/backend_architecture.md`
  - `docs/architecture/frontend_architecture.md`
  - `docs/architecture/ai_rag_architecture.md`
  - `docs/architecture/security_architecture.md`
  - `docs/architecture/deployment_architecture.md`
- **Files modified:**
  - `GLOBALPATH_MASTER_PLAN.md` (updated Phase 3 deliverable paths & status to `IN REVIEW`)
  - `GLOBALPATH_PROGRESS.md` (Session 005, Phase 3 `IN REVIEW`, updated `DOC-003`–`DOC-006`/`DOC-008`, testing & next steps)
- **Database changes:** None (schema responsibilities designed; actual SQLAlchemy models & Alembic migrations begin Phase 4)
- **API changes:** None (REST contract patterns defined; implementation begins Phase 4+)
- **Tests executed:** Self-audit of all 6 Phase 3 docs (existence, 7 Mermaid diagrams, valid diagram types/quoting, zero microservices, alignment with approved stack & Phase 2 FR/NFR/RBAC).
- **Test results:** Passed documentation self-audit; no automated software tests exist yet.
- **Bugs discovered:** None in code. Noted potential WCAG 2.2 AA contrast risk on `teal-600` (`#168C83`) & `warning` (`#A96716`) for small text on white — flagged for programmatic verification in Phase 5 (`DOC-007`).
- **Bugs fixed:** None
- **Remaining issues:** Detailed column-level ER schema / OpenAPI endpoints to be generated in Phase 4+; hosting/email/LLM vendors intentionally deferred until deployment/Phase 16; Phases 1–3 await formal user sign-off.

### Session 004 — 24 Dec 2026 (Phase 2 — Product Requirements Document)

- **Date:** 24 Dec 2026
- **Phase:** Phase 2 — Product Requirements, Scope & MVP Definition
- **Objective:** Author complete PRD, functional & non-functional requirements, RBAC permissions matrix, testable acceptance criteria, and MVP vs. future scope — grounded in baseline docs (`01`–`09`), approved modular-monolith stack, and Phase 1 research, without writing application code or starting Phase 3.
- **Work performed:**
  - Created all 6 requested Phase 2 deliverables under `docs/requirements/`.
  - Defined the 5 standardized data reliability classifications (`Official requirement`, `Verified information`, `Estimated cost`, `Student experience`, `Unverified information`) + review cadence & auto-expiry rules.
  - Specified the deterministic **Student Reality Checker** (5 pillars, 4 honest status labels, optional read-only AI explanation, zero admission/visa prediction percentages).
  - Defined complete RBAC matrix (`guest`, `student`, `mentor`, `reviewer`, `moderator`, `admin`), private-by-default isolation, opt-in mentor sharing, and immutable audit logging rules.
  - Surfaced 4 genuinely necessary open decisions (DPDP 18+ gate, 4 vs. 6 P0 countries, unauthenticated Reality Checker preview, Vault P0 vs. P1).
- **Files created:**
  - `docs/requirements/PRD.md`
  - `docs/requirements/functional_requirements.md`
  - `docs/requirements/non_functional_requirements.md`
  - `docs/requirements/user_roles_and_permissions.md`
  - `docs/requirements/acceptance_criteria.md`
  - `docs/requirements/MVP_scope.md`
- **Files modified:**
  - `GLOBALPATH_MASTER_PLAN.md` (updated Phase 2 deliverable paths & status to `IN REVIEW`)
  - `GLOBALPATH_PROGRESS.md` (Session 004, Phase 2 `IN REVIEW`, `DOC-002` updated, next steps updated)
- **Database changes:** None (N/A for Phase 2)
- **API changes:** None (N/A for Phase 2)
- **Tests executed:** Self-audit of all 6 Phase 2 documents against prompt checklist (file existence, all 15 PRD areas, free-access & non-guarantee rules, 5 reliability labels, aligned React/Vite/Tailwind + FastAPI/SQLAlchemy/PostgreSQL stack).
- **Test results:** Passed documentation self-audit; no automated software tests exist yet (application code begins Phase 4).
- **Bugs discovered:** None in code (no code exists).
- **Bugs fixed:** None
- **Remaining issues:** 4 open product decisions awaiting user choice before Phase 3; operational playbooks (detailed community moderation SLA / data verification SOP) to accompany Phase 8/15–17. Phase 1 primary interviews/survey remain open (`R-01`).

### Session 003 — 24 Dec 2026 (Phase 1 — Research and Problem Validation)

- **Date:** 24 Dec 2026
- **Phase:** Phase 1 — Research and Problem Validation
- **Objective:** Validate problems GlobalPath solves for Indian students across 5 focus areas, verify official source URLs for 6 initial target countries, analyze competitors, create interview & survey instruments, prioritize MVP features, and document the Student Reality Checker — without fabricating user data or starting Phase 2.
- **Work performed:**
  - Verified zero prior standalone R&D notes existed; reviewed baseline docs (`README.md`, `01`–`09`, master plan, progress tracker).
  - Researched official government study-abroad portals, immigration/visa sites, APS India, scholarship portals, English/admission exam boards, university application portals, central bank FX sources, and India DPDP Act 2023 context via live web search (24 Dec 2026).
  - Caught and corrected a malformed `.id` domain in a search summary back to the verified official Irish AVATS `.gov.ie` portal (`visas.inis.gov.ie`).
  - Created all 6 requested research deliverables under `docs/research/`.
  - Documented 10 explicit hypotheses (`A-01`–`A-10`), 5 provisional personas, 8 key risks/gaps (`R-01`–`R-08`), P0/P1/P2 MVP prioritization, and the 5-pillar deterministic **Student Reality Checker** specification.
  - Kept all proof-of-funds monetary snapshots strictly labeled `NEEDS REVIEW` (search-retrieved snapshots requiring direct page verification before Phase 8 DB ingestion).
- **Files created:**
  - `docs/research/student_problem_validation.md`
  - `docs/research/student_interview_questions.md`
  - `docs/research/student_survey.md`
  - `docs/research/competitor_analysis.md`
  - `docs/research/official_data_sources.md`
  - `docs/research/mvp_feature_prioritization.md`
- **Files modified:**
  - `GLOBALPATH_MASTER_PLAN.md` (updated Phase 1 deliverable paths & status to `IN REVIEW`)
  - `GLOBALPATH_PROGRESS.md` (Session 003, Phase 1 `IN REVIEW`, updated gaps/testing/next steps)
- **Database changes:** None (N/A for Phase 1)
- **API changes:** None (N/A for Phase 1)
- **Tests executed:** Self-audit of all 6 Phase 1 documents against prompt checklist (deliverable existence, zero fabricated stats/quotes, official URL domain sanity, disclaimer/DPDP checks).
- **Test results:** Passed documentation self-audit; no automated software tests exist yet (application code begins Phase 4).
- **Bugs discovered:** None in code. Note search-retrieved malformed URL caught and corrected before saving (`visas.inis.gov.ie`).
- **Bugs fixed:** Corrected Irish AVATS URL to official `.gov.ie` domain before writing `official_data_sources.md`.
- **Remaining issues:** Primary student interviews (`15–25`) and survey (`100+` target) have not yet been fielded (`R-01`). Search-retrieved proof-of-funds monetary figures require direct official page audit before Phase 8 seeding (`R-06`). Phase 1 awaits user review/sign-off before marking `COMPLETED`.

### Session 002 — 24 Dec 2026 (Master Project Instructions Review & Stack Alignment)

- **Date:** 24 Dec 2026
- **Phase:** Pre-development (Documentation Review & Repository Audit)
- **Objective:** Review all project documentation against the Master Project Instructions, audit the repository, and record the newly approved technology stack without implementing features or starting Phase 1.
- **Work performed:**
  - Confirmed all 12 Markdown files in the repository (`README.md`, `01`–`09`, `GLOBALPATH_MASTER_PLAN.md`, `GLOBALPATH_PROGRESS.md`).
  - Delivered full structured documentation review and repository audit.
  - Recorded the approved modular-monolith stack (`React + Vite + Tailwind CSS`, `Python + FastAPI + SQLAlchemy + migrations`, `PostgreSQL + pgvector`, `Redis/background jobs when required`) and **Student Reality Checker** scope in `GLOBALPATH_MASTER_PLAN.md` and `GLOBALPATH_PROGRESS.md`.
- **Files created:** None
- **Files modified:** `GLOBALPATH_MASTER_PLAN.md`, `GLOBALPATH_PROGRESS.md`
- **Database changes:** None
- **API changes:** None
- **Tests executed:** `git status --short` & directory audit
- **Test results:** Confirmed only `.md` files exist; zero application code, dependencies, or `.env` files exist.
- **Bugs discovered:** None in code. Logged DOC-008 below regarding SEO/public-page note vs. Vite SPA choice (to decide cleanly in Phase 3) and updated DOC-003.
- **Bugs fixed:** None
- **Remaining issues:** Awaiting explicit user instruction to begin Phase 1 — Research and Problem Validation.

### Session 001 — 24 Dec 2026 (Tracking System Initialization)

- **Date:** 24 Dec 2026
- **Phase:** Pre-development (Master Roadmap & Progress Tracker Initialization)
- **Objective:** Audit existing documentation and repository state, and establish permanent project tracking documents (`GLOBALPATH_MASTER_PLAN.md` and `GLOBALPATH_PROGRESS.md`) without starting Phase 1.
- **Work performed:**
  - Read and reviewed all 10 existing Markdown design documentation files (`README.md`, `01`–`09`).
  - Inspected full repository contents and git history (`main`, tracking `origin/main`, single commit `f8d2ffa All the .md files`).
  - Confirmed zero application code, config/package files, backend, database, tests, or research/architecture docs exist yet.
  - Created `GLOBALPATH_MASTER_PLAN.md` with complete 18-phase roadmap, dependencies, deliverables, acceptance criteria, security/privacy rules, quality standards, and completion checklist.
  - Created `GLOBALPATH_PROGRESS.md` initializing all 18 phases honestly as `NOT STARTED` (`0 / 18`, `0%`), documenting repository status, documentation gaps, and handover instructions.
  - Re-read and verified both tracking files for completeness (all 18 phases, dependency integrity, no falsely completed phases, next task set to Phase 1).
- **Files created:**
  - `GLOBALPATH_MASTER_PLAN.md`
  - `GLOBALPATH_PROGRESS.md`
- **Files modified:** None
- **Database changes:** None (no database exists yet)
- **API changes:** None (no API exists yet)
- **Tests executed:** Manual verification of both tracker documents (phase count, dependency consistency, status accuracy, formatting)
- **Test results:** Passed document verification; no automated software tests exist yet (no codebase).
- **Bugs discovered:** None in code (no code exists). Documentation/planning gaps logged under Section 6.
- **Bugs fixed:** None
- **Remaining issues:** See Section 6 (DOC-001 through DOC-007) — expected pre-development documentation gaps scheduled to be addressed across Phases 1–3. Phase 1 has not been started.

---

## 4. Completed Work

*No product development phases or application features have been implemented or verified yet.*

### Existing Repository Assets Verified (Not Phase Completions)

- **Design Documentation Pack** (committed in `f8d2ffa`):
  - `README.md`
  - `01_PRODUCT_AND_DESIGN_PRINCIPLES.md`
  - `02_VISUAL_DESIGN_SYSTEM.md`
  - `03_COMPONENT_LIBRARY.md`
  - `04_PAGE_AND_NAVIGATION_SPEC.md`
  - `05_UX_FLOWS.md`
  - `06_RESPONSIVE_AND_ACCESSIBILITY.md`
  - `07_CONTENT_AND_MICROCOPY.md`
  - `08_DESIGN_QA_CHECKLIST.md`
  - `09_AI_CODING_AGENT_INSTRUCTIONS.md`
- **Backend Initialization (User Phase 05 / Master Plan Phase 4 — `IN REVIEW`):**
  - `backend/` Python 3.13 venv, FastAPI modular monolith (`app/core/*`, `app/modules/health/router.py`), SQLAlchemy 2.x, Alembic config, `docker-compose.yml`, `scripts/dev-check.ps1`, `backend/README.md`, `frontend/README.md`
  - `ruff check` & `format` clean, `pytest` **5/5 PASS**, live `/api/v1/health` **`200`** + CORS verified, `/api/v1/ready` **`503`** fast-fail verified
- **Frontend Scaffold & Design System (User Phase 04 / Master Plan Phase 4[FE] + Phase 5 — `IN REVIEW`):**
  - `frontend/` React 19 + Vite 6 + TypeScript 5 + Tailwind CSS v4 + Lucide + self-hosted Inter
  - Design tokens (`tokens.css`, `globals.css`), 30+ reusable UI/layout/domain components, `/design-system` showcase, transparent unbuilt-module route stubs
  - `frontend/src/tests/designSystem.test.tsx` (10/10 passing)
  - `docs/design/component_documentation.md` & `docs/design/design_system_verification_checklist.md`
- **Phase 3 Architecture Pack** (created 24 Dec 2026 — `IN REVIEW`, awaiting user sign-off):
  - `docs/architecture/system_architecture.md`
  - `docs/architecture/backend_architecture.md`
  - `docs/architecture/frontend_architecture.md`
  - `docs/architecture/ai_rag_architecture.md`
  - `docs/architecture/security_architecture.md`
  - `docs/architecture/deployment_architecture.md`
- **Phase 2 PRD & Requirements Pack** (created 24 Dec 2026 — `IN REVIEW`, awaiting user sign-off on 4 open decisions):
  - `docs/requirements/PRD.md`
  - `docs/requirements/functional_requirements.md`
  - `docs/requirements/non_functional_requirements.md`
  - `docs/requirements/user_roles_and_permissions.md`
  - `docs/requirements/acceptance_criteria.md`
  - `docs/requirements/MVP_scope.md`
- **Phase 1 Research Pack** (created 24 Dec 2026 — `IN REVIEW`, awaiting user sign-off & optional primary research execution):
  - `docs/research/student_problem_validation.md`
  - `docs/research/student_interview_questions.md`
  - `docs/research/student_survey.md`
  - `docs/research/competitor_analysis.md`
  - `docs/research/official_data_sources.md`
  - `docs/research/mvp_feature_prioritization.md`
- **Project Tracking Infrastructure** (created 24 Dec 2026):
  - `GLOBALPATH_MASTER_PLAN.md`
  - `GLOBALPATH_PROGRESS.md`

---

## 5. Pending Work (Priority Order)

1. **Phase 1 — Research and Problem Validation** *(Next task — awaiting user instruction)*
2. **Phase 2 — Product Requirements, Scope & MVP Definition**
3. **Phase 3 — Technical Architecture, Data Model & Trust Framework** (stack selection, schema, API spec, security/privacy, AI grounding, test/deployment plan)
4. **Phase 4 — Repository Setup, Infrastructure & Dev Environment**
5. **Phase 5 — Design System, Tokens & Reusable Component Library**
6. **Phase 6 — Public Website & Marketing Pages**
7. **Phase 7 — Authentication, Authorization, Privacy Controls & Student Profile**
8. **Phase 8 — Data Source Registry, Ingestion Pipeline & Admin Content Foundation**
9. **Phase 9 — University & Course Discovery Module**
10. **Phase 10 — Scholarship Discovery & Potential Matching Module**
11. **Phase 11 — Exam Guide & Preparation Module**
12. **Phase 12 — Financial Planner & Proof-of-Funds Guidance**
13. **Phase 13 — Application Manager & Private Document Vault**
14. **Phase 14 — Visa Assistant & Country Readiness Checklists**
15. **Phase 15 — Student Community & Peer Mentorship**
16. **Phase 16 — Source-Grounded AI Assistant**
17. **Phase 17 — Full Admin Portal, Audit Logs, Moderation & Governance**
18. **Phase 18 — End-to-End QA, Accessibility, Security Hardening, Launch & Handover**

---

## 6. Known Bugs and Issues

*No software bugs exist yet because no application code exists. Pre-development documentation gaps are tracked below so they are not overlooked.*

| Issue ID | Description | Severity | Affected Module | Status | Resolution |
|---|---|---|---|---|---|
| DOC-001 | Missing research & problem validation documentation (personas validation, target MVP countries, official source catalog, assumptions/risks) | High (blocks Phase 2) | Planning / Research | In Review (Docs drafted; primary research not run) | All 6 docs created in Phase 1; real interviews/survey still open (`R-01`) |
| DOC-002 | Missing PRD, explicit MVP vs. post-MVP scope matrix, and formal RBAC/acceptance criteria (detailed operational SOP & community policy docs remain follow-up) | High (blocks Phase 3) | Product & Governance | In Review (6 core PRD docs drafted) | All 6 files created in `docs/requirements/`; awaiting user sign-off on 4 open decisions |
| DOC-003 | Architecture & module boundaries designed in Phase 3; column-level ER/Alembic schema & live OpenAPI spec generated in Phase 4+ | Medium (non-blocking for Phase 4 start) | Architecture / Engineering | In Review | `docs/architecture/*` created |
| DOC-004 | Security, auth, cookie+CSRF, RBAC, and private document storage architecture documented in Phase 3; formal legal Privacy Policy/Terms still needed before launch | Medium (must finalize before launch) | Security / Privacy | In Review | `docs/architecture/security_architecture.md` created; legal review open (`R-08`) |
| DOC-005 | AI RAG architecture, citation verifier, fallback, and eval plan documented in Phase 3 | Low (Phase 16 implementation) | AI Assistant | In Review | `docs/architecture/ai_rag_architecture.md` created |
| DOC-006 | Deployment architecture, CI/CD baseline, and backup/recovery strategy documented; vendor selection & live restore drill in Phase 18 | Low (Phase 4/18) | QA / DevOps | In Review | `docs/architecture/deployment_architecture.md` created |
| DOC-007 | Proposed color tokens audited mathematically: `teal-600` (`#168C83`) is `4.11:1` (UI/large only) and `warning` (`#A96716`) is `4.53:1` (borderline). Companion text tokens `teal-700` (`6.34:1`) and `warning-text` (`6.32:1`) added in `tokens.css` | Low | Design System | Resolved (Code) / Manual Check Pending | Documented in `docs/design/component_documentation.md` |
| ENV-001 | Neither `docker` nor `psql` is installed/on `PATH` on this machine, so PostgreSQL cannot run locally yet for Alembic migrations | Medium (blocks live DB work) | Environment / DB | Open | Install PostgreSQL 16 (with `pgvector`) locally or Docker Desktop and run `docker compose up -d` |
| SEC-001 | `npm install` reported 5 audit notices (1 moderate, 2 high, 2 critical); offline sandbox blocked `npm audit --omit=dev` triage | Medium | Frontend dependencies | Open | Run `npm audit` online before production build to verify dev-only vs. runtime and patch cleanly |
| DOC-008 | Vite SPA SEO strategy defined (P0 dynamic meta + sitemap; P1 optional build-time prerendering for public pages) | Low (design resolved) | Frontend / Architecture | In Review | Documented in `frontend_architecture.md` |

---

## 7. Technical Decisions

> Only locked product/design rules from existing documentation are decided so far. All implementation stack choices remain intentionally **TBD** until Phase 3.

| Area | Decision | Status | Reason / Source |
|---|---|---|---|
| **Product access model** | Core student-facing features remain free; no paywalls in core journeys | LOCKED | Non-negotiable rule in `README.md` and `01_PRODUCT_AND_DESIGN_PRINCIPLES.md`. |
| **Visual theme** | Calm navy/teal semantic palette, Inter/Manrope sans-serif, Lucide outline icons, subtle borders over shadows, light mode first | PROPOSED (baseline) | Defined in `02_VISUAL_DESIGN_SYSTEM.md`; contrast verification pending in Phases 3 & 5. |
| **Frontend** | **React + Vite + Tailwind CSS** (reusable component architecture) | LOCKED (24 Dec 2026) | Approved in Master Project Instructions; modular monolith. |
| **Backend** | **Python + FastAPI** (REST APIs) + **SQLAlchemy** + database migrations | LOCKED (24 Dec 2026) | Approved in Master Project Instructions; strict separation of business logic from UI. |
| **Database** | **PostgreSQL** + **`pgvector`** (when implementing semantic retrieval) | LOCKED (24 Dec 2026) | Approved in Master Project Instructions; relational integrity + provenance + vector retrieval. |
| **Caching / Jobs** | **Redis** + background jobs *(when required)* | APPROVED (conditional) | Use only when justified (reminders, rate limiting, async ingestion/indexing). |
| **APIs** | REST APIs with typed schemas (OpenAPI via FastAPI); contracts TBD | LOCKED (style) / TBD (spec) | Detailed endpoint specification scheduled for Phase 3. |
| **Authentication** | Not yet designed (secure hashing, RBAC, rate limiting, safe sessions/tokens required) | TBD (Phase 3) | Must support roles (`student`, `mentor`, `reviewer`, `admin`) and private data isolation. |
| **AI architecture** | Backend AI service + RAG + deterministic logic for calculations/eligibility + citations & fallback | LOCKED (pattern) / TBD (provider) | Provider, embedding model, and eval suite scheduled for Phase 3. |
| **Deployment** | Modular monolith; hosting/CI/CD TBD | LOCKED (style) / TBD (infra) | Keep `.env` out of Git, provide `.env.example`, no secrets in frontend or logs. |
| **Security & privacy** | Private non-public document storage, opt-in mentor sharing, zero bank passwords/OTPs, no sensitive logging | LOCKED (policy) | Required by `README.md`, `03_COMPONENT_LIBRARY.md`, `08_DESIGN_QA_CHECKLIST.md`, and `09_AI_CODING_AGENT_INSTRUCTIONS.md`. |

---

## 8. Testing History

| Test Name | Date | Result | Failures | Fixes |
|---|---|---|---|---|
| Repository & git inspection | 24 Dec 2026 | PASS | None — confirmed 10 `.md` files only, commit `f8d2ffa` | N/A |
| Master plan & tracker completeness audit | 24 Dec 2026 | PASS | None — all 18 phases present, dependencies acyclic & consistent, 0 false completions, next task = Phase 1 | N/A |
| Phase 1 deliverables self-audit (6 docs, zero fabricated data, URL domains, DPDP/disclaimer notes) | 24 Dec 2026 | PASS | None — all 6 files present; Irish AVATS domain verified `.gov.ie`; monetary snapshots flagged `NEEDS REVIEW` | Caught & avoided malformed `.id` URL from search summary |
| Phase 2 PRD pack self-audit (6 docs, 15 required areas, 5 reliability labels, RBAC, AC traceability, MVP cutline) | 24 Dec 2026 | PASS | None — all 6 files present and aligned with approved stack & baseline docs | N/A |
| Phase 3 architecture pack self-audit (6 docs, 7 Mermaid diagrams, modular monolith, stack & security alignment) | 24 Dec 2026 | PASS | None — all 6 files present, zero microservices, all 7 diagrams included | N/A |
| WCAG 2.2 AA color contrast calculation (`02_VISUAL_DESIGN_SYSTEM.md` tokens) | 24 Dec 2026 | PASS (with companions) | `teal-600` = `4.11:1` (large/UI only); `warning` = `4.53:1` borderline | Added `teal-700` (`6.34:1`) & `warning-text` (`6.32:1`) |
| `npm run typecheck` (`tsc --noEmit`) | 24 Dec 2026 | PASS | None | N/A |
| `npm test` (`vitest run` — `designSystem.test.tsx`) | 24 Dec 2026 | PASS (10/10) | None | N/A |
| `npm run build` (`tsc -b && vite build`) | 24 Dec 2026 | PASS | Initial `TS2307` on CSS side-effect imports | Added `src/vite-env.d.ts`; rebuilt cleanly in 12.55s |
| Backend `ruff check .` & `ruff format --check .` | 24 Dec 2026 | PASS | Initial S105 in test + 1 line format | Updated `pyproject.toml` test ignores & formatted `logging.py` |
| Backend `pytest` (`test_health.py`) | 24 Dec 2026 | PASS (5/5) | 1 Starlette `httpx` deprecation warning | Safe; monitor upstream |
| Backend `alembic heads` | 24 Dec 2026 | PASS | None | N/A |
| Live `uvicorn` HTTP probe (`/api/v1/health` + `/api/v1/ready` + CORS) | 24 Dec 2026 | PASS | Initial `/ready` timed out >4s without local Postgres | Added `connect_timeout=3`; now `/health` = `200` + CORS, `/ready` = `503` fast |
| Backend `pytest` (all 4 suites — Phase 08) | 26 Dec 2026 | PASS (20/20) | 1 pre-existing Starlette `httpx` deprecation warning | Dashboard real aggregation, empty state, isolation, feedback persistence & `429` |
| Frontend `typecheck`, `vitest run`, `tsc -b && vite build` (Phase 08) | 26 Dec 2026 | PASS (19/19) | Initial 5s `jsdom` timeouts fixed via `testTimeout: 15000` | Built cleanly in 14.59s |
| Backend `pytest` (`test_health.py` + `test_database.py` + `test_auth_profile.py`) | 25 Dec 2026 | PASS (17/17) | 1 pre-existing Starlette `httpx` deprecation warning | `scrypt` hashing, CSRF, email verify, reset/revoke, rate limit `429`, RBAC `403/200`, IDOR `404` |
| Frontend `typecheck`, `vitest run`, `tsc -b && vite build` (Phase 07) | 25 Dec 2026 | PASS (16/16) | Initial `isLoading`/`variant="ghost"` & duplicate button query fixed | Rebuilt cleanly in 19.99s |
| Backend `pytest` (`test_health.py` + `test_database.py`) | 25 Dec 2026 | PASS (12/12) | 1 pre-existing Starlette `httpx` deprecation warning | Clean SQLite migration round-trip (`upgrade → downgrade → upgrade`), 42 tables, CHECKs, cascades, isolation, idempotent honest seed |
| Offline PostgreSQL DDL (`alembic upgrade head --sql` & `downgrade --sql`) | 25 Dec 2026 | PASS | Initial run caught double-prefixed CHECK names & `VARCHAR` for `Text` | Fixed via `op.f(...)` and `sa.Text` ordering; re-verified clean `TEXT`/`UUID`/`JSONB`/`NUMERIC`/`TIMESTAMPTZ` |
| Backend `ruff check .` & `ruff format --check .` (32 files) | 25 Dec 2026 | PASS | None (1 auto-fixable import/format fixed) | Clean |
| Frontend `npm run typecheck`, `vitest run`, `npm run build` (post Phase 05 updates) | 24 Dec 2026 | PASS (13/13) | None | Built cleanly in 8.45s |

---

## 9. Next Steps

1. Install **PostgreSQL 16 (+ `pgvector`)** or **Docker Desktop** locally so `alembic` migrations and `/api/v1/ready` can connect to a real database (`ENV-001`).
2. Start backend + frontend locally (commands in `backend/README.md` and `frontend/README.md`) and click **"Test API connection"** on `http://localhost:5173/` to confirm live browser ↔ FastAPI connectivity.
3. Run `cd frontend && npm audit` online to triage `SEC-001`.
4. Confirm sign-off on Phases 1–5 and instruct explicitly before starting **Phase 6** (Database Schema / Auth / Public Website). Do **not** start Phase 6 automatically.

---

## 10. Handover Notes

### Repository Snapshot (24 Dec 2026)
- **Workspace path:** `C:\Users\ayush\Global-Path`
- **Git branch:** `main` (tracking `origin/main`)
- **Latest commit prior to tracker creation:** `f8d2ffa All the .md files`
- **Contents:** 10 baseline design documentation `.md` files (`README.md`, `01`–`09`) plus the 2 newly created tracking files (`GLOBALPATH_MASTER_PLAN.md`, `GLOBALPATH_PROGRESS.md`). Zero source code, zero dependencies, zero databases, zero tests.

### How Any Future AI Session Should Resume
1. Read `GLOBALPATH_MASTER_PLAN.md` and `GLOBALPATH_PROGRESS.md` first.
2. Read the baseline `.md` docs relevant to the active phase (`01`–`09`).
3. Confirm the exact phase authorized by the user — **never** start a future phase automatically.
4. Keep changes honest: never fabricate university fees, deadlines, test scores, scholarship rules, visa rules, user testimonials, or statistics; never mark *"Verified"* without a real review workflow.
5. Update `GLOBALPATH_PROGRESS.md` (add a new Session entry under Section 3 without deleting prior sessions, update Phase Status Table, Current Project Status, Completed/Pending Work, Bugs, Decisions, Testing History, Next Steps, and Handover Notes) at the end of every meaningful session.
6. Only recalculate `Overall progress` from phases whose status is strictly `COMPLETED` after passing the checklist below.

---

## 11. Phase Completion Checklist Template

Copy and check off for every phase audit before changing status to `COMPLETED`:

- [ ] Requirements reviewed.
- [ ] Implementation completed.
- [ ] Frontend verified.
- [ ] Backend verified.
- [ ] Database verified, if applicable.
- [ ] API verified, if applicable.
- [ ] Security checked.
- [ ] Responsive design checked.
- [ ] Automated tests executed.
- [ ] Test failures resolved or documented.
- [ ] Documentation updated.
- [ ] Manual verification completed.
- [ ] Final phase audit passed.

---

## 12. Strict Tracking Rules (Permanent Reference)

1. Read `GLOBALPATH_MASTER_PLAN.md` and `GLOBALPATH_PROGRESS.md` before starting every new phase.
2. Update `GLOBALPATH_PROGRESS.md` after every meaningful development session.
3. Update the master plan when requirements, scope, or technical decisions change.
4. Never mark a task completed without implementing and verifying it.
5. Record failed tests honestly.
6. Record incomplete work instead of hiding it.
7. Record all important files created or modified.
8. Maintain phase dependencies.
9. Never automatically skip a phase.
10. Never start a future phase without user instruction.
11. Preserve existing history when updating progress.
12. Do not delete previous progress entries.
13. Use actual dates.
14. Calculate overall progress based on verified completed phases, not estimated effort.
15. If work is blocked, record the reason and what is needed to unblock it.
