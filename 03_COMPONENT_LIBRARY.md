# Component Library

Build reusable components before duplicating patterns across pages.

## Application shell

- `AppShell`: global layout wrapper.
- `PublicHeader`: public-site navigation.
- `DashboardSidebar`: authenticated navigation.
- `MobileNavigation`: compact mobile menu.
- `PageHeader`: title, description, breadcrumbs and page actions.
- `ContentContainer`: consistent maximum width and horizontal padding.

## Navigation

- Navigation item with active, hover and focus states.
- Breadcrumbs for nested pages.
- Tabs for closely related views only.
- Pagination for long result lists.
- Search and filter controls with clear reset behaviour.

## Cards

- `UniversityCard`: university name, location, course context, key costs, source status and compare/save actions.
- `ScholarshipCard`: award type, value/coverage, eligibility summary, deadline, source and verification date.
- `ExamCard`: exam name, purpose, format, fee/date fields where verified, and official link.
- `MentorCard`: verified identity status, country, institution, programme, current study period and request action.
- `TaskCard`: task title, due date, status and next action.
- `InfoCard`: concise supporting information; do not use it for every paragraph.

Cards should have consistent internal spacing and aligned actions. Do not make an entire card clickable if it contains multiple separate actions.

## Forms

- Text input
- Email input
- Password input with show/hide control
- Select / combobox
- Multi-select
- Date picker
- Currency input with currency code
- File upload with accepted formats and size limit
- Checkbox and radio group
- Text area
- Form field with label, hint and inline error

Rules:
- Always show a visible label.
- Do not rely on placeholder text as the label.
- Explain why sensitive information is requested.
- Validate on the server as well as the client.
- Preserve entered values when a recoverable validation error occurs.
- Never request bank passwords, OTPs or online banking credentials.

## Feedback and status

- Inline alert
- Toast notification
- Empty state
- Loading skeleton
- Error state with retry action
- Success state
- Status badge: Draft, In progress, Needs review, Verified, Expired, Closed

Status labels must be based on actual system data. Do not label content “Verified” unless a defined review process has occurred.

## Data display

- Filterable table
- Sortable table
- Comparison table
- Progress bar with text label
- Stepper
- Checklist
- Timeline
- Chart with source and date

## Dialogs and overlays

- Confirmation dialog for destructive actions.
- Drawer for contextual details on mobile.
- Modal for short focused tasks only.
- Popover for brief supplemental information.

## Community components

- Mentor profile summary
- Mentorship request form
- Conversation list
- Message thread
- Community post
- Reply thread
- Report content action
- Block user action

Provide clear privacy controls. Do not expose a student's private academic or financial profile to mentors by default.

## Component quality rules

Every reusable component must define:
- Default state
- Hover state
- Keyboard focus state
- Disabled state
- Loading state where relevant
- Error state where relevant
- Mobile behaviour
- Accessible name and semantics
