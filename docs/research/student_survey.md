# GlobalPath — Student Survey Questionnaire

> **Phase:** Phase 1 — Research and Problem Validation  
> **Status:** Ready to deploy (**no survey responses collected yet; zero fabricated statistics**)  
> **Estimated completion time:** 5–7 minutes (26 core questions + optional contact opt-in).  
> **Target sample:** 100+ Indian students across stages (convenience + college/community distribution; explicitly record sampling bias when analyzing results).  
> **Recommended survey logic:** Implement conditional branching in Google Forms / Typeform / Tally / Tally-like free tool.  
> **DPDP Act 2023 compliance note:** Place an **Age Gate** at Question 1. If a respondent selects **Under 18**, either end the survey politely without collecting PII or route through a separate verifiable parental-consent notice before collecting any personal data. Do **not** collect names, phone numbers, bank details, or passport numbers inside the core survey.

---

## Introduction & Consent Copy (Display on Screen 1)

> **Help improve free study-abroad planning for Indian students**  
> We're building **GlobalPath**, a completely free study-abroad guidance platform. This short anonymous survey (5–7 minutes) helps us understand what actually causes stress around finances, visas, exams, applications, and choosing universities.  
> - **Privacy:** Do not enter passwords, bank details, or ID numbers. Responses are used only for product research.  
> - **Voluntary:** You can skip optional questions or exit anytime.

---

## Section 1: Screening & Profile (Q1–Q7)

**Q1. Age group** *(Single choice — Required; DPDP age gate)*
- [ ] Under 18 *(Branch: Show brief non-PII exit notice unless parental consent mechanism is active)*
- [ ] 18–20
- [ ] 21–23
- [ ] 24–26
- [ ] 27–30
- [ ] 31+

