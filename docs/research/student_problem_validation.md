# GlobalPath — Student Problem Validation & Personas

> **Phase:** Phase 1 — Research and Problem Validation  
> **Status:** Draft research baseline (hypotheses documented; **primary student interviews and survey not yet conducted**)  
> **Last updated:** 24 Dec 2026  
> **Evidence notice:** No fabricated survey results, invented interview quotes, or unverified market statistics are included in this document. Every behavioral claim is marked as either **Documented Requirement / Official Rule** (with source reference) or **Hypothesis — Needs Validation**.

---

## 1. Review of Existing R&D Notes

Prior to Phase 1, the repository contained **no standalone R&D, user-interview, or survey notes**. Existing baseline material consisted solely of:

- Design documentation pack: `README.md` and `01_PRODUCT_AND_DESIGN_PRINCIPLES.md` through `09_AI_CODING_AGENT_INSTRUCTIONS.md`.
- Tracking infrastructure: `GLOBALPATH_MASTER_PLAN.md` and `GLOBALPATH_PROGRESS.md`.

**Key problem-framing signals carried forward from the baseline docs:**
- Primary audience: students in India exploring international higher education (`01_PRODUCT_AND_DESIGN_PRINCIPLES.md`).
- Core free-access requirement with zero paywalls, zero guarantees, and clear separation of **Official source**, **Estimate**, **Student experience**, and **Needs review** (`README.md`, `07_CONTENT_AND_MICROCOPY.md`).
- Sensitive financial and academic documents must remain private and must never request banking passwords or OTPs (`03_COMPONENT_LIBRARY.md`, `08_DESIGN_QA_CHECKLIST.md`).
- Six core student journeys already drafted at UX level (`05_UX_FLOWS.md`): onboarding → plan, university discovery, scholarship matching, financial planning, mentorship, and application tracking.

---

## 2. Initial Target Countries (Proposed MVP Scope)

Based on the baseline documentation's India-first focus and availability of transparent official English-language government portals, the proposed initial research set covers **6 destination countries**:

1. **United States (USA)** — High complexity across direct university portals, I-20 financial documentation, F-1 visa, and exam variability (GRE/GMAT/SAT/English tests).
2. **United Kingdom (UK)** — Distinct tuition + maintenance rules (London vs. outside London), 28-day bank holding rule, CAS, and UK Student visa.
3. **Canada** — High sensitivity around proof of financial support, GIC/loan documentation, tuition + living cost rules (outside vs. inside Quebec), and IRCC study permit process.
4. **Germany** — Public/low-tuition appeal alongside **APS India** mandatory credential verification (`aps-india.de`), **Blocked Account (*Sperrkonto*)** funding rule, and `uni-assist`/direct portals.
5. **Australia** — Subclass 500 financial capacity rules (living costs + tuition + travel or parental income threshold) and CoE/CRICOS institutional verification.
6. **Ireland** — Upfront tuition transfer rules, 6-month continuous bank statement scrutiny, AVATS online application, and growing popularity for 1-year Master's programs.

> **Decision pending validation:** Whether MVP launches with all 6 countries or starts deeper on **3–4 countries** (e.g., Germany, UK, Canada, USA) to guarantee data accuracy and review capacity. Final cutline belongs in Phase 2 after real-student demand validation.

---

## 3. Core Problem Validation Analysis (5 Research Areas)

### Area 1: Financial Uncertainty & Hidden Costs *(TOP PRIORITY)*

**Priority focus:** Proof-of-funds requirements & financial documentation.

