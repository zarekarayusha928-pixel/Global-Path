# GlobalPath — PostgreSQL Schema Specification

> **Phase:** User Phase 06 — Database Design and Implementation  
> **Target RDBMS:** PostgreSQL 16 (dialect-verified via Alembic offline SQL + SQLAlchemy `postgresql.dialect()`)  
> **Total Tables:** 42 normalized tables across 10 backend modules (`auth`, `profile`, `provenance`, `catalog`, `finance`, `applications`, `documents`, `visa`, `community`, `notifications`)  
> **Migration:** [`0001_initial_schema.py`](../../backend/alembic/versions/0001_initial_schema.py)  
> **Companion ERD:** [ERD.md](./ERD.md)  
> **Last updated:** 25 Dec 2026

---

## 1. Normalization & Design Decisions

Rather than blindly generating one table per bullet point, the schema makes explicit normalized trade-offs aligned with `docs/requirements/PRD.md`, `user_roles_and_permissions.md`, and `docs/architecture/`:

| Decision | Choice Made | Why |
|---|---|---|
| **Roles & Permissions** | 4 normalized tables (`roles`, `permissions`, `role_permissions`, `user_roles`) | Supports additive roles (e.g., `student` + `mentor`) and least-privilege checks without mutating a single scalar `role` column. |
| **Sessions & One-Time Tokens** | `user_sessions` + `auth_tokens` (storing **SHA-256 hashes only**) | Supports multi-device revocation, CSRF hash binding, and expiring single-use email verification/reset tokens without polluting `users`. |
| **Preferred Countries** | Normalized `student_preferred_countries` M:N table | Keeps FK integrity to `countries.code` and enables indexed matching queries (avoids unindexed JSON arrays). |
| **Student Exam Records** | `student_exam_records` referencing `exams.id` | Distinguishes official catalog `exams` from private student attempts/scores; `section_scores` uses `JSONB` because section structures vary across IELTS/TOEFL/GRE/GMAT/SAT. |
| **Exam Requirements** | Single `exam_requirements` table with **4 nullable typed FKs + strict XOR `CHECK`** | Unifies course, university, scholarship, and **country visa** exam acceptance (`FR-EXAM-005`) while guaranteeing referential integrity (exactly one target FK matches `scope_type`). |
| **Scholarship Eligibility** | Structured `scholarship_eligibility_rules` table (`rule_type`, `operator`, `rule_value` JSONB) | Lets the deterministic matching engine return per-rule `appears_to_fit`, `needs_confirmation`, and `missing_profile_fields` without opaque prose parsing. |
| **Tasks & Deadlines** | Unified `tasks` table (nullable `application_id`, nullable `scholarship_id`) | Handles application checklists, SOP/LOR subtasks, scholarship prep tasks, visa prep, and Reality Checker gaps without duplicating task tables. |
| **Documents & Linking** | `documents` + M:N `application_documents` | Allows a student to attach one reusable transcript/resume to multiple applications without duplicating encrypted files in private storage. |
| **Financial Separation** | `proof_of_funds_rules` + `fx_rates` vs. `financial_plans` + `financial_plan_items` | Strictly separates **official legal minimums** from **editable personal estimates** and hidden upfront costs (`FR-FIN-002`). All money uses exact `NUMERIC(14,2)` — **never** floating point. |
| **Provenance vs. Audit Logs** | Separate append-only `verification_history` and `admin_audit_logs` | Keeps content trust lifecycle queries cleanly separated from security/governance audits (role changes, moderation, mentor proof review). |
| **Saved Items** | Single polymorphic `saved_items` (`user_id`, `entity_type`, `entity_id`) | Avoids 4 identical bookmark tables for lightweight user saves while preserving unique constraints. |
| **Safety Controls** | `user_blocks` + `content_reports` included now | Required by `user_roles_and_permissions.md` so mentorship requests/messages and inaccurate-data reports enforce blocking and moderation at the DB layer from Day 1. |
| **Natural vs. Surrogate PKs** | `CHAR(2)` ISO-3166 PK for `countries`; `UUID` PK elsewhere | Country codes (`DE`, `GB`, `CA`, `US`, `AU`, `IE`, `IN`) are stable global identifiers; UUIDs prevent sequential ID enumeration on student/private resources. |