**Q2. Current stage in your study-abroad journey** *(Single choice — Required)*
- [ ] Just exploring ideas (haven't shortlisted yet)
- [ ] Preparing exams / shortlisting universities
- [ ] Actively filling applications / writing SOPs & LORs
- [ ] Admitted — arranging finances / loans / visa
- [ ] Already studying abroad
- [ ] Deferred / paused / decided not to go for now

**Q3. Current location / city tier** *(Single choice)*
- [ ] Indian Tier-1 metro (e.g., Delhi NCR, Mumbai, Bengaluru, Hyderabad, Chennai, Pune, Kolkata, Ahmedabad)
- [ ] Indian Tier-2 / Tier-3 city or town
- [ ] Outside India

**Q4. Intended (or current) degree level** *(Single choice)*
- [ ] Undergraduate (Bachelor's)
- [ ] Postgraduate (Master's / MS / MSc / MEng / MA)
- [ ] MBA / Management
- [ ] PhD / Doctoral / Research
- [ ] Diploma / Postgraduate Certificate / Pathway
- [ ] Undecided

**Q5. Which destination countries are you seriously considering (or studying in)?** *(Multi-select — choose up to 3)*
- [ ] United States (USA)
- [ ] United Kingdom (UK)
- [ ] Canada
- [ ] Germany
- [ ] Australia
- [ ] Ireland
- [ ] Other EU (e.g., Netherlands, France, Sweden, Italy)
- [ ] New Zealand / Singapore / Other
- [ ] Undecided

**Q6. Target intake timeline** *(Single choice)*
- [ ] Within 3 months
- [ ] 3–6 months away
- [ ] 6–12 months away
- [ ] 12–24 months away
- [ ] Already enrolled / Completed
- [ ] Unsure

**Q7. Primary planned funding source** *(Multi-select)*
- [ ] Family savings / income
- [ ] Education loan (Indian or international lender)
- [ ] Scholarship / grant / assistantship
- [ ] Personal savings / work income
- [ ] Still figuring this out

---

## Section 2: Current Tools & Biggest Challenges (Q8–Q11)

**Q8. Which sources do you currently rely on most for study-abroad information?** *(Multi-select — choose up to 4)*
- [ ] Official university / government websites
- [ ] YouTube / Instagram / influencers
- [ ] Reddit / Discord / Telegram / WhatsApp groups
- [ ] Free study-abroad consultancies (e.g., IDP, Leverage Edu, Shiksha, LeapScholar, Edwise, etc.)
- [ ] Paid independent counselors
- [ ] Peer platforms (e.g., Yocket, GradCafe, The Student Room)
- [ ] Seniors / friends / family abroad
- [ ] Search engines / AI chatbots (e.g., ChatGPT, Gemini, Perplexity)

**Q9. How do you track universities, deadlines, and documents right now?** *(Multi-select)*
- [ ] Spreadsheet (Excel / Google Sheets)
- [ ] Notes app / Notion / Trello
- [ ] Google Drive / local folders only
- [ ] Consultancy portal / counselor emails
- [ ] Memory / WhatsApp messages to myself
- [ ] I don't have a structured system yet

**Q10. Rank your top 3 biggest frustrations in the study-abroad process** *(Select & rank 1 = biggest frustration, 2, 3)*
- [ ] Understanding true total costs & hidden expenses
- [ ] Preparing proof-of-funds & financial documentation
- [ ] Visa rules, delays & fear of refusal
- [ ] Finding accurate, up-to-date official requirements
- [ ] Knowing if my profile & budget are actually realistic
- [ ] Tracking university-specific deadlines across portals
- [ ] Writing SOPs & getting LORs on time
- [ ] Finding scholarships I might realistically qualify for
- [ ] Understanding exam & minimum section-score requirements
- [ ] Getting unbiased advice without sales/commission pressure
- [ ] Connecting with trustworthy students already abroad

**Q11. Overall stress check: How confident do you feel right now about your study-abroad plan?** *(1–5 scale)*
- `1` (Very uncertain / overwhelmed) — `2` — `3` — `4` — `5` (Very clear & well-prepared)

---

## Section 3: Finances, Proof-of-Funds & Hidden Costs (Q12–Q15)

**Q12. How clear are you on the difference between official visa proof-of-funds and actual living costs?** *(Single choice)*
- [ ] Very clear — I have verified numbers for both
- [ ] Somewhat clear — I know ballpark figures
- [ ] Confused — I keep seeing conflicting amounts
- [ ] Haven't checked yet

**Q13. Which financial items have caused (or worry you will cause) the biggest issues?** *(Multi-select)*
- [ ] Bank statement duration / holding rules (e.g., 28-day rule, 6-month history)
- [ ] Setting up a blocked account or GIC on time
- [ ] Education loan approval / sanction letter formatting
- [ ] Explaining sponsor income / large lump-sum deposits
- [ ] Hidden upfront fees (APS, application, exam/score-sending, insurance, deposits, wire/FX fees)
- [ ] Exchange-rate fluctuations (`INR` vs. foreign currency)
- [ ] Understanding LRS / TCS / transfer timelines
- [ ] Estimating realistic rent & monthly living costs by city
- [ ] None / Not applicable yet

**Q14. Have you encountered unexpected costs you did NOT include in your initial budget?** *(Single choice — skip if just exploring)*
- [ ] Yes — major surprise (significantly affected my budget)
- [ ] Yes — minor surprises (manageable)
- [ ] No surprises so far
- [ ] Not applicable yet

**Q15. Would a free planner comparing `INR` budget, dated FX rates, hidden upfront costs, and linked official proof-of-funds rules be useful?** *(1–5 scale)*
- `1` (Not useful) — `2` — `3` — `4` — `5` (Essential)

---

## Section 4: Visas, Applications, Deadlines & Exams (Q16–Q19)

**Q16. Which application or visa issues have you already experienced (or are most worried about)?** *(Multi-select)*
- [ ] Outdated/conflicting visa checklist info online
- [ ] Prerequisite bottlenecks (e.g., APS India, CAS, I-20, CoE, AVATS)
- [ ] Missing a university or scholarship deadline
- [ ] Document formatting / naming / mismatch errors across transcripts & passport
- [ ] Delayed LOR submission from referees
- [ ] Struggling to tailor SOPs honestly without generic templates
- [ ] Confusion about 3-year vs. 4-year degree / GPA / backlog eligibility
- [ ] Missing minimum section/band scores in English exams
- [ ] Unsure whether GRE/GMAT/SAT/dMAT is required for specific programs
- [ ] Visa appointment wait times or processing delays

**Q17. How many universities do you plan to apply to (or did you apply to)?** *(Single choice)*
- [ ] 1–3
- [ ] 4–6
- [ ] 7–10
- [ ] 11+
- [ ] Unsure

**Q18. Which exams have you taken or plan to take?** *(Multi-select)*
- [ ] IELTS
- [ ] TOEFL
- [ ] PTE Academic
- [ ] Duolingo English Test (DET)
- [ ] GRE
- [ ] GMAT
- [ ] SAT / ACT
- [ ] German language test (Goethe / TestDaF / etc.) / dMAT
- [ ] None / Unsure

**Q19. Have you ever had to retake an exam or drop a university because of an overlooked exam rule (e.g., sub-score cutoff or test-type acceptance)?** *(Single choice)*
- [ ] Yes
- [ ] Almost / caught it just in time
- [ ] No
- [ ] Not applicable yet

---

## Section 5: Trust, Platform Features & Privacy (Q20–Q26)

**Q20. Have you used a "free" study-abroad consultancy?** *(Single choice)*
- [ ] Yes — currently using one
- [ ] Yes — tried one and stopped
- [ ] No — avoiding them
- [ ] No — haven't looked yet

**Q21. How much do you trust recommendations from commission-based study-abroad consultancies?** *(1–5 scale)*
- `1` (Don't trust at all) — `2` — `3` — `4` — `5` (Completely trust)

**Q22. How important is it that GlobalPath shows official source links and "last verified" dates next to fees, scores, scholarships, and visa rules?** *(1–5 scale)*
- `1` (Not important) — `2` — `3` — `4` — `5` (Must-have)

**Q23. Which GlobalPath features would you use FIRST? (Select up to 3)** *(Multi-select)*
- [ ] Unbiased University & Course Finder + Side-by-Side Compare
- [ ] Scholarship Finder (with *"appears to fit / needs confirmation"* explanation)
- [ ] Financial & Proof-of-Funds Planner (with `INR` conversion & hidden costs)
- [ ] **Student Reality Checker** (academic + financial + timeline feasibility check, no guarantees)
- [ ] Country Visa Readiness Checklists (official links & lead times)
- [ ] Application Manager & Deadline Tracker
- [ ] Private Document Vault (store transcripts, SOPs, financial checklists securely)
- [ ] Exam Guide & university score requirements
- [ ] Source-cited AI Assistant (with *"I couldn't confirm this"* fallback)
- [ ] Verified Student Mentorship & Peer Community

**Q24. Would you enter approximate GPA, target budget range, and exam status into a free tool to get personalized feasibility/scholarship checks (with NO bank passwords or OTPs ever asked)?** *(Single choice)*
- [ ] Yes, definitely
- [ ] Maybe — only after reading clear privacy settings
- [ ] No — prefer browsing without entering personal details

**Q25. Would you upload sensitive documents (transcripts, SOP drafts, financial checklists) to a new free platform's encrypted private vault?** *(Single choice)*
- [ ] Yes, if encryption, privacy controls, and delete-anytime are clearly explained
- [ ] Maybe — I'd upload SOPs/drafts, not financial/passport documents
- [ ] No — I prefer keeping files on Google Drive / local device and using checklists only

**Q26. Optional open text:** What is the **one thing** you wish existed when you started planning to study abroad?

---

## Optional Follow-Up Opt-In (Separate Form Preferred to Keep Core Survey Anonymous)

> Link to a separate optional opt-in form for students willing to join a 30-min interview or test early prototypes (separate storage prevents tying emails back to anonymous survey answers).

---

## Analysis Plan & Bias Notes (For When Real Data Arrives)

- **Sampling notes to record:** Distribution channels (college groups, Reddit, LinkedIn, personal network), response dates, total `N`, completion rate, and drop-off points.
- **Disaggregate before concluding:** Slice Q10 (top frustrations) and Q23 (feature priority) by **Stage** (`Exploring` vs. `Applying` vs. `Admitted`) and **Destination Country**, because a prospective student's top need differs from an admitted student's proof-of-funds anxiety.
- **Do NOT claim market representativeness** from convenience samples; report exact sample size and segment counts (e.g., `n = 42 Master's applicants`).
- **Map results directly back to hypotheses `A-01`–`A-10`** in `student_problem_validation.md`.
