# GlobalPath — Product Requirements Document (PRD)

> **Document ID:** GP-PRD-v1.0  
> **Phase:** Phase 2 — Product Requirements Document  
> **Status:** Draft for user review (no application code implemented yet)  
> **Last updated:** 24 Dec 2026  
> **Primary sources:** `README.md`, `01`–`09`, `GLOBALPATH_MASTER_PLAN.md`, `docs/research/*` (Phase 1)  
> **Companion documents:**
> - [functional_requirements.md](./functional_requirements.md)
> - [non_functional_requirements.md](./non_functional_requirements.md)
> - [user_roles_and_permissions.md](./user_roles_and_permissions.md)
> - [acceptance_criteria.md](./acceptance_criteria.md)
> - [MVP_scope.md](./MVP_scope.md)

---

## 1. Product Vision & Mission

### Vision
Every student exploring higher education abroad should have access to **honest, transparent, source-cited, and financially realistic guidance** — free from paywalls, commission bias, and misleading promises.

### Mission
**GlobalPath** is a completely **free** study-abroad planning and student-support platform, initially focused on **students in India**. It brings together official university, scholarship, exam, and immigration sources with practical financial planning, checklists, a transparent **Student Reality Checker**, a source-grounded AI assistant, and opt-in peer mentorship — helping students decide whether their plans are academically, financially, and practically realistic before committing money or time.

### Non-Negotiable Product Commitments
1. **Always free for core student journeys:** No subscriptions, paywalls, or paid unlocks on discovery, planning, checklists, Reality Checker, scholarship matching, visa guidance, or core community features.
2. **Zero fabricated facts:** Never invent universities, courses, scholarships, eligibility rules, fees, deadlines, test scores, visa thresholds, statistics, or testimonials.
3. **Zero outcome guarantees:** Never promise or predict admission, scholarships, part-time earnings, employment, PR, or visa approval.
4. **Zero commission bias:** Rankings and recommendations are never secretly influenced by institutional commissions or sponsorships.
5. **Privacy & safety by default:** Protect personal, academic, and financial documents in private non-public storage; never ask for bank passwords, OTPs, or online banking logins; keep student profiles hidden from mentors unless explicitly opted in.

---

## 2. Target Users & Personas

*(Aligned with `01_PRODUCT_AND_DESIGN_PRINCIPLES.md` and Phase 1 `student_problem_validation.md`; student personas remain provisional until real interviews/survey run.)*

| Persona | User Type | Primary Goal | Top Pain Points | Key GlobalPath Value |
|---|---|---|---|---|
| **Aarav** *(Explorer)* | Prospective student (18–22, early research) | Pick realistic countries/programs and understand true `INR` cost + required exams. | Conflicting blogs/videos, commission-agency spam, hidden costs, uncertainty on budget realism. | Free discovery, `INR` total-cost planner, exam guide, **Student Reality Checker**. |
| **Priya** *(Applicant)* | Active applicant (applying to 4–10 programs) | Track deadlines across portals, prepare SOPs/LORs, confirm exact eligibility & sub-scores. | Spreadsheet chaos, delayed LORs, document errors, confusing 3-yr vs. 4-yr/ECTS criteria. | Application manager, deadline timeline, scholarship potential-match explainer, private doc vault. |
| **Rohan** *(Admitted)* | Admitted student (loan/visa stage) | Satisfy official proof-of-funds rules and visa checklists with zero avoidable mistakes. | 28-day / 6-month bank statement rules, blocked account/GIC timing, FX drift, fear of refusal. | Official proof-of-funds vs. budget split, dated FX, country visa readiness checklists. |
| **Ananya** *(Mentor)* | Current student abroad / peer mentor | Share honest lived experiences without spam or legal liability. | Unsolicited doc requests, privacy risk, peers treating opinions as official visa rules. | Opt-in mentorship requests, verified-mentor badge (real review), report/block, *Student experience* label. |
| **Reviewer / Admin** | Internal GlobalPath operator | Maintain source accuracy, verify mentors, moderate safety reports, audit actions. | Stale policies across many countries/universities, spam/misinformation risks. | Source registry, review queue, mentor verification, moderation queue, immutable audit logs. |