### Intentionally Deferred Tables (Future Phases)
- `reality_check_runs` (P1 saved history — PRD `FR-REAL-007`, added in Reality Checker phase).
- `community_posts` & `community_replies` (P2 discussions — added in Community phase).
- `corpus_chunks` (`pgvector` embeddings), `ai_conversations`, `ai_messages` (P1 RAG — added in Phase 16 alongside `pgvector` extension migration).

---

## 2. Constraint Naming Convention & Data Types

All constraints follow a deterministic `Base.metadata` naming convention for predictable Alembic migrations:
- Primary key: `pk_<table>`
- Foreign key: `fk_<table>_<col>_<ref_table>`
- Unique: `uq_<table>_<cols>`
- Check: `ck_<table>_<name>`
- Index: `ix_<table>_<cols>`

PostgreSQL data-type standards:
- **IDs:** `UUID` (generated application-side via `uuid.uuid4`, works without requiring `pgcrypto` extension privileges).
- **Money:** `NUMERIC(14, 2)` paired with ISO-4217 `CHAR(3)` currency code.
- **FX Rates:** `NUMERIC(18, 8)` (strictly `> 0`, `base_currency <> quote_currency`).
- **Timestamps:** `TIMESTAMPTZ` (`DateTime(timezone=True)`, `server_default=now()`).
- **Structured Metadata:** `JSONB` on PostgreSQL (variant falls back to `JSON` for portable SQLite unit tests).

---

## 3. Table Catalog (PKs, FKs, Constraints, Indexes & Cascades)

### 3.1 Auth & RBAC (`app/modules/auth/models.py`)

| Table | PK | Key Foreign Keys & `ON DELETE` | Constraints & Key Indexes |
|---|---|---|---|
| `users` | `id (uuid)` | — | `UQ(email)`; `CK(account_status IN (...))`; `IX(account_status)` |
| `roles` | `id (uuid)` | — | `UQ(code)` (`student`, `mentor`, `reviewer`, `moderator`, `admin`) |
| `permissions` | `id (uuid)` | — | `UQ(code)` |
| `role_permissions` | `(role_id, permission_id)` | Both `CASCADE` | Composite PK prevents duplicates |
| `user_roles` | `(user_id, role_id)` | `user_id CASCADE`, `role_id RESTRICT`, `assigned_by_id SET NULL` | Prevents deleting an active system role |
| `user_sessions` | `id (uuid)` | `user_id CASCADE` | `UQ(token_hash)`; `IX(user_id, expires_at)` |
| `auth_tokens` | `id (uuid)` | `user_id CASCADE` | `UQ(token_hash)`; `CK(purpose IN ('email_verification','password_reset'))`; `IX(user_id, purpose)` |

### 3.2 Profile & Academics (`app/modules/profile/models.py`)

| Table | PK | Key Foreign Keys & `ON DELETE` | Constraints & Key Indexes |
|---|---|---|---|
| `student_profiles` | `user_id (uuid)` | `user_id CASCADE`, `home_country_code SET NULL` | 1:1 with `users`; `CK(approx_budget_amount >= 0)`; default privacy JSONB sets all personal fields private |
| `student_preferred_countries` | `(user_id, country_code)` | `user_id CASCADE`, `country_code RESTRICT` | `CK(priority_rank >= 1)` |
| `academic_records` | `id (uuid)` | `user_id CASCADE`, `country_code SET NULL` | `CK(duration_years > 0)`, `CK(backlogs_count >= 0)`, `CK(score_value >= 0)`; `IX(user_id)` |
| `student_exam_records` | `id (uuid)` | `user_id CASCADE`, `exam_id RESTRICT` | `CK(status IN (...))`, `CK(overall_score >= 0)`; `IX(user_id, exam_id)` |

### 3.3 Provenance & Audit (`app/modules/provenance/models.py`)

