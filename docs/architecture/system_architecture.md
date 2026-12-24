# GlobalPath — System Architecture Overview

> **Phase:** Phase 3 — System Architecture  
> **Architecture style:** **Modular Monolith** (single deployable backend, single SPA frontend, single PostgreSQL database, optional Redis/worker only where justified — **no microservices**)  
> **Status:** Design complete for review (no application code written yet)  
> **Last updated:** 24 Dec 2026  
> **Companion docs:**
> - [backend_architecture.md](./backend_architecture.md)
> - [frontend_architecture.md](./frontend_architecture.md)
> - [ai_rag_architecture.md](./ai_rag_architecture.md)
> - [security_architecture.md](./security_architecture.md)
> - [deployment_architecture.md](./deployment_architecture.md)

---

## 1. Architectural Assumptions (Pending Phase 2 Open-Decision Sign-Off)

Because the 4 Phase 2 open decisions await final confirmation, this architecture cleanly supports the recommended defaults via configuration without lock-in:

1. **DPDP Act age gate:** Configured for `18+` self-signup by default; auth/profile schema reserves clean extension columns if verifiable parental consent is added later.
2. **Country scope:** Completely country-agnostic relational schema (`countries` reference table) — supports 4 deep MVP countries or 6+ countries with zero code changes.
3. **Reality Checker preview:** Supports both stateless unauthenticated preview (`POST /api/v1/reality-check/preview`, toggleable via flag) and saved authenticated evaluations (`POST /api/v1/reality-check`).
4. **Private Document Vault:** Isolated behind a clean `StorageProvider` interface and `documents` module so it can ship in P0 or P1 without coupling to `applications`.
5. **Contrast check (`DOC-007`) & SPA SEO (`DOC-008`):** Evaluated in [frontend_architecture.md](./frontend_architecture.md).

---

## 2. Why a Modular Monolith (Not Microservices)

| Consideration | Modular Monolith Decision | Trade-Off Accepted |
|---|---|---|
| **Team & operational simplicity** | One FastAPI repo/container, one PostgreSQL DB, one Alembic migration chain, atomic cross-module transactions (e.g., saving an audit log *in the same DB transaction* as verifying a source). | Requires strict code-boundary discipline so modules don't turn into a tightly coupled ball of mud. |
| **Cost (free-core sustainability)** | Minimal hosting footprint — no service mesh, no inter-service network hops, no distributed DB bills. | Single process scales vertically/horizontally as one unit until traffic actually warrants extraction. |
| **Development speed & debugging** | Single local `docker compose` stack, end-to-end typed REST contracts, single request-ID trace. | Heavy background jobs (e.g., batch RAG embedding) run in an optional separate worker process sharing the same codebase. |
| **Future extractability** | Clean module interfaces (`services/`, `repositories/`, explicit domain DTOs) allow extracting `ai` or `notifications` later *only if* real bottlenecks appear. | Avoids premature complexity today. |

---

## 3. High-Level System Architecture Diagram

```mermaid
flowchart TB
    subgraph Users["Clients (Desktop / Tablet / Mobile Browsers)"]
        Guest["Unauthenticated Visitor"]
        Student["Student / Mentor"]
        Staff["Reviewer / Moderator / Admin"]
    end

    subgraph Edge["Edge / Reverse Proxy (HTTPS / TLS)"]
        Proxy["CDN + Reverse Proxy (Static SPA + /api/v1)"]
    end

    subgraph FE["Frontend SPA (React + Vite + Tailwind CSS)"]
        PubUI["Public Site & Previews"]
        AppUI["Student Workspace & Reality Checker"]
        AdminUI["Separate RBAC Admin Console"]
        Tokens["Design System Tokens & Reusable UI"]
    end

    subgraph BE["Backend Modular Monolith (Python + FastAPI)"]
        MW["Middleware: Request ID, CORS, Rate Limit, AuthN/AuthZ"]
        Modules["Independent Domain Modules (auth, profile, catalog, finance, reality_check, applications, documents, visa, community, ai, notifications, admin)"]
        Core["Shared Core: Validation, Decimal Math, Provenance Engine, Audit Logger, Error Handling"]
    end

    subgraph Async["Optional Worker (Same Codebase — When Required)"]
        Worker["Background Job Worker (Emails, Reminders, Stale Sweep, RAG Indexing)"]
    end

    subgraph Data["Data & Storage Layer"]
        PG[("PostgreSQL (Primary Relational DB + pgvector for Phase 16)")]
        Redis[("Redis (Optional: Rate Limits, Cache, Job Queue)")]
        Obj[("Private Object Storage (S3-Compatible Encrypted Bucket)")]
    end

    subgraph Ext["External Services (Backend-Only Credentials)"]
        FX["Official FX Reference Feed (ECB / FBIL / Fed H.10)"]
        LLM["LLM & Embedding API (Phase 16)"]
        Mail["Transactional Email Provider (SMTP / API)"]
        Official["Official Gov / Univ / Exam Portals (Human-Verified Links)"]
    end

    Users -->|"HTTPS"| Proxy
    Proxy -->|"Static assets"| FE
    Proxy -->|"REST JSON /api/v1"| MW
    MW --> Modules
    Modules --> Core
    Modules -->|"SQLAlchemy"| PG
    Modules -.->|"Cache / Rate Limit / Enqueue"| Redis
    Modules -->|"Signed URLs / PutObject"| Obj
    Redis -.->|"Dequeue jobs"| Worker
    Worker --> PG
    Worker --> Mail
    Worker --> LLM
    Worker --> FX
    Modules -->|"Phase 16 RAG"| LLM
    Modules -.->|"Seeded / Checked Links"| Official
```

