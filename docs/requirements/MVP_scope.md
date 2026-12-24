# GlobalPath — MVP Scope vs. Future Scope

> **Phase:** Phase 2 — Product Requirements Document  
> **Status:** Proposed scope cutline pending user sign-off on Open Decisions (Section 5)  
> **Last updated:** 24 Dec 2026  
> **Guiding principle:** Launch a **smaller, rock-solid, deeply accurate, 100% free** product that genuinely prevents financial, visa, and deadline mistakes — rather than a sprawling catalog full of stale or unverified records.

---

## 1. Scope Tiers

- **P0 — Core MVP Launch:** Minimum cohesive product that delivers trustworthy value across India's highest-priority study-abroad pain points (`P1` Financial/Proof-of-Funds, `P2` Visa Readiness, `P3` Application Deadlines, `P5` Fit & Reality Check).
- **P1 — V1.0 Fast-Follow:** High-value companion modules built directly on top of the P0 core (Document Vault, Scholarships, Exams, AI Assistant, Reality Checker AI explainer & history).
- **P2 — Post-MVP Expansion:** Community/social and advanced governance features with cold-start or moderation overhead.
- **Out of Scope (Prohibited / Deferred Indefinitely):** Features that conflict with GlobalPath's core principles or require major unauthorized third-party integrations.

---

## 2. Feature Comparison Matrix (MVP vs. Future)