| Problem Dimension | Official / Structural Complexity Observed | Validation Status |
|---|---|---|
| **Proof-of-funds vs. actual living cost confusion** | Official visa minimums are legal floors, not guaranteed real budgets (e.g., Irish immigration states EUR 10,000 minimum baseline for >8-month courses, though Dublin living costs can exceed it; UK sets fixed 9-month maintenance caps). | **Structural fact (source-backed)**; student misunderstanding frequency is **Hypothesis — Needs Validation** |
| **Documentation formatting & holding rules** | Countries enforce strict documentary rules: UK 28-day holding rule; Ireland 6-month continuous stamped bank statements + upfront tuition EFT receipt; Germany blocked account deposit; Canada GIC/loan/4–6-month history; Australia savings or annual income proof. | **Structural fact (official portals)**; exact rejection/error rates among Indian students are **Hypothesis — Needs Validation** |
| **Hidden upfront & ancillary costs** | Beyond tuition: APS India fee (INR 18,000 observed), exam attempt fees, score-sending fees, application/portal fees (`uni-assist`/direct), health insurance/IHS, visa & biometrics fees, blocked-account setup fees, wire transfer/FX markup, LRS/TCS cash-flow timing, return airfare, and initial housing deposits. | **Structural cost categories verified**; student under-budgeting severity is **Hypothesis — Needs Validation** |
| **Unexplained lump-sum deposits & sponsor paperwork** | Visa officers scrutinize sudden large deposits and incomplete sponsor relationship/income proofs (especially for family-funded Indian students). | **Documented on official/consular guidance (e.g., Ireland/Canada)**; prevalence of mistakes is **Hypothesis — Needs Validation** |
| **Multi-currency & FX drift** | Tuition and proof-of-funds are denominated in USD/GBP/CAD/EUR/AUD while families plan and borrow in INR; exchange-rate shifts alter INR funding gaps between shortlisting and visa filing. | **Structural fact**; user demand for dated FX tracking is **Hypothesis — Needs Validation** |

**What GlobalPath must solve here:**
- Strictly separate **Official proof-of-funds rule** (source link, country, intake, last-verified date) from **Personal budget estimate** (editable assumptions).
- Provide transparent line-item checklists of hidden upfront costs in both destination currency and `INR` with dated FX reference rates.
- Provide a **financial document readiness checklist** (without ever asking for bank passwords, OTPs, or online banking logins).

---

### Area 2: Visa Requirements, Delays & Documentation *(TOP PRIORITY)*

**Priority focus:** Visa readiness.

| Problem Dimension | Official / Structural Complexity Observed | Validation Status |
|---|---|---|
| **Country-specific prerequisite bottlenecks** | India-specific sequential gates like Germany's **APS certificate** (often several weeks; longer during peak May–August intakes) or Ireland's **AVATS → printed/signed summary → VFS/embassy** flow catch late applicants off guard. | **Documented on official portals (`aps-india.de`, `inis.gov.ie`)**; frequency of missed intakes is **Hypothesis — Needs Validation** |
| **Outdated advice from peers / blogs** | Proof-of-funds thresholds, dependent rules, and application portals change periodically (e.g., Germany's Consular Services Portal, Ireland's PAC closure for shared postgraduate applications). Students relying on old YouTube/blog posts risk incorrect filings. | **Confirmed structural risk**; how often students encounter stale advice is **Hypothesis — Needs Validation** |
| **Missing / mismatched documentation** | Inconsistent names across passport/marksheets/admission letter, expired passports, missing insurance proofs, unsigned summary forms, or incomplete financial histories delay or jeopardize visa filings. | **Hypothesis — Needs Validation** (grounded in official checklist strictness) |
| **Anxiety & commission-driven misinformation** | Unscrupulous agents sometimes imply *"100% visa success"* or hide refusal risks. | **Hypothesis — Needs Validation** |

**What GlobalPath must solve here:**
- Country-specific step-by-step **visa readiness checklists** ordered by lead time (prerequisite → financial proof → portal submission → biometrics → decision).
- Mandatory **last-verified dates**, direct links to official government immigration portals, stale-data warnings, and explicit **no visa prediction / no guarantee** disclaimers.

---

### Area 3: Application Forms, SOPs, LORs & Missed Deadlines *(TOP PRIORITY)*

**Priority focus:** Application document errors & university-specific deadlines.

| Problem Dimension | Official / Structural Complexity Observed | Validation Status |
|---|---|---|
| **Fragmented portals & deadlines** | Applications span centralized portals (UCAS, Common App, OUAC, CAO, `uni-assist`) and direct university portals — plus rolling vs. priority vs. scholarship deadlines that differ from general admission deadlines. | **Structural fact**; how students currently track deadlines (spreadsheets vs. Notion vs. WhatsApp) is **Hypothesis — Needs Validation** |
| **Application document errors** | Errors in transcript formatting/conversion, missing syllabi/credit descriptions, wrong SOP university name, missing referee institutional emails, wrong file format/size, or missing prerequisite docs (e.g., APS). | **Hypothesis — Needs Validation** |
| **SOP & LOR coordination bottlenecks** | Students often underestimate how long professors/managers take to submit LORs or struggle to tailor generic SOPs to specific program curricula without copying templates. | **Hypothesis — Needs Validation** |
| **Confusion over user-entered vs. submitted status** | Managing 5–12 applications across portals creates confusion about which documents were uploaded, which referees submitted, and what fee payments cleared. | **Hypothesis — Needs Validation** |