> **Age / DPDP Act 2023 note:** India's DPDP Act 2023 defines a child as anyone under 18. See **Section 12** (*Open Decisions*) for MVP scoping recommendation (18+ initial launch vs. verifiable parental consent flow).

---

## 3. Main Student Problems Solved

| # | Problem Area | Priority | Core Need |
|---|---|---|---|
| **P1** | Financial uncertainty & hidden costs *(proof-of-funds & financial documentation)* | **Top (P0)** | Separate official legal minimums from realistic living costs + hidden upfront fees, converted to `INR` with dated FX rates and documentary rule checklists. |
| **P2** | Visa requirements, delays & documentation *(visa readiness)* | **Top (P0)** | Country-specific, lead-time-ordered checklists linked directly to official immigration portals with last-verified dates and no-guarantee disclaimers. |
| **P3** | Application forms, SOPs, LORs & missed deadlines *(document errors & deadlines)* | **Top (P0)** | Per-university/intake workspace tracking deadlines, SOP/LOR status, document checklist items, and private encrypted file storage. |
| **P4** | English-language & admission exams | **High (P1)** | Accurate exam overviews, official registration links, verified section-score cutoffs, and suppression of unsourced/stale fees or dates. |
| **P5** | Choosing universities (academic fit, affordability, realistic prospects) | **High (P0)** | Unbiased search/comparison, transparent eligibility/gap explanations, and the deterministic **Student Reality Checker**. |

---

## 4. Data Reliability Classifications *(Mandatory Taxonomy)*

Every factual, financial, or experiential statement shown in GlobalPath **must** carry one of the five standardized reliability labels below (aligned with `07_CONTENT_AND_MICROCOPY.md` and Phase 2 instructions):

| Classification | UI Badge Label | Definition | Visual & Structural Rule | Example |
|---|---|---|---|---|
| **Official requirement** | `Official source` | Rule, threshold, deadline, or policy taken directly from a primary authority (government immigration agency, official exam board, university official page, official scholarship body). | Must link directly to the primary `source_url`, show country/intake (where relevant), and display `Last checked: DD Mon YYYY`. | UK maintenance rule link on `gov.uk`; APS India requirement on `aps-india.de`. |
| **Verified information** | `Verified by GlobalPath` | Information cross-checked and approved by an authorized GlobalPath reviewer through the documented review workflow (audit-logged). *Never decorative.* | Requires linked `source_id`, `reviewer_id`, and `verified_at` timestamp; auto-downgrades to `Needs review` when past review window. | Reviewed tuition entry, verified university IELTS sub-score table, verified mentor enrollment status. |
| **Estimated cost** | `Estimate` | Calculated or indicative figure based on explicit, editable user assumptions or reference averages — **not** an official fee or legal proof-of-funds requirement. | Must show assumptions, currency code (`EUR`, `INR`, etc.), billing period, and FX reference date if converted. | Estimated monthly rent, buffer for airfare/deposits, calculated INR funding gap. |
| **Student experience** | `Student experience` | First-hand personal account, tip, or answer from a peer/mentor — **not** official immigration, legal, financial, or admissions advice. | Must display disclaimer banner/tag separating personal accounts from policy; include Report action. | Mentor sharing how long their housing search took or how they prepared for interviews. |
| **Unverified information** | `Unverified` / `Needs review` | Draft, incomplete, outdated, user-entered, or AI-uncertain information that has **not** passed current official verification. | Show explicit caution copy: *"This information may have changed. Check the official source before making a decision."* Excluded from official AI factual assertions. | Stale exam fee past 90-day check window; user-entered university tuition; unverified community claim. |

### Source Review Cadence & Auto-Expiry Rules
- **Visa & proof-of-funds rules:** Review every **60–90 days** (or immediately on announced policy change).
- **Exam rules & fees:** Review every **90 days**; hide fee/date numbers and link to official site if stale.
- **Scholarship deadlines & eligibility:** Review **each intake cycle** (minimum twice/year).
- **University tuition & entry requirements:** Review **once per academic year / intake**.
- **Reference FX rates:** Refresh **daily/weekly**; flag stale warning if older than **7 days**.