| Table | PK | Key Foreign Keys & `ON DELETE` | Constraints & Key Indexes |
|---|---|---|---|
| `data_sources` | `id (uuid)` | `country_code SET NULL`, `reviewed_by_id SET NULL` | `UQ(url)`; **non-decorative DB rule:** `CK(verification_status <> 'verified' OR (reviewed_by_id IS NOT NULL AND last_checked_at IS NOT NULL))`; `IX(verification_status, next_review_due_at)` |
| `verification_history` | `id (uuid)` | `source_id SET NULL`, `reviewed_by_id SET NULL` | Append-only (no `updated_at`); `IX(entity_type, entity_id, created_at)` |
| `admin_audit_logs` | `id (uuid)` | `actor_user_id SET NULL` | Append-only (no `updated_at`); `IX(actor_user_id, created_at)`, `IX(entity_type, entity_id)`, `IX(action)` |

### 3.4 Catalog (`app/modules/catalog/models.py`)

| Table | PK | Key Foreign Keys & `ON DELETE` | Constraints & Key Indexes |
|---|---|---|---|
| `countries` | `code (char(2))` | `default_application_portal_source_id SET NULL` | `UQ(name)`; ISO uppercase checks on `code`, `currency_code` |
| `cities` | `id (uuid)` | `country_code RESTRICT` | `UQ(country_code, name, state_or_province)` |
| `universities` | `id (uuid)` | `country_code RESTRICT`, `city_id SET NULL`, `primary_source_id SET NULL` | `UQ(slug)`; `IX(country_code, is_published)` |
| `courses` | `id (uuid)` | `university_id CASCADE`, `source_id SET NULL` | `UQ(university_id, slug)`; `CK(duration_months > 0)`, `CK(tuition_amount >= 0)`; `IX(degree_level, subject_area)` |
| `intakes` | `id (uuid)` | `course_id CASCADE`, `source_id SET NULL` | `UQ(course_id, intake_term, intake_year, deadline_type)`; `CK(intake_year BETWEEN 2024 AND 2100)` |
| `scholarships` | `id (uuid)` | `country_code SET NULL`, `university_id SET NULL`, `source_id SET NULL` | `UQ(slug)`; `CK(award_amount >= 0)`; `IX(country_code, funding_type, is_published)` |
| `scholarship_eligibility_rules` | `id (uuid)` | `scholarship_id CASCADE`, `source_id SET NULL` | `CK(operator IN ('eq','in','gte','lte','exists','manual_review'))`; `IX(scholarship_id)` |
| `exams` | `id (uuid)` | `source_id SET NULL` | `UQ(code)`; `CK(official_fee_amount >= 0)`, `CK(validity_months > 0)` |
| `exam_requirements` | `id (uuid)` | `exam_id RESTRICT`, 4 target FKs `CASCADE` | **Strict polymorphic XOR `CHECK`**: exactly 1 of `course_id`, `university_id`, `country_code`, `scholarship_id` is non-null matching `scope_type` |
| `saved_items` | `id (uuid)` | `user_id CASCADE` | `UQ(user_id, entity_type, entity_id)`; `IX(user_id, entity_type)` |

### 3.5 Finance (`app/modules/finance/models.py`)

| Table | PK | Key Foreign Keys & `ON DELETE` | Constraints & Key Indexes |
|---|---|---|---|
| `fx_rates` | `id (uuid)` | `source_id SET NULL` | `UQ(base_currency, quote_currency, rate_date, source_id)`; `CK(rate > 0)`, `CK(base_currency <> quote_currency)` |
| `proof_of_funds_rules` | `id (uuid)` | `country_code RESTRICT`, `source_id SET NULL` | `CK(amount >= 0)`, `CK(holding_period_days >= 0)`; `IX(country_code, verification_status)` |
| `financial_plans` | `id (uuid)` | `user_id CASCADE`, `country_code RESTRICT`, optional catalog FKs `SET NULL` | `CK(program_duration_months > 0)`, savings/loan `>= 0`; `IX(user_id, is_archived)` |
| `financial_plan_items` | `id (uuid)` | `plan_id CASCADE` | `CK(amount >= 0)`; `IX(plan_id, category)` |

### 3.6 Applications, Tasks & Documents (`app/modules/applications/models.py`, `app/modules/documents/models.py`)

