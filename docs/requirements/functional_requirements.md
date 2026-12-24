# GlobalPath — Functional Requirements Specification

> **Phase:** Phase 2 — Product Requirements Document  
> **ID Convention:** `FR-<MODULE>-<NNN>`  
> **Priority Labels:** `P0` (Core MVP), `P1` (V1.0 Fast-Follow), `P2` (Post-MVP Expansion) — see [MVP_scope.md](./MVP_scope.md)  
> **Rule:** Every requirement enforces server-side validation, backend authorization, honest provenance labeling, and zero business logic inside React UI components.

---

## 1. Public Website & Navigation (`PUB`)

| ID | Requirement | Priority |
|---|---|---|
| `FR-PUB-001` | Provide uncluttered top navigation: `Home`, `Explore universities`, `Scholarships`, `Exams`, `How it works`, `Student community`, `Sign in`, `Create free account`, with accessible mobile drawer menu. | P0 |
| `FR-PUB-002` | Render Home page in the documented 9-part order (`04_PAGE_AND_NAVIGATION_SPEC.md`): hero, primary CTAs (*Explore universities* / *Build my plan*), 3–4 step explanation, feature overview, scholarship/exam preview, community preview, trust & information-quality explanation, FAQ, and footer with policies/contact/source disclaimer. | P0 |
| `FR-PUB-003` | Clearly communicate that GlobalPath's core platform is free and unbiased (no commission rankings, no spam lead selling, no guaranteed outcomes). | P0 |
| `FR-PUB-004` | Allow visitors to browse public University, Scholarship, and Exam directories/details without forced registration. | P0 |
| `FR-PUB-005` | Provide dedicated `How it works`, `Privacy Policy`, `Terms of Use`, `Source & Disclaimer Policy`, and `Community Guidelines` pages (clearly marked draft until legal review). | P0 |
| `FR-PUB-006` | Include zero fake statistics, fake testimonials, or dead links/buttons. | P0 |

---

## 2. Authentication, Onboarding, Profile & Privacy (`AUTH` / `PROF`)

| ID | Requirement | Priority |
|---|---|---|
| `FR-AUTH-001` | Support student account registration (`Create free account`), email verification, sign-in, sign-out, and forgot/reset password flows with show/hide password toggle. | P0 |
| `FR-AUTH-002` | Include an explicit age confirmation gate aligned with the DPDP Act 2023 decision (block <18 self-signup or require verifiable parental consent if enabled). | P0 |
| `FR-AUTH-003` | Hash passwords securely, enforce session/token expiration & rotation, rate-limit auth endpoints, and apply generic non-enumerating error copy on login/reset. | P0 |
| `FR-AUTH-004` | Support role-based access control (`student`, `mentor`, `reviewer`, `moderator`, `admin`) enforced server-side on every protected endpoint. | P0 |
| `FR-PROF-001` | Provide a short, skippable post-signup onboarding flow (intended degree, subject, preferred countries, plus optional academic band, budget + currency, exam status). | P0 |
| `FR-PROF-002` | Allow students to view/edit all profile fields later and preserve entered form inputs on recoverable validation errors. | P0 |
| `FR-PROF-003` | Provide granular privacy/visibility settings defaulting all academic, budget, financial plan, and document fields to **private** (hidden from mentors and other students). | P0 |
| `FR-PROF-004` | Provide notification preferences (in-app / optional email reminders for deadlines & stale saved requirements). | P1 |
| `FR-PROF-005` | Provide user-initiated **account deletion** (and data export request) with explicit confirmation dialog, irreversibility warning, and cleanup per retention policy. | P0 |

---

## 3. Authenticated Student Dashboard (`DASH`)

