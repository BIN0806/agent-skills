# Mobile Applications Playbook

**Primary User Objective:** Accomplish focused tasks comfortably with one hand under variable network and viewport conditions (`Operate` / `Persuade`).

## Recommended Information Hierarchy
1. **Top Context Bar (Compact):** Concise title, back affordance top-left (plus left-edge swipe back on iOS), primary filter/search.
2. **Focused Single-Column Flow:** One primary decision or task per screen (`<= 4` chunks); bottom sheets replace nested desktop popovers.
3. **Thumb-Zone Navigation & Primary CTA:** Place primary triggers and bottom tabs cleanly within comfortable lower-screen thumb reach, respecting `env(safe-area-inset-bottom)`.

## Layout, Aesthetics, Type & Spacing
- **Layout:** Single-column vertical stack, horizontal card rails showing **`~3.5` items** (`scroll-snap-type: x mandatory`) so cut-off cards signal horizontal scroll (`Illusion of completeness`).
- **Aesthetics:** Halve desktop borders, corner notches, heavy shadows, and tilts (`design-styles` phone rules); reserve background textures cleanly away from scrolling list items.
- **Typography & Spacing:** Minimum `16px` body font (`>= 11–12px` micro-labels), `>= 44×44pt` Apple / `48×48dp` Material touch hit targets (`Fitts's Law`).
- **Motion Intensity:** Fluid & gesture-driven—`1:1` direct pointer/finger tracking during drag, `0.998/ms` inertial decay, rubber-banding past edges, fling-to-dismiss sheets (`> 25%` or `0.4px/ms`), zero hover-only disclosures.

## Key Components & Accessibility
- Bottom sheets with visible drag handle signifier + accessible close button, `touch-action: manipulation`, safe-area padding, `prefers-reduced-motion` crossfades, instant optimistic toggles + offline/retry handling.

## Common Mistakes
- Gating menus or tooltips behind `:hover`, shrinking desktop multi-column tables below `11px`, sticky hover states after taps, blocking pinch zoom (`user-scalable=no`), neglecting `safe-area-inset`.

## Routing & Review Criteria
- **Local directories:** [`../interaction-design/gestures.md`](../interaction-design/gestures.md), [`../layout-and-composition/responsive-layouts.md`](../layout-and-composition/responsive-layouts.md), [`../frontend-engineering/responsive-design/`](../frontend-engineering/responsive-design/README.md).
- **Upstream references:** [`responsive-and-rtl-adaptation.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/03-layout-spacing-composition/responsive-and-rtl-adaptation.md), [`charles-ux-animation`](https://github.com/LemonFace0309/charles-skills/tree/main/skills/design/charles-ux-animation) (drag/sheet/fling recipes).
- **Final Review:** Inspected at `390×844`, edge-tap tested on all `44px` controls, swipe/tap fallback verified, zero sideways scroll.