---

## 5. Product Overview: GlobalPath Student Reality Checker

The **Student Reality Checker** is a **free, deterministic, transparent decision-support tool** — **not** a predictor of admission, scholarship awards, or visa approval.

### Core Design Rules
1. **Deterministic core:** All numerical calculations, currency conversions, funding-gap checks, lead-time checks, and rule-based eligibility comparisons execute in **deterministic Python backend logic** (`FastAPI` domain service), never inside the UI or LLM.
2. **Optional AI explainer:** After deterministic evaluation, the student may ask the AI assistant to explain the structured findings in calm plain English. AI **must never** alter deterministic statuses, calculate its own numbers, or invent requirements.
3. **5 Evaluation Pillars:**
   - **Academic Fit** (3-yr vs. 4-yr degree compatibility, GPA/subject notes *only where sourced*, clear flags when rules vary by program).
   - **Financial Feasibility & Proof-of-Funds** (available funding in destination currency via dated FX vs. official legal floor + Year-1 tuition *separately* from full estimated total including hidden upfront costs).
   - **Exams & Sub-Scores** (missing/planned English or admission tests, overall & section-score gaps vs. verified program thresholds, visa vs. university test-acceptance warnings).
   - **Timeline & Documents** (months to target intake vs. prerequisite bottlenecks like APS India, 28-day holding rule, 6-month bank history, passport validity, SOP/LOR readiness).
   - **Recommended Next Steps** (prioritized, clickable actions linking to Financial Planner, Exam Guide, Visa Checklist, Application Manager, or Official Source).
4. **Honest Status Outputs (never percentages or guarantees):**
   - `Looks aligned (based on entered info)`
   - `Gap detected / tight`
   - `Needs official confirmation`
   - `Missing input`
5. **Persistent Disclaimer:** *"Decision-support diagnostic based on your inputs and listed sources — NOT an admission, scholarship, or visa prediction."*

---

## 6. Complete User Journeys

*(Extends all 6 flows in `05_UX_FLOWS.md` with Reality Checker, Visa Readiness, AI Assistant, and Admin Governance.)*

1. **J1 — First Visit to Useful Plan:** Visitor lands on Home → understands free, zero-commission promise → optionally browses public previews or starts quick onboarding → creates free account → verifies email → enters goal/country/degree (non-essential fields skippable) → arrives on Dashboard with clear next steps.
2. **J2 — University & Course Discovery:** Open University Finder → search/filter by country, degree, subject, tuition/currency, intake → inspect detail page (tuition + estimate breakdown, exam rules, official sources, last-checked dates) → save or compare side-by-side.
3. **J3 — Student Reality Checker:** Enter/review profile goals, approximate `INR`/foreign funding, degree/GPA band, exam status, intake & document readiness → run deterministic check → inspect 5 pillar cards + source links/dates → optionally request AI plain-language explanation → add flagged gaps to plan checklist.
4. **J4 — Financial & Proof-of-Funds Planning:** Select country/institution/course → system pre-fills sourced costs (where available) → edit personal estimates & hidden upfront costs → view currency-coded total & funding gap (FX source + date shown) → compare scholarship scenarios → view **Official proof-of-funds** separately from **Personal estimate** → save/revise plan privately.
5. **J5 — Scholarship Discovery & Potential Matching:** Browse/filter freely → (if signed in) inspect *Potential matches* showing `appears_to_fit`, `needs_confirmation`, and `missing_profile_fields` → open detail page → verify official link & deadline → save & add application tasks.
6. **J6 — Exam Planning:** Browse Exam Guide → review structure, scoring, registration, official resources, verified university section-score cutoffs → record exam status on Profile → see gaps updated in Reality Checker & Dashboard.
7. **J7 — Application & Private Document Tracking:** Add university + intake → review/customize suggested checklist → update SOP/LOR progress & notes → track deadline timeline → upload private documents to encrypted vault (MIME/size checked, short-lived signed access) → record *User-entered status* → archive/delete with confirmation.
8. **J8 — Visa Readiness:** Select destination country → review official immigration links & last-verified date → follow lead-time-ordered checklist (prerequisite → financial proof → submission → biometrics) → track completion privately → cross-link official proof-of-funds with Financial Planner.
9. **J9 — Source-Grounded AI Assistant:** Open chat → pick suggested question or ask custom question → backend retrieves approved/verified corpus → returns cited answer with source dates, `General guidance` label, or *"I couldn't confirm this"* fallback → user can flag/report errors or delete chat history.
10. **J10 — Peer Mentorship & Community:** Search mentors by country/university/program → review verification status (`Student experience` label) → send request with short question + **opt-in** profile-sharing checkboxes → mentor accepts/declines → private conversation opens (participant-only auth) → either party can report, block, or end interaction.
11. **J11 — Admin Data Verification & Moderation:** Reviewer/admin logs into separate RBAC Admin Console → creates/updates source-linked records → processes Review Queue (approve/verify, flag `Needs review`, expire) → reviews private mentor proof (approve/revoke) → resolves community reports → inspects read-only immutable Audit Log.