| ID | Requirement | Priority |
|---|---|---|
| `FR-DASH-001` | Answer *"Where am I in the process?"* and *"What should I do next?"* with welcome banner, active study goal, progress summary, and prioritized next recommended actions. | P0 |
| `FR-DASH-002` | Display saved universities, upcoming application/scholarship/visa deadlines, and Reality Checker snapshot status (with honest empty states when none exist). | P0 |
| `FR-DASH-003` | Display saved scholarships and exam status summary once Phases 10–11 connect. | P1 |
| `FR-DASH-004` | Display recent mentor conversations once Phase 15 connects. | P2 |
| `FR-DASH-005` | Surface **Information Updates** alerts when any saved university, scholarship, exam, or visa guide transitions to `Needs review` or `Expired`. | P0 |

---

## 4. Data Source Registry & Provenance Engine (`PROV`)

| ID | Requirement | Priority |
|---|---|---|
| `FR-PROV-001` | Store a normalized `DataSource` record for every official/external source: `url`, `title`, `source_type` (government immigration, university, exam board, scholarship body, central bank FX, etc.), `country`, `applicable_intake`, `last_checked_at`, `next_review_due_at`, and `status`. | P0 |
| `FR-PROV-002` | Enforce the 5 standardized display labels across all factual modules: `Official source`, `Verified by GlobalPath`, `Estimate`, `Student experience`, `Unverified` / `Needs review`. | P0 |
| `FR-PROV-003` | Reject any server-side attempt to set a record to `Verified by GlobalPath` without an authorized `reviewer`/`admin` role, a linked `source_id`, and an immutable audit-log entry. | P0 |
| `FR-PROV-004` | Automatically flag records past `next_review_due_at` as `Needs review`, surface stale-data caution banners in UI, and exclude stale/unverified records from official AI assertions. | P0 |
| `FR-PROV-005` | Provide validated admin CSV/JSON batch import with preview, row-level validation errors, and mandatory source attribution (never auto-publish unverified scraped data). | P1 |

---

## 5. University & Course Discovery (`UNIV`)

| ID | Requirement | Priority |
|---|---|---|
| `FR-UNIV-001` | Provide keyword search, sorting, pagination, and URL-synced filters (country, degree level, subject, tuition range + currency, intake, exam requirement) with clear `Reset filters` action. | P0 |
| `FR-UNIV-002` | Render `UniversityCard` with university name, city/country, course context, key cost with currency code & billing period, reliability/source status, and separate Save & Compare actions (no nested full-card link conflicts). | P0 |
| `FR-UNIV-003` | Provide University & Course Detail pages displaying entry requirements, tuition (`Official source` vs. `Estimate`), estimated living costs (`Estimate`), exam requirements, related scholarships, intake/year, official links, and last-checked date. | P0 |
| `FR-UNIV-004` | Display honest `"Entry criteria incomplete — confirm on official website"` copy whenever eligibility data is missing. | P0 |
| `FR-UNIV-005` | Allow authenticated students to save/unsave universities and courses and view them in Saved & Dashboard. | P0 |
| `FR-UNIV-006` | Provide side-by-side **Comparison Table** (up to 4 courses/universities) showing tuition, duration, estimated living cost, exam requirements, deadlines, and verification status — with responsive mobile representation. | P0 |
| `FR-UNIV-007` | Allow one-click *"Estimate costs in Financial Planner"* and *"Add to Application Manager"* actions from a course detail page. | P0 |

---

## 6. Scholarship Finder & Potential Matching (`SCHOL`)

| ID | Requirement | Priority |
|---|---|---|
| `FR-SCHOL-001` | Provide search and filters by country, degree level, subject, funding type (full/partial/tuition/stipend), and eligibility/match status with reset action. | P1 |
| `FR-SCHOL-002` | Implement deterministic backend **Potential Matching Engine** comparing student-provided profile fields against structured scholarship rules and returning `appears_to_fit[]`, `needs_confirmation[]`, and `missing_profile_fields[]`. | P1 |
| `FR-SCHOL-003` | Never display guaranteed-eligibility or guaranteed-funding language; label results strictly as *"Potential scholarship matches"*. | P1 |
| `FR-SCHOL-004` | Render Scholarship Detail page with coverage/value + currency, eligibility rules, required documents, deadline & intake, application steps, official URL, source & last-verified date. | P1 |
| `FR-SCHOL-005` | Allow saving scholarships and adding deadline/preparation tasks directly to the student's plan/Application Manager. | P1 |

