# GlobalPath — Entity-Relationship Diagram (ERD)

> **Phase:** User Phase 06 — Database Design and Implementation  
> **Target RDBMS:** PostgreSQL 16 (+ `pgvector` planned for AI Phase 16)  
> **Total Tables:** 42 normalized tables across 10 backend modules  
> **Companion Doc:** [schema.md](./schema.md)  
> **Last updated:** 25 Dec 2026

> [!NOTE]
> Split into domain-focused Mermaid ER diagrams for readability and clean rendering. Every table uses explicit primary keys, foreign keys, `ON DELETE` rules, and `CHECK` constraints documented in [schema.md](./schema.md).

---

## 1. Identity, RBAC, Profile & Governance

```mermaid
erDiagram
    users ||--o{ user_roles : has
    roles ||--o{ user_roles : grants
    roles ||--o{ role_permissions : includes
    permissions ||--o{ role_permissions : assigned_to
    users ||--o{ user_sessions : opens
    users ||--o{ auth_tokens : requests
    users ||--o| student_profiles : owns
    users ||--o{ academic_records : owns
    users ||--o{ student_exam_records : records
    users ||--o{ student_preferred_countries : targets
    countries ||--o{ student_preferred_countries : selected_in
    countries ||--o{ student_profiles : home_country
    countries ||--o{ academic_records : studied_in
    exams ||--o{ student_exam_records : attempted_for

    users {
        uuid id PK
        varchar email UK
        varchar password_hash
        boolean is_email_verified
        boolean age_confirmed_18_plus
        varchar account_status
        timestamptz created_at
    }
    roles {
        uuid id PK
        varchar code UK
        varchar name
        boolean is_system
    }
    permissions {
        uuid id PK
        varchar code UK
        varchar description
    }
    user_roles {
        uuid user_id PK,FK
        uuid role_id PK,FK
        uuid assigned_by_id FK
        timestamptz assigned_at
    }
    role_permissions {
        uuid role_id PK,FK
        uuid permission_id PK,FK
    }
    user_sessions {
        uuid id PK
        uuid user_id FK
        char64 token_hash UK
        char64 csrf_token_hash
        timestamptz expires_at
        timestamptz revoked_at
    }
    auth_tokens {
        uuid id PK
        uuid user_id FK
        varchar purpose
        char64 token_hash UK
        timestamptz expires_at
        timestamptz used_at
    }
    student_profiles {
        uuid user_id PK,FK
        char3 preferred_currency
        char2 home_country_code FK
        numeric approx_budget_amount
        jsonb privacy_settings
        jsonb notification_preferences
    }
    academic_records {
        uuid id PK
        uuid user_id FK
        varchar record_type
        numeric duration_years
        numeric score_value
        integer backlogs_count
        boolean is_private
    }
    student_exam_records {
        uuid id PK
        uuid user_id FK
        uuid exam_id FK
        varchar status
        numeric overall_score
        jsonb section_scores
    }
```

---

## 2. Provenance, Trust Lifecycle & Audit Logs

```mermaid
erDiagram
    countries ||--o{ data_sources : covers
    users ||--o{ data_sources : reviews
    data_sources ||--o{ verification_history : backs
    users ||--o{ verification_history : reviewed_by
    users ||--o{ admin_audit_logs : actor

    data_sources {
        uuid id PK
        varchar url UK
        varchar title
        varchar source_type
        char2 country_code FK
        varchar reliability_classification
        varchar verification_status
        timestamptz last_checked_at
        timestamptz next_review_due_at
        uuid reviewed_by_id FK
    }
    verification_history {
        uuid id PK
        varchar entity_type
        uuid entity_id
        uuid source_id FK
        varchar previous_status
        varchar new_status
        varchar reliability_label
        uuid reviewed_by_id FK
        text reason
        timestamptz created_at
    }
    admin_audit_logs {
        uuid id PK
        uuid actor_user_id FK
        varchar actor_role
        varchar action
        varchar entity_type
        uuid entity_id
        jsonb diff_summary
        varchar request_id
        timestamptz created_at
    }
```

