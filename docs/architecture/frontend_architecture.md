# GlobalPath — Frontend Architecture (React + Vite + Tailwind CSS)

> **Phase:** Phase 3 — System Architecture  
> **Stack:** React 18/19, Vite, Tailwind CSS, reusable component architecture (`03_COMPONENT_LIBRARY.md`), Lucide outline icons, Inter (or Manrope)  
> **Language recommendation:** **TypeScript (strict mode)** — catches API contract mismatches with FastAPI OpenAPI early *(confirm at Phase 4 start)*.  
> **Status:** Design complete for review  
> **Last updated:** 24 Dec 2026

---

## 1. Folder Structure & Separation of Concerns

UI components **never** compute financial formulas, eligibility rules, or direct `fetch` calls scattered inside JSX.

```text
frontend/
├── index.html                    # Semantic shell, font loading, favicon, base meta tags
├── src/
│   ├── main.tsx                  # App mount + ErrorBoundary + providers
│   ├── app/
│   │   ├── router.tsx            # React Router (public, auth, student, admin layouts + route guards)
│   │   ├── providers.tsx         # QueryClient, AuthProvider, ToastProvider
│   │   └── queryKeys.ts          # Centralized server-state cache keys
│   ├── styles/
│   │   ├── tokens.css            # Exact CSS custom properties from 02_VISUAL_DESIGN_SYSTEM.md
│   │   └── globals.css           # Tailwind layers, focus-visible defaults, reduced-motion rules
│   ├── components/               # Reusable Design System Library (03_COMPONENT_LIBRARY.md)
│   │   ├── layout/               # AppShell, PublicHeader, DashboardSidebar, MobileNavigation, PageHeader, ContentContainer
│   │   ├── ui/                   # Button, Badge, TrustBadge, Card, Input, Select, DatePicker, CurrencyInput, FileUpload, Modal, Drawer, ConfirmDialog, Tabs, Table, Pagination, Skeleton, EmptyState, ErrorState, InlineAlert, Toast, ProgressBar, Stepper, Checklist, Timeline
│   │   └── domain/               # UniversityCard, ScholarshipCard, ExamCard, MentorCard, TaskCard, ProvenanceBanner, RealityPillarCard
│   ├── features/                 # Feature slices (pages + feature-local UI + hooks)
│   │   ├── public/               # Home (9 sections), How It Works, Policies/Disclaimers
│   │   ├── auth/                 # Sign in, Create free account (age gate), Verify, Reset, Onboarding
│   │   ├── dashboard/            # Student Dashboard overview
│   │   ├── profile/              # Profile, exam records, privacy & account deletion
│   │   ├── universities/         # Finder, Detail, Saved, Side-by-side Compare
│   │   ├── scholarships/         # Finder, Detail, Potential match breakdown
│   │   ├── exams/                # Directory, Detail, verified score cutoffs
│   │   ├── finance/              # Financial & Proof-of-Funds Planner
│   │   ├── reality-check/        # 5-pillar Student Reality Checker + optional AI explain
│   │   ├── applications/         # Application Manager, checklists, SOP/LOR, deadlines, Vault
│   │   ├── visa/                 # Country Visa Hubs & readiness checklists
│   │   ├── community/            # P2: Mentors, opt-in requests, chat, discussions, report/block
│   │   ├── ai/                   # P1: Source-grounded AI Assistant chat
│   │   └── admin/                # Separate RBAC Admin Console (lazy-loaded chunk!)
│   ├── services/
│   │   ├── apiClient.ts          # Central fetch wrapper (base URL, credentials, CSRF header, error normalization, 401 refresh)
│   │   └── <module>Api.ts        # Typed endpoint functions mirroring FastAPI /api/v1
│   ├── types/                    # Shared TS interfaces (ideally generated from FastAPI OpenAPI schema)
│   └── utils/                    # Formatting ONLY (dates "24 Dec 2026", currency codes "EUR 1,200") — NO business math!
├── tests/
│   ├── unit/                     # Vitest + React Testing Library (+ jest-axe/axe-core checks)
│   └── e2e/                      # Playwright (desktop + mobile breakpoints)
├── .env.example                  # VITE_API_BASE_URL only — ZERO secrets!
└── vite.config.ts
```

---

## 2. Frontend / Backend Communication Diagram

```mermaid
sequenceDiagram
    participant UI as React Feature Component
    participant RQ as Server-State Cache (TanStack Query)
    participant API as apiClient.ts (Credentials + CSRF)
    participant BE as FastAPI /api/v1 Router
    participant Svc as Backend Domain Service
    participant DB as PostgreSQL

    UI->>RQ: Request / mutate resource (e.g., courses or financial plan)
    RQ-->>UI: Immediate loading state (accessible skeleton)
    RQ->>API: Call typed endpoint (credentials: include)
    API->>BE: HTTPS REST JSON (+ CSRF token on mutations)
    BE->>BE: Validate session, RBAC, Pydantic schema, rate limit
    alt Valid & Authorized
        BE->>Svc: Execute domain logic (Decimal math / rules / queries)
        Svc->>DB: Parameterized SQLAlchemy query
        DB-->>Svc: Rows (+ provenance metadata)
        Svc-->>BE: Typed response DTO
        BE-->>API: 200/201 JSON (+ X-Request-ID)
        API-->>RQ: Parsed data
        RQ-->>UI: Render content + TrustBadge / Last checked date
    else Validation / Auth / Server Error
        BE-->>API: 4xx/5xx Safe JSON Error Envelope
        API-->>RQ: Normalized ApiError
        RQ-->>UI: Inline field errors / Toast / ErrorState with Retry (preserves form values)
    end
```

