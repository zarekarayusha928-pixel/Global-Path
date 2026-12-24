# GlobalPath — Component Library & Design Tokens Documentation

> **Phase:** Phase 04 — UI/UX Design Implementation  
> **Source of truth:** `02_VISUAL_DESIGN_SYSTEM.md`, `03_COMPONENT_LIBRARY.md`, `06_RESPONSIVE_AND_ACCESSIBILITY.md`, `07_CONTENT_AND_MICROCOPY.md`  
> **Code location:** `frontend/src/`  
> **Interactive gallery:** `/design-system` (temporary showcase page — specimen text only)  
> **Last updated:** 24 Dec 2026

---

## 1. Design Tokens & Theme Configuration

- **CSS variables:** `frontend/src/styles/tokens.css`
- **Tailwind v4 `@theme` mapping & base styles:** `frontend/src/styles/globals.css`
- **Font:** Self-hosted **Inter** (`@fontsource/inter`: weights `400`, `500`, `600`, `700`) — zero external CDN dependency.
- **Icons:** **Lucide** outline icons (`lucide-react`: `16 px` inline, `20 px` standard, `24 px` feature).
- **Theme mode:** Light mode only (`ADR-012`).

### WCAG 2.2 AA Contrast Audit (`DOC-007` — Computed 24 Dec 2026)

All hex values from `02_VISUAL_DESIGN_SYSTEM.md` are preserved verbatim. Companion accessible text tokens (`teal-700`, `warning-text`) were added where small text on white/tinted fills requires `≥ 4.5:1`:

| Pair | Ratio | Status | Usage Rule |
|---|---|---|---|
| `text-primary` (`#172B3A`) on `surface` (`#FFFFFF`) | `14.55:1` | PASS (AA/AAA) | Body & headings |
| `text-primary` on `background` (`#F7F9FB`) | `13.79:1` | PASS (AA/AAA) | App canvas text |
| `text-primary` on `surface-muted` (`#EEF3F6`) | `13.02:1` | PASS (AA/AAA) | Muted section text |
| `text-secondary` (`#5E6F7D`) on `surface` / `bg` / `muted` | `5.19:1` / `4.92:1` / `4.64:1` | PASS (AA) | Supporting text |
| `brand-900` (`#123047`) on `surface` | `13.64:1` | PASS (AA/AAA) | Primary headings |
| `brand-700` (`#1D5572`) ↔ `surface` | `8.09:1` | PASS (AA/AAA) | Primary buttons & links |
| `brand-600` (`#26708D`) ↔ `surface` | `5.55:1` | PASS (AA) | Hover / focus ring |
| `teal-600` (`#168C83`) ↔ `surface` | `4.11:1` | **UI / large only** | Progress bars, icons, accents — **not** small text |
| `teal-700` (`#116B64`) ↔ `surface` *(added companion)* | `6.34:1` | PASS (AA) | Small teal text & `Estimate` badge |
| `success` (`#237A57`) on `surface` | `5.26:1` | PASS (AA) | Success states |
| `warning` (`#A96716`) on `surface` | `4.53:1` | Borderline AA | Icons / borders / solid indicators |
| `warning-text` (`#8A530F`) on `surface` *(added companion)* | `6.32:1` | PASS (AA) | Small text inside warning alerts/badges |
| `danger` (`#B54747`) ↔ `surface` | `5.31:1` | PASS (AA) | Errors & destructive actions |
| `info` (`#286A9B`) on `surface` | `5.79:1` | PASS (AA) | Informational states |

### Breakpoints (`06_RESPONSIVE_AND_ACCESSIBILITY.md`)
- Default (`< 480 px`): Small mobile (single-column stack, full-width inputs)
- `sm:` (`480 px`): Mobile
- `md:` (`768 px`): Tablet (2-column grids where useful)
- `lg:` (`1024 px`): Desktop (stable left sidebar + horizontal public nav)
- `xl:` (`1280 px`): Wide desktop (max container `1240 px`)

---

## 2. Reusable Component Catalog

### Layout (`src/components/layout/`)
| Component | Purpose | Key Props / Notes |
|---|---|---|
| `PublicLayout` | Wraps public site with skip-to-content link, `PublicHeader`, `<main>`, `Footer` | Uncluttered nav; mobile drawer |
| `DashboardLayout` | Wraps student workspace with skip link, sticky desktop sidebar (`260 px`), mobile drawer trigger, `<main>`, `Footer` | Stable sidebar on `lg+` |
| `PublicHeader` | Exact documented public nav items + `Sign in` / `Create free account` + responsive drawer | Accessible `aria-expanded` & `Escape` |
| `SidebarNavList` | Authenticated student workspace links with active state & Lucide icons | `44 px` minimum touch height |
| `PageHeader` | Breadcrumbs, `h1`, description (`gp-reading`), right-aligned actions | Responsive vertical stack on mobile |
| `ContentContainer` | Centered `1240 px` container with responsive horizontal padding | Used across public sections |
| `Footer` | Free-access statement, links, source disclaimer | Zero fake claims |