---

## 3. Catalog: Countries, Universities, Courses, Scholarships & Exams

```mermaid
erDiagram
    countries ||--o{ cities : contains
    countries ||--o{ universities : hosts
    cities ||--o{ universities : locates
    universities ||--o{ courses : offers
    courses ||--o{ intakes : schedules
    countries ||--o{ scholarships : funds_in
    universities ||--o{ scholarships : sponsors
    scholarships ||--o{ scholarship_eligibility_rules : defines
    exams ||--o{ exam_requirements : specifies
    courses ||--o{ exam_requirements : requires
    universities ||--o{ exam_requirements : requires
    countries ||--o{ exam_requirements : visa_accepts
    scholarships ||--o{ exam_requirements : requires
    users ||--o{ saved_items : bookmarks

    countries {
        char2 code PK
        varchar name UK
        char3 currency_code
        boolean is_active_mvp
        uuid default_application_portal_source_id FK
    }
    cities {
        uuid id PK
        char2 country_code FK
        varchar name
        varchar state_or_province
        boolean is_major_student_hub
    }
    universities {
        uuid id PK
        varchar slug UK
        varchar name
        char2 country_code FK
        uuid city_id FK
        uuid primary_source_id FK
        varchar verification_status
        boolean is_published
    }
    courses {
        uuid id PK
        uuid university_id FK
        varchar slug
        varchar degree_level
        numeric tuition_amount
        char3 tuition_currency
        boolean accepts_three_year_degree
        uuid source_id FK
        varchar verification_status
    }
    intakes {
        uuid id PK
        uuid course_id FK
        varchar intake_term
        integer intake_year
        date application_deadline_date
        varchar deadline_type
        uuid source_id FK
    }
    scholarships {
        uuid id PK
        varchar slug UK
        varchar title
        char2 country_code FK
        uuid university_id FK
        varchar funding_type
        numeric award_amount
        uuid source_id FK
    }
    scholarship_eligibility_rules {
        uuid id PK
        uuid scholarship_id FK
        varchar rule_type
        varchar operator
        jsonb rule_value
        boolean is_mandatory
    }
    exams {
        uuid id PK
        varchar code UK
        varchar name
        varchar exam_type
        numeric official_fee_amount
        char3 official_fee_currency
        uuid source_id FK
    }
    exam_requirements {
        uuid id PK
        uuid exam_id FK
        varchar scope_type
        uuid course_id FK
        uuid university_id FK
        char2 country_code FK
        uuid scholarship_id FK
        numeric min_overall_score
        jsonb min_section_scores
    }
    saved_items {
        uuid id PK
        uuid user_id FK
        varchar entity_type
        uuid entity_id
        timestamptz created_at
    }
```

---

## 4. Finance, Applications, Documents & Visa Readiness

