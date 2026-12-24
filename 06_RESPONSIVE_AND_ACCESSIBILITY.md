# Responsive Design and Accessibility

## Responsive breakpoints

Use content-driven breakpoints. Suggested starting points:
- Small mobile: up to 479 px
- Mobile: 480–767 px
- Tablet: 768–1023 px
- Desktop: 1024–1279 px
- Wide desktop: 1280 px and above

## Responsive behaviour

### Mobile
- Use a compact header and accessible navigation drawer.
- Stack cards in one column.
- Convert wide tables into labelled cards or allow intentional horizontal scrolling with clear affordance.
- Keep primary actions easy to reach without covering content.
- Use full-width form controls where appropriate.
- Avoid multi-column forms.
- Ensure dialogs fit the viewport and can scroll.

### Tablet
- Use a collapsible sidebar or top navigation.
- Use two-column card grids where space allows.
- Keep form layouts simple.

### Desktop
- Use a stable dashboard sidebar.
- Use two- or three-column content grids only when they improve scanning.
- Keep reading content constrained.
- Avoid excessive whitespace that separates related information.

## Accessibility requirements

Target WCAG 2.2 AA.

- All functionality must be keyboard accessible.
- Use visible focus indicators.
- Use semantic headings in logical order.
- Associate labels and descriptions with form fields.
- Announce validation errors and important status changes to assistive technology.
- Provide sufficient text and control contrast.
- Do not communicate status through colour alone.
- Provide text alternatives for informative images.
- Use descriptive link and button labels.
- Support browser zoom up to 200% without loss of functionality.
- Respect reduced-motion preferences.
- Avoid auto-playing media.
- Give tables captions and header associations.
- Make touch targets comfortably usable; aim for at least 44 × 44 CSS pixels where practical.

## Forms and errors

- Identify the field with an error.
- Explain how to correct it.
- Do not clear the whole form after a validation failure.
- Do not rely only on colour or an icon.
- Make required and optional fields explicit.

## Language and international use

- Avoid idioms that may not translate well.
- Keep dates unambiguous and show the relevant timezone where needed.
- Display currency codes, not only currency symbols.
- Plan layouts so longer translated labels do not break the interface.
- If right-to-left languages are introduced, implement proper direction-aware layout rather than manually reversing individual elements.
