# GlobalPath — Master Plan & Roadmap

> **Document role:** Permanent source of truth for the GlobalPath product roadmap, architecture intent, phase dependencies, acceptance criteria, and quality standards.  
> **Companion tracker:** [GLOBALPATH_PROGRESS.md](./GLOBALPATH_PROGRESS.md) (updated after every development session).  
> **Last updated:** 24 Dec 2026  
> **Current status:** Pre-development (Documentation pack present; tracking initialized; Phase 1 not started)

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Product Vision](#2-product-vision)
3. [Core Objectives](#3-core-objectives)
4. [Target Users](#4-target-users)
5. [Core Features](#5-core-features)
6. [Technology Stack](#6-technology-stack)
7. [Architecture Overview](#7-architecture-overview)
8. [Important Development Rules](#8-important-development-rules)
9. [Complete 18-Phase Roadmap](#9-complete-18-phase-roadmap)
10. [Phase Dependencies](#10-phase-dependencies)
11. [Deliverables Summary by Phase](#11-deliverables-summary-by-phase)
12. [Acceptance Criteria Summary by Phase](#12-acceptance-criteria-summary-by-phase)
13. [Important Technical Decisions](#13-important-technical-decisions)
14. [Security and Privacy Requirements](#14-security-and-privacy-requirements)
15. [Product Quality Standards](#15-product-quality-standards)
16. [Future Improvements](#16-future-improvements)
17. [Standard Phase Completion Checklist](#17-standard-phase-completion-checklist)

---

## 1. Project Overview

**GlobalPath** is a free study-abroad guidance and planning platform focused initially on students — especially students in India — exploring international higher education. It brings together university and course discovery, financial planning and proof-of-funds guidance, scholarship matching, exam preparation guidance, application and document tracking, visa readiness checklists, a source-grounded AI assistant, and peer mentorship from verified students already studying abroad.

### Source Documentation Baseline (Existing Repository)

The following design documentation files exist in the repository root and form the baseline requirements:

| File | Purpose |
|---|---|
| `README.md` | Overview, reading order, and non-negotiable product rules |
| `01_PRODUCT_AND_DESIGN_PRINCIPLES.md` | Product scope, primary user types, and 7 core design principles |
| `02_VISUAL_DESIGN_SYSTEM.md` | Brand direction, semantic color tokens, typography, spacing, layout, icons, charts, light-mode-first rule |
| `03_COMPONENT_LIBRARY.md` | Reusable UI component inventory, rules, and required interaction states |
| `04_PAGE_AND_NAVIGATION_SPEC.md` | Information architecture for public site, authenticated student area, and admin area |
| `05_UX_FLOWS.md` | Six core student journeys and global interaction rules |
| `06_RESPONSIVE_AND_ACCESSIBILITY.md` | Breakpoints, mobile/tablet/desktop behavior, WCAG 2.2 AA target, i18n rules |
| `07_CONTENT_AND_MICROCOPY.md` | Voice, wording, 6 trust labels, sample microcopy, date/money formatting, community safety copy |
| `08_DESIGN_QA_CHECKLIST.md` | Visual, usability, trust, responsive, accessibility, and privacy/safety release checklist |
| `09_AI_CODING_AGENT_INSTRUCTIONS.md` | Engineering constraints, data integrity rules, and 9-step feature workflow |

---

## 2. Product Vision

Help students make informed, realistic, and financially grounded study-abroad decisions without paywalls, opaque rankings, sales pressure, or false promises — combining official source provenance, practical step-by-step planning tools, and honest peer experiences in a calm, mobile-first, accessible web platform.

---

## 3. Core Objectives

1. **Free core access:** Keep all core student-facing discovery, planning, tracking, and guidance tools completely free — no paywalls or payment prompts in core journeys.
2. **Trust through provenance:** Attach source URL, source type, country/jurisdiction, applicable intake, and last-verified date to every changing fact (fees, deadlines, scores, visa rules, exchange rates).
3. **Clear separation of certainty:** Visually and structurally distinguish **Official source**, **Verified by GlobalPath**, **Estimate**, **Student experience**, **Needs review**, and AI-generated general guidance.
4. **Honest personalization:** Explain *why* an option appears to match a student's profile and what still needs confirmation. Never imply guaranteed admission, scholarships, jobs, or visa approval.
5. **Manageable workflows:** Break complex multi-month processes (tests, shortlisting, funding, applications, visas) into clear checklists, progress indicators, and actionable next steps.
6. **Student privacy & safety:** Protect personal, academic, and financial documents in private storage; hide private profiles from mentors by default; provide reporting, blocking, and moderation controls.
7. **Accessible & mobile-first quality:** Target WCAG 2.2 AA and clean usability from small mobile (`<= 479 px`) to wide desktop (`>= 1280 px`).
8. **Zero fabricated facts:** Never populate production or seemingly verified UI states with invented university fees, deadlines, scores, scholarship benefits, statistics, or testimonials.

---

## 4. Target Users

From `01_PRODUCT_AND_DESIGN_PRINCIPLES.md`:

| User Type | Description & Needs |
|---|---|
| **Prospective student** | Exploring countries, courses, universities, and indicative costs; needs clarity without long forced onboarding. |
| **Applicant** | Preparing exams, SOPs/LORs, documents, and university applications; needs checklists, deadlines, and document safety. |
| **Admitted student** | Comparing offers, planning proof-of-funds, and preparing visa readiness documents; needs official links and realistic budget tools. |
| **Student abroad / mentor** | Sharing first-hand experiences and answering student questions; needs clear boundaries, privacy controls, and moderation tools. |
| **Administrator / reviewer** | Maintaining data quality, source provenance, review queues, mentor verification, community moderation, user reports, and audit logs. |

---

## 5. Core Features

1. **Public Website:** Landing page, How It Works, FAQ, public browsing previews (universities, scholarships, exams, community), policies, and source disclaimer.
2. **Student Account & Profile:** Authentication, skippable onboarding, academic/budget/exam/country preferences, and granular privacy/visibility settings.
3. **Student Dashboard:** Unified overview answering *"Where am I in the process?"* and *"What should I do next?"* (progress, recommended actions, saved items, upcoming deadlines, recent mentor messages, information updates).
4. **University & Course Discovery:** Search, multi-filter discovery, detailed university/course pages, tuition & living cost breakdown, exam requirements, related scholarships, save & compare, and official provenance.
5. **Scholarship Finder & Potential Matching:** Filtered discovery, explainable profile-based potential matching (fit criteria + criteria needing confirmation), deadlines, required documents, official application links, and save-to-plan actions.
6. **Exam Guide:** Directory and detail pages (structure, sections, scoring, registration, official resources, university-specific score requirements where verified, fees/dates only when sourced and current).
7. **Financial Planner & Proof-of-Funds Guidance:** Editable cost assumptions, currency codes, FX rate source/date, estimated total, funding gap, scholarship scenarios, and strict separation of official proof-of-funds rules vs. personal estimates.
8. **Application Manager & Document Vault:** Applications by university and intake, suggested checklists, SOP/LOR progress, deadline calendar, user-entered vs. confirmed university status, and secure private document upload/storage.
9. **Visa Assistant:** Country-specific guidance, official immigration links, document checklist, timeline/reminders, last-verified dates, and explicit non-guarantee disclaimers.
10. **Student Community & Peer Mentorship:** Mentor search, verified mentor profiles, mentorship requests, private messaging (opt-in profile sharing), community discussions, reporting, blocking, and moderation.
11. **Source-Grounded AI Assistant & Student Reality Checker:** Chat interface with suggested questions, inline citations to verified sources, explicit *"I couldn't verify this"* fallback, general guidance labels, deterministic academic/financial/practical realism checks explained by AI, and guardrails against admission/legal/immigration/financial decisions.
12. **Admin & Governance Portal (RBAC):** Data source management, university/course/scholarship/exam records, review queue for stale/changing information, mentor verification workflow, community moderation, user reports, audit logs, and role/permission management.

---

## 6. Technology Stack

> **Status: APPROVED (Locked by Master Project Instructions, 24 Dec 2026).**  
> Architecture style: **Modular monolith** (do not introduce microservices without a justified need). Business logic stays out of UI components. Detailed schema, API contracts, and supporting package versions will be finalized in **Phase 3**.

| Layer | Approved Choice | Notes |
|---|---|---|
| **Frontend & Routing** | **React + Vite** (with reusable component architecture) | Client-side SPA; evaluate routing & SEO/metadata strategy in Phase 3 (note: `04_PAGE_AND_NAVIGATION_SPEC.md` includes public marketing pages). |
| **Styling & Design System** | **Tailwind CSS** | Encodes semantic CSS custom properties from `02_VISUAL_DESIGN_SYSTEM.md`; light mode first. |
| **Iconography** | Lucide outline icons *(proposed in `02_VISUAL_DESIGN_SYSTEM.md`)* | Standardized sizes: 16 / 20 / 24 px. |
| **Typography** | Inter or Manrope *(proposed in `02_VISUAL_DESIGN_SYSTEM.md`)* | Single sans-serif family across app. |
| **Backend / API** | **Python + FastAPI** (REST APIs) | Typed request/response schemas, server-side validation, RBAC, rate limiting, audit logging. |
| **ORM & Migrations** | **SQLAlchemy** + database migrations (e.g., Alembic) | Explicit schema migrations; no manual untracked DB changes. |
| **Database** | **PostgreSQL** + **`pgvector`** (for semantic retrieval) | Relational integrity for provenance, RBAC, audit logs; `pgvector` added when implementing Phase 16 RAG. |
| **Caching / Background Jobs** | **Redis** + background jobs *(when required)* | Introduce when needed for reminders, rate limiting, ingestion, or async indexing. |
| **File Storage** | **Secure private file storage** (exact provider TBD in Phase 3) | Non-public bucket/store, server-side MIME/size validation, ownership checks, short-lived signed access. |
| **AI Integration** | Backend AI service with **RAG** over verified sources | Deterministic logic for financial/eligibility checks; AI explains results with citations & fallback. Never put AI keys in frontend. |
| **Testing** | Automated frontend & backend testing *(tools TBD in Phase 3)* | Unit tests (calculations, matching), API/auth tests, E2E & accessibility checks. |
| **Hosting / CI/CD / Monitoring** | TBD (Phase 3) | Isolated env secrets (`.env` excluded from Git, `.env.example` provided), CI checks, backups, no PII/secrets in logs. |

---

## 7. Architecture Overview

> **Status: CONCEPTUAL BASELINE — Detailed architecture to be authored in Phase 3.**

### Intended Separation of Concerns (from `09_AI_CODING_AGENT_INSTRUCTIONS.md`)

```mermaid
flowchart TB
    subgraph Client["Presentation Layer (Web App — Mobile-First)"]
        Pub["Public Pages & Previews"]
        Stu["Authenticated Student Area"]
        Adm["Admin / Reviewer Portal (RBAC)"]
        DS["Design Tokens & Reusable UI Library"]
    end

    subgraph API["API & Security Boundary"]
        Auth["AuthN / AuthZ (RBAC) & Rate Limiting"]
        Val["Server-Side Input Validation"]
        Routes["REST / RPC Endpoints"]
    end

    subgraph Domain["Business Logic Layer"]
        Match["Scholarship & Eligibility Explainer"]
        Fin["Financial & FX Calculator"]
        Prov["Provenance & Verification Engine"]
        Mod["Community Safety & Moderation"]
        RAG["Source-Grounded AI Orchestrator"]
    end

    subgraph Data["Data & Storage Layer"]
        DB[("Relational DB + Audit Logs")]
        Vec[("Verified Source Corpus Index")]
        Vault[("Private Encrypted Document Storage")]
    end

    subgraph Ext["External Systems (Documented Integrations)"]
        FX["FX Rate Feed (dated/sourced)"]
        Email["Transactional Email / Reminders"]
        LLM["LLM Provider API"]
        Sources["Official University / Gov Sources"]
    end

    Client --> API
    API --> Domain
    Domain --> Data
    Fin --> FX
    Routes --> Email
    RAG --> LLM
    Prov -.->|"Curated / Verified Links"| Sources
```

### Core Architectural Principles

1. **Provenance-first data model:** Changing factual records (tuition, living cost estimates, deadlines, exam fees/scores, scholarships, visa rules, FX rates) reference a `source` record containing `url`, `source_type`, `country`, `intake/year`, `verification_status`, and `last_checked_at`.
2. **Strict layer separation:** Presentation components never contain business rules, direct DB queries, or raw formula logic.
3. **Private-by-default data access:** Every student profile field, application, financial plan, private message, and uploaded document requires explicit ownership or role authorization on the backend.
4. **Honest AI boundary:** The AI assistant queries only approved/indexed records plus general guidance instructions and attaches source citations; it never writes directly to student eligibility or official status fields.
5. **Auditability:** Admin mutations, verification decisions, mentor approvals, moderation actions, and role changes emit immutable audit log entries.

---

## 8. Important Development Rules

1. **Documentation & tracker discipline:** Read `GLOBALPATH_MASTER_PLAN.md` and `GLOBALPATH_PROGRESS.md` before starting every new phase; update `GLOBALPATH_PROGRESS.md` after every meaningful session; preserve all prior history.
2. **Strict phase gating:** Follow phase dependencies; never skip a phase; never start a future phase without explicit user instruction; never mark a phase `COMPLETED` without passing the [Standard Phase Completion Checklist](#17-standard-phase-completion-checklist).
3. **Inspect before modifying:** Always inspect existing repository code, configs, and conventions before writing code. Do not replace the stack or perform large refactors without explaining why and getting alignment.
4. **Honest data only:** Never invent fees, deadlines, test scores, visa rules, scholarship awards, statistics, or testimonials. Never label content *"Verified"* without a real, documented review workflow.
5. **Honest status & language:** Follow `07_CONTENT_AND_MICROCOPY.md` — avoid *"guaranteed"*, *"100% visa success"*, *"perfect university"*, or fake urgency/countdowns.
6. **Build tokens and components first:** Use semantic tokens from `02_VISUAL_DESIGN_SYSTEM.md` and build reusable components from `03_COMPONENT_LIBRARY.md` instead of ad-hoc per-page styling.
7. **Complete interaction states:** Every async view and reusable component covers default, hover, focus-visible, disabled, loading, empty, error (with retry/recovery), and success states.
8. **No dead controls:** Do not leave non-functional buttons, placeholder links, or broken filters.
9. **Free core platform:** Never introduce paywalls, locked core features, or payment prompts into core student journeys.
10. **Security & privacy hygiene:** Validate all inputs server-side, never request bank passwords/OTPs, keep secrets in environment variables only, never commit API keys, and never log passwords, tokens, or sensitive document contents.
11. **Test critical logic:** Write automated tests for financial calculations, funding gaps, currency conversion, eligibility/matching explanations, authorization checks, and core user flows.
12. **Light mode first:** Do not add dark mode until the light theme is consistent, verified, and tested across all screens.
13. **Status vocabulary:** Use only `NOT STARTED`, `IN PROGRESS`, `BLOCKED`, `IN REVIEW`, `COMPLETED`.

---

## 9. Complete 18-Phase Roadmap

> **Note:** Student **Dashboard** structure is scaffolded in **Phase 7** and progressively wired to live module data across **Phases 9–16**, with final cross-module integration verified in **Phase 18**.

---

### Phase 1 — Research and Problem Validation

- **Objective:** Validate target student pain points (primarily students in India), competitive/alternative workflows, trustworthy official data sources, legal/disclaimer boundaries, and core assumptions before locking product scope.
- **Detailed tasks:**
  - Document problem statements and jobs-to-be-done across all 4 student personas (prospective, applicant, admitted, student abroad/mentor) and admin/reviewer.
  - Define initial target destination countries and priority academic levels/intakes for MVP.
  - Audit existing study-abroad workflows and identify trust/cost/information gaps GlobalPath solves.
  - Catalog official primary data sources (government immigration sites, official scholarship portals, official exam boards, university pages) and record update frequencies.
  - Identify legal, privacy, immigration-disclaimer, and Indian/international data protection considerations (e.g., handling student PII and financial docs).
  - Document key assumptions, risks, and validation questions (distinguishing validated facts from hypotheses).
- **Expected deliverables:**
  - `docs/research/student_problem_validation.md`
  - `docs/research/student_interview_questions.md`
  - `docs/research/student_survey.md`
  - `docs/research/competitor_analysis.md`
  - `docs/research/official_data_sources.md`
  - `docs/research/mvp_feature_prioritization.md` *(includes Student Reality Checker specification)*
- **Dependencies:** None
- **Acceptance criteria:**
  - All 5 user types have documented goals, pain points, and key trust concerns.
  - Initial MVP country/degree scope is proposed with rationale and official source links.
  - Assumptions needing real-user interviews/validation are explicitly marked (no fabricated user quotes or survey numbers).
  - Regulatory/disclaimer boundaries for visa, financial, and AI guidance are documented.
- **Status:** `IN REVIEW`
- **Completion date:** — *(Pending user review / final Phase 1 sign-off)*
- **Notes:** All 6 research deliverables created on 24 Dec 2026 using live official portal checks. Primary interviews and survey are ready to field (zero fabricated responses). Snapshots of monetary proof-of-funds thresholds in `official_data_sources.md` are marked `NEEDS REVIEW` for direct manual verification before Phase 8 DB ingestion.

---

### Phase 2 — Product Requirements, Scope & MVP Definition

- **Objective:** Translate research and existing design docs (`01`–`09`) into an actionable Product Requirements Document (PRD), MVP vs. post-MVP boundary, feature specifications, and governance policies.
- **Detailed tasks:**
  - Author complete PRD aligning `01`–`09` with Phase 1 findings.
  - Define strict MVP scope vs. V1.1/future scope across all 12 core feature areas.
  - Define exact data provenance rules and what qualifies content as *"Official source"* vs. *"Verified by GlobalPath"* vs. *"Needs review"*.
  - Define mentor verification policy, community code of conduct, and moderation SLA guidelines.
  - Define core acceptance metrics (honest, student-outcome-safe metrics — not dark-pattern engagement).
  - Resolve any open questions or ambiguities across existing markdown docs.
- **Expected deliverables:**
  - `docs/requirements/PRD.md`
  - `docs/requirements/functional_requirements.md`
  - `docs/requirements/non_functional_requirements.md`
  - `docs/requirements/user_roles_and_permissions.md`
  - `docs/requirements/acceptance_criteria.md`
  - `docs/requirements/MVP_scope.md`
- **Dependencies:** Phase 1
- **Acceptance criteria:**
  - Every core feature has user stories, edge cases, privacy rules, and explicit MVP/post-MVP placement.
  - Verification taxonomy unambiguously defines `Official requirement`, `Verified information`, `Estimated cost`, `Student experience`, and `Unverified information`.
  - Non-negotiable free-access and non-guarantee rules are enforced in feature requirements.
  - User signs off on MVP scope & open decisions before Phase 3 architecture.
- **Status:** `IN REVIEW`
- **Completion date:** — *(Pending user review & sign-off on Open Decisions #1–#4)*
- **Notes:** All 6 Phase 2 PRD deliverables created on 24 Dec 2026. Data verification SOP & community safety policy operational playbooks remain detailed follow-ups inside Phase 3/Phase 15–17.

---

### Phase 3 — Technical Architecture, Data Model & Trust Framework

- **Objective:** Select and justify the technology stack, design the relational database schema (with provenance, RBAC, privacy, and audit logs), define API contracts, security/threat model, AI grounding architecture, and deployment strategy.
- **Detailed tasks:**
  - Evaluate and select frontend, backend, database, object storage, auth, AI/RAG, testing, and hosting stack (record ADRs).
  - Design full ER schema covering: users, profiles, privacy settings, roles/permissions, sources, universities, courses, tuition/living costs, scholarships, exams, exam score requirements, financial plans, FX rates, applications, tasks/checklists, private documents, visa checklists, mentors, mentor verifications, mentorship requests, conversations/messages, community posts/replies, reports, blocks, AI conversations/citations, audit logs.
  - Define API contract specification (auth, pagination, filtering, validation, standard error format, rate limits).
  - Author security, privacy, and document-storage architecture (encryption, signed URLs, access control matrix, zero PII logging, retention/deletion).
  - Author AI assistant grounding architecture (retrieval corpus, citation schema, refusal policy, eval strategy, prompt-injection defense).
  - Define testing strategy (unit, integration, E2E, a11y, security) and CI/CD + backup plan.
  - Review and reconcile design system decisions (`02_VISUAL_DESIGN_SYSTEM.md` contrast audit).
- **Expected deliverables:**
  - `docs/architecture/system_architecture.md`
  - `docs/architecture/backend_architecture.md`
  - `docs/architecture/frontend_architecture.md`
  - `docs/architecture/ai_rag_architecture.md`
  - `docs/architecture/security_architecture.md`
  - `docs/architecture/deployment_architecture.md`
  - Updated Technical Decisions (ADRs) in this master plan & `GLOBALPATH_PROGRESS.md`
- **Dependencies:** Phase 2
- **Acceptance criteria:**
  - Every factual entity includes provenance linkage (`source_id`, `verification_status`, `last_checked_at`, applicable intake/year).
  - Private document access flow proves no unauthenticated/public bucket exposure.
  - All major stack selections have recorded rationale, tradeoffs, and cost/free-tier feasibility.
  - Threat model covers OWASP Top 10, IDOR on student docs/messages, RBAC escalation, spam/harassment, and AI hallucination/injection.
- **Status:** `IN REVIEW`
- **Completion date:** — *(Pending user review / sign-off before Phase 4)*
- **Notes:** All 6 architecture docs created on 24 Dec 2026 with all 7 required Mermaid diagrams. Detailed column-level SQLAlchemy ER schema & Alembic migrations are generated during Phase 4 setup.

---

### Phase 4 — Repository Setup, Infrastructure & Dev Environment

- **Objective:** Scaffold the chosen project repository cleanly with strict typing, linting, formatting, environment templates, database tooling/migrations, test runners, and basic CI checks.
- **Detailed tasks:**
  - Initialize project using the Phase 3 approved stack (preserving all existing `.md` and `docs/` files).
  - Configure TypeScript strict mode (or equivalent), linter, formatter, and folder structure separating `ui`, `api`, `domain/services`, `db/models`, and `lib/validation`.
  - Set up environment variable schema validation and `.env.example` (no committed secrets).
  - Configure `.gitignore`, pre-commit hygiene (secret scanning if available), and database migration/seed scripts (seed strictly non-misleading dev fixtures clearly marked as sample/dev only — never masquerading as verified live facts).
  - Set up unit test runner, integration test harness, and Playwright/E2E + axe tooling skeleton.
  - Add health-check endpoint and structured error-handling baseline (no sensitive data in logs).
  - Configure CI workflow (typecheck, lint, test, build).
- **Expected deliverables:**
  - Working runnable app skeleton with clean build
  - Database migration toolchain + verified initial core migration
  - Test runner configured with at least one passing smoke test
  - `.env.example` and developer setup README section
  - CI pipeline configuration
- **Dependencies:** Phase 3
- **Acceptance criteria:**
  - Clean install, typecheck, lint, test, and production build all pass.
  - App starts locally and renders health/status route.
  - No secrets or API keys committed to git.
  - Separation of UI, API, domain logic, and data models is established.
- **Status:** `IN REVIEW` *(Frontend React+Vite+TS+Tailwind & Backend FastAPI+SQLAlchemy+Alembic initialized, linted, tested, and health-checked live on 24 Dec 2026; local PostgreSQL server & CI workflow not yet running/configured)*
- **Completion date:** —
- **Notes:** First phase that writes application code. User Phase 04 executed the frontend scaffold + design system (Master Plan Phase 5); User Phase 05 initialized backend FastAPI, SQLAlchemy, Alembic, API client, ErrorBoundary, READMEs, and live health check.

---

### Phase 5 — Design System, Tokens & Reusable Component Library

- **Objective:** Implement the calm navy/teal visual design system (`02_VISUAL_DESIGN_SYSTEM.md`) and reusable accessible UI component library (`03_COMPONENT_LIBRARY.md`) before building feature pages.
- **Detailed tasks:**
  - Encode semantic color tokens, typography scale (Inter or Manrope), 4 px spacing scale, radii, borders, elevation, and container widths as CSS variables/theme tokens. Verify WCAG 2.2 AA contrast ratios across token pairs (adjust if any suggested hex fails contrast).
  - Load consistent outline icon library (Lucide) with standardized sizes (16 / 20 / 24 px).
  - Build layout shell components: `AppShell`, `PublicHeader`, `DashboardSidebar`, `MobileNavigation`, `PageHeader`, `ContentContainer`.
  - Build navigation & controls: nav items, breadcrumbs, tabs, pagination, search/filter bar with reset, buttons (primary, secondary, tertiary, destructive, loading/disabled).
  - Build form primitives: text, email, password (show/hide), select/combobox, multi-select, date picker, currency input (with code), file upload control (formats/size limit UI), checkbox/radio group, textarea, `FormField` (visible label, hint, inline error).
  - Build feedback & trust components: inline alert, toast, empty state, loading skeleton, error state with retry, success state, trust/status badges (`Official source`, `Verified by GlobalPath`, `Estimate`, `Student experience`, `Needs review`, `Last checked`, plus task statuses).
  - Build data & overlay components: filterable/sortable table, comparison table shell, progress bar with text label, stepper, checklist, timeline, confirmation dialog, mobile drawer, modal, popover.
  - Build domain card shells (`UniversityCard`, `ScholarshipCard`, `ExamCard`, `MentorCard`, `TaskCard`, `InfoCard`) with explicit states and non-nested-click action accessibility.
  - Respect `prefers-reduced-motion`, 200% zoom, 44×44 px touch targets, and light-mode-first rule.
  - Build an internal dev-only component showcase/styleguide page (excluded from prod or gated) and automated a11y checks.
- **Expected deliverables:**
  - `frontend/src/styles/tokens.css` & `frontend/src/styles/globals.css` (Tailwind v4 `@theme`)
  - Reusable accessible component library (`frontend/src/components/ui/`, `layout/`, `domain/`)
  - Interactive temporary showcase (`/design-system`)
  - `docs/design/component_documentation.md`
  - `docs/design/design_system_verification_checklist.md`
  - Unit/a11y tests (`frontend/src/tests/designSystem.test.tsx`)
- **Dependencies:** Phase 4 *(frontend scaffold completed alongside this phase)*
- **Acceptance criteria:**
  - Zero hard-coded random colors or gradients outside semantic tokens.
  - Every component supports default, hover, focus-visible, disabled, loading/error (where relevant), mobile layout, and accessible name/semantics.
  - Keyboard navigation, Escape handling on dialogs/drawers, and focus trapping work properly.
  - Color contrast meets WCAG 2.2 AA (4.5:1 normal text, 3:1 large text/UI controls).
- **Status:** `IN REVIEW`
- **Completion date:** — *(Pending user visual review in real browser across 375/768/1440 px)*
- **Notes:** Delivered in User Phase 04 (UI/UX Design Implementation). Exact `02_VISUAL_DESIGN_SYSTEM.md` hex values preserved verbatim; companion accessible tokens `teal-700` (`6.34:1`) and `warning-text` (`6.32:1`) added after programmatic contrast audit. `tsc --noEmit`, `vitest run` (10/10), and `vite build` all passed.

---

### Phase 6 — Public Website & Marketing Pages

- **Objective:** Build the clean, honest, mobile-first public website following `04_PAGE_AND_NAVIGATION_SPEC.md` and `07_CONTENT_AND_MICROCOPY.md`, without fabricated statistics, fake testimonials, or guarantees.
- **Detailed tasks:**
  - Implement public navigation (`Home`, `Explore universities`, `Scholarships`, `Exams`, `How it works`, `Student community`, `Sign in`, `Create free account`) with accessible mobile menu drawer.
  - Build Home page in the specified 9-part order: hero, primary CTAs (*Explore universities* / *Build my plan*), 3–4 step How It Works, main feature overview, scholarship & exam preview, student community preview, trust & information-quality explanation, FAQ accordion, and footer with policies/contact/source disclaimer.
  - Build standalone `How it works`, policy placeholders/pages (Privacy Policy, Terms of Use, Source & Disclaimer Policy, Community Guidelines — clearly marked draft until legal review).
  - Create honest public landing previews for Universities, Scholarships, Exams, and Community (connecting to real DB queries as Phases 9–11 & 15 ship, or showing clear honest empty/coming-soon states with no fake facts).
  - Ensure SEO metadata, semantic heading hierarchy, alt text, and fast responsive layout.
- **Expected deliverables:**
  - Public homepage and informational/policy pages
  - Public header/footer and mobile navigation
  - Responsive + a11y + copy review against `07_CONTENT_AND_MICROCOPY.md`
- **Dependencies:** Phase 5
- **Acceptance criteria:**
  - No invented stats, fake testimonials, or claims like *"guaranteed admission"* or *"always accurate"*.
  - Clear single primary action per section; free access is obvious.
  - Works cleanly from 320 px to 1440 px+ and passes axe checks with zero critical/serious violations.
  - No dead links or non-functional buttons.
- **Status:** `NOT STARTED`
- **Completion date:** —
- **Notes:** Public preview routes link seamlessly into auth/module pages as later phases complete.

---

### Phase 7 — Authentication, Authorization, Privacy Controls & Student Profile

- **Objective:** Implement secure account creation, email verification, sign-in/out, password reset, RBAC foundation, skippable student onboarding, student profile management with privacy controls, and the authenticated Student Dashboard shell.
- **Detailed tasks:**
  - Build Sign Up (*Create free account*), Sign In, Email Verification, Forgot/Reset Password, and Sign Out flows with clear inline errors and preserved form values.
  - Enforce server-side input validation, strong password handling, rate limiting, CSRF/session protection, and RBAC middleware (`student`, `mentor`, `reviewer`, `admin`).
  - Implement short, skippable onboarding (Flow 1): intended degree, subject, preferred countries, plus optional academic results, budget + currency, and exam status — allow skipping straight to exploration/dashboard.
  - Build Student Profile & Privacy Settings page: editable academic/goal/budget/exam fields, granular profile visibility controls (private to mentors by default), notification preferences, and account deletion flow with confirmation dialog.
  - Build authenticated `AppShell` + `DashboardSidebar` + initial Student Dashboard answering *"Where am I in the process?"* and *"What should I do next?"* (progress summary, next recommended actions, graceful empty states for saved items/deadlines/messages/updates until Phases 9–16 connect live data).
- **Expected deliverables:**
  - Auth pages, backend routes, session & RBAC middleware
  - Onboarding flow & Student Profile + Privacy Settings page
  - Authenticated Dashboard shell with empty/loading/error states
  - Auth & authorization tests (including unauthenticated redirect & cross-user access denial)
- **Dependencies:** Phase 4, Phase 5
- **Acceptance criteria:**
  - Account verification, login, logout, and reset flows work end-to-end.
  - Unauthenticated users cannot access protected student routes or APIs; non-admin users cannot access admin routes.
  - Non-essential profile fields are skippable and editable later.
  - Student academic/financial fields default to private.
  - Account deletion requires confirmation and cleans up/marks user data per privacy policy.
- **Status:** `NOT STARTED`
- **Completion date:** —
- **Notes:** Core identity foundation for all authenticated student and admin modules.

---

### Phase 8 — Data Source Registry, Ingestion Pipeline & Admin Content Foundation

- **Objective:** Build the foundational RBAC-protected Admin Data Source Registry, provenance engine, core content CRUD APIs/UI, and review-queue foundation so that Universities, Scholarships, Exams, and Visa modules consume real, sourced, auditable records instead of hardcoded data.
- **Detailed tasks:**
  - Implement database tables & server services for `DataSource` (URL, source type, country/jurisdiction, verification status, last checked date, next review date, notes).
  - Implement provenance status lifecycle: `draft` → `in_review` → `verified` / `needs_review` / `expired` / `closed` — enforcing that *"Verified by GlobalPath"* requires an authorized reviewer action recorded in the audit log.
  - Build structured ingestion/import tooling (CSV/JSON validated admin import with preview, error reporting, and mandatory source attribution — never auto-publishing unverified scraped facts as official).
  - Build foundational RBAC-protected Admin Console shell (separate from student navigation): source management, draft/review queue skeleton, and immutable audit-log writer.
  - Create reusable `ProvenanceBanner` / `SourceBadge` UI wired directly to live source metadata and stale-data warning copy (*"This information may have changed..."*).
- **Expected deliverables:**
  - Data source registry schema, APIs, and admin UI
  - Validated import utility & provenance helper module
  - Immutable audit log service for content changes
  - Stale-data detection helper + unit tests
- **Dependencies:** Phase 3, Phase 7
- **Acceptance criteria:**
  - Admin/reviewer roles can create, edit, link, review, and expire source records; students cannot access admin APIs (403 verified).
  - Every publishable factual record links to a source record with country, intake/year (where applicable), and last-checked timestamp.
  - Attempting to mark content *"Verified"* without reviewer permissions or source link is rejected server-side.
  - Audit log records actor, timestamp, action, entity, and change summary.
- **Status:** `NOT STARTED`
- **Completion date:** —
- **Notes:** Enables real, trustworthy data across Phases 9, 10, 11, 14, and 16.

---

### Phase 9 — University & Course Discovery Module

- **Objective:** Implement Flow 2 (University Discovery): search, filters, university/course detail pages, provenance display, save, and side-by-side comparison using sourced data from Phase 8.
- **Detailed tasks:**
  - Implement University and Course schema, admin CRUD (integrated with Phase 8 source/review queue), and public/student read APIs with pagination, sorting, and filtering (country, degree level, subject, tuition range + currency, intake, exam requirement).
  - Build University Finder page with filter controls, clear reset behavior, URL-synced filters, result cards (`UniversityCard`), loading skeletons, empty state, and error/retry state.
  - Build University & Course Detail pages: entry requirements, tuition & estimated living costs (labeled Official vs. Estimate with currency codes and period), exam requirements, related scholarships link, official source links, last-verified dates, and stale-data warnings.
  - Implement Save/Unsave university/course (authenticated) and Comparison Table view (side-by-side, accessible table captions/headers + mobile responsive layout).
  - Wire saved universities into the Student Dashboard.
  - Seed only explicitly sourced official sample records (with real URLs and check dates) or clearly marked non-production dev fixtures.
- **Expected deliverables:**
  - University & Course backend APIs + admin authoring forms
  - University Finder, Detail, Saved, and Compare pages
  - Dashboard integration for saved universities
  - API & filtering tests + responsive/a11y checks
- **Dependencies:** Phase 5, Phase 8
- **Acceptance criteria:**
  - Search, multi-filter, sort, pagination, and reset work reliably with URL state preserved.
  - Incomplete eligibility data displays honestly (never shows a definitive match without criteria).
  - Every cost/requirement distinguishes Official source vs. Estimate and shows currency code, billing period (per year/semester), intake, source URL, and last-checked date.
  - Compare view works on both desktop and mobile.
- **Status:** `NOT STARTED`
- **Completion date:** —
- **Notes:** Primary discovery flow for prospective students.

---

### Phase 10 — Scholarship Discovery & Potential Matching Module

- **Objective:** Implement Flow 3 (Scholarship Matching): filtered scholarship discovery, transparent profile-based potential matching with fit/unconfirmed criteria explanations, detail pages, save, and add-to-plan tasks.
- **Detailed tasks:**
  - Implement Scholarship schema (funding type, coverage/value, currency, eligibility criteria JSON/structured fields, required documents, deadline, intake, official application URL, provenance), admin CRUD, and search/filter APIs.
  - Build explainable **Potential Matching Engine** (pure domain logic with unit tests) that compares student-provided profile fields against structured scholarship rules and outputs: `appears_to_fit` criteria, `needs_confirmation` criteria, and `missing_profile_fields` — never asserting guaranteed eligibility or award.
  - Build Scholarship Finder page with filters (country, degree, subject, funding type, eligibility status) and `ScholarshipCard` list using honest microcopy (*"Potential scholarship matches"*).
  - Build Scholarship Detail page: benefits/coverage, eligibility breakdown, required documents, deadline & application process, official link, source & last-verified date, save action, and *"Add task to my plan"* action.
  - Wire saved scholarships and upcoming scholarship deadlines into the Student Dashboard.
- **Expected deliverables:**
  - Scholarship APIs + admin authoring forms
  - Tested Potential Matching Engine
  - Scholarship Finder & Detail pages
  - Dashboard integration (saved scholarships & deadlines)
- **Dependencies:** Phase 7, Phase 8
- **Acceptance criteria:**
  - Matching engine unit tests cover full match, partial match, missing profile fields, mismatch, and expired deadline.
  - UI never uses phrasing implying guaranteed eligibility or confirmed funding.
  - Every match explains *why* it appears to fit and what the student must confirm on the official page.
  - Unauthenticated browsing works without forcing profile creation.
- **Status:** `NOT STARTED`
- **Completion date:** —
- **Notes:** Connects naturally to Phase 12 (Financial Planner) and Phase 13 (Application tasks).

---

### Phase 11 — Exam Guide & Preparation Module

- **Objective:** Build the Exam Guide directory and detail pages with structured exam info, official links, university score mappings where verified, and transparent sourcing for fees/dates.
- **Detailed tasks:**
  - Implement Exam & UniversityScoreRequirement schema (name, purpose, format/structure, sections, scoring scale, registration info, official URL, optional fee/date fields shown **only** when sourced and current, provenance), admin CRUD, and APIs.
  - Build Exam Directory page with `ExamCard` grid/list and filters (exam category/purpose, destination country).
  - Build Exam Detail page: overview, structure/sections/scoring, registration steps, preparation guidance, official resources, university-specific score requirements (only where verified, with source link & intake), and student exam-status tracking hook linked to Profile.
  - Ensure any unverified/outdated fee or test date displays *"Check official website"* rather than stale or guessed numbers.
- **Expected deliverables:**
  - Exam APIs + admin authoring forms
  - Exam Directory & Detail pages
  - Cross-links between University/Course detail pages and Exam detail pages
- **Dependencies:** Phase 5, Phase 8
- **Acceptance criteria:**
  - Exam fees/dates never render without attached source URL and last-checked date.
  - Official registration/resource links are clearly labeled and open safely.
  - Responsive, keyboard-accessible, and passes WCAG 2.2 AA checks.
  - Student exam status updates reflect consistently on Profile and Dashboard.
- **Status:** `NOT STARTED`
- **Completion date:** —
- **Notes:** Keeps exam preparation honest and free of commercial test-prep upsells.

---

### Phase 12 — Financial Planner & Proof-of-Funds Guidance

- **Objective:** Implement Flow 4 (Financial Planning): cost modeling with editable assumptions, multi-currency conversion with dated/sourced exchange rates, funding gap calculation, scholarship scenarios, and strict separation between official proof-of-funds rules and personal budget estimates.
- **Detailed tasks:**
  - Implement FinancialPlan schema (linked optional university/course/country, currency, editable line-item assumptions, available funding inputs, scholarship scenarios, saved snapshots) and ExchangeRate table (base/quote, rate, source URL, fetched/checked date).
  - Implement pure, unit-tested **Financial Calculation Engine** (totals, period normalization, currency conversion, funding gap, scenario comparison — zero floating-point rounding bugs; use minor units/decimal math).
  - Build Financial Planner UI: country/institution/course selector (pre-fills sourced costs when available), editable personal estimate fields, currency selector (always displaying currency codes e.g. `EUR 1,200`, `INR 1,20,000`), estimated total & funding gap summary, and interactive scenario comparison.
  - Visually separate **Official Proof-of-Funds Rules** (with official source link, country, intake, last-verified date) from **Personal Budget Estimates** (with assumptions & estimate disclaimer).
  - Add accessible text/table alternative for any chart/breakdown visualization.
  - Ensure financial inputs are private to the owning student and never ask for bank passwords, OTPs, or banking credentials.
- **Expected deliverables:**
  - Financial Plan & FX Rate APIs + calculation engine
  - Financial Planner page with save/edit/delete (with confirmation)
  - Comprehensive unit tests for financial/FX/funding-gap calculations
- **Dependencies:** Phase 7, Phase 9, Phase 10
- **Acceptance criteria:**
  - Calculation unit tests pass edge cases (zero funding, surplus, deficit, mixed currencies, missing sourced tuition, stale FX rate warning).
  - Every displayed figure shows currency code, period (per year/semester/one-time), and Estimate vs. Official label.
  - FX rate source and date are always visible; stale rates trigger an honest warning.
  - Authorization tests verify one student cannot read/modify another student's financial plan.
- **Status:** `NOT STARTED`
- **Completion date:** —
- **Notes:** Never requests online banking credentials or promises loan/visa financial approval.

---

### Phase 13 — Application Manager & Private Document Vault

- **Objective:** Implement Flow 6 (Application Tracking) with per-university/intake checklists, SOP/LOR progress tracking, deadline calendar, user-entered vs. confirmed status distinction, and secure private document storage.
- **Detailed tasks:**
  - Implement Application, ApplicationTask, and PrivateDocument schema (strictly owner-scoped, storage object key never public, MIME/extension allowlist, size limit, checksum/metadata, soft-delete/hard-delete lifecycle).
  - Implement secure private file upload/download API: server-side MIME & size validation, sanitized filenames, private bucket upload, short-lived signed download URLs gated by authenticated ownership check, no logging of file contents.
  - Build Application Manager UI: add application (university + intake), auto-suggested editable checklist from sourced requirements, task status updates, SOP/LOR progress trackers, notes, deadline calendar/timeline, archive/delete with confirmation dialog.
  - Clearly label statuses as **User-entered status** (never implying GlobalPath submitted an application unless a real authorized integration confirms it).
  - Wire application tasks, upcoming deadlines, and reminder preferences (in-app + optional email queue if configured) into the Student Dashboard.
- **Expected deliverables:**
  - Application, Task & Private Document APIs
  - Secure private storage integration + ownership verification
  - Application Manager, Checklist, Calendar/Timeline & Document Vault UI
  - Security & authorization tests (unauthenticated download blocked, cross-user access blocked, invalid file types/oversized files rejected)
- **Dependencies:** Phase 7, Phase 9
- **Acceptance criteria:**
  - Documents are unreachable via direct public URL; downloads require authorized session + short-lived signed URL.
  - Upload rejects disallowed MIME types/extensions and files exceeding configured size limit with clear recovery copy.
  - Application progress clearly distinguishes user-entered records from confirmed university submissions.
  - Archiving/deleting applications or documents requires confirmation and updates persisted state properly.
- **Status:** `NOT STARTED`
- **Completion date:** —
- **Notes:** High-sensitivity module; requires explicit security review of storage policies.

---

### Phase 14 — Visa Assistant & Country Readiness Checklists

- **Objective:** Build country-specific Visa Assistant pages with official immigration source links, editable document checklists, timeline/reminders, last-verified dates, and explicit non-guarantee disclaimers.
- **Detailed tasks:**
  - Implement VisaGuide, VisaChecklistTemplate, and StudentVisaChecklist schemas (country, visa category, official immigration links, document checklist items, indicative steps/timeline, provenance, disclaimers), plus admin authoring integrated with Phase 8.
  - Build Visa Assistant UI: country selector, overview with official immigration links, last-verified date & stale-data warnings, interactive student readiness checklist (persisted per student), timeline/reminders integrated with Dashboard deadlines.
  - Display clear persistent disclaimer: guidance only; no visa outcome prediction, score, likelihood, or approval guarantee.
  - Cross-link official proof-of-funds references with Phase 12 Financial Planner.
- **Expected deliverables:**
  - Visa Guide & Student Readiness Checklist APIs + admin forms
  - Visa Assistant UI (country hub, official links, checklist, timeline)
  - Dashboard integration for visa milestones
- **Dependencies:** Phase 7, Phase 8, Phase 13
- **Acceptance criteria:**
  - No visa approval likelihood percentage, prediction, or guarantee language exists anywhere.
  - Every visa guide links to official government immigration sources with last-verified date.
  - Student checklist state persists cleanly across reloads and devices; only owning student can view/edit.
  - Stale visa records surface a prominent *"Check the official source before making a decision"* alert.
- **Status:** `NOT STARTED`
- **Completion date:** —
- **Notes:** Must stay strictly informational and link to official government sources.

---

### Phase 15 — Student Community & Peer Mentorship

- **Objective:** Implement Flow 5 (Mentorship) and Community Discussions with verified mentor badges (backed by real review), opt-in profile sharing, private messaging, reporting, blocking, and clear personal-experience labeling.
- **Detailed tasks:**
  - Implement schemas: MentorProfile, MentorVerification, MentorshipRequest, Conversation, Message, CommunityPost, CommunityReply, ContentReport, UserBlock.
  - Build Mentor Directory (search/filter by country, university, program), Mentor Profile Summary (showing actual verification status — never decorative *"Verified"*), and Mentorship Request form (short question, preferred contact method, explicit opt-in checkboxes for any profile fields the student chooses to share).
  - Build Mentor inbox (accept/decline/end request) and private Conversation/Message thread between accepted pairs (strict participant-only backend auth).
  - Build Community Discussions (posts, replies, topic/country filtering) with persistent **Student experience** disclaimer clarifying posts are personal accounts, not official immigration/legal/financial advice.
  - Implement Report Content and Block User flows everywhere in community/messaging (blocked users cannot message or interact with the blocker).
  - Surface recent mentor conversations on Student Dashboard.
- **Expected deliverables:**
  - Mentorship, Messaging, Discussions, Report & Block APIs
  - Mentor Directory, Profile, Request, Inbox, Messaging, and Community Discussion UI
  - Dashboard integration for recent mentor conversations
  - Authorization, privacy-default, and block-enforcement tests
- **Dependencies:** Phase 7, Phase 8
- **Acceptance criteria:**
  - Student academic/financial profile fields are **never** exposed to mentors unless explicitly opted in per request.
  - Non-participants receive 403 when attempting to read/send messages in a conversation.
  - Blocking immediately prevents messaging/requests between the two users.
  - Report button works across posts, replies, mentor profiles, and messages and feeds Phase 17 moderation queue.
  - Every peer post/mentor profile carries the **Student experience** label and safety reminder.
- **Status:** `NOT STARTED`
- **Completion date:** —
- **Notes:** Mentor verification review UI finishes in Phase 17 (basic API/reviewer gating created here or in Phase 8).

---

### Phase 16 — Source-Grounded AI Assistant

- **Objective:** Build the source-grounded AI Assistant chat experience that cites verified GlobalPath/official sources, clearly marks general guidance, gracefully refuses to guess when evidence is missing, and never makes final admission, legal, immigration, or financial decisions.
- **Detailed tasks:**
  - Implement indexing pipeline over approved/verified GlobalPath records (universities, courses, scholarships, exams, visa guides, official source metadata) so stale/unverified/draft records are excluded or explicitly flagged.
  - Build backend AI Orchestrator: retrieval, system guardrails (no guarantees, no legal/immigration/financial decision-making, no fabricated fees/deadlines, prompt-injection resistance), structured response output (`answer`, `citations[]`, `confidence/grounding_status`, `disclaimer`), rate limiting, and safe logging (never log private docs/secrets).
  - Build AI Assistant chat UI: conversation list/history (private to user), suggested starter questions, inline clickable source citations with last-verified dates, distinct *"General guidance"* badge vs. *"Based on official/verified sources"*, explicit fallback copy (*"I couldn't confirm this from the sources available..."*), feedback/report issue button, and delete conversation (with confirmation).
  - Execute AI grounding evaluation suite covering: verified factual questions, unanswerable/missing-data questions (must trigger fallback), guarantee-seeking prompts (*"Will I get a visa?"*), legal/financial advice prompts, and stale-source awareness.
- **Expected deliverables:**
  - Retrieval index & sync pipeline for verified corpus
  - AI Assistant backend API with guardrails, citations & rate limits
  - AI Assistant chat UI
  - Automated/documented grounding & safety evaluation results
- **Dependencies:** Phase 8, Phase 9, Phase 10, Phase 11, Phase 14
- **Acceptance criteria:**
  - Factual answers include valid citations linking to real stored sources (no hallucinated URLs).
  - Out-of-scope or unsupported factual questions consistently return the *"couldn't confirm"* fallback instead of fabricating numbers/dates/rules.
  - Guarantee-seeking and legal/immigration/financial-decision prompts are safely declined/reframed to official sources.
  - Conversations are strictly private to the owning user; prompt-injection attempts do not leak secrets or bypass rules.
- **Status:** `NOT STARTED`
- **Completion date:** —
- **Notes:** Never sends private student financial/academic documents to external models without explicit user consent and privacy-policy clearance.

---

### Phase 17 — Full Admin Portal, Audit Logs, Moderation & Governance

- **Objective:** Complete the dedicated, RBAC-protected Admin & Reviewer portal covering full data operations, review queues, mentor verification workflow, community moderation, user reports, audit logs, and role/permission management.
- **Detailed tasks:**
  - Complete Admin Console navigation (strictly separate from student navigation, gated by RBAC on both UI and every API endpoint).
  - Complete **Review Queue** for changing/stale/flagged universities, courses, scholarships, exams, visa guides, and FX rates (approve/verify, request edits, mark expired, link/update source).
  - Build **Mentor Verification Workflow**: review applicant credentials/proof (stored privately), approve/reject/revoke verified mentor status with reason logged, never exposing verification proof publicly.
  - Build **Community Moderation & Reports Queue**: inspect reported posts, replies, profiles, and messages (only authorized moderators with audit trail), actions (dismiss, warn, hide/remove content, suspend/ban account).
  - Build **Audit Log Viewer** (searchable, filterable, read-only, tamper-resistant) for all admin/reviewer/moderator actions.
  - Build **Role & Permission Management** (least-privilege assignment, prevent self-lockout, mandatory audit log entry).
  - Build lightweight internal data-health overview (counts of Verified vs. Needs Review vs. Expired vs. Missing Source — derived from real DB queries).
- **Expected deliverables:**
  - Complete Admin Portal UI & APIs
  - Mentor verification, moderation, reports, audit log & RBAC management screens
  - RBAC security test suite verifying student/mentor/reviewer/admin boundaries
- **Dependencies:** Phase 8, Phase 15, Phase 16
- **Acceptance criteria:**
  - Every admin endpoint rejects unauthorized roles (401/403 tested).
  - Every verification, moderation, suspension, and role-change action records an immutable audit log entry.
  - Mentor verification documents are inaccessible to non-admin users and never appear in public endpoints.
  - Stale/expired content workflows visibly update student-facing trust labels and AI retrieval eligibility.
- **Status:** `NOT STARTED`
- **Completion date:** —
- **Notes:** Completes platform governance and trust operations.

---

### Phase 18 — End-to-End QA, Accessibility, Security Hardening, Launch & Handover

- **Objective:** Execute full cross-platform QA against `08_DESIGN_QA_CHECKLIST.md`, WCAG 2.2 AA accessibility audit, security/privacy hardening, performance validation, production deployment readiness, monitoring, and operational handover.
- **Detailed tasks:**
  - Run full end-to-end test suite across all 6 core UX flows (`05_UX_FLOWS.md`), auth/RBAC, community safety, AI assistant, and admin portal.
  - Execute complete `08_DESIGN_QA_CHECKLIST.md` audit across every page (visual consistency, usability, trust/data quality, responsiveness at `<= 479 px`, `480–767 px`, `768–1023 px`, `1024–1279 px`, `>= 1280 px`, accessibility, privacy/safety).
  - Verify WCAG 2.2 AA: keyboard-only walkthrough, focus indicators, screen-reader labels/announcements, contrast, 200% zoom, reduced motion, touch targets.
  - Perform security hardening & review: dependency vulnerability scan, security headers (CSP, HSTS, X-Content-Type-Options, etc.), rate limits, bucket privacy verification, secret audit, CORS/CSRF check, error message sanitization (no stack traces/PII leaked).
  - Verify performance budgets (Core Web Vitals on public & dashboard pages, DB query indexing, pagination).
  - Verify backups, restore drill, error monitoring, uptime checks, environment separation (dev/staging/prod), and rollback runbook.
  - Final data-honesty sweep: confirm zero placeholder/fake data, zero dead buttons/links, zero guarantee claims, and accurate privacy/terms/source disclaimers.
  - Author deployment & operations runbook and complete final project handover.
- **Expected deliverables:**
  - Completed `08_DESIGN_QA_CHECKLIST.md` audit report
  - Automated E2E + accessibility + security verification report
  - Production deployment, monitoring, backup & rollback runbook (`docs/ops/DEPLOYMENT_AND_RUNBOOK.md`)
  - Verified live production release (upon user go-live approval)
- **Dependencies:** Phase 6, Phase 12, Phase 13, Phase 14, Phase 15, Phase 16, Phase 17 (and indirectly all prior phases including Phase 11)
- **Acceptance criteria:**
  - Zero open critical/high severity bugs or security vulnerabilities.
  - All core E2E flows pass on desktop and mobile viewports.
  - WCAG 2.2 AA check passes with zero critical/serious automated violations and completed manual keyboard verification.
  - Private documents and student data verified inaccessible without authorization.
  - Backups, monitoring, and rollback procedure tested and documented.
- **Status:** `NOT STARTED`
- **Completion date:** —
- **Notes:** Final gate before public launch.

---

## 10. Phase Dependencies

```mermaid
flowchart LR
    P1["P1: Research"] --> P2["P2: PRD & Scope"]
    P2 --> P3["P3: Architecture"]
    P3 --> P4["P4: Repo Setup"]
    P4 --> P5["P5: Design System"]
    P5 --> P6["P6: Public Site"]
    P4 --> P7["P7: Auth & Profile"]
    P5 --> P7
    P3 --> P8["P8: Data & Admin Base"]
    P7 --> P8
    P5 --> P9["P9: Universities"]
    P8 --> P9
    P7 --> P10["P10: Scholarships"]
    P8 --> P10
    P5 --> P11["P11: Exam Guide"]
    P8 --> P11
    P7 --> P12["P12: Financial Planner"]
    P9 --> P12
    P10 --> P12
    P7 --> P13["P13: Applications & Vault"]
    P9 --> P13
    P7 --> P14["P14: Visa Assistant"]
    P8 --> P14
    P13 --> P14
    P7 --> P15["P15: Community & Mentors"]
    P8 --> P15
    P8 --> P16["P16: AI Assistant"]
    P9 --> P16
    P10 --> P16
    P11 --> P16
    P14 --> P16
    P8 --> P17["P17: Full Admin Portal"]
    P15 --> P17
    P16 --> P17
    P6 --> P18["P18: QA & Launch"]
    P12 --> P18
    P13 --> P18
    P14 --> P18
    P15 --> P18
    P16 --> P18
    P17 --> P18
```

| Phase | Phase Name | Direct Dependencies |
|---|---|---|
| 1 | Research and Problem Validation | None |
| 2 | Product Requirements, Scope & MVP Definition | Phase 1 |
| 3 | Technical Architecture, Data Model & Trust Framework | Phase 2 |
| 4 | Repository Setup, Infrastructure & Dev Environment | Phase 3 |
| 5 | Design System, Tokens & Reusable Component Library | Phase 4 |
| 6 | Public Website & Marketing Pages | Phase 5 |
| 7 | Authentication, Authorization, Privacy Controls & Student Profile | Phase 4, Phase 5 |
| 8 | Data Source Registry, Ingestion Pipeline & Admin Content Foundation | Phase 3, Phase 7 |
| 9 | University & Course Discovery Module | Phase 5, Phase 8 |
| 10 | Scholarship Discovery & Potential Matching Module | Phase 7, Phase 8 |
| 11 | Exam Guide & Preparation Module | Phase 5, Phase 8 |
| 12 | Financial Planner & Proof-of-Funds Guidance | Phase 7, Phase 9, Phase 10 |
| 13 | Application Manager & Private Document Vault | Phase 7, Phase 9 |
| 14 | Visa Assistant & Country Readiness Checklists | Phase 7, Phase 8, Phase 13 |
| 15 | Student Community & Peer Mentorship | Phase 7, Phase 8 |
| 16 | Source-Grounded AI Assistant | Phase 8, Phase 9, Phase 10, Phase 11, Phase 14 |
| 17 | Full Admin Portal, Audit Logs, Moderation & Governance | Phase 8, Phase 15, Phase 16 |
| 18 | End-to-End QA, Accessibility, Security Hardening, Launch & Handover | Phase 6, Phase 12, Phase 13, Phase 14, Phase 15, Phase 16, Phase 17 |

---

## 11. Deliverables Summary by Phase

| Phase | Primary Deliverables |
|---|---|
| 1 | Problem validation doc, target countries & official source catalog, risks/assumptions/compliance doc |
| 2 | PRD, MVP scope matrix, data verification SOP, community safety policy |
| 3 | System architecture, DB schema, API spec, security & privacy spec, AI grounding architecture, test/deployment plan |
| 4 | Runnable project scaffold, migrations, `.env.example`, test runner, CI config, health endpoint |
| 5 | Semantic design tokens, accessible reusable component library (`03_COMPONENT_LIBRARY.md`), contrast & a11y report |
| 6 | Public homepage (9 sections), How It Works, draft policy/disclaimer pages, public module previews |
| 7 | Auth flows, RBAC middleware, skippable onboarding, profile/privacy settings, Dashboard shell |
| 8 | DataSource registry, provenance lifecycle, validated import tool, Admin shell, immutable audit logger |
| 9 | University/course APIs, Finder, Detail, Save, Compare views, Dashboard integration |
| 10 | Scholarship APIs, tested Potential Matching Engine, Finder, Detail, Save/Add-to-plan, Dashboard integration |
| 11 | Exam APIs, Directory, Detail, verified score requirement links, Profile/Dashboard exam status sync |
| 12 | Financial & FX calculation engine + tests, Financial Planner UI, official vs. estimate separation |
| 13 | Application/task APIs, private encrypted document vault + signed URLs, checklist/calendar UI |
| 14 | Visa guides & readiness checklist APIs/UI, official immigration links, non-guarantee disclaimers |
| 15 | Mentor directory, opt-in mentorship requests, private messaging, discussions, report & block flows |
| 16 | Verified corpus RAG pipeline, cited AI Assistant API/UI, refusal guardrails, evaluation report |
| 17 | Full Admin Portal (review queue, mentor verification, moderation, reports, audit log, role management) |
| 18 | Full QA/a11y/security audit reports, verified E2E tests, deployment & rollback runbook, live release |

---

## 12. Acceptance Criteria Summary by Phase

| Phase | Key Exit Gate |
|---|---|
| 1 | All personas, MVP countries, official sources, hypotheses, and legal boundaries documented honestly. |
| 2 | Complete PRD with MVP cutline, verification SOP, and safety policy approved by user. |
| 3 | Chosen stack justified; provenance DB schema, private storage model, API spec, threat model, and AI spec complete. |
| 4 | Clean install, typecheck, lint, test, build, health check, and CI pass with zero committed secrets. |
| 5 | Tokenized UI library built with all required states, keyboard support, and WCAG 2.2 AA contrast. |
| 6 | Public site matches 9-part flow, free/honest copy, zero fake stats/testimonials, mobile + a11y clean. |
| 7 | Secure auth/RBAC verified; onboarding skippable; private-by-default profile; Dashboard shell working. |
| 8 | Admin-only source/review/audit foundation enforces source links before any *"Verified"* status. |
| 9 | Sourced search/filter/detail/save/compare work with currency codes, dates, and honest incomplete-data handling. |
| 10 | Explainable matching tested; fit vs. needs-confirmation shown; zero guaranteed-funding language. |
| 11 | Official exam info displayed; fees/dates suppressed or flagged when unsourced/stale; links verified. |
| 12 | Decimal-safe financial/FX/gap tests pass; Official proof-of-funds strictly separated from Estimates. |
| 13 | Private docs blocked from public/cross-user access; signed URLs work; user-entered status clearly labeled. |
| 14 | Country visa checklists persist; official links + stale alerts shown; zero outcome predictions. |
| 15 | Opt-in sharing, participant-only messaging, blocking, reporting, and *Student experience* labels verified. |
| 16 | Citations link to real stored sources; unsupported/guarantee prompts trigger safe fallback; evals pass. |
| 17 | All admin/mod/role APIs enforce RBAC (401/403); audit logs record every privileged action; proof docs private. |
| 18 | Zero critical/high bugs or vulns; `08_DESIGN_QA_CHECKLIST.md` + WCAG 2.2 AA + backup/rollback verified. |

---

## 13. Important Technical Decisions

> Formal Architecture Decision Records (ADRs) will be finalized in **Phase 3** and logged in both this section and `GLOBALPATH_PROGRESS.md`.

| ID | Decision Area | Status | Notes / Constraint |
|---|---|---|---|
| ADR-001 | Frontend framework | LOCKED (24 Dec 2026) | **React + Vite** with reusable component architecture (modular monolith). TypeScript adoption & routing/SEO details finalized in Phase 3. |
| ADR-002 | Styling & design tokens | LOCKED (24 Dec 2026) | **Tailwind CSS** wired to `02_VISUAL_DESIGN_SYSTEM.md` semantic tokens; light mode first. |
| ADR-003 | Icon & font choice | PROPOSED | Lucide outline icons + Inter or Manrope (suggested in `02_VISUAL_DESIGN_SYSTEM.md`). |
| ADR-004 | Backend API architecture | LOCKED (24 Dec 2026) | **Python + FastAPI** REST APIs + **SQLAlchemy** + database migrations (modular monolith). No microservices without justified need. |
| ADR-005 | Database & vector retrieval | LOCKED (24 Dec 2026) | **PostgreSQL** + **`pgvector`** when implementing semantic retrieval (Phase 16). |
| ADR-006 | Private document storage | PENDING (Phase 3) | Approved requirement: secure private file storage; exact provider/implementation chosen in Phase 3. |
| ADR-007 | Authentication & RBAC | PENDING (Phase 3) | Secure password hashing, session/token handling, rate limiting, and roles (`student`, `mentor`, `reviewer`, `admin`). |
| ADR-008 | AI provider & grounding design | PENDING (Phase 3) | Backend AI service using RAG + citations + fallback; deterministic logic for financial/eligibility checks; AI explains results. |
| ADR-009 | FX rate source & caching | PENDING (Phase 3) | Must preserve rate source URL, currency codes, and fetch/last-checked date; Redis optional when needed. |
| ADR-010 | Hosting, CI/CD & monitoring | PENDING (Phase 3) | `.env` excluded from Git, `.env.example` required, isolated secrets, backups, no PII in logs. |
| ADR-011 | Free-core product model | LOCKED | From `README.md` & `01_PRODUCT_AND_DESIGN_PRINCIPLES.md`: core student features remain free. |
| ADR-012 | Light-mode-first policy | LOCKED | From `02_VISUAL_DESIGN_SYSTEM.md`: defer dark mode until light theme is tested and consistent. |
| ADR-013 | Redis & background jobs | APPROVED (when required) | Introduce Redis/worker jobs only when justified (e.g., reminders, rate limiting, ingestion, async indexing). |

---

## 14. Security and Privacy Requirements

1. **Private student documents:** Academic transcripts, financial statements, passports/IDs, and SOPs/LORs must be stored in private, non-public storage with server-side ownership checks and short-lived signed URLs. Never commit or upload to public buckets.
2. **Sensitive credential prohibition:** Never request or store bank passwords, OTPs, PINs, or online banking credentials.
3. **Profile privacy by default:** Academic results, budgets, financial plans, and documents are hidden from mentors and other students unless explicitly opted in.
4. **Role-based access control (RBAC):** Protect all admin, reviewer, moderator, and mentor-verification endpoints server-side; UI hiding alone is never sufficient.
5. **Input validation & upload safety:** Validate all inputs server-side; enforce MIME/extension allowlists, file size limits, and sanitized filenames; use parameterized queries/ORM against injection.
6. **Secrets & logging hygiene:** All secrets in environment variables only; never commit API keys; never log passwords, tokens, session IDs, or sensitive document contents.
7. **Community safety:** Reporting, blocking, moderation queues, and clear personal-experience disclaimers across all peer features.
8. **AI safety & privacy:** Never feed private student documents to external LLM APIs without explicit informed consent; guard against prompt injection; never emit unverified claims as official rules.
9. **Auditability & deletion:** Immutable audit logs for privileged actions; user-initiated account/document deletion with confirmation dialogs.
10. **Transport & browser security:** HTTPS in production, secure HttpOnly cookies/sessions, CSRF protection, rate limiting, and hardened security headers (CSP, HSTS, etc.).

---

## 15. Product Quality Standards

- **Design QA:** Every page passes [08_DESIGN_QA_CHECKLIST.md](./08_DESIGN_QA_CHECKLIST.md) (visual consistency, usability, trust/data quality, responsive, accessibility, privacy/safety).
- **Accessibility:** Target **WCAG 2.2 AA** — full keyboard navigation, visible focus states, semantic headings, labeled forms/errors, color never sole status indicator, 200% zoom support, `prefers-reduced-motion`, 44×44 px touch targets where practical.
- **Responsive breakpoints:** `<= 479 px`, `480–767 px`, `768–1023 px`, `1024–1279 px`, `>= 1280 px`.
- **Content & microcopy:** Simple international English per [07_CONTENT_AND_MICROCOPY.md](./07_CONTENT_AND_MICROCOPY.md); currency codes (`EUR 1,200`, `INR 1,20,000`); unambiguous dates (`24 Dec 2026`); explicit billing periods and intakes.
- **Trust labels:** Strictly accurate usage of `Official source`, `Verified by GlobalPath`, `Estimate`, `Student experience`, `Needs review`, and `Last checked`.
- **Reliability:** Graceful loading, empty, error-with-retry, and stale-data states across every view; automated tests for core calculations, eligibility logic, and authorization boundaries.

---

## 16. Future Improvements (Post-MVP / Post-Phase 18 Candidates)

- Multilingual UI & internationalization (including RTL layout readiness where relevant, per `06_RESPONSIVE_AND_ACCESSIBILITY.md`).
- Dark mode implemented with deliberate semantic dark tokens (only after light mode is fully tested).
- Expanded country coverage, additional intakes, and specialized degree tracks (PhD, vocational, diplomas).
- Authorized official university/application-portal integrations (only with explicit institutional authorization).
- Smart email/push/calendar reminders for custom deadline windows and stale saved requirements.
- Richer accessible financial scenario exports (PDF/CSV summary with source dates & disclaimers).
- Native mobile app wrapper or PWA offline checklist support.
- Community knowledge curation (moderated FAQ threads sourced from recurring mentor Q&A, clearly labeled as student experiences).
- Transparent sponsorship/partnership policy tooling (if ever introduced — strictly labeled and never affecting rankings or core free access).

---

## 17. Standard Phase Completion Checklist

Every phase MUST pass all applicable checks below before its status may change from `IN REVIEW` to `COMPLETED`:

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

*(For documentation-only phases like Phases 1–3, verify document completeness, internal consistency, source accuracy, and user review in place of inapplicable runtime checks — noting N/A explicitly in `GLOBALPATH_PROGRESS.md` rather than silently checking them.)*