---

## 7. Exam Guidance (`EXAM`)

| ID | Requirement | Priority |
|---|---|---|
| `FR-EXAM-001` | Provide Exam Directory (IELTS, TOEFL, PTE Academic, Duolingo English Test, GRE, GMAT, SAT, etc.) filterable by exam type and destination country. | P1 |
| `FR-EXAM-002` | Provide Exam Detail pages: purpose, format/structure, sections, scoring scale, registration process, preparation tips (unbiased, non-commercial), and official provider links. | P1 |
| `FR-EXAM-003` | Display exam fees and test dates **only** when linked to a current, sourced provider record; otherwise render *"Check official website"*. | P1 |
| `FR-EXAM-004` | Display university-specific overall and **section-score** requirements where verified (with source URL & intake), cross-linked to University/Course pages. | P1 |
| `FR-EXAM-005` | Distinguish university exam acceptance from **visa/immigration exam acceptance** where they differ. | P1 |
| `FR-EXAM-006` | Allow students to record their exam status (not started / planned / taken + optional scores) on Profile, syncing with Reality Checker & Dashboard. | P1 |

---

## 8. Financial & Proof-of-Funds Planner (`FIN`)

| ID | Requirement | Priority |
|---|---|---|
| `FR-FIN-001` | Allow students to select a country, optional university/course, and program duration; pre-fill **sourced** tuition/proof-of-funds rules where available. | P0 |
| `FR-FIN-002` | Visually and structurally **separate** `Official proof-of-funds requirement` (with official link, country, intake, last-checked date) from `Personal budget estimate` (editable assumptions & hidden upfront cost categories). | P0 |
| `FR-FIN-003` | Include editable hidden upfront cost line items: application fees, exam/score-sending fees, credential verification (e.g., APS India), health insurance/IHS, visa & biometrics, blocked-account/GIC setup, FX/wire transfer fees, airfare, housing deposit. | P0 |
| `FR-FIN-004` | Execute all calculations in deterministic backend Python using **decimal-safe arithmetic** (no floating-point rounding drift): totals, period normalization (per year/semester/month/one-time), multi-currency conversion, and funding gap. | P0 |
| `FR-FIN-005` | Always display explicit **currency codes** (`EUR 1,200`, `INR 1,20,000`, `GBP 1,570`, `CAD 23,448`, `AUD 29,710`, `USD 10,000`), billing period, and **FX reference rate source + date** (warning if rate > 7 days old). | P0 |
| `FR-FIN-006` | Support editable **available funding** inputs (savings, planned loan, scholarship scenario toggles) and compare estimated surplus/deficit scenarios without asking for bank passwords, OTPs, or account numbers. | P0 |
| `FR-FIN-007` | Provide a **financial documentation readiness checklist** (e.g., 28-day rule, 6-month continuous statements, sponsor proof, loan sanction letter, blocked account/GIC confirmation) linked to official pages. | P0 |
| `FR-FIN-008` | Include an accessible text/table alternative for any cost breakdown chart. | P0 |
| `FR-FIN-009` | Persist multiple named plans per student (create/edit/duplicate/delete with confirmation), strictly private to owner. | P0 |

---

## 9. Application & Document Manager (`APP` / `DOC`)

