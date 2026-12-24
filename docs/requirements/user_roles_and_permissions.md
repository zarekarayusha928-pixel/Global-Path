# GlobalPath — User Roles & Permissions Matrix (RBAC)

> **Phase:** Phase 2 — Product Requirements Document  
> **Enforcement rule:** All permissions below **must be enforced server-side in FastAPI dependencies/services**. Hiding buttons in React is a UX convenience only, never a security control.  
> **Principle:** Least privilege + private student data by default + immutable audit logging for every privileged action.

---

## 1. Role Definitions

| Role Code | Role Name | Description |
|---|---|---|
| `guest` | **Unauthenticated Visitor** | Browses public informational pages, universities, scholarships, exams, and official links without an account. |
| `student` | **Student** *(default on signup)* | Standard authenticated user managing their own profile, saved items, financial plans, Reality Checks, applications, private documents, visa checklists, AI chats, and mentorship requests. |
| `mentor` | **Verified Mentor** *(additive status/role on a user account)* | Current student abroad whose enrollment/identity passed GlobalPath's documented mentor verification workflow. Shares *Student experience* — **never** official immigration/legal advice or automatic access to student profiles. |
| `reviewer` | **Data Reviewer / Editor** | Maintains source-linked universities, courses, scholarships, exams, proof-of-funds rules, FX rates, and visa guides. Can approve/verify records with required source links. |
| `moderator` | **Community Moderator** | Reviews user reports, moderates community posts/replies/messages involved in reports, and applies warnings/content hiding/suspensions with logged reasons. |
| `admin` | **Administrator** | Full operational governance: manages roles/permissions, mentor verifications, all content/sources, escalations, system configuration, and read-only access to audit logs. |

> **Separation of duties note:** Roles are additive or composable as needed during Phase 3 schema design, while keeping `student`/`mentor` strictly isolated from `reviewer`/`moderator`/`admin` consoles and APIs.

---

## 2. Module & Action Permission Matrix

Legend:
- **Yes** = Allowed globally
- **Own** = Allowed **only** on records owned by the authenticated user
- **Opt-In / Part.** = Allowed **only** for participating users / explicitly shared fields
- **No** = Denied server-side (`401` if unauthenticated, `403` if authenticated without permission)
- **Logged** = Allowed **and** must write an immutable `AuditLog` entry

| Resource / Action | `guest` | `student` | `mentor` | `reviewer` | `moderator` | `admin` |
|---|---|---|---|---|---|---|
| **Public Pages, Policies & Official Links** | Yes | Yes | Yes | Yes | Yes | Yes |
| **Browse Published Universities / Courses / Scholarships / Exams / Visa Guides** | Yes | Yes | Yes | Yes | Yes | Yes |
| **Save / Compare Universities & Scholarships** | No | Own | Own | Own | Own | Own |
| **Student Profile & Privacy Settings (read/edit/delete)** | No | Own | Own | Own | Own | Own *(cannot read others' private budgets unless lawful/admin need)* |
| **Run Student Reality Checker (preview)** | Yes *(if Open Decision #3 approved; non-persisted)* | Own | Own | Own | Own | Own |
| **Save Reality Checker History** | No | Own | Own | Own | Own | Own |
| **Financial Plans & Proof-of-Funds Inputs** | No | Own | Own | No | No | No *(strictly private)* |
| **Applications, Tasks, SOP/LOR Tracker, Visa Checklists** | No | Own | Own | No | No | No *(strictly private)* |
| **Private Document Vault (upload/download/delete)** | No | Own | Own | No | No | No *(never browse user vault)* |
| **AI Assistant Chat & History** | No *(or rate-limited public demo if decided later)* | Own | Own | Own | Own | Own |
| **Report Inaccurate Data / AI Answer** | No | Yes | Yes | Yes | Yes | Yes |
| **Mentor Directory (view public/verified profiles)** | Yes *(public summary only)* | Yes | Yes | Yes | Yes | Yes |
| **Send Mentorship Request & Opt-In Shared Fields** | No | Own | Own | No | No | No |
| **Accept / Decline Mentorship Request** | No | No | Own *(addressed to mentor)* | No | No | No |
| **Private Mentorship Messages** | No | Opt-In / Part. | Opt-In / Part. | No | Reported only *(Logged)* | Reported only *(Logged)* |
| **Community Posts & Replies (read / create / edit / delete)** | Read only | Create / Own | Create / Own | Read / Own | Hide/Remove *(Logged)* | Hide/Remove *(Logged)* |
| **Report Content / Block User** | No | Yes | Yes | Yes | Yes | Yes |
| **Apply for Mentor Verification (+ private proof upload)** | No | Own | Own | No | No | No |
| **Review Mentor Verification Proof (approve/reject/revoke)** | No | No | No | No | No | **Yes (Logged)** |
| **Admin Console Access** | No | No | No | Yes | Yes | Yes |
| **CRUD Draft Data Sources / Universities / Scholarships / Exams / Visa / FX** | No | No | No | **Yes (Logged)** | No | **Yes (Logged)** |
| **Mark Record `Verified by GlobalPath` / `Needs review` / `Expired`** | No | No | No | **Yes (Logged)** | No | **Yes (Logged)** |
| **Batch Import CSV/JSON Data** | No | No | No | **Yes (Logged)** | No | **Yes (Logged)** |
| **Process Community Reports / Warnings / Suspensions** | No | No | No | No | **Yes (Logged)** | **Yes (Logged)** |
| **View Read-Only Immutable Audit Logs** | No | No | No | Own actions *(optional)* | Moderation subset *(optional)* | **Yes** |
| **Modify User Roles & Permissions** | No | No | No | No | No | **Yes (Logged; cannot remove last admin)** |

---

## 3. Private Data & Explicit-Sharing Rules

1. **Zero implicit exposure:** A `student`'s GPA, backlogs, budget, loan status, financial plans, Reality Checker history, applications, SOPs/LORs, visa checklists, and uploaded documents are **never** visible to:
   - Other students
   - Mentors *(unless the student explicitly checks specific summary fields inside a mentorship request)*
   - Reviewers or moderators
   - Admins *(admins do not get a UI button to browse arbitrary student private documents or financial plans)*
2. **Mentor verification proof isolation:** Enrollment proofs / student IDs uploaded by mentor applicants are accessible **only** to the uploading applicant and authorized `admin` reviewers performing verification, stored in private non-public storage, never exposed on public mentor cards, and purged per retention policy after verification decision if no longer needed.
3. **Reported private message scope:** Moderators/admins inspect private messages **only** when tied to an active `ContentReport`, recording an audit-log entry whenever accessed.
4. **Blocking precedence:** If User A blocks User B, neither user can send mentorship requests, messages, or direct interactions to the other — enforced server-side regardless of cached UI state.
5. **Account deletion precedence:** Deleting a student account invalidates sessions immediately, removes profile/private documents/plans/chats from active access, and records only minimal non-PII deletion/audit metadata required for operational integrity.

---

## 4. Unauthorized Access Behavior

- **Unauthenticated (`guest`) → protected API:** Return HTTP `401 Unauthorized` (standard JSON error shape, no stack trace).
- **Authenticated without role/ownership → protected API:** Return HTTP `403 Forbidden` (do **not** reveal whether another user's private document/plan ID exists — prefer `404` or uniform `403` policy finalized in Phase 3).
- **Suspended/banned account:** Block write actions and active sessions with clear plain-language notice and appeal/contact route.
- **Unauthenticated UI route access:** Redirect smoothly to Sign In preserving safe internal return path (`next`), never open redirects.