```mermaid
erDiagram
    countries ||--o{ proof_of_funds_rules : defines
    data_sources ||--o{ fx_rates : publishes
    data_sources ||--o{ proof_of_funds_rules : backs
    users ||--o{ financial_plans : owns
    countries ||--o{ financial_plans : plans_for
    proof_of_funds_rules ||--o{ financial_plans : references
    financial_plans ||--o{ financial_plan_items : contains

    users ||--o{ applications : owns
    universities ||--o{ applications : target
    courses ||--o{ applications : program
    intakes ||--o{ applications : cycle
    users ||--o{ tasks : owns
    applications ||--o{ tasks : tracks
    scholarships ||--o{ tasks : prepares
    users ||--o{ documents : owns
    applications ||--o{ application_documents : attaches
    documents ||--o{ application_documents : linked_to

    countries ||--o{ visa_requirements : regulates
    proof_of_funds_rules ||--o{ visa_requirements : links_funds
    visa_requirements ||--o{ visa_checklist_templates : has_steps
    users ||--o{ student_visa_checklist_items : tracks
    visa_requirements ||--o{ student_visa_checklist_items : for_visa
    visa_checklist_templates ||--o{ student_visa_checklist_items : based_on

    fx_rates {
        uuid id PK
        char3 base_currency
        char3 quote_currency
        numeric rate
        date rate_date
        uuid source_id FK
    }
    proof_of_funds_rules {
        uuid id PK
        char2 country_code FK
        varchar region_or_tier
        numeric amount
        char3 currency_code
        integer holding_period_days
        uuid source_id FK
    }
    financial_plans {
        uuid id PK
        uuid user_id FK
        char2 country_code FK
        uuid proof_of_funds_rule_id FK
        char3 plan_currency
        numeric available_savings_amount
        numeric planned_loan_amount
    }
    financial_plan_items {
        uuid id PK
        uuid plan_id FK
        varchar category
        numeric amount
        char3 currency_code
        varchar frequency
        varchar cost_classification
    }
    applications {
        uuid id PK
        uuid user_id FK
        uuid university_id FK
        uuid course_id FK
        uuid intake_id FK
        varchar user_status
        varchar sop_status
        varchar lor_status
    }
    tasks {
        uuid id PK
        uuid user_id FK
        uuid application_id FK
        uuid scholarship_id FK
        varchar category
        date due_date
        varchar status
    }
    documents {
        uuid id PK
        uuid user_id FK
        varchar document_category
        varchar storage_key UK
        bigint file_size_bytes
        char64 sha256_checksum
        boolean is_sensitive_proof
    }
    visa_requirements {
        uuid id PK
        char2 country_code FK
        varchar visa_name
        uuid proof_of_funds_rule_id FK
        uuid source_id FK
    }
    visa_checklist_templates {
        uuid id PK
        uuid visa_requirement_id FK
        varchar stage
        integer lead_time_days_before_intake
    }
    student_visa_checklist_items {
        uuid id PK
        uuid user_id FK
        uuid visa_requirement_id FK
        uuid template_id FK
        varchar status
    }
```

---

## 5. Mentorship, Community Safety & Notifications

```mermaid
erDiagram
    users ||--o| mentor_profiles : applies_as
    countries ||--o{ mentor_profiles : studies_in
    universities ||--o{ mentor_profiles : attends
    documents ||--o| mentor_profiles : private_proof
    users ||--o{ mentorship_requests : requests
    mentor_profiles ||--o{ mentorship_requests : receives
    mentorship_requests ||--o| conversations : spawns
    users ||--o{ conversations : participates
    conversations ||--o{ messages : contains
    users ||--o{ messages : sends
    users ||--o{ user_blocks : blocks
    users ||--o{ content_reports : reports
    users ||--o{ notifications : receives

    mentor_profiles {
        uuid user_id PK,FK
        char2 country_code FK
        uuid university_id FK
        varchar verification_status
        uuid verification_proof_document_id FK
        uuid verified_by_id FK
    }
    mentorship_requests {
        uuid id PK
        uuid student_id FK
        uuid mentor_id FK
        jsonb shared_profile_fields
        varchar status
    }
    conversations {
        uuid id PK
        uuid mentorship_request_id FK,UK
        uuid student_id FK
        uuid mentor_id FK
        varchar status
    }
    messages {
        uuid id PK
        uuid conversation_id FK
        uuid sender_id FK
        text body
        timestamptz read_at
    }
    user_blocks {
        uuid blocker_id PK,FK
        uuid blocked_id PK,FK
        timestamptz created_at
    }
    content_reports {
        uuid id PK
        uuid reporter_id FK
        varchar target_type
        uuid target_id
        varchar status
    }
    notifications {
        uuid id PK
        uuid user_id FK
        varchar notification_type
        varchar idempotency_key UK
        varchar channel
        varchar delivery_status
        timestamptz read_at
    }
```