| Table | PK | Key Foreign Keys & `ON DELETE` | Constraints & Key Indexes |
|---|---|---|---|
| `applications` | `id (uuid)` | `user_id CASCADE`, `university_id RESTRICT`, `course_id SET NULL`, `intake_id SET NULL` | `CK` enums for `user_status`, `sop_status`, `lor_status`; `IX(user_id, is_archived)`, `IX(application_deadline_date)` |
| `tasks` | `id (uuid)` | `user_id CASCADE`, `application_id CASCADE`, `scholarship_id SET NULL` | `CK` enums for `category`, `priority`, `status`; `IX(user_id, status, due_date)` |
| `documents` | `id (uuid)` | `user_id CASCADE` | `UQ(storage_key)`; `CK(file_size_bytes > 0 AND file_size_bytes <= 10485760)`; `IX(user_id, document_category)` |
| `application_documents` | `(application_id, document_id)` | Both `CASCADE` | Prevents duplicate attachment |

### 3.7 Visa Readiness (`app/modules/visa/models.py`)

| Table | PK | Key Foreign Keys & `ON DELETE` | Constraints & Key Indexes |
|---|---|---|---|
| `visa_requirements` | `id (uuid)` | `country_code RESTRICT`, `source_id SET NULL`, `proof_of_funds_rule_id SET NULL` | `IX(country_code, is_published)` |
| `visa_checklist_templates` | `id (uuid)` | `visa_requirement_id CASCADE`, `source_id SET NULL` | `CK(stage IN (...))`; `IX(visa_requirement_id, sort_order)` |
| `student_visa_checklist_items` | `id (uuid)` | `user_id CASCADE`, `visa_requirement_id RESTRICT`, `template_id SET NULL` | `IX(user_id, visa_requirement_id, status)` |

### 3.8 Mentorship, Safety & Notifications (`app/modules/community/models.py`, `app/modules/notifications/models.py`)

| Table | PK | Key Foreign Keys & `ON DELETE` | Constraints & Key Indexes |
|---|---|---|---|
| `mentor_profiles` | `user_id (uuid)` | `user_id CASCADE`, `country_code RESTRICT`, `university_id SET NULL`, `verification_proof_document_id SET NULL`, `verified_by_id SET NULL` | `CK(verification_status <> 'verified' OR (verified_by_id IS NOT NULL AND verified_at IS NOT NULL))` |
| `mentorship_requests` | `id (uuid)` | `student_id CASCADE`, `mentor_id CASCADE` | `CK(student_id <> mentor_id)`; `shared_profile_fields` defaults `{}`; `IX(mentor_id, status)` |
| `conversations` | `id (uuid)` | `mentorship_request_id SET NULL (UQ)`, `student_id CASCADE`, `mentor_id CASCADE` | `CK(student_id <> mentor_id)`; `IX(student_id)`, `IX(mentor_id)` |
| `messages` | `id (uuid)` | `conversation_id CASCADE`, `sender_id SET NULL` | `IX(conversation_id, created_at)` |
| `user_blocks` | `(blocker_id, blocked_id)` | Both `CASCADE` | `CK(blocker_id <> blocked_id)` |
| `content_reports` | `id (uuid)` | `reporter_id SET NULL`, `resolved_by_id SET NULL` | `IX(status, target_type, created_at)` |
| `notifications` | `id (uuid)` | `user_id CASCADE` | `UQ(idempotency_key)`; `IX(user_id, read_at, created_at)` |

---

## 4. Sensitive Data Handling & Privacy Isolation

