# Instructions for AI Coding Agents and Developers

Use this document together with all other files in this folder when implementing GlobalPath.

## Primary instruction

Build a polished, consistent, accessible and responsive study-abroad platform. Follow the product principles, design tokens, component patterns, page specifications and UX flows in this documentation.

## Before writing code

1. Inspect the existing repository and identify the current framework, routing, styling and component conventions.
2. Reuse existing working code where appropriate.
3. Do not replace the project's stack or restructure the application without explaining why.
4. Identify which pages and components already exist.
5. Propose a small implementation plan before a large refactor.

## Design requirements

- Use the tokens in `02_VISUAL_DESIGN_SYSTEM.md`.
- Build reusable components from `03_COMPONENT_LIBRARY.md`.
- Follow the navigation and page requirements in `04_PAGE_AND_NAVIGATION_SPEC.md`.
- Implement the flows in `05_UX_FLOWS.md`.
- Follow responsive and accessibility rules in `06_RESPONSIVE_AND_ACCESSIBILITY.md`.
- Use the writing rules in `07_CONTENT_AND_MICROCOPY.md`.
- Check work against `08_DESIGN_QA_CHECKLIST.md`.

## Visual quality bar

The result should feel like a carefully designed modern education product:
- Strong visual hierarchy
- Calm navy/teal palette with restrained accents
- Generous but disciplined spacing
- Consistent typography
- Clear navigation
- Clean cards and forms
- Useful empty and loading states
- Subtle borders and restrained shadows
- Consistent iconography
- Responsive layouts

Do not:
- Add random gradients or bright colours.
- Use emoji as the main icon system.
- Make every section a card.
- Add fake statistics, fake testimonials or invented university data.
- Add decorative charts with made-up values.
- leave non-functional buttons or links.
- use placeholder content that looks like verified facts.
- claim that a student is eligible or a visa is likely without evidence.

## Data and trust requirements

- Keep source URL, source type, country/jurisdiction and last-checked date for changing information.
- Distinguish official facts, estimates, AI-generated explanations and student-reported experiences.
- Use realistic loading, empty, error and stale-data states.
- Never invent fees, deadlines, scores, visa rules or scholarship benefits.
- Do not send private student documents to public storage.
- Validate all inputs on the backend.

## Implementation requirements

- Use semantic HTML and accessible controls.
- Keep components small and reusable.
- Separate UI, API calls, business logic and data models.
- Avoid putting business rules inside presentation components.
- Handle API loading, error and empty states.
- Add tests for important calculations and eligibility rules.
- Use environment variables for secrets; never commit API keys.
- Do not log passwords, tokens or sensitive document contents.

## Work process

For each feature:
1. State the user problem being solved.
2. Identify the page and reusable components.
3. Define data needed and its source.
4. Implement the responsive UI.
5. Implement real interactions and API integration.
6. Add loading, empty, error and success states.
7. Test keyboard and mobile behaviour.
8. Run the QA checklist.
9. Summarize files changed and any known limitations.

## Definition of done

A feature is not complete just because it looks attractive. It must work, be responsive, be accessible, protect user data and communicate the reliability of its information honestly.
