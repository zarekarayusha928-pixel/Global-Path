# GlobalPath — Official Data Sources Registry (Initial Research Catalog)

> **Phase:** Phase 1 — Research and Problem Validation  
> **Last checked:** 24 Dec 2026 (URLs retrieved via live web search; **direct manual page audit required before marking `verified` in the Phase 8 database**)  
> **CRITICAL DATA RULE:** Monetary thresholds and policy details noted in Section 6 are **search-retrieved snapshots observed on 24 Dec 2026**. Do **not** hardcode them into production UI or treat them as permanently current. Every production record must link to its primary official URL and store a reviewer-confirmed `last_checked_at` date and applicable intake/year.

---

## 1. Official Government Study-Abroad Portals (Target Countries)

| Country | Portal Name | Official URL | Source Type | Primary Use in GlobalPath | Last Checked |
|---|---|---|---|---|---|
| **USA** | EducationUSA (U.S. Dept. of State) | `https://educationusa.state.gov/` | Official gov network | Official U.S. education overview, application steps, visa guidance | 24 Dec 2026 |
| **USA** | EducationUSA India | `https://www.educationusa.in/` | Official gov-supported advising (India) | India-specific advising centers & official guidance | 24 Dec 2026 |
| **UK** | Study UK (British Council) | `https://www.britishcouncil.org/study-uk` | Official national campaign / gov partner | UK course search context, scholarships, UK study overview | 24 Dec 2026 |
| **Canada** | EduCanada | `https://www.educanada.ca/` | Official government portal | Official Canadian education, costs context, scholarships | 24 Dec 2026 |
| **Germany** | DAAD (German Academic Exchange Service) | `https://www.daad.de/` | Official national academic agency | Official degree program DB, admissions criteria, grants | 24 Dec 2026 |
| **Germany** | DAAD India | `https://www.daad.in/` | Official national agency (India office) | India-specific German study & scholarship guidance | 24 Dec 2026 |
| **Australia** | Study Australia | `https://www.studyaustralia.gov.au/` | Official government portal | Courses, living cost context, student support info | 24 Dec 2026 |
| **Australia** | CRICOS Institutional Register | `https://cricos.education.gov.au/` | Official government register | Verify accredited courses/providers eligible for student visas | 24 Dec 2026 |
| **Ireland** | Education in Ireland | `https://www.educationinireland.com/` | Official government-backed brand | Irish HEIs, programs, entry standards, student info | 24 Dec 2026 |

---

## 2. Official Immigration, Visa & Credential-Verification Sources

| Country | Authority / Portal | Official URL | Source Type | Primary Use in GlobalPath | Last Checked |
|---|---|---|---|---|---|
| **USA** | U.S. Department of State — Student Visa | `https://travel.state.gov/content/travel/en/us-visas/study/student-visa.html` | Official government immigration | F-1 student visa rules, process, official steps | 24 Dec 2026 |
| **USA** | DHS Study in the States | `https://studyinthestates.dhs.gov/` | Official government compliance | SEVIS, I-20, school compliance, work-rule guidance | 24 Dec 2026 |
| **UK** | GOV.UK — Student Visa | `https://www.gov.uk/student-visa` | Official government immigration | UK Student visa eligibility, CAS, fees, maintenance rules | 24 Dec 2026 |
| **Canada** | Canada.ca (IRCC) — Study Permit | `https://www.canada.ca/en/immigration-refugees-citizenship/services/study-canada/study-permit.html` | Official government immigration | Study permit eligibility, proof of financial support, documents | 24 Dec 2026 |
| **Germany** | German Consular Services Portal | `https://digital.diplo.de/` | Official government consular portal | National student visa digital applications | 24 Dec 2026 |
| **Germany** | Make it in Germany — Student Visa | `https://www.make-it-in-germany.com/en/visa-residence/types/studying` | Official government portal | Overview of student visa & residence permit requirements | 24 Dec 2026 |
| **Germany** | German Missions in India *(verify sub-pages)* | `https://india.diplo.de/` | Official embassy / consulate (India) | India-specific checklists, blocked account & VFS steps | 24 Dec 2026 |
| **Germany** | **APS India** (Academic Evaluation Centre) | `https://aps-india.de/` | Official bilateral academic verification | Mandatory Indian credential verification (+ dMAT info) | 24 Dec 2026 |
| **Australia** | Dept. of Home Affairs — Student Visa (Subclass 500) | `https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/student-500` | Official government immigration | Subclass 500 rules, financial capacity, CoE, documents | 24 Dec 2026 |
| **Ireland** | Irish Immigration Service Delivery (ISD) | `https://www.irishimmigration.ie/` | Official government immigration | Study visa rules, finances, conditions | 24 Dec 2026 |
| **Ireland** | AVATS Online Visa Application Facility | `https://www.visas.inis.gov.ie/` | Official government application portal | Mandatory starting online form for non-EEA study visas | 24 Dec 2026 |