---

## 4. Database Responsibilities & Core Domain Boundaries

**Single PostgreSQL instance** with clear table ownership per backend module (zero cross-module ad-hoc table writes outside service boundaries):

| Module Owner | Core Table Group Responsibilities | Provenance / Privacy Rule |
|---|---|---|
| `auth` | `users`, `user_roles`, `sessions` / `refresh_tokens`, `email_verification_tokens`, `password_reset_tokens` | Argon2id password hashes; tokens hashed at rest |
| `profile` | `student_profiles`, `privacy_settings`, `notification_preferences`, `user_exam_records` | Private by default; never joined into public mentor responses |
| `provenance` | `data_sources`, `review_queue_items`, `audit_logs` | Every factual entity FK-links to `data_sources`; `audit_logs` append-only |
| `catalog` | `countries`, `universities`, `courses`, `course_costs`, `course_exam_requirements`, `scholarships`, `exams`, `saved_items` | Requires `source_id`, `reliability_status`, `last_checked_at`, `intake` |
| `finance` | `exchange_rates`, `proof_of_funds_rules`, `financial_plans`, `financial_line_items` | Official rules (`proof_of_funds_rules`) strictly separate from user estimates (`financial_plans`) |
| `reality_check` | `reality_check_runs` *(optional authenticated history)* | Stores deterministic JSON output + source IDs/dates used; zero prediction scores |
| `applications` | `applications`, `application_tasks`, `sop_lor_trackers` | Owner-scoped; status explicitly labeled `user_entered` |
| `documents` | `private_documents` (metadata + random storage key only) | Owner-scoped; file bytes live exclusively in private object storage |
| `visa` | `visa_guides`, `visa_checklist_templates`, `student_visa_checklists` | Country guides linked to official immigration `data_sources` |
| `community` *(P2)* | `mentor_profiles`, `mentor_verifications`, `mentorship_requests`, `conversations`, `messages`, `community_posts`, `community_replies`, `content_reports`, `user_blocks` | Private verification proof isolated; opt-in shared snapshots copied explicitly per request |
| `ai` *(P1)* | `ai_conversations`, `ai_messages`, `ai_citations`, `corpus_chunks` *(with `pgvector` column)*, `ai_feedback_reports` | Only approved/current corpus chunks indexed; conversations strictly owner-scoped |
| `notifications` | `notifications` (in-app), `scheduled_reminders`, `delivery_logs` | Idempotent dispatch; no sensitive document contents in email body |

> *Full column-level ER schema and migration plan belong to the Phase 4 repository setup / DB design step.*

---

## 5. Student Application Journey (Cross-Module System Flow)

```mermaid
flowchart LR
    V["Visit Public Site"] --> D["Browse Universities, Scholarships & Exams (Public Catalog)"]
    V --> RC0["Quick Reality Check Preview (Stateless — Optional)"]
    D --> Auth["Sign Up (18+ Gate) & Verify Email"]
    RC0 --> Auth
    Auth --> Onb["Skippable Onboarding & Private Profile"]
    Onb --> Dash["Student Dashboard (Next Actions & Alerts)"]
    Dash --> Save["Save & Compare Courses"]
    Save --> Fin["Financial & Proof-of-Funds Planner (Decimal Math + Dated FX)"]
    Dash --> RC["Saved Reality Check (5 Deterministic Pillars)"]
    RC -.->|"Optional Read-Only Explain"| AI["AI Assistant (RAG + Citations)"]
    Fin --> App["Application Manager (Checklists, SOP/LOR, Deadlines)"]
    Save --> App
    App --> Vault["Private Document Vault (Encrypted Non-Public Storage)"]
    App --> Visa["Country Visa Readiness Checklist (Official Links)"]
    Dash --> Ment["Peer Mentorship (P2: Opt-In Sharing + Student Experience)"]
    App --> Notif["Reminders & Stale-Source Alerts"]
    Visa --> Notif
```