---

## 7. Global UI State Standards (Error, Empty, Loading & Success)

Every page and async component across GlobalPath **must** implement all applicable states below (using wording consistent with `07_CONTENT_AND_MICROCOPY.md`):

| State | Standard Behavior | Example Copy / Action |
|---|---|---|
| **Loading** | Use accessible skeletons matching final layout (avoid jarring layout shift); disable duplicate submit buttons with loading state; announce busy status where needed. | *"Finding relevant options…"* |
| **Empty** | Friendly, plain-language explanation + **one clear next action** (never a blank white box or dead screen). | *"You haven't saved any universities yet. Explore courses and save options you want to compare."* + `[Explore universities]` |
| **Success** | Inline confirmation or non-blocking accessible toast explaining what changed and where to view it. | *"Saved to your plan. View in Applications."* |
| **Error (recoverable)** | Plain-language message, preserve all user-entered form data, explain how to recover, include `[Try again]` action. Never show raw stack traces or internal DB errors. | *"We couldn't load this information. Check your connection and try again."* |
| **Stale / Needs review** | Inline amber alert (icon + text, never color alone) linking directly to official source. | *"This information may have changed. Check the official source before making a decision."* |
| **AI Fallback** | Calm neutral response admitting uncertainty + clickable official portal suggestions. | *"I couldn't confirm this from the sources available. Please check the official university or government website."* |
| **Validation Error** | Inline field-level error tied via `aria-describedby`, error summary if long form, preserve valid inputs, mark required vs. optional clearly. | *"Enter a positive amount in INR or select another currency."* |

---

## 8. AI Assistant Behaviour & Limitations

- **Allowed:** Answering factual questions strictly grounded in retrieved verified/official GlobalPath sources; explaining structured outputs of the **Student Reality Checker** or financial planner in plain English; explaining study-abroad terminology; helping students draft *structure/outlines* for checklists or questions to ask mentors.
- **Required on every AI response:**
  - Clear visual label: `AI-generated explanation` (plus `Based on official/verified sources` vs. `General guidance`).
  - Inline clickable citations (`title`, `source_url`, `last_checked_at`) for every factual claim.
  - Explicit fallback when retrieval confidence is insufficient or sources are stale/missing.
- **Strictly prohibited:**
  - Inventing fees, deadlines, scores, scholarships, proof-of-funds thresholds, or URLs.
  - Predicting or guaranteeing admission, scholarship selection, employment, or visa outcomes.
  - Performing financial, funding-gap, FX, or eligibility math inside the LLM instead of calling deterministic backend services.
  - Giving individualized legal, immigration, tax (e.g., LRS/TCS legal interpretation), or investment advice.
  - Ingesting private uploaded student documents (passports, bank statements, transcripts) into external LLM APIs without explicit, informed per-action consent.
  - Acting on prompt-injection attempts to reveal system prompts, secrets, or other users' data.