> **Verification hygiene catch:** During web research, one search summary displayed a malformed `.id` domain for AVATS. We independently re-verified and recorded only the genuine official `.gov.ie` domain (`visas.inis.gov.ie`). Always validate top-level government domains manually during Phase 8 ingestion.

---

## 3. Official Scholarship Portals (Initial Flagship Set)

| Country / Region | Program / Authority | Official URL | Source Type | Last Checked |
|---|---|---|---|---|
| **UK** | Chevening Scholarships (Global & India) | `https://www.chevening.org/scholarship/india/` | Official gov scholarship (FCDO) | 24 Dec 2026 |
| **UK** | Commonwealth Scholarships (CSC) | `https://cscuk.fcdo.gov.uk/apply/` | Official gov scholarship (FCDO) | 24 Dec 2026 |
| **USA / India** | Fulbright-Nehru Fellowships (USIEF) | `https://www.usief.org.in/Fellowships/Fellowships-for-Indian-Citizens.aspx` | Official binational foundation | 24 Dec 2026 |
| **Germany** | DAAD Scholarships (Global / India) | `https://www.daad.de/` & `https://www.daad.in/` | Official national agency | 24 Dec 2026 |
| **Australia** | Australia Awards (Global / India) | `https://www.australiaawards.com.au/` & `https://australiaawardsindia.org/` | Official gov scholarship | 24 Dec 2026 |
| **European Union** | Erasmus Mundus Catalogue | `https://www.eacea.ec.europa.eu/scholarships/erasmus-mundus-catalogue_en` | Official EU agency | 24 Dec 2026 |
| **European Union** | European Education Area — Erasmus Mundus | `https://education.ec.europa.eu/levels/higher-education/erasmus-mundus` | Official EU portal | 24 Dec 2026 |

---

## 4. Official English-Language & Admission Exam Providers

| Exam | Type | Official URL | Source Type | Notes | Last Checked |
|---|---|---|---|---|---|
| **IELTS** | English proficiency | `https://www.ielts.org/` | Official exam provider | India booking partners: `https://takeielts.britishcouncil.org/` and `https://ielts.idp.com/` | 24 Dec 2026 |
| **TOEFL** | English proficiency | `https://www.ets.org/toefl` | Official exam provider (ETS) | Verify current test format, fees & score-sending rules | 24 Dec 2026 |
| **PTE Academic** | English proficiency | `https://www.pearsonpte.com/` | Official exam provider (Pearson) | Verify country/visa acceptance on official immigration page | 24 Dec 2026 |
| **Duolingo English Test** | English proficiency | `https://englishtest.duolingo.com/` | Official exam provider | University acceptance varies; visa acceptance must be checked separately | 24 Dec 2026 |
| **GRE** | Graduate admission | `https://www.ets.org/gre` | Official exam provider (ETS) | Check per-program required/optional/waived policy | 24 Dec 2026 |
| **GMAT** | Business/management admission | `https://www.mba.com/` | Official exam provider (GMAC) | Check per-program policy & validity | 24 Dec 2026 |
| **SAT** | Undergraduate admission | `https://satsuite.collegeboard.org/` | Official exam provider (College Board) | Primarily relevant for UG applicants | 24 Dec 2026 |

---

## 5. Official University Application Portals

| Country | Portal | Official URL | Scope | Notes | Last Checked |
|---|---|---|---|---|---|
| **UK** | UCAS | `https://www.ucas.com/` | Primarily UG (some PG) | Check individual UK university portals for most PG courses | 24 Dec 2026 |
| **Germany** | `uni-assist` | `https://www.uni-assist.de/` | International applications to participating German universities | Verify per program whether `uni-assist` or direct portal applies | 24 Dec 2026 |
| **USA** | Common App | `https://www.commonapp.org/` | Primarily UG | Most PG programs apply directly on university portals | 24 Dec 2026 |
| **Canada (Ontario)** | OUAC | `https://www.ouac.on.ca/` | Ontario UG & select professional | Other provinces/PG use direct or provincial portals | 24 Dec 2026 |
| **Ireland** | CAO | `https://www.cao.ie/` | Undergraduate | Note: Shared **PAC** platform (`pac.ie`) ceased shared operations; verify current PG portal per university | 24 Dec 2026 |

---

## 6. Official Reference Exchange Rate & India Regulatory Sources

