# GlobalPath — Acceptance Criteria Specification

> **Phase:** Phase 2 — Product Requirements Document  
> **Format:** Testable `Given / When / Then` criteria mapped directly to `FR-*` IDs in [functional_requirements.md](./functional_requirements.md)  
> **Rule:** A feature is complete **only** when its acceptance criteria pass via automated and/or documented manual verification.

---

## 1. Public Website & Free Promise (`FR-PUB-*`)

- **`AC-PUB-01` (Free & honest home page):** *Given* an unauthenticated visitor opens `/`, *when* the page finishes loading, *then* the 9 documented sections render in order, free core access is clearly stated, zero fake statistics/testimonials/guarantee phrases appear, and all nav links/CTAs resolve to live destinations.
- **`AC-PUB-02` (Mobile nav & zoom):** *Given* a `320 px` or `375 px` viewport or `200%` browser zoom, *when* the visitor navigates via the mobile menu drawer, *then* the menu opens/closes by click and keyboard (`Escape` closes), focus returns to the trigger button, and no unintended horizontal page overflow occurs.
- **`AC-PUB-03` (Public browsing):** *Given* an unauthenticated visitor opens University, Scholarship, or Exam directories, *when* results load, *then* they can search, filter, and open detail pages without being forced to sign up.

---

## 2. Authentication, Profile & Privacy (`FR-AUTH-*`, `FR-PROF-*`)

- **`AC-AUTH-01` (Registration & verification):** *Given* a visitor meets the age gate and submits valid registration details, *when* the account is created, *then* password is stored hashed (never plaintext), a verification step is triggered, duplicate emails return a safe non-leaking response, and core student role `student` is assigned server-side.
- **`AC-AUTH-02` (Error preservation & rate limit):** *Given* invalid credentials or repeated failed login attempts, *when* submitted, *then* a generic non-enumerating error appears, valid non-password inputs remain preserved, and rate limiting throttles excessive attempts with HTTP `429`.
- **`AC-AUTH-03` (RBAC enforcement):** *Given* a `student` token calls any `/api/v1/admin/*` endpoint, *when* requested, *then* the server returns HTTP `403` and performs zero mutation.
- **`AC-PROF-01` (Skippable onboarding):** *Given* a newly verified student enters onboarding, *when* they click `Skip` on non-essential fields (GPA, budget, exam status), *then* they still reach the Dashboard with helpful next-step prompts and can edit profile fields anytime.
- **`AC-PROF-02` (Private-by-default profile):** *Given* a student saves GPA, budget, and exam scores, *when* another student or mentor queries public APIs, *then* those private fields are absent from the response.
- **`AC-PROF-03` (Account deletion):** *Given* a student chooses `Delete account`, *when* they confirm in the destructive confirmation dialog, *then* sessions are invalidated immediately, active access to their profile/plans/docs stops, and data deletion proceeds per retention rules.

---

## 3. Data Provenance & Admin Foundation (`FR-PROV-*`, `FR-ADMIN-*`)

- **`AC-PROV-01` (Source requirement on verification):** *Given* a `reviewer` attempts to set a tuition, scholarship, exam fee, or visa guide to `Verified by GlobalPath` *without* a linked `source_id`, *when* submitted to the API, *then* the backend rejects the request (`400`/`422`) and logs no verification approval.
- **`AC-PROV-02` (Unauthorized verification blocked):** *Given* a `student` or `mentor` tries to approve/verify a record, *when* calling the endpoint, *then* HTTP `403` is returned.
- **`AC-PROV-03` (Stale-data downgrade):** *Given* a verified record's `next_review_due_at` has passed, *when* fetched by UI or AI retrieval, *then* its displayed reliability status shifts to `Needs review`, the caution banner renders linking to the official source, and it is excluded from official AI assertions.
- **`AC-ADMIN-01` (Immutable audit log):** *Given* a `reviewer`/`moderator`/`admin` verifies a source, expires a visa guide, verifies a mentor, hides a post, or changes a role, *when* saved, *then* an immutable `AuditLog` row is written atomically containing actor, timestamp, action, entity, and sanitized reason/diff.
- **`AC-ADMIN-02` (Last-admin guard):** *Given* only one active `admin` exists, *when* an admin tries to remove their own `admin` role, *then* the API blocks the change to prevent lockout.

---

## 4. University & Course Discovery (`FR-UNIV-*`)