**What GlobalPath must solve here:**
- Per-university, per-intake **application workspace** with customizable checklists, SOP/LOR progress trackers, deadline timeline, and **private encrypted document vault**.
- Explicit distinction between **User-entered status** and confirmed official university submission.

---

### Area 4: English-Language & Admission Examination Requirements

| Problem Dimension | Official / Structural Complexity Observed | Validation Status |
|---|---|---|
| **Test acceptance & section-score variation** | Universities and immigration authorities differ in accepting IELTS, TOEFL, PTE Academic, or Duolingo English Test — and often enforce minimum *per-band/section* scores in addition to overall scores. | **Structural fact (exam/university policies)**; frequency of retakes due to missed sub-scores is **Hypothesis — Needs Validation** |
| **Conditional / optional standardized tests** | GRE/GMAT/SAT requirements vary by university, program, and intake (required vs. optional vs. waived vs. strongly recommended), and specialized tests (e.g., dMAT for certain German APS Master's tracks) add extra hurdles. | **Structural fact (`aps-india.de`, ETS/GMAC/College Board)** |
| **Score validity & retake timelines** | Planning exam dates too late leaves insufficient buffer for score reporting, retakes, or prerequisite filings (e.g., APS). | **Hypothesis — Needs Validation** |
| **Fee & scheduling transparency** | Exam fees, rescheduling fees, and extra score-report charges fluctuate by region and currency. | **Structural fact**; demand for sourced fee reminders is **Hypothesis — Needs Validation** |

**What GlobalPath must solve here:**
- Clean exam directory with official links, format/structure/scoring overview, and university-specific score requirements **only where verified with source URL and intake**.
- Unverified/outdated fees always default to *"Check official website"*.

---

### Area 5: Choosing Universities — Academic Fit, Affordability & Future Opportunities

| Problem Dimension | Official / Structural Complexity Observed | Validation Status |
|---|---|---|
| **Commission-bias distrust** | Many commercial "free" study-abroad agencies in India earn commissions from partner universities (`competitor_analysis.md`), raising concern that shortlists favor partner commissions over academic fit or affordability. | **Observed industry model**; strength of Indian student distrust/switching intent is **Hypothesis — Needs Validation** |
| **Opaque total cost of attendance** | Students compare sticker tuition without factoring program duration (e.g., 1-year UK/Ireland vs. 2-year USA/Canada), city living costs, mandatory insurance, or realistic scholarship odds. | **Hypothesis — Needs Validation** |
| **Mismatch between profile & entry criteria** | Indian students struggle to interpret GPA/percentage conversions, backlog limits, 3-year vs. 4-year bachelor's degree eligibility (e.g., US/Canada), or subject-credit prerequisites (e.g., German ECTS equivalents). | **Hypothesis — Needs Validation** |
| **Unrealistic expectations around part-time work & post-study jobs** | Students sometimes assume part-time work will fully cover tuition/living costs or guarantee post-study sponsorship/PR without checking legal work-hour caps or realistic job markets. | **Hypothesis — Needs Validation** |

**What GlobalPath must solve here:**
- Unbiased, free discovery with **explainable fit & gap criteria** (never hidden commission rankings).
- Side-by-side comparison including tuition + living cost estimates + duration + official source links.
- **Student Reality Checker** (deterministic academic + financial + timeline feasibility checks explained clearly by AI — zero guarantees).

---

## 4. Assumptions Register (Must Be Validated with Real Students)

| ID | Assumption / Hypothesis | Priority | How to Validate |
|---|---|---|---|
| A-01 | Indian students experience highest anxiety around **proof-of-funds, hidden costs, and visa documentation** (ahead of university ranking search). | Critical | Survey Q11–Q18 + Interviews Part B/C |
| A-02 | Students actively distrust commission-based consultancies' shortlists and will adopt a **neutral, source-cited free self-service platform**. | Critical | Survey Q20–Q22 + Interviews Part F |
| A-03 | A **free "Reality Checker"** (checking budget gap + proof-of-funds + timeline + documented eligibility gaps) provides higher immediate trust and activation than a generic AI chatbot. | High | Survey Q23 + Concept test in interviews |
| A-04 | Students are willing to enter **approximate budget ranges, exam status, and GPA** privately if they see clear privacy controls and *no* bank credentials are requested. | High | Survey Q24–Q25 + Interviews Part D |
| A-05 | Most students currently juggle **3+ disconnected tools** (Excel/Sheets, WhatsApp/Telegram, Reddit, YouTube, counselor PDFs) and lose track of deadlines/doc versions. | High | Survey Q8–Q10 + Interviews Part A |
| A-06 | Students will **create an account and upload private documents** to a new platform's Document Vault (vs. keeping files solely on Google Drive). | High | Survey Q25 + Interviews Part D |
| A-07 | Connecting with **verified Indian/international student mentors** (clearly labeled as personal experience) meaningfully increases trust and return usage. | Medium | Survey Q26 + Interviews Part F |
| A-08 | **Postgraduate Master's applicants (age 21–26)** form the strongest initial MVP wedge compared to high-school UG applicants (who also trigger India DPDP Act parental-consent rules under age 18). | Critical | Survey Q1–Q4 + Phase 2 scope decision |
| A-09 | Focusing MVP deeply on **3–4 countries** with verified official sources beats shallow coverage across 10+ countries. | High | Survey Q5 + Data-maintenance capacity check |
| A-10 | Students prefer **explicit "I couldn't confirm this" fallback + official link** over confident AI guesses. | High | Interview concept test + Phase 16 evals |

---

## 5. Student & Ecosystem Personas *(Provisional — Pending Validation)*

> **Note:** These personas are structured hypotheses aligned with `01_PRODUCT_AND_DESIGN_PRINCIPLES.md`. Refine them after completing 15–25 real interviews.

### Persona 1: Aarav — Prospective Explorer *(Prospective Student)*
- **Profile (hypothesized):** Final-year B.Tech / B.Com / B.Sc student in a Tier-1 or Tier-2 Indian city, age 20–22, early exploration (9–18 months before intake).
- **Goals:** Pick 1–2 realistic countries, understand true total cost in INR (not just tuition), know which exams to take first.
- **Core pains:** Overwhelmed by conflicting blogs/YouTube videos; unsure if budget of INR X is realistic; wary of consultancy spam calls.
- **Key GlobalPath value:** Free discovery, realistic INR total-cost planner, exam guide, Student Reality Checker.

### Persona 2: Priya — Multi-Portal Applicant *(Applicant)*
- **Profile (hypothesized):** Graduate with 0–3 years work experience, applying to 5–10 Master's programs across 1–2 countries, intake 4–9 months away.
- **Goals:** Avoid missing university/scholarship/APS deadlines, keep SOP/LOR/transcript versions error-free, confirm exact English sub-score requirements.
- **Core pains:** Managing spreadsheets across portals, waiting on professor LORs, confusing eligibility text (3-yr vs. 4-yr degree, ECTS, backlogs).
- **Key GlobalPath value:** Application manager, deadline timeline, scholarship potential-match explainer, private document vault.

### Persona 3: Rohan — Admitted & Preparing Visa *(Admitted Student)*
- **Profile (hypothesized):** Holds 1–3 offers, comparing affordability/scholarships, preparing education loan + proof-of-funds + visa packet (1–4 months before travel).
- **Goals:** Satisfy every official financial documentation rule (e.g., 28-day rule, blocked account, GIC, 6-month bank statements) with zero avoidable errors or delays.
- **Core pains:** High stress around family savings/loan sanction letters, sudden deposit scrutiny, fear of visa refusal, FX swings.
- **Key GlobalPath value:** Offer comparison, proof-of-funds vs. budget separation, country visa readiness checklist with official links & dates.

### Persona 4: Ananya — Current Student Abroad *(Peer Mentor)*
- **Profile (hypothesized):** Indian student currently enrolled in a university abroad willing to answer realistic questions about city costs, coursework, housing, and adaptation.
- **Goals:** Give back honestly without being flooded by spam, repetitive DMs, or expectations of legal/visa advice.
- **Core pains:** Privacy boundaries, unsolicited document-review requests, people treating personal experience as official immigration rules.
- **Key GlobalPath value:** Opt-in mentorship requests, verified-mentor badge backed by real review, report/block controls, clear *Student experience* boundary.

### Persona 5: GlobalPath Reviewer / Admin *(Internal Operator)*
- **Profile:** Small volunteer/core editorial team maintaining official source URLs, verifying review dates, verifying mentors, and moderating reports.
- **Goals:** Keep data honest and current without manually chasing hundreds of universities every week.
- **Key GlobalPath value:** Source registry, stale-data review queue, audit logs, and minimal-scope MVP coverage.

---

## 6. Risks, Unknowns & Research Gaps

| ID | Risk / Unknown / Gap | Severity | Mitigation / Next Step |
|---|---|---|---|
| R-01 | **Zero primary user data yet** — no real interviews or surveys have been run. | Critical | Execute `student_interview_questions.md` (15–25 interviews) and `student_survey.md` (100+ target responses if reachable) before locking final MVP assumptions. |
| R-02 | **India DPDP Act 2023 (minors under 18)** — Under-18 UG applicants legally require verifiable parental consent, ban behavioral tracking/targeted ads, and require strong security safeguards (penalties up to INR 200–250 Cr noted in official/legal summaries). | High | Strongly consider scoping MVP to **18+ / postgraduate & adult UG applicants** (or gating account creation with age attestation + parental consent workflow before allowing under-18 accounts). Confirm with legal counsel before launch. |
| R-03 | **Unauthorized immigration/financial advice liability** — Guidance crossing into individualized visa predictions, tax/LRS/TCS advice, or loan recommendations carries regulatory/harm risk. | High | Maintain explicit informational-only disclaimers, link directly to official authorities, prohibit visa-chance percentages, and keep Reality Checker strictly rule-based & transparent. |
| R-04 | **Data-maintenance burden** — Fees, proof-of-funds thresholds, deadlines, and visa checklists change frequently across countries and universities. | High | Limit MVP depth to high-priority countries & curated programs with clear `last_checked_at`, automated stale-data flags, and direct links to official pages. |
| R-05 | **Cold-start trust for Document Vault & Community** — Students may hesitate to upload sensitive transcripts/bank PDFs or ask mentors questions on a brand-new platform. | Medium | Make Discovery, Reality Checker, Financial Planner, and Checklists valuable **without** requiring document uploads; emphasize clear encryption/privacy/deletion controls. |
| R-06 | **Exact live proof-of-funds & fee figures drift** — Figures retrieved via web search on 24 Dec 2026 may change by the next intake or differ by region/category (e.g., Quebec vs. rest of Canada, country-specific US/Australia exceptions). | High | Treat all figures in `official_data_sources.md` as **search-retrieved snapshots requiring direct official-page verification during Phase 8 ingestion**. |
| R-07 | **Sustaining free-forever operations** — Hosting, PostgreSQL, private object storage, email, and LLM API costs scale with users while core features remain free. | Medium | Keep architecture modular-monolith and lean; rate-limit AI queries; use deterministic logic first before calling LLMs; document sustainable non-biased future funding policy outside core paywalls. |
| R-08 | **Missing legal/policy docs** — Privacy Policy, Terms of Use, Data Retention Schedule, and Community Guidelines do not exist yet. | Medium | Draft in Phase 2/Phase 6; obtain legal review prior to public launch handling real PII/documents. |

---

## 7. Summary: Validated Baseline vs. Pending Real-Student Feedback

### Established from Official Sources & Documentation (Baseline Facts)
- Official financial proof rules, holding periods, and prerequisite processes genuinely differ sharply across the 6 target countries (e.g., UK 28-day rule, Germany APS India + blocked account, Ireland 6-month history + upfront tuition transfer + AVATS, Australia Subclass 500 financial capacity/income alternative, Canada living cost + tuition + GIC/history).
- Commercial "free" study-abroad counseling in India commonly relies on university partner commissions, creating a documented transparency gap for an unbiased, free, source-cited planning platform.
- Official primary portals exist and are publicly linkable across all 6 target countries, major scholarships, exam boards, application portals, and central-bank FX sources.
- India's DPDP Act 2023 establishes a strict under-18 child-data regime that directly impacts whether GlobalPath MVP should target under-18 school students.

### Decisions Still Requiring Real Student Feedback
1. Exact ranking of top 3 pain points (financial proofs vs. visa readiness vs. deadlines vs. university shortlisting).
2. Final MVP country shortlist (3–4 deep vs. 6 broad).
3. Primary target segment (Master's/18+ only vs. UG including <18).
4. Willingness to store private documents inside GlobalPath vs. external cloud links.
5. Desired Reality Checker output format (checklist + gap summary vs. scenario sliders vs. PDF export).
6. Preference for peer mentorship format (structured async Q&A vs. 1:1 chat requests vs. public discussions).