| Module / Capability | P0 (Core MVP) | P1 (V1.0 Fast-Follow) | P2 (Post-MVP) | Out of Scope |
|---|---|---|---|---|
| **Public Website** | Home (9 sections), How It Works, draft Policies/Disclaimers, public browsing previews | SEO prerendering/enhancements, FAQ expansion from real student questions | Multilingual public site (regional/international) | Paid landing pages with fake countdowns, testimonials, or stats |
| **Auth, Profile & Privacy** | Signup, email verify, sign-in/out, reset, age gate, skippable onboarding, private-by-default profile, account deletion | Email deadline/stale-data notification digests, data export download | OAuth/SSO options, optional 2FA, parental-consent portal (if <18 enabled) | Mandatory long onboarding wall; selling contact leads |
| **Student Dashboard** | Progress summary, next actions, saved universities, deadlines, Reality Check snapshot, stale-source alerts | Saved scholarships, exam status widget, saved financial scenarios | Recent mentor conversations widget | Dark-pattern streak counters / fake urgency |
| **Provenance & Admin Base** | `DataSource` registry, 5 reliability labels, manual CRUD, review queue, stale-date auto-flagging, immutable audit log | CSV/JSON validated batch importer, Data Health dashboard, role management UI | Scheduled broken-link / page-change detector (assists human reviewers — never auto-publishes) | Auto-scraping & publishing unverified facts as `Official source` |
| **University & Course Discovery** | Search, filters, URL state, reset, detail pages with provenance, Save, Side-by-side Compare (curated deep dataset) | Expanded catalog & subject filters, related scholarship cross-links | Additional countries & specialized tracks (PhD/vocational/diploma) | Commission-boosted rankings or sponsored top slots disguised as organic |
| **Financial & Proof-of-Funds Planner** | Official proof-of-funds vs. personal estimate split, hidden upfront costs, decimal-safe `INR`/FX math, dated FX source, doc checklist, save/edit/delete | Scholarship scenario import directly from Scholarship Finder, accessible CSV/PDF print summary | Live bank/education-loan comparison *(only if transparent & unbiased — never predatory)* | Requesting bank passwords/OTPs/logins; claiming guaranteed loan approval |
| **Student Reality Checker** | Deterministic 5-pillar engine (`POST /api/v1/reality-check`), status labels (no %), citations, add-gap-to-checklist | Historical check snapshots, optional AI plain-English explanation | Side-by-side multi-country Reality Check matrix | Admission or visa approval percentage/prediction scores |
| **Application Manager** | Per-university/intake apps, editable checklists, SOP/LOR trackers, deadline timeline, `User-entered status`, archive/delete | Smart reminder scheduling (email/in-app via Redis jobs when needed) | Authorized external portal integrations *(only if officially licensed)* | Auto-submitting applications without authorized integration |
| **Private Document Vault** | *(Decision #4: default P1 unless user pulls into P0)* | Encrypted private storage, MIME/size check, short-lived signed URLs, tag-to-application, delete-anytime | Document version history, checklist auto-link reminders | Public URLs for student files; AI reading bank PDFs without explicit consent |
| **Scholarship Finder** | Link out to official flagship scholarship pages from Country/University docs | Full Finder, deterministic Potential Matching Engine (`appears_to_fit` / `needs_confirmation` / `missing_profile_fields`), save & tasks | Expanded regional/state/private Indian trusts (strictly verified) | *"Guaranteed scholarship"* badges |
| **Exam Guide** | Reference links to official exam boards from Course/Profile pages | Full Exam Directory & Detail pages, verified section-score cutoffs, visa vs. university test warning, unsourced fee suppression | Prep study-timeline planner (free/neutral resources) | Commercial test-prep upsells or paid mock-test paywalls |
| **AI Assistant (RAG)** | Not required for P0 launch (deterministic Reality Checker ships first!) | `PostgreSQL` + `pgvector` RAG over approved corpus, inline citations, `"couldn't confirm"` fallback, report inaccuracy, rate limits | Multi-turn context improvements, eval-driven retrieval tuning | Uncited LLM answers for fees/visas; individualized legal/immigration/tax advice |
| **Student Community & Mentorship** | Clear informational preview / waitlist (no fake empty-room chats) | Mentor application + private verification proof schema (internal prep) | Mentor Directory, opt-in requests, participant-only chat, discussions (`Student experience`), full report/block/moderation UI | Unmoderated public forums; exposing private student profiles by default |
| **Visual Theme & Platform** | Light mode (`02_VISUAL_DESIGN_SYSTEM.md`), WCAG 2.2 AA, 5 responsive breakpoints, React/Vite/Tailwind + FastAPI/PostgreSQL | Polished print/PDF checklists, Redis rate limiting/jobs if load justifies | Dark mode (semantic tokens only after light mode verified), PWA offline checklists, native wrapper | Microservices split without proven scale need; paid subscription gates |

---

## 3. Data Depth Strategy for MVP Launch

**Recommended strategy:** **Deep & Accurate on 3–4 Countries** rather than shallow across 10+.

Suggested initial P0 countries (pending user confirmation + Phase 1 survey validation):
1. **Germany** — Public/low-tuition appeal + uniquely painful India requirements (**APS India** + blocked account + `uni-assist`).
2. **United Kingdom** — Clear `gov.uk` source quality + strict 28-day rule + London vs. outside-London split.
3. **Canada** — High Indian student interest + critical proof-of-financial-support / GIC / tuition separation.
4. **United States** — Major destination + high hidden-cost / I-20 / portal fragmentation complexity.

*(Candidate fast-follow expansion immediately in P1: **Ireland** and **Australia**, both already cataloged in `docs/research/official_data_sources.md`.)*

---

## 4. Target Roadmap Alignment

| Scope Tier | Aligned `GLOBALPATH_MASTER_PLAN.md` Phases |
|---|---|
| **Foundations** | Phase 1 (Research), Phase 2 (PRD), Phase 3 (Architecture & Schema), Phase 4 (Repo & CI), Phase 5 (Design System) |
| **P0 — Core MVP** | Phase 6 (Public Site), Phase 7 (Auth/Profile/Dashboard), Phase 8 (Data Source Registry & Admin Base), Phase 9 (Universities), Phase 12 (Financial Planner + Reality Checker core engine), Phase 13 (Application Manager — Vault optionally P1), Phase 14 (Visa Readiness) |
| **P1 — V1.0 Fast-Follow** | Phase 10 (Scholarships), Phase 11 (Exams), Phase 13 Document Vault *(if deferred from P0)*, Phase 16 (RAG AI Assistant + Reality Checker AI Explainer) |
| **P2 — Post-MVP** | Phase 15 (Community & Peer Mentorship), Phase 17 (Full Admin Moderation & Mentor Verification UI) |
| **Launch Gate** | Phase 18 (End-to-End QA, WCAG 2.2 AA, Security Hardening, Backup/Restore Drill & Production Launch) |

---

## 5. Key Decisions Needed from You Before Locking Phase 3

1. **Age / DPDP Act 2023 gate:** Launch MVP as **18+ only** *(recommended for lean legal compliance)* or include **under-18 verifiable parental consent** from Day 1?
2. **P0 Country Count:** **4 deep countries** (Germany, UK, Canada, USA — add Australia & Ireland in P1) or **all 6** at baseline depth in P0?
3. **Reality Checker access:** Offer a **free unauthenticated quick check** (no persistence) on the public site to demonstrate instant trust, or require signup first?
4. **Private Document Vault timing:** Ship encrypted file upload in **P1** (checklists ship first in P0) or require full encrypted file upload inside **P0**?

---

## 6. Explicitly Out of Scope (Never Build)

- Paid subscription walls, premium tiers blocking core guidance, or *"pay to unlock visa checklist"*.
- Commission-driven university rankings or selling student phone numbers/emails to agencies or lenders.
- Asking students for bank passwords, ATM PINs, OTPs, or online banking logins.
- *"AI Admission Chance %"* or *"Visa Approval Likelihood %"* or *"Guaranteed Admission/Visa"* claims.
- Fake testimonials, fake mentor profiles, fabricated student counts, or decorative unverified badges.