| ID | Requirement | Priority |
|---|---|---|
| `FR-APP-001` | Allow authenticated students to create/manage applications per university, course, and intake, with editable notes and statuses clearly marked **`User-entered status`**. | P0 |
| `FR-APP-002` | Auto-generate an editable document/task checklist from sourced course requirements (plus custom user tasks), with due dates, completion toggles, and priority flags. | P0 |
| `FR-APP-003` | Provide dedicated **SOP** and **LOR** progress trackers (e.g., draft, reviewing, ready; referee name/status reminder without spamming external referees automatically). | P0 |
| `FR-APP-004` | Provide a consolidated **deadline timeline / calendar view** highlighting admission, scholarship, prerequisite (e.g., APS), and visa milestones. | P0 |
| `FR-APP-005` | Never imply GlobalPath submitted an application to a university unless an authorized real integration confirms it. | P0 |
| `FR-APP-006` | Support archiving and deleting applications with confirmation dialog. | P0 |
| `FR-DOC-001` | Provide a **Private Document Vault** (transcripts, SOPs, LOR drafts, financial checklists, resumes, admission letters) stored in non-public encrypted object storage. | P1 |
| `FR-DOC-002` | Validate file MIME type, extension allowlist (e.g., PDF, DOCX, PNG, JPG), and max file size server-side; sanitize stored object names; never log document contents. | P1 |
| `FR-DOC-003` | Serve document downloads **only** through authenticated owner-checked endpoints generating short-lived signed URLs (or authorized streaming); reject all unauthenticated or cross-user requests (401/403). | P1 |
| `FR-DOC-004` | Support tagging/linking documents to specific applications and permanently deleting documents with confirmation. | P1 |

---

## 10. Visa Readiness & Timeline Tracker (`VISA`)

| ID | Requirement | Priority |
|---|---|---|
| `FR-VISA-001` | Provide country-specific Visa Hub pages (initially MVP target countries) with visa category overview, direct official government immigration links, and `last_checked_at` date. | P0 |
| `FR-VISA-002` | Provide lead-time-ordered **Visa Readiness Checklists** (prerequisites like APS India → admission/CAS/I-20/CoE → financial proof → online portal like AVATS/Consular Services Portal → biometrics/appointment → pre-departure), persisted privately per student. | P0 |
| `FR-VISA-003` | Cross-link official proof-of-funds rules directly to the Financial Planner (`FIN`). | P0 |
| `FR-VISA-004` | Display a persistent, clear disclaimer: guidance only; **no visa approval probability, score, prediction, or guarantee**. | P0 |
| `FR-VISA-005` | Surface prominent amber stale-data alert whenever a country guide is flagged `Needs review`. | P0 |

---

## 11. GlobalPath Student Reality Checker (`REAL`)

| ID | Requirement | Priority |
|---|---|---|
| `FR-REAL-001` | Implement a deterministic backend evaluation endpoint (`POST /api/v1/reality-check`) evaluating **5 pillars**: (1) Academic Fit, (2) Financial Feasibility & Proof-of-Funds, (3) Exams & Sub-Scores, (4) Timeline & Prerequisites, (5) Documents & Visa Readiness. | P0 |
| `FR-REAL-002` | Accept optional/editable inputs (goal, country, degree, intake, approx funding + currency, degree duration/GPA band, exam status/scores, readiness checkboxes) — never request banking passwords/OTPs/ID numbers. | P0 |
| `FR-REAL-003` | Return structured per-pillar status limited strictly to: `Looks aligned (based on entered info)`, `Gap detected / tight`, `Needs official confirmation`, or `Missing input` — **never** numeric admission/visa probabilities. | P0 |
| `FR-REAL-004` | Include plain-language explanation of what was checked, specific gap/assumption details, linked `source_url` + `last_checked_at` (with reliability badge), and concrete next actions linking to the relevant module. | P0 |
| `FR-REAL-005` | Allow one-click *"Add gap to my checklist"* for authenticated students. | P0 |
| `FR-REAL-006` | Provide optional *"Explain these results"* action invoking the backend AI service strictly grounded in the deterministic JSON output + citations (read-only; cannot alter statuses or numbers). | P1 |
| `FR-REAL-007` | Save historical check snapshots privately for authenticated users so they can track progress as they close gaps. | P1 |

---

## 12. Source-Grounded AI Assistant (`AI`)

