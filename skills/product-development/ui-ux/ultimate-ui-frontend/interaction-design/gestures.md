# Direct Manipulation & Gestures

Custom drag, swipe, and scroll gestures must obey physical laws and always provide accessible single-tap or keyboard alternatives (`WCAG 2.2 SC 2.5.7`).

## Gesture Mechanics

- **1:1 Direct Manipulation:** While a pointer/finger is down, move the dragged surface strictly `1:1` with pointer delta from the exact grab point using pointer events (`setPointerCapture`) and `transform`—**zero easing, spring, or lerp lag during drag**. Springs and momentum engage only on release, seeded with release velocity. Clear state cleanly on `pointercancel`, `lostpointercapture`, and `blur`.
- **Rubber Banding:** Past container bounds (after a tiny dead zone), resist smoothly via diminishing return (`offset = (1 - 1 / (drag * 0.55 / size + 1)) * size`) and spring back on release rather than hitting a rigid wall.
- **Inertial Scrolling (`custom canvases/carousels`):** Measure release velocity over the final `50–100ms` and decay exponentially (`0.998/ms` normal or `0.99/ms` fast; Motion inertia defaults: power `0.8`, timeConstant `700`) with zero ease-in. Rely on native scrolling wherever possible.
- **Scroll Snap:** Use `scroll-snap-type: x mandatory` + `scroll-snap-align: start` (or `center`) on horizontal carousels, adding `scroll-snap-stop: always` when stepping sequentially; size tracks to show `~3.5` cards (`Illusion of completeness`) so users see scrollability without fade masks. Use `proximity` (never `mandatory`) on vertical sections taller than the viewport.
- **Fling-to-Dismiss Sheets:** Close when dragged past `~25%` sheet height **or** flicked downward faster than `~0.4px/ms` (Vaul defaults), inheriting release velocity into the close transition. Always include a visible close button (`44×44px`) and `Esc` handler.
- **Touch Action Hygiene:** Set `touch-action: manipulation` on interactive buttons to eliminate double-tap delay, and explicit `touch-action: pan-y` / `none` on custom drag tracks so page scrolling does not fight horizontal gestures.

See [`../upstream/ui-frontend/05-ui-patterns-interaction-copy/touch-pointer-and-direct-manipulation.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/05-ui-patterns-interaction-copy/touch-pointer-and-direct-manipulation.md).
