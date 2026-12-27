# Breakpoints, Container Queries & Touch Ergonomics

## Viewport & Container Adaptation
- Test consistently at **`1440×900` (desktop)**, **tablet (`~768px`)**, and **`390×844` (mobile)**—reorganizing multi-column tracks into single-column reading flow rather than scaling pixels down.
- Use CSS Container Queries (`@container`) on reusable cards/widgets so components respond to parent column width regardless of viewport breakpoints.
- Ensure zero unintentional horizontal scrollbars (`overflow-x`), `min-w-0` on flex/grid text children so `truncate` / `break-words` actually wrap, and `env(safe-area-inset-*)` padding on full-bleed mobile bars.
- Never ship `<meta name="viewport" content="user-scalable=no">` or `maximum-scale=1`.

## Touch & Pointer Separation
- Gate hover visual transforms strictly behind `@media (hover: hover) and (pointer: fine)` (Tailwind v4's `hover:` checks `hover: hover`) so mobile taps never leave sticky hover states.
- Set `touch-action: manipulation` on buttons/tabs to eliminate tap delay, and explicit `touch-action` on custom drag sliders/carousels.
- Enforce `44×44px` hit areas (`48dp` Material, `24px` WCAG floor) via pseudo-element padding when icons stay compact.
- Handle `pointercancel`, `lostpointercapture`, and `blur` cleanly on custom pointer interactions.