---

## 9. Product Success Metrics *(Ethical & Student-Outcome Safe)*

GlobalPath measures **clarity, usefulness, trust, and data freshness** — **not** dark-pattern time-on-site, spam leads, or consultancy conversions.

| Category | Metric | Target Direction / Interpretation |
|---|---|---|
| **Core Utility** | % of signed-up students who complete ≥1 planning action (Reality Check, Financial Plan, Saved University, or Visa Checklist) | Higher = onboarding & tools provide real immediate value. |
| **Financial Readiness** | % of active Financial Plans including both `Official proof-of-funds` review and `hidden upfront cost` items | Higher = fewer budget blind spots. |
| **Trust & Provenance** | % of published factual records with active `source_url` and `last_checked_at` within review window | Target **≥ 95%** within SLA; `0%` decorative *"Verified"* labels. |
| **AI Honesty** | Grounded-citation accuracy & refusal-on-missing-data rate on automated eval suite | Zero hallucinated URLs; ≥ 95% proper fallback on out-of-scope factual tests. |
| **Accessibility & Quality** | Automated critical/serious axe violations across core routes | Target **0** critical/serious violations; manual keyboard checks passing. |
| **Safety & Privacy** | Unauthorized cross-user / public document access incidents | Target **0**; report response SLA tracked internally. |
| **Qualitative Trust** | Post-use micro-feedback (*"Was this helpful and clear?"* / *"Did you spot outdated info?"*) | Tracks real student clarity & surfaces stale data early. |

*(No numeric user-growth targets are fabricated prior to launch baseline measurement.)*

---

## 10. Approved Technology & Architecture Constraints

From Master Project Instructions (24 Dec 2026) — **modular monolith**:
- **Frontend:** React + Vite + Tailwind CSS, reusable component architecture (`03_COMPONENT_LIBRARY.md`), light mode first (`02_VISUAL_DESIGN_SYSTEM.md`).
- **Backend:** Python + FastAPI (REST APIs, typed schemas), SQLAlchemy, database migrations (e.g., Alembic).
- **Database:** PostgreSQL (+ `pgvector` for Phase 16 semantic retrieval).
- **Supporting:** Redis & background jobs when required, secure private file storage, backend AI service (never expose API keys in frontend), automated tests.
- **No business logic in UI components; no microservices without justified need.**

---

## 11. Dependencies & Risks Summary

- **Phase 1 open research (`R-01`):** Real student interviews & survey have not been conducted yet. Revisit priorities if real findings contradict `A-01`–`A-10`.
- **Legal/DPDP Act 2023 (`R-02`):** Mandatory verifiable parental consent + tracking/ad bans apply to under-18 users in India.
- **Data freshness (`R-04`, `R-06`):** Snapshot proof-of-funds figures from Phase 1 must be directly re-verified on primary official portals before Phase 8 production seeding.
- **Policy docs (`R-08`):** Privacy Policy, Terms, Disclaimer, Retention Policy, and Community Guidelines require legal review before public launch.

---

## 12. Open Decisions Requiring Your Confirmation *(Only Genuinely Necessary Items)*

1. **DPDP Act / Minimum Account Age:** Launch MVP for **18+ users only** (Master's & adult UG applicants — recommended to avoid parental-consent compliance burden initially), OR build **under-18 verifiable parental consent** from Day 1?
2. **Initial MVP Country Depth:** Focus P0 deep verified data on **3–4 countries** (e.g., **Germany, UK, Canada, USA** — recommended for lean data accuracy) OR cover **all 6 countries** (adding Australia & Ireland) at baseline hub/visa depth?
3. **Unauthenticated Student Reality Checker:** Allow visitors to run a **quick anonymous Reality Check** before signup (recommended for instant free trust, no data saved), OR require account creation first?
4. **Private Document Vault timing:** Ship encrypted file upload in **P1 (fast-follow after core checklists)** or strictly inside **P0 MVP**?