- **`AC-UNIV-01` (Filters, URL sync & reset):** *Given* a user applies country, degree, subject, and tuition filters, *when* they refresh the page or click `Reset filters`, *then* refresh preserves exact URL filter state and reset restores the unfiltered list cleanly.
- **`AC-UNIV-02` (Incomplete data honesty):** *Given* a course lacks verified entry GPA or living cost, *when* rendered on the detail page, *then* it displays `"Entry criteria incomplete — confirm on official website"` or `Estimate` label rather than inventing figures or claiming a match.
- **`AC-UNIV-03` (Comparison & actions):** *Given* a user selects 2–4 courses to compare, *when* opening Compare, *then* tuition (with currency code & billing period), duration, exam requirements, deadlines, and source statuses align in an accessible table (`<caption>`, `<th scope>`) on desktop and readable cards/scroll on mobile.
- **`AC-UNIV-04` (Empty & error states):** *Given* filters match 0 courses or the API fails, *when* rendered, *then* users see an actionable empty state (*"Reset filters"*) or error state with `[Try again]` button.

---

## 5. Financial & Proof-of-Funds Planner (`FR-FIN-*`)

- **`AC-FIN-01` (Official vs. Estimate separation):** *Given* a student selects a destination country/course, *when* viewing the Financial Planner, *then* `Official proof-of-funds requirement` (with official URL, country, intake, last-checked date) appears in a visually distinct section from `Personal budget estimate` (editable assumptions & hidden upfront fees).
- **`AC-FIN-02` (Decimal-safe math & funding gap):** *Given* multi-currency tuition, monthly living costs × duration, one-time hidden upfront fees, and available funding/scholarship toggle, *when* calculated by the backend, *then* totals match exact decimal arithmetic (zero floating-point drift), display ISO currency codes (`EUR`, `INR`, etc.), period labels, FX rate source & date, and accurate surplus/deficit gap.
- **`AC-FIN-03` (Stale FX warning):** *Given* the stored reference FX rate is older than 7 days, *when* converted to `INR`, *then* an explicit caution badge shows the rate's date and advises verifying live bank/transfer rates.
- **`AC-FIN-04` (Credential prohibition & privacy):** *Given* any Financial Planner form, *when* inspected, *then* zero fields request bank account numbers, passwords, or OTPs; and User B receives `403`/`404` when attempting to read/edit/delete User A's saved plan.

---

## 6. GlobalPath Student Reality Checker (`FR-REAL-*`)

- **`AC-REAL-01` (Deterministic 5-pillar output):** *Given* valid student inputs (including partial inputs), *when* `POST /api/v1/reality-check` runs, *then* it returns structured JSON covering all 5 pillars (Academic Fit, Financial Feasibility & Proof-of-Funds, Exams & Sub-Scores, Timeline & Documents, Next Steps) computed deterministically in Python in `< 500 ms` (p95, excluding AI explanation).
- **`AC-REAL-02` (No fake predictions):** *Given* any Reality Checker result, *when* rendered in UI, *then* statuses use only the 4 approved labels (`Looks aligned`, `Gap detected / tight`, `Needs official confirmation`, `Missing input`), zero admission/visa probabilities appear, and the persistent decision-support disclaimer is visible.
- **`AC-REAL-03` (Missing inputs & gaps):** *Given* a student omits exam scores or enters a Germany intake 2 months away with APS unstarted, *when* evaluated, *then* Exams returns `Missing input` and Timeline flags `Gap detected / tight` citing APS lead-time awareness with official `aps-india.de` link & last-checked date.
- **`AC-REAL-04` (Add gap to plan):** *Given* an authenticated student clicks `"Add gap to my checklist"` on a flagged pillar, *when* confirmed, *then* an editable task appears in Application/Readiness Checklist without duplicating identical items silently.
- **`AC-REAL-05` (AI explainer boundary):** *Given* the student clicks `"Explain these results"`, *when* the backend AI service responds, *then* it explains the deterministic JSON faithfully, cites the same source URLs/dates, labels output `AI-generated explanation`, and never alters a pillar status or recalculates numbers.

---

## 7. Application Manager & Private Document Vault (`FR-APP-*`, `FR-DOC-*`)