| ID | Requirement | Priority |
|---|---|---|
| `FR-AI-001` | Provide a chat interface with suggested starter questions, streaming or loading state, and private per-user conversation history (with delete confirmation). | P1 |
| `FR-AI-002` | Ground factual answers via backend **RAG** (`PostgreSQL` + `pgvector`) indexing **only** approved/current GlobalPath records (excluding `draft`, `expired`, and unverified community posts from official claims). | P1 |
| `FR-AI-003` | Attach inline clickable citations (`title`, `source_url`, `last_checked_at`, reliability label) to factual statements; never render hallucinated URLs. | P1 |
| `FR-AI-004` | Return explicit fallback response (*"I couldn't confirm this from the sources available. Please check the official university or government website."*) when evidence is missing, contradictory, or stale. | P1 |
| `FR-AI-005` | Refuse/reframe guarantee-seeking prompts (*"Will I get a visa?"*) and individualized legal/immigration/tax/financial decision requests. | P1 |
| `FR-AI-006` | Route any numeric calculation or eligibility check to deterministic backend tools — never let the LLM invent arithmetic or thresholds. | P1 |
| `FR-AI-007` | Label every AI reply clearly as `AI-generated`, enforce per-user rate limiting, include `"Report inaccurate answer"` feedback feeding the admin review queue, and never send private uploaded docs to external LLMs without explicit consent. | P1 |

---

## 13. Student Community & Peer Mentorship (`COMM`)

| ID | Requirement | Priority |
|---|---|---|
| `FR-COMM-001` | Provide Mentor Directory filterable by country, university, and program, showing actual verification status (backed by real admin review — never decorative). | P2 |
| `FR-COMM-002` | Provide Mentorship Request form with short question, preferred contact method, and **explicit opt-in checkboxes** for any profile fields the student chooses to share (default = none shared). | P2 |
| `FR-COMM-003` | Provide mentor inbox (accept / decline / end) and private participant-only conversation threads between accepted pairs. | P2 |
| `FR-COMM-004` | Provide topic/country-filterable Community Discussions (posts & replies) labeled **`Student experience`** — not official immigration, legal, or financial advice. | P2 |
| `FR-COMM-005` | Provide **Report content** and **Block user** actions across posts, replies, profiles, and messages; blocking immediately halts messaging/requests both ways. | P2 |

---

## 14. Admin Panel, Verification & Moderation (`ADMIN`)

| ID | Requirement | Priority |
|---|---|---|
| `FR-ADMIN-001` | Provide dedicated Admin Console completely separate from student navigation, protected by server-side RBAC on every route & API. | P0 |
| `FR-ADMIN-002` | CRUD interfaces for `DataSource`, Universities, Courses, Tuition/Costs, Official Proof-of-Funds Rules, FX Rates, Visa Guides, and Checklists (Scholarships/Exams added with P1). | P0 |
| `FR-ADMIN-003` | **Review Queue** listing `draft`, `needs_review`, stale, expiring, and user-flagged items (including AI inaccuracy reports) with approve/verify, request-changes, and expire actions. | P0 |
| `FR-ADMIN-004` | Immutable **Audit Log** recording actor, role, timestamp, action, entity type/ID, and sanitized diff/reason for every privileged mutation. | P0 |
| `FR-ADMIN-005` | **Mentor Verification Workflow** reviewing private applicant proof (never public), approving/rejecting/revoking verified status with logged reason. | P2 |
| `FR-ADMIN-006` | **Community Moderation & Reports Queue** (dismiss, warn, hide/remove, suspend/ban) with authorized moderator audit trail. | P2 |
| `FR-ADMIN-007` | **Role & Permission Management** enforcing least privilege, preventing accidental removal of the last admin, and logging all role changes. | P1 |
| `FR-ADMIN-008` | Internal **Data Health Summary** computed from real DB counts (`Official/Verified`, `Needs review`, `Expired`, `Missing source`). | P1 |
