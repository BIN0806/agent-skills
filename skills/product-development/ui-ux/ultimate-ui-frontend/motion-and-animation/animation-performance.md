# Animation Performance & Interruptibility

Smooth motion requires both GPU-friendly rendering and non-blocking interruptible state machines.

## 1. Compositor-Only Properties
- **Animate freely:** `transform` (`translate`, `scale`, `rotate`), `opacity`, `clip-path`, `stroke-dashoffset`, and subtle `filter: blur(...)` (`<= 20px` max; heavy blurs drop frames severely in Safari).
- **Avoid animating layout properties:** Never animate `width`, `height`, `top`, `left`, `margin`, `padding`, or `font-size`.
  - Collapse removed rows via FLIP `transform`.
  - Animate accordions/expanders cleanly via CSS Grid `grid-template-rows: 0fr -> 1fr` (or bounded `transform`).
  - Animate dynamic rotating-word slots using measured explicit container targets sparingly.
- **Targeted `will-change`:** Apply `will-change: transform` *only* on elements experiencing a 1px GPU/CPU handoff shimmer during animation—never blanket every element with `will-change`, which wastes GPU memory.

## 2. Interruptibility & Non-Blocking Input
- **Never block input while animating:** Users must be able to reverse a menu, close a drawer, or scroll immediately mid-transition.
- **CSS transitions & springs for reversible UI:** CSS transitions and spring engines (`Motion`, `React Spring`) redirect smoothly from their current interpolated velocity/position when toggled mid-flight.
- **Avoid `@keyframes` on toggleable elements:** Keyframe animations snap back to `0%` when reversed; reserve `@keyframes` exclusively for non-interruptible one-shots, spinners, and progress indicators.

## 3. Canvas, Loops & Offscreen Budgets
- **Ambient sine loops:** Drive subtle ambient floats (`<= ±10px`, `1–3%` scale) via continuous sine phases rather than keyframe turnarounds, and **always pause loops off-screen** via `IntersectionObserver`.
- **Canvas rules:** Cap DPR at `2`, read pixel buffers once on load, never call `getImageData` inside `requestAnimationFrame`, and run heavy procedural updates at `8–12 fps` rather than `60 fps`.
- **Check busy-thread transitions:** Shared-element moves firing while JS fetches or renders next views should run in CSS/WAAPI so main-thread work never stutters them.
