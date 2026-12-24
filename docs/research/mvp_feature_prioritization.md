# GlobalPath — MVP Feature Prioritization & Student Reality Checker Spec

> **Phase:** Phase 1 — Research and Problem Validation  
> **Status:** Proposed prioritization pending real student feedback (interviews + survey) and Phase 2 PRD sign-off  
> **Last updated:** 24 Dec 2026  
> **Principle:** Prioritize features that reduce **financial shocks, visa-readiness errors, and missed deadlines** first, while protecting data honesty and keeping the core platform free.

---

## 1. Prioritization Framework

Features are scored qualitatively across four criteria aligned with GlobalPath's core principles:

1. **Pain severity (Problem areas 1–5):** Highest weight on *proof-of-funds, financial docs, visa readiness, document errors, and university deadlines*.
2. **Trust & differentiation:** Does this clearly outperform commission consultancies and generic AI chatbots?
3. **Data-maintenance feasibility:** Can a lean team keep the underlying data genuinely accurate with official links?
4. **Risk & safety:** DPDP Act 2023 compliance (18+ vs. under-18), privacy sensitivity, and legal disclaimer boundaries.

Tiers:
- **P0 — Core MVP** (Required for a genuinely useful, trustworthy launch)
- **P1 — Fast-Follow MVP / V1.0** (High value, ship right after P0 foundation)
- **P2 — V1.1 / Post-Launch Expansion** (Valuable, higher maintenance or cold-start dependency)

---

## 2. Feature Prioritization Matrix

| Feature Area | Priority | Target Pain Area(s) | Rationale | Key Dependency / Risk |
|---|---|---|---|---|
| **1. Data Source Registry & Provenance Layer (Admin Foundation)** | **P0** | Trust across all 5 areas | Non-negotiable backbone. Every fee, score, proof-of-funds rule, scholarship, and visa checklist must carry `source_url`, `source_type`, `country`, `intake`, and `last_checked_at`. | Must ship *before* content modules so zero fake/unsourced data enters the app. |
| **2. Design System + Public Site (Free Promise & Clear Positioning)** | **P0** | Trust, onboarding | Establishes calm navy/teal accessible UI, explains free/zero-commission mission, and lets students browse without forced signup. | Contrast audit (`DOC-007`). |
| **3. Auth, RBAC & Skippable Student Profile (with Privacy Controls)** | **P0** | Personalization & privacy | Required for saved items, checklists, financial plans, and private documents. Default private; age-gate/consent design for DPDP Act 2023. | Verify 18+ scope vs. parental consent workflow in Phase 2. |
| **4. Financial & Proof-of-Funds Planner** | **P0** | **#1 Financial uncertainty & proof-of-funds** | Highest-differentiation India-specific need. Deterministic `INR` ↔ destination currency math, dated FX rates, hidden upfront costs checklist, strict **Official proof-of-funds** vs. **Personal estimate** split. | Zero banking passwords/OTPs; decimal-safe calculation tests. |
| **5. Country Visa Readiness Checklists (curated 3–4 countries first)** | **P0** | **#2 Visa readiness & documentation** | Directly prevents avoidable mistakes (e.g., APS India timing, 28-day rule, 6-month bank history, AVATS summary). Official links + last-checked dates + no-guarantee disclaimer. | Keep country count narrow & accurate at launch. |
| **6. GlobalPath Student Reality Checker** *(see Section 3)* | **P0** | **#1, #2, #4, #5 Holistic feasibility** | Differentiating wedge answering *"Is my plan realistically feasible right now?"* using deterministic rules + plain-language explanation. | Must avoid fake admission/visa percentages! |
| **7. University & Course Discovery (Search, Filter, Save, Compare)** | **P0** | **#5 Academic fit & affordability** | Entry point for prospective students; start **deep & sourced** on priority countries/programs rather than shallow & stale. | Data maintenance load (`R-04`). |
| **8. Application Manager & Deadline Tracker** | **P0** | **#3 Deadlines, SOP/LOR, doc errors** | Solves multi-portal spreadsheet chaos with per-university checklists, SOP/LOR tracking, and deadline timeline. Clearly marks *User-entered status*. | Keep checklists editable; no fake submission integration. |
| **9. Private Document Vault (Encrypted / Non-Public Storage)** | **P1** | **#3 Document errors & privacy** | Very valuable alongside Application Manager — *but* validate student trust comfort (`A-06`) before over-investing. Build only with hardened private bucket + signed URLs + delete-anytime. | Highest security sensitivity; never expose publicly. |
| **10. Scholarship Finder & Potential Match Explainer** | **P1** | **#1 Cost gap & #5 Affordability** | High appeal; explainable `appears_to_fit` / `needs_confirmation` / `missing_profile_fields` logic. Launch with verified flagship scholarships first. | Cycle-based deadline maintenance. |
| **11. Exam Guide & Verified Score Requirements** | **P1** | **#4 English & admission exams** | Essential reference linking official exam boards and university section-score cutoffs where verified. Suppress unsourced fees/dates. | Low technical risk; high editorial clarity. |
| **12. Source-Grounded AI Assistant (RAG + Citations)** | **P1** | Cross-cutting Q&A | Pairs well with Reality Checker once verified source corpus (`P0`) exists. Strict `"I couldn't confirm this"` fallback; deterministic math stays outside LLM. | Depends on clean curated corpus (`Phase 8–14`). LLM cost rate-limiting. |
| **13. Student Community & Verified Peer Mentorship** | **P2** | Trust & lived experience | High value, but suffers cold-start risk (needs real verified mentors + moderation ops). Launch after core planning tools are reliable. | Moderation overhead, privacy defaults, report/block flows. |
| **14. Full Admin Portal (Moderation, Mentor Verification, Audit UI)** | **P1/P2** | Governance & safety | Core source/review queue & audit log ship in **P0** (Phase 8); full mentor verification & community moderation UI ship alongside **P2** community. | Strict RBAC enforcement throughout. |