---

## 3. State Management Strategy

Keep state minimal and clearly categorized — avoid heavy global Redux boilerplate:

1. **Server state (`TanStack Query` or equivalent):** All API responses, loading/error/retry states, cache invalidation on mutation, background refetch.
2. **URL state (`React Router searchParams`):** Discovery search queries, filters, sort order, pagination, comparison IDs — ensures shareable/refresh-safe links (`AC-UNIV-01`).
3. **Auth state (`AuthContext`):** Lightweight session snapshot populated via `GET /api/v1/auth/me` (never storing raw JWT secrets in `localStorage` when using `HttpOnly` cookies!).
4. **Form state (`React Hook Form` + `Zod`):** Client-side UX feedback mirroring FastAPI Pydantic rules (always re-validated server-side), preserving entered values on error.
5. **Local UI state (`useState`):** Dialog open/close, active tabs, drawer state.

---

## 4. Routing & Code Splitting

- **Public layout (`PublicHeader` + footer):** `/`, `/how-it-works`, `/universities`, `/universities/:slug`, `/scholarships`, `/scholarships/:slug`, `/exams`, `/exams/:slug`, `/visa/:country`, `/reality-check` *(if public preview enabled)*, `/community` *(preview/P2)*, `/privacy`, `/terms`, `/sources-policy`, `/community-guidelines`.
- **Auth layout:** `/sign-in`, `/sign-up`, `/verify-email`, `/forgot-password`, `/reset-password`, `/onboarding`.
- **Student workspace layout (`DashboardSidebar` + `MobileNavigation`):** `/dashboard`, `/profile`, `/saved`, `/compare`, `/finance`, `/applications`, `/applications/:id`, `/documents`, `/visa`, `/assistant`, `/mentors`, `/messages`.
- **Admin Console layout (`React.lazy` isolated chunk!):** `/admin/*` — completely separate navigation, guarded by both client route guard AND server RBAC on every API call.

---

## 5. Design System & Accessibility Enforcement

- **Semantic CSS variables (`tokens.css`) mapped into Tailwind `@theme` / config** directly from `02_VISUAL_DESIGN_SYSTEM.md`:
  - `--gp-brand-900`, `--gp-brand-700`, `--gp-brand-600`, `--gp-teal-600`, `--gp-bg`, `--gp-surface`, `--gp-surface-muted`, `--gp-text-primary`, `--gp-text-secondary`, `--gp-border`, `--gp-success`, `--gp-warning`, `--gp-danger`, `--gp-info`.
  - **Light mode only** in MVP (`ADR-012`).
- **Pre-implementation WCAG 2.2 AA contrast audit (`DOC-007`):** Notice `text-secondary` (`#5E6F7D` on `#FFFFFF` ≈ 5.1:1 ✅, on `#EEF3F6` ≈ 4.6:1 ✅) and `warning` (`#A96716` on `#FFFFFF` ≈ 4.5:1 — borderline!) and `teal-600` (`#168C83` on `#FFFFFF` ≈ 4.1:1 — **fails 4.5:1 for small white text on teal or small teal text on white!**). We will verify every exact pair programmatically in **Phase 5** and darken accent/warning text tokens slightly if needed for strict AA compliance.
- **Formatting helpers:** `formatMoney(amount, currencyCode)` always outputs `ISO CODE` (e.g., `EUR 1,200`, `INR 1,20,000`); `formatDate(isoDate)` outputs `24 Dec 2026`.
- **Accessibility defaults:** Skip-to-content link, `h1` focus management on route change (where helpful), `aria-live="polite"` toast/status region, `prefers-reduced-motion` check, `44×44 px` minimum interactive touch targets on mobile.

---

## 6. Addressing Vite SPA SEO (`DOC-008`)

Because React + Vite builds a client-side SPA, evaluate this trade-off honestly:
- **Authenticated student/admin workspaces** do not need search-engine indexing — Vite SPA excels here.
- **Public marketing & catalog pages** benefit from proper `<title>`, `<meta description>`, Open Graph tags, and crawlable HTML.
- **Practical phased approach (no premature Next.js rewrite):**
  1. **P0:** Per-route dynamic document title/meta + clean `robots.txt` / `sitemap.xml` generated from public catalog URLs.
  2. **P1 (if organic search growth warrants):** Add lightweight build-time static prerendering for core public pages (`/`, `/how-it-works`, policy pages, top country guides) using Vite prerender tooling — keeping the single React + Vite codebase intact.
