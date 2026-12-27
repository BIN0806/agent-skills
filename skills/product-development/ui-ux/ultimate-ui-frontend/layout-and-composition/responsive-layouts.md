# Responsive Layouts & Directional Adaptation

Adapting between desktop (`1440×900`), tablet, and phone (`390×844`) requires rethinking layout topology and input ergonomics—not shrinking desktop pixels down proportionally.

## Viewport Adaptation Rules

- **Phone (`390×844`):**
  - Stack multi-column grids in logical reading order; keep the headline, primary action, and core focal crop within the opening `844px` viewport.
  - Halve thick borders, heavy offset shadows, corner notches, and steep tilts (`-13deg -> -7deg`).
  - Simplify dense data tables/previews (fewer columns, stacked summaries) rather than shrinking text below `11–12px` (body stays `>= 16px`).
  - Prefer bottom sheets over cramped desktop dropdown menus; never block pinch zoom (`user-scalable=no`).
- **Safe Areas & Scroll Containment:** Apply `env(safe-area-inset-*)` on full-bleed mobile screens, keep `overscroll-behavior: contain` on modals/drawers, and eliminate horizontal overflow.
- **RTL & Internationalization:** Use CSS logical properties (`margin-inline`, `padding-inline`, `inset-inline`, `text-align: start/end`), set `dir="rtl"` and `lang` accurately, and mirror directional arrows and spatial transitions.

See [`../upstream/ui-frontend/03-layout-spacing-composition/responsive-and-rtl-adaptation.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/03-layout-spacing-composition/responsive-and-rtl-adaptation.md) for touch targets and RTL centering caveats.