> **Scope note:** All 18 phases in `GLOBALPATH_MASTER_PLAN.md` remain part of the complete product roadmap. This matrix recommends **sequencing and launch-depth focus** — to be finalized with the user in **Phase 2 — PRD & MVP Scope**.

---

## 3. Proposed Feature Specification: GlobalPath Student Reality Checker

### 3.1 What It Is (and Is NOT)

**What it IS:**  
A **free, deterministic, rule-based feasibility diagnostic** (with an optional AI plain-language explanation layer) that checks a student's *stated plan* against **documented official minimums, cost categories, exam rules, and lead times**—highlighting concrete gaps, unknowns, and next actions before the student spends money on applications or loans.

**What it is NOT:**
- **NOT** an admission-chance predictor (no *"72% chance of Harvard"*).
- **NOT** a visa-approval predictor (no *"guaranteed F-1/UK visa"*).
- **NOT** financial, tax, loan, or immigration legal advice.
- **NOT** powered by LLM guesswork — **every numeric calculation and threshold comparison runs in deterministic backend Python code**; AI only helps summarize the structured results in calm, plain English with linked citations.

### 3.2 User Inputs (All Optional / Editable, No Sensitive Credentials)

| Input Group | Fields | Privacy Note |
|---|---|---|
| **Goal** | Target country(ies), degree level, intended intake month/year, optional shortlisted university/course | Standard profile fields; private by default |
| **Finances** | Approximate available funding (savings + planned loan/scholarship) with currency (`INR` or destination), willing to include hidden upfront costs? | **Never** asks for bank account numbers, passwords, or OTPs |
| **Academics** | Degree duration (`3-year` / `4-year` / `other`), GPA/percentage band, backlog count (optional), relevant subject background (optional) | Private by default |
| **Exams** | English exam taken/planned + overall & section scores (optional), GRE/GMAT/SAT status (optional) | Private by default |
| **Readiness Status** | Passport validity (>6 months past intake?), APS India started? (if Germany), bank-statement aging started?, SOP/LOR readiness | Self-reported checkboxes |

### 3.3 Deterministic Check Dimensions (5 Pillars)

Each pillar evaluates independently and returns one honest status label:
- **`Looks aligned (based on entered info)`** — No gap detected against currently sourced minimums.
- **`Gap detected / tight`** — Concrete shortfall or deadline risk identified against stated assumptions.
- **`Needs official confirmation`** — Rule varies by university/program or source record is marked `Needs review`.
- **`Missing input`** — Student hasn't provided enough info to check this pillar.

