# GlobalPath — Design-System Verification Checklist

> **Phase:** Phase 04 — UI/UX Design Implementation  
> **Aligned with:** `08_DESIGN_QA_CHECKLIST.md` & `06_RESPONSIVE_AND_ACCESSIBILITY.md`  
> **Last checked:** 24 Dec 2026

---

## Visual Consistency
- [x] Exact documented navy/teal palette, neutrals, and status colors configured in `tokens.css` & Tailwind `@theme`.
- [x] Single sans-serif family (**Inter**, self-hosted via `@fontsource/inter`) with documented scale.
- [x] 4 px base spacing scale, subtle borders as default separator, shadows reserved for dialogs/elevated surfaces.
- [x] Single outline icon family (**Lucide**, `lucide-react`) across all components.
- [x] Light mode only (`ADR-012`); zero random gradients or excessive glassmorphism.
- [x] Sentence case headings and buttons.

## Accessibility & Contrast (WCAG 2.2 AA Baseline)
- [x] Contrast ratios computed mathematically (`docs/design/component_documentation.md`).
- [x] Companion accessible text tokens added for `teal-700` (`6.34:1`) and `warning-text` (`6.32:1`) while preserving documented brand tokens verbatim.
- [x] `:focus-visible` indicator defined globally (`2px solid #26708D`).
- [x] `prefers-reduced-motion: reduce` respected globally.
- [x] Status badges always combine icon + text label (never color alone).
- [x] Skip-to-content link present in both `PublicLayout` and `DashboardLayout`.
- [x] Forms require visible labels, connect `hint`/`error` via `aria-describedby`, set `aria-invalid`, and render `role="alert"`.
- [x] `Modal`, `ConfirmDialog`, and `Drawer` support `Escape` close and `aria-modal`.
- [x] Tables include `<caption>` and `<th scope="col">`.
- [ ] Full manual screen-reader (NVDA/VoiceOver) + 200% zoom check across real browser *(pending interactive browser run; recommended during Phase 18 QA and before prod launch)*.

## Component Coverage & Honest UI
- [x] Buttons, inputs, password toggle, select, currency input (ISO code), textarea, checkbox, radio group, file upload control.
- [x] Cards (`UniversityCard`, `ScholarshipCard`, `ExamCard`, `MentorCard`, `TaskCard`) — zero nested full-card click conflicts.
- [x] Trust/status badges (`Official source`, `Verified by GlobalPath`, `Estimate`, `Student experience`, `Needs review`, `Unverified`, `Draft`, `In progress`, `Expired`, `Closed`).
- [x] Alerts, toasts (`aria-live="polite"`), loading skeleton, empty state, error state with retry, success state.
- [x] Dialogs (`Modal`, `ConfirmDialog`, `Drawer`), breadcrumbs, tabs, pagination, search/filter bar with reset.
- [x] `DataTable`, `ProgressBar`, `Stepper`, `Checklist`, `Timeline`.
- [x] Unbuilt module routes clearly say *"Module not implemented yet"* — zero fake features or dead links.
- [x] Design showcase card text explicitly labeled as *UI specimen only — not verified university data*.

## Responsive Breakpoints
- [x] Configured Tailwind breakpoints matching `06_RESPONSIVE_AND_ACCESSIBILITY.md` (`480`, `768`, `1024`, `1280`).
- [x] Mobile drawer navigation (`PublicHeader` and `DashboardLayout`).
- [x] Single-column stacking on mobile, responsive grids on tablet/desktop, scrollable table wrapper.
- [ ] Real-browser visual screenshot check at `375 px`, `768 px`, and `1440 px` *(verify manually via `npm run dev` on your machine or headless check when browser tooling is available)*.

## Privacy & Safety
- [x] `.env.example` contains only public `VITE_API_BASE_URL` (zero secrets).
- [x] `.gitignore` excludes `.env`, `node_modules/`, `dist/`, `.private_storage/`.
- [x] `FileUploadControl` includes privacy notice and warns never to upload bank passwords/OTPs.
- [x] `MentorCard` displays `Student experience` badge.
