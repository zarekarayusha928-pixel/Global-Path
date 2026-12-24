# GlobalPath — Design Documentation

This folder contains the product-design rules and page specifications for GlobalPath.

GlobalPath is a free study-abroad guidance platform. It helps students explore universities, understand costs, find scholarships, prepare for exams, manage applications and visa tasks, and connect with students already studying abroad.

## Read these files in order

1. `01_PRODUCT_AND_DESIGN_PRINCIPLES.md` — product purpose, audience and design principles.
2. `02_VISUAL_DESIGN_SYSTEM.md` — colors, typography, spacing, layout, surfaces and visual rules.
3. `03_COMPONENT_LIBRARY.md` — reusable UI components and their states.
4. `04_PAGE_AND_NAVIGATION_SPEC.md` — information architecture and page-level requirements.
5. `05_UX_FLOWS.md` — key student journeys and interaction behaviour.
6. `06_RESPONSIVE_AND_ACCESSIBILITY.md` — responsive behaviour and accessibility requirements.
7. `07_CONTENT_AND_MICROCOPY.md` — writing style, labels, empty states and trust language.
8. `08_DESIGN_QA_CHECKLIST.md` — quality checks before a page is considered complete.
9. `09_AI_CODING_AGENT_INSTRUCTIONS.md` — implementation instructions for an AI coding assistant or development team.

## Non-negotiable product rules

- Core student-facing features must remain free.
- Never imply that admission, scholarships, employment or visa approval is guaranteed.
- Clearly distinguish verified official information, estimates, and student-reported experiences.
- Show source links and last-verified dates for changing information.
- Protect personal, academic and financial documents.
- Make the interface calm, clear, consistent and usable on mobile.

## Suggested implementation

Treat these documents as the design source of truth. Build reusable components and tokens before creating every page. Do not create a different visual style for each module.

The visual values in this pack are a proposed starting point. Review them with the team and adjust only through deliberate design-system decisions.