---

## 6. External Data-Source Integration Strategy

GlobalPath **does not** blindly scrape and auto-publish third-party sites as `Official source`.

| Source Type | Integration Pattern | Freshness & Failure Behavior |
|---|---|---|
| **Government immigration / APS / University / Scholarship / Exam pages** | **Human-curated `DataSource` registry** + validated admin CSV/JSON batch import (P1). Optional future P2 link-health/change-detection worker flags *changed* URLs into the **Review Queue** for human verification — **never auto-publishes**. | Records past `next_review_due_at` automatically flip display status to `Needs review` with amber banner. |
| **Reference FX rates (`ECB`, `FBIL`, `Fed H.10`)** | Scheduled read-only fetch job (or manual admin update in MVP) writing timestamped immutable rows to `exchange_rates` with `source_url` and `rate_date`. | On fetch failure, keep last-known rate; display caution warning if older than **7 days**. |
| **Transactional Email** | Backend `NotificationService` adapter (SMTP / Resend / SES / Postmark — chosen in deployment). | Graceful fallback: in-app notifications continue working even if email provider is down. |
| **LLM & Embedding Provider (Phase 16)** | Backend `AIProvider` adapter behind strict timeouts, token caps, rate limits, and structured JSON output validation. | If LLM API fails or times out, deterministic Reality Checker, planners, and catalog remain 100% functional. |

---

## 7. Major Technical Decisions & Trade-Offs Summary

| Decision | Choice | Why | Trade-Off |
|---|---|---|---|
| **Architecture style** | Modular monolith | Low cost, transactional integrity for audit logs/verification, fast iteration, simple debugging. | Requires disciplined module boundaries inside FastAPI. |
| **Frontend stack** | React + Vite + Tailwind CSS | Fast dev DX, clean SPA workspace for authenticated planning tools, approved by project instructions. | Client-rendered SPA needs explicit prerendering/meta plan for public SEO (`DOC-008`, see [frontend_architecture.md](./frontend_architecture.md)). |
| **Backend stack** | Python + FastAPI + SQLAlchemy 2.x + Pydantic v2 | Strong typing, automatic OpenAPI docs, `Decimal` financial math, first-class Python AI/RAG ecosystem. | Keep async vs. sync SQLAlchemy driver consistent across codebase (recommend async `asyncpg` or clean sync `psycopg3` — finalize in Phase 4). |
| **Primary DB + vectors** | PostgreSQL + `pgvector` | One battle-tested relational DB handles ACID provenance/audit logs **plus** Phase 16 vector search without running a separate vector DB vendor. | For massive scale (>millions of chunks) dedicated vector search could be considered later — far beyond MVP needs. |
| **Redis & worker** | Optional / justified-only | Avoids unnecessary infra in earliest phases while cleanly plugging in for rate limits, caching, scheduled reminders, and async RAG indexing. | MVP must support an in-process/DB-backed fallback when Redis isn't provisioned locally. |
| **Document storage** | Private S3-compatible bucket (local adapter in dev) | Keeps sensitive student transcripts/financial PDFs strictly off public disk & web servers. | Dev requires a clean local non-public directory adapter (or MinIO) sharing the exact `StorageProvider` interface. |
| **AI vs. deterministic logic** | Deterministic Python math/rules; LLM explains & retrieves | Zero hallucinated fees, funding gaps, or eligibility rules; audit-friendly; cheaper API bills. | Less "freeform chat magic" — intentionally traded for honesty and reliability. |
| **Language on frontend** | **TypeScript recommended** (React + Vite + TS) | Catches contract mismatches with FastAPI OpenAPI schemas early. | Minor upfront typing overhead; confirm before Phase 4 scaffold. |

---

## 8. Cross-Cutting Security Boundaries

All external traffic terminates at HTTPS reverse proxy. Only the backend talks to PostgreSQL, Redis, private object storage, FX feeds, email, and LLM APIs. Detailed trust zones, authentication sequences, RBAC enforcement, document-upload defense, and audit rules live in [security_architecture.md](./security_architecture.md).