| Pillar | Deterministic Rule Checks | Example Honest Output |
|---|---|---|
| **1. Financial & Proof-of-Funds Feasibility** | Compares `available_funding_in_target_currency` (using dated FX rate) against `official_proof_of_funds_floor + Year-1 tuition (if sourced)` AND separately against `estimated_total_budget_with_hidden_costs`. | *"Estimated gap of `EUR X` vs. official blocked-account minimum + estimated upfront fees (using FX rate checked `DD Mon YYYY`). Note: official minimum is a legal floor, not a full living budget."* |
| **2. Timeline & Prerequisite Lead-Time** | Checks months remaining until target intake against known sequential bottlenecks (e.g., Germany APS India processing window, UK 28-day bank holding period, Ireland 6-month statement history, typical exam booking/retake buffer, scholarship/university deadline). | *"Target intake is 3 months away. Your bank statement history window / APS prerequisite may be tight — check official current timelines before booking non-refundable fees."* |
| **3. Academic Entry Fit (High-Level)** | Flags well-known structural mismatches **only when backed by sourced rules**: e.g., 3-year bachelor's degree compatibility, missing required subject credits/ECTS check, missing verified course entry data. | *"Some programs require a 4-year bachelor's equivalent — confirm recognition directly on the university's official admissions page."* |
| **4. Exam Readiness** | Compares entered exam status/section scores against **verified** program requirements (when selected) or general exam-planning status; flags missing sub-scores or unconfirmed test acceptance (e.g., Duolingo visa acceptance vs. university acceptance). | *"Your overall score meets the listed total, but one section score is below the listed minimum (source checked `DD Mon YYYY`)."* |
| **5. Documentation & Visa Readiness** | Checks readiness checklist completeness: passport validity buffer, credential verification (e.g., APS), funding proof type readiness, health insurance awareness, SOP/LOR status. | *"2 of 6 high-priority readiness items not started. View official checklist links."* |

### 3.4 Output Layout & Trust Guardrails

1. **Plain-language Summary Banner:** *"Diagnostic snapshot based on your inputs — NOT an admission, scholarship, or visa prediction."*
2. **5 Pillar Status Cards:** Each showing Status label (text + icon, never color alone), **What we checked**, **What needs attention**, **Official source link + last-checked date**, and **Next concrete action** (e.g., *"Open Financial Planner"*, *"Open Visa Checklist"*).
3. **Optional "Explain these results" AI button:** Calls backend AI service strictly grounded in the JSON output of the deterministic engine + linked citations. Never overrides a deterministic status.
4. **Actionable Checklist Export / Add-to-Plan:** One-click adds flagged gaps as editable tasks in the student's Application / Readiness Checklist.

### 3.5 Where It Fits in the 18-Phase Roadmap

- **Phase 2:** Confirm exact MVP pillar rules & non-guarantee copy in PRD.
- **Phase 3:** Design deterministic rule schema & API contract (`POST /api/v1/reality-check`).
- **Phase 12:** Build financial/FX/proof-of-funds pillar calculation engine (tested in Python).
- **Phase 13–14:** Connect timeline & visa-readiness checklist pillars.
- **Phase 16:** Connect optional AI plain-language explainer layer + RAG citations (never modifying deterministic math).

---

## 4. Recommended MVP Country Strategy (Pending Real Student Validation)

- **Option A — Deep 3–4 Countries First (Recommended for lean editorial capacity):** Launch with verified official baseline data for **Germany, UK, Canada, and USA** (or swap in **Ireland** / **Australia** based on survey Q5). Easier to keep proof-of-funds, APS/28-day/GIC rules, and visa checklists genuinely fresh.
- **Option B — Broad 6 Countries at Shallow Depth:** Covers all 6 countries with official hub links, high-level visa checklists, and FX/budget planner — adding university-level detail progressively.

*Hold final selection for Phase 2 after running `student_survey.md` Q5 and assessing reviewer capacity.*

---

## 5. Open Decisions Requiring Real Student Feedback Before Phase 2 Lock

1. **Top MVP wedge:** Should landing/onboarding lead with **Financial & Proof-of-Funds Planner**, **Student Reality Checker**, or **University Finder**?
2. **Target age/degree focus:** Confirm whether MVP focuses on **18+ / postgraduate applicants** first to reduce DPDP Act 2023 minor-consent complexity while maximizing pain intensity.
3. **Country shortlist:** Which 3–4 destination countries matter most to initial target users?
4. **Document Vault priority:** Build full encrypted file upload in V1.0 or launch checklists first if students prefer Google Drive?
5. **Mentorship timing:** Is async verified-mentor Q&A essential at launch or appropriate for P2 post-MVP?
6. **Reality Checker detail:** Do students prefer a quick 2-minute unauthenticated preview check (before signup) vs. authenticated full check?