### Core UI (`src/components/ui/`)
| Component | Variants / Features | Accessibility Built-In |
|---|---|---|
| `Button` | `primary`, `secondary`, `tertiary`, `destructive`; `sm`/`md`/`lg`; `loading`, `disabled`, `leftIcon`/`rightIcon`, `fullWidth` | `aria-busy`, `44 px` default height, disabled state |
| `StatusBadge` | `official_source`, `verified`, `estimate`, `student_experience`, `needs_review`, `unverified`, `draft`, `in_progress`, `expired`, `closed` | Always pairs Lucide icon + text label (never color alone) |
| `Card` / `CardHeader` / `CardBody` / `CardFooter` | `default`, `muted`, `elevated`; subtle borders default | Responsive `16 px` mobile / `20–24 px` desktop padding |
| `InlineAlert` | `info`, `success`, `warning`, `danger`, optional `action` / `onDismiss` | `role="alert"` (danger) / `role="status"` |
| `Skeleton` / `CardSkeleton` | Accessible loading placeholders | `role="status"` + screen-reader text |
| `EmptyState` / `ErrorState` / `SuccessState` | Friendly title, description, recovery/next-step action | `ErrorState` includes retry button & `role="alert"` |
| `ToastProvider` / `useToast` | Non-blocking stacked bottom-right notifications | `aria-live="polite"` |
| `FormField` / `TextInput` / `PasswordInput` / `TextArea` / `Select` / `CurrencyInput` / `Checkbox` / `RadioGroup` / `FileUploadControl` | Always visible labels, required/optional indicator, hint, inline error, show/hide password, ISO currency selector, privacy note | `htmlFor`, `aria-invalid`, `aria-describedby`, `role="alert"`, `fieldset`/`legend`, `44 px` hit targets |
| `Modal` / `ConfirmDialog` / `Drawer` | Short focused dialogs, destructive confirmations, mobile nav drawers | `role="dialog"`, `aria-modal`, `Escape` close, scroll-safe, body scroll lock, focus restoration on `Modal` |
| `Breadcrumbs` / `Tabs` / `Pagination` / `SearchFilterBar` | URL/filter-friendly navigation & reset control | `aria-current="page"`, `role="tablist"`/`aria-selected`, clear `Reset filters` |
| `DataTable` / `ProgressBar` / `Stepper` / `Checklist` / `Timeline` | Semantic structured data & workflow visualization | `<caption>`, `<th scope="col">`, `role="progressbar"`, `aria-pressed`, `aria-current="step"` |

### Domain Cards & Trust (`src/components/domain/DomainCards.tsx`)
- `ProvenanceBanner` — Shows reliability badge, country, intake, `Last checked` date, and external official link; renders amber caution alert when `needs_review` or `unverified`.
- `UniversityCard` — Separate `View details`, `Save`, and `Compare` actions (never nested full-card click).
- `ScholarshipCard` — Award type, coverage, eligibility summary, deadline, status, `Review eligibility` action.
- `ExamCard` — Purpose, format, sourced fee or *"Check official website"*, safe external link.
- `MentorCard` — Persistent `Student experience` badge, explicit `Enrollment checked` indicator only when verified, `Request mentorship` action.
- `TaskCard` — Status badge, due date, title, next action button.

### Formatting Utilities (`src/utils/format.ts`)
- `formatMoney(amount, currencyCode)` → `INR 1,20,000`, `EUR 1,200` (ISO code always visible).
- `formatDate(isoDate)` → `24 Dec 2026` (unambiguous format).

---

## 3. Rules for Adding Future Feature Pages
1. Compose pages from `PublicLayout` / `DashboardLayout` + `PageHeader` + reusable components above.
2. Do **not** hardcode hex colors — use Tailwind semantic classes (`bg-surface`, `text-brand-900`, `border-line`, etc.).
3. Do **not** put financial calculations or eligibility logic inside React components — call backend FastAPI endpoints.
4. Cover loading (`CardSkeleton`), empty (`EmptyState`), error (`ErrorState` with retry), success, and stale (`ProvenanceBanner`) states on every async screen.
5. Remove or gate `/design-system` before public production launch (`Phase 18`).
