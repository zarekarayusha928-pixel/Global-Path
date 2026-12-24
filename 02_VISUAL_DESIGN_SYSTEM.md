# Visual Design System

This is the proposed visual foundation for GlobalPath. Use the same tokens across all pages.

## Brand direction

**Personality:** Calm, capable, trustworthy, modern, encouraging and globally minded.

Avoid:
- Loud gradients on every section
- Excessive glassmorphism
- Heavy shadows
- Too many accent colours
- Oversized marketing headings inside dashboards
- Dense tables without filters or clear hierarchy
- Decorative icons that do not help understanding

## Colour tokens

Use semantic tokens rather than hard-coding colours throughout components.

| Token | Suggested value | Usage |
|---|---|---|
| `brand-900` | `#123047` | Deep navy, primary brand text and dark sections |
| `brand-700` | `#1D5572` | Primary interactive colour |
| `brand-600` | `#26708D` | Hover / active primary |
| `teal-600` | `#168C83` | Secondary accent, positive progress |
| `background` | `#F7F9FB` | App background |
| `surface` | `#FFFFFF` | Cards, panels and forms |
| `surface-muted` | `#EEF3F6` | Subtle section backgrounds |
| `text-primary` | `#172B3A` | Main text |
| `text-secondary` | `#5E6F7D` | Supporting text |
| `border` | `#DCE5EA` | Dividers and outlines |
| `success` | `#237A57` | Successful states |
| `warning` | `#A96716` | Caution and pending states |
| `danger` | `#B54747` | Errors and destructive actions |
| `info` | `#286A9B` | Informational states |

Check contrast before release. Do not rely on colour alone to communicate status.

## Typography

Use a clean sans-serif family such as **Inter** or **Manrope**. Use one family consistently unless there is a strong reason not to.

Suggested scale:
- Display: 40–48 px, bold, marketing pages only
- H1: 32 px / 1.2 line height
- H2: 24 px / 1.3
- H3: 20 px / 1.35
- Body: 16 px / 1.5
- Small: 14 px / 1.45
- Caption: 12–13 px / 1.4

Use sentence case for headings and buttons. Avoid all-caps labels except short data labels.

## Spacing

Use a consistent 4 px base scale:
`4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80`.

- Card padding: 20–24 px desktop; 16 px mobile.
- Form field gap: 16–20 px.
- Section gap: 40–64 px.
- Dense dashboard content: 16–24 px between groups.

## Layout

- Use a centred content container with a maximum width around 1200–1280 px.
- Keep long-form reading widths around 680–760 px.
- Use a 12-column grid on desktop where useful.
- Keep dashboard side navigation stable and content area flexible.
- Avoid stretching paragraphs across the full viewport.

## Shape and elevation

- Small controls: 8 px radius.
- Cards and panels: 12–16 px radius.
- Modal/dialog: 16 px radius.
- Use subtle borders as the default separation method.
- Reserve shadows for floating menus, dialogs and elevated surfaces.

## Buttons

- Primary: filled brand colour; one primary action per region.
- Secondary: neutral surface with border.
- Tertiary: text button for low-emphasis actions.
- Destructive: danger styling and confirmation when irreversible.
- Disabled: visibly disabled and not presented as an active option.

Buttons need hover, focus-visible, pressed, loading and disabled states.

## Icons and imagery

- Use one consistent outline icon family, such as Lucide.
- Keep icon sizes consistent: 16 px inline, 20 px standard, 24 px feature.
- Use authentic, diverse student and campus imagery sparingly.
- Avoid generic stock photos as decoration in every card.
- Provide meaningful alt text for informative images; empty alt text for purely decorative images.

## Data visualisation

- Use charts only when they make a comparison or trend easier to understand.
- Label axes, units, time periods and data sources.
- Distinguish estimates from official figures.
- Include a text/table alternative for important chart information.

## Dark mode

Do not implement dark mode until the light theme is consistent and tested. If added, define semantic dark tokens rather than inverting colours automatically.