1. **Zero secrets or bank credentials:** Schema has **no** columns for bank account numbers, routing/IFSC codes, OTPs, PINs, card numbers, online-banking logins, or raw passwords.
2. **Credential hashing:** `users.password_hash` stores Argon2id output; `user_sessions.token_hash`, `user_sessions.csrf_token_hash`, and `auth_tokens.token_hash` store **SHA-256 hashes** only (never raw tokens).
3. **Private document isolation:** `documents.storage_key` holds a random UUID object key in non-public encrypted storage — never a public URL or raw user-supplied filename (prevents path traversal). `documents.is_sensitive_proof = true` isolates mentor verification proofs from public mentor profiles and normal reviewer endpoints.
4. **Student record isolation (application + query layer):**
   - Every private table (`student_profiles`, `academic_records`, `student_exam_records`, `saved_items`, `financial_plans`, `applications`, `tasks`, `documents`, `student_visa_checklist_items`, `notifications`) is anchored by a mandatory `NOT NULL user_id` FK.
   - All FastAPI repository methods MUST scope private queries with `WHERE user_id = :current_user_id` and return `404` on non-owned IDs (preventing ID enumeration).
   - `conversations` & `messages` strictly require `current_user_id IN (student_id, mentor_id)`; `user_blocks` blocks requests/messages in both directions.
   - `mentorship_requests.shared_profile_fields` defaults to `{}` (explicit opt-in only — zero implicit exposure of GPA, backlogs, budgets, loans, or documents).
   - `admin_audit_logs.diff_summary` and `notifications.body` must **never** store passwords, tokens, GPA, bank amounts, or private message content.
5. **Cascade vs. Retention rules:**
   - Deleting a user (`DELETE FROM users`) cascades cleanly through all private student data (`student_profiles`, `academic_records`, `financial_plans`, `applications`, `tasks`, `documents`, `saved_items`, `notifications`, `user_sessions`, `auth_tokens`).
   - Deleting a user sets `SET NULL` on `admin_audit_logs.actor_user_id`, `verification_history.reviewed_by_id`, `data_sources.reviewed_by_id`, `content_reports.reporter_id`, and `messages.sender_id` so append-only governance/audit history and other participants' threads remain intact without retaining deleted user PII.
   - Deleting a country/university with active applications/plans is blocked (`RESTRICT`) to prevent silent loss of student records.
6. **DPDP Act 2023 readiness:** `users.age_confirmed_18_plus` supports the initial 18+ self-signup gate; `users.deleted_at` & `documents.deleted_at` support orchestrated object-storage cleanup on account/document deletion.

---

## 5. Seed-Data Rules & Instructions

> [!CAUTION]
> **Never seed fabricated real-world universities, tuition fees, scholarship amounts, exam fees, deadlines, or proof-of-funds thresholds as `verified`.**

The idempotent seed script [`backend/app/db/seed.py`](../../backend/app/db/seed.py) seeds **ONLY safe, non-fabricated structural & official-link reference data**:
1. **System RBAC Roles** (`student`, `mentor`, `reviewer`, `moderator`, `admin`)
2. **System Permissions** (`catalog:read_admin`, `catalog:write`, `provenance:verify`, `moderation:resolve`, `mentor:verify`, `audit:read`, `roles:manage`) + role mappings
3. **Target Countries** (`IN`, `DE`, `GB`, `CA`, `US`, `AU`, `IE`) with ISO-4217 currency codes (`INR`, `EUR`, `GBP`, `CAD`, `USD`, `AUD`)
4. **Core Official Exam Definitions** (`IELTS_ACADEMIC`, `TOEFL_IBT`, `PTE_ACADEMIC`, `DET`, `GRE`, `GMAT`, `SAT`) — official URLs only, **zero** hardcoded fees/dates, status `needs_review`
5. **Official Government Data Source Registry** (from `docs/research/official_data_sources.md`) — all seeded honestly with `verification_status = 'needs_review'` and `reviewed_by_id = NULL` until a real human reviewer opens each page and verifies it!

### Running Migrations & Seed Data (Clean PostgreSQL Database)

```powershell
# 1. Start PostgreSQL (+ pgvector) via Docker (or local PostgreSQL 16)
docker compose up -d

# 2. Configure backend/.env from backend/.env.example
Copy-Item backend\.env.example backend\.env

# 3. Run migrations from a clean database
cd backend
.\.venv\Scripts\alembic.exe upgrade head

# 4. Seed safe reference data (idempotent — safe to re-run)
.\.venv\Scripts\python.exe -m app.db.seed

# 5. Verify downgrade & re-upgrade cleanly (dev/staging only!)
.\.venv\Scripts\alembic.exe downgrade base
.\.venv\Scripts\alembic.exe upgrade head
```

### Offline PostgreSQL DDL Verification (Without Local PostgreSQL)

```powershell
cd backend
.\.venv\Scripts\alembic.exe upgrade head --sql > ..\docs\database\generated_postgres_ddl.sql
```