| Area | Source Name | Official URL | Source Type | Purpose | Last Checked |
|---|---|---|---|---|---|
| **FX (`EUR` base)** | European Central Bank (`eurofxref`) | `https://www.ecb.europa.eu/stats/policy_and_exchange_rates/html/index.en.html` | Official central bank | Dated daily reference FX rates | 24 Dec 2026 |
| **FX (`INR` benchmarks)** | Financial Benchmarks India (FBIL) | `https://www.fbil.org.in/` | Official benchmark administrator | Official INR benchmark rates (`USD`, `EUR`, `GBP`, `JPY`) | 24 Dec 2026 |
| **FX (`INR` archive)** | Reserve Bank of India (RBI) | `https://www.rbi.org.in/` | Official central bank | Cross-published reference rate archive & official context | 24 Dec 2026 |
| **FX (`USD` base)** | Federal Reserve H.10 Release | `https://www.federalreserve.gov/releases/h10/` | Official central bank | Daily certified USD bilateral FX rates | 24 Dec 2026 |
| **India Privacy Law** | MeitY — DPDP Act 2023 | `https://www.meity.gov.in/` *(verify direct Act PDF path in Phase 3)* | Official government ministry | Under-18 verifiable parental consent, breach/security obligations, data principal rights | 24 Dec 2026 |

---

## 7. Indicative Proof-of-Funds Snapshot *(Search-Retrieved Only — Must Re-Verify Directly Before Production Use)*

> **WARNING:** Do **not** import these figures directly into the GlobalPath database as `verified`. They are recorded purely to illustrate the **structural rule differences** discovered during Phase 1 research. During Phase 8, an authorized reviewer must open each official government page directly, confirm exact current amounts, region exceptions, and effective dates, and log them with `last_checked_at`.

| Country | Structural Proof-of-Funds Pattern | Snapshot Figure(s) Observed (24 Dec 2026) | Key Documentary Rule Pattern | Status |
|---|---|---|---|---|
| **UK** | Unpaid Year-1 tuition (per CAS) + up to 9 months maintenance | London: `GBP 1,570/month` (max `GBP 14,130`); Outside London: `GBP 1,203/month` (max `GBP 10,827`) | 28-day consecutive holding period rule | `NEEDS REVIEW` (re-verify directly on `gov.uk`) |
| **Canada** | Year-1 tuition + living cost minimum (+ travel) | Outside Quebec (single student): `CAD 23,448/year` | GIC / bank loan / 4–6 months history; Quebec differs | `NEEDS REVIEW` (re-verify directly on `canada.ca`) |
| **Germany** | Blocked account (*Sperrkonto*) or scholarship / formal sponsor letter | `EUR 11,904/year` (`EUR 992/month` max payout) + APS India fee `INR 18,000` | APS certificate mandatory for most Indian applicants | `NEEDS REVIEW` (re-verify directly on `india.diplo.de` & `aps-india.de`) |
| **Australia** | Year-1 tuition + 12-month living cost + travel *(or)* parent/partner annual income alternative | Living: `AUD 29,710` (primary); Income option: `AUD 87,856` (single) / `AUD 102,500` (with family) | Official CoE & CRICOS provider; family add-ons apply | `NEEDS REVIEW` (re-verify directly on `immi.homeaffairs.gov.au`) |
| **Ireland** | Upfront tuition payment + Year-1 living expense baseline | Living: `EUR 10,000/year` (`EUR 833/month` if ≤8 months); upfront tuition `EUR 6,000` min (or full if < `EUR 6,000`) | 6-month continuous stamped bank statements; unexplained lump sums scrutinized | `NEEDS REVIEW` (re-verify directly on `irishimmigration.ie`) |
| **USA** | University-specific I-20 estimated annual cost (tuition + living + insurance + fees) | Varies per university & program (no single national flat figure) | Official I-20 + liquid financial proof / loan sanction | `NEEDS REVIEW` (per-university official cost pages) |

---

## 8. Source Maintenance Policy Input (For Phase 2 SOP)

- **Recommended review cadence (proposed, finalize in Phase 2):**
  - Proof-of-funds & visa checklists: review every **60–90 days** or immediately on government notice.
  - Exam fees & test rules: review every **90 days**.
  - Scholarship deadlines & eligibility: review **each intake cycle** (twice/year minimum).
  - University tuition & entry requirements: review **once per academic year / intake**.
  - Reference FX rates: refresh **daily/weekly** with explicit timestamp; warn if older than **7 days**.
- **Rule:** If a record passes its review window without re-verification, automatically transition display badge to **`Needs review`** with the copy from `07_CONTENT_AND_MICROCOPY.md`: *"This information may have changed. Check the official source before making a decision."*