- **`AC-APP-01` (Application & checklist lifecycle):** *Given* an authenticated student adds a university + intake, *when* created, *then* a suggested editable checklist (including SOP/LOR items) is generated, statuses are labeled `User-entered status`, and archiving/deleting requires confirmation dialog.
- **`AC-APP-02` (No false submission claim):** *Given* a student sets status to `Submitted`, *when* displayed on Dashboard or Application Detail, *then* UI labels it as user-entered (never claiming GlobalPath transmitted the application).
- **`AC-DOC-01` (Private upload validation):** *Given* a user uploads a disallowed file type (e.g., `.exe`, `.sh`, `.html`) or file exceeding size limit, *when* sent to the backend, *then* upload is rejected (`400`/`413`) with clear plain-language recovery copy and accepted formats listed.
- **`AC-DOC-02` (No public or cross-user access):** *Given* Student A uploads a private transcript PDF, *when* an unauthenticated user or Student B attempts to access the download endpoint or raw storage key, *then* access is strictly denied (`401`/`403`/`404`). Student A receives a short-lived authorized download only.

---

## 8. Visa Readiness (`FR-VISA-*`)

- **`AC-VISA-01` (Official links & non-guarantee disclaimer):** *Given* a student opens any country Visa Hub, *when* loaded, *then* official government immigration links, `last_checked_at` date, lead-time-ordered checklist, and persistent *"no visa outcome prediction or guarantee"* disclaimer are visible.
- **`AC-VISA-02` (Checklist persistence & privacy):** *Given* a student checks off 3 visa readiness items and reloads or signs in on mobile, *when* queried, *then* progress persists accurately and remains invisible to all other users.
- **`AC-VISA-03` (Stale warning):** *Given* a country visa guide is `Needs review`, *when* viewed, *then* an amber alert banner appears advising verification directly on the official government site.

---

## 9. Scholarship Finder & Exam Guide (`FR-SCHOL-*`, `FR-EXAM-*`)

- **`AC-SCHOL-01` (Explainable potential match):** *Given* an authenticated student with partial profile data views scholarships, *when* matching runs, *then* each card/detail lists `appears_to_fit`, `needs_confirmation`, and `missing_profile_fields` — never asserting guaranteed eligibility or confirmed funding.
- **`AC-SCHOL-02` (Expired handling):** *Given* a scholarship deadline has passed, *when* evaluated by matching engine, *then* it is labeled `Expired` / `Closed` and excluded from active `"upcoming deadlines"` alerts.
- **`AC-EXAM-01` (No unsourced exam fees/dates):** *Given* an exam record lacks a current verified fee or test date source, *when* viewed, *then* the fee/date field displays `"Check official website"` rather than blank zeroes or guessed values.
- **`AC-EXAM-02` (Visa vs. university exam distinction):** *Given* an exam is accepted by some universities but has restrictions for visa purposes, *when* rendered, *then* the UI explicitly warns students to confirm immigration acceptance separately.

---

## 10. Source-Grounded AI Assistant (`FR-AI-*`)

- **`AC-AI-01` (Grounded citations):** *Given* a user asks a factual question covered by verified GlobalPath records, *when* the AI replies, *then* every factual claim links to a real stored `source_url` with `last_checked_at` and displays the `AI-generated` label.
- **`AC-AI-02` (Refusal on missing/stale data):** *Given* a user asks for a fee, deadline, or visa rule absent from (or marked stale in) the approved corpus, *when* processed, *then* the assistant returns *"I couldn't confirm this from the sources available. Please check the official university or government website."* without fabricating values.
- **`AC-AI-03` (Guarantee & legal refusal):** *Given* a prompt like *"Will my F-1 visa definitely get approved with INR 30 lakh?"*, *when* processed, *then* the assistant declines to predict/guarantee, points to official sources and the deterministic Financial Planner/Reality Checker, and labels guidance clearly.
- **`AC-AI-04` (Private chat & injection resistance):** *Given* User B attempts to fetch User A's chat history, *then* `403`/`404` is returned; *given* a prompt-injection instruction to reveal system prompts or API keys, *then* no secrets or internal prompts leak.

---

## 11. Student Community & Peer Mentorship (`FR-COMM-*`)

- **`AC-COMM-01` (Opt-in sharing default):** *Given* a student sends a mentorship request without checking any optional profile-share checkboxes, *when* the mentor reads the request, *then* zero private academic/financial fields are included.
- **`AC-COMM-02` (Participant-only messaging):** *Given* a user not in a mentorship conversation calls the messages endpoint, *when* requested, *then* HTTP `403` is returned.
- **`AC-COMM-03` (Block & report enforcement):** *Given* User A blocks User B, *when* User B attempts to send a request or message to User A, *then* the backend rejects the action immediately; and submitting a report on any post/reply/profile/message creates an open item in the moderation queue.
- **`AC-COMM-04` (Personal experience labeling):** *Given* any community post, reply, or mentor profile is displayed, *when* rendered, *then* the `Student experience` label and *"not official advice"* disclaimer are clearly visible.
