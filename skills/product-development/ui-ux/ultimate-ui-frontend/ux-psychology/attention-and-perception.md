# Attention, Waiting & Perception

Perceived speed matters as much as raw backend latency. Manage attention intentionally so the interface feels responsive, trustworthy, and clear.

## Response & Waiting Thresholds

| Elapsed Wait | Human Perception | Required Pattern |
|---|---|---|
| **`<= 100 ms`** | Instantaneous | Immediate press state (`0.97` scale or surface shift), optimistic UI update |
| **`100–400 ms`** | **Doherty Threshold** | Normal flow stays unbroken; never block input without visible acknowledgment |
| **`300 ms – 1 s`** | **Spinner Delay** | Wait **`~300 ms`** before showing a spinner so fast responses never flash; once visible, keep up **`>= 500 ms`** to prevent strobe flicker |
| **`1 s – 10 s`** | **Flow Boundary** | Full-page loads -> geometry-matched **skeleton screens** (`160 ms ease-out` fade-in; disable shimmer under reduced motion); single modules -> fast spinner (`labor illusion`: surface real active steps `"Checking flights"` at ~1/s, never fake artificial delays) |
| **`> 10 s`** | **Attention Limit** | Determinate progress bar showing `%`, amount done, rounded ETA (`"About 12s left"`), and a **Cancel** button; progress never moves backwards |

## Directing Attention & Preventing Change Blindness

- **Change Blindness:** Users overlook updates far from their cursor (e.g., top-right cart badge). When critical, carry the eye with a `~400ms` curved arc copy shrinking to `0.4` into the target followed by a single `1 -> 1.16 -> 1` badge bump—or surface inline confirmation directly next to the clicked control, paired with an `aria-live="polite"` announcement.
- **Exaggerated Feedback Restraint:** Save bold emphasis (e.g., `360ms` wrong-password horizontal shake or celebratory heart burst) strictly for high-stakes errors or rare milestones—never routine clicks.
- **Avoid Layout Jumps & Flip-Flops:** Keep existing cached content visible while refreshing in background; never render a default icon (e.g., unstarred bookmark) that flips once async data lands.

See [`../upstream/ui-frontend/01-design-principles-ux-psychology/perception-waiting-and-feedback.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/01-design-principles-ux-psychology/perception-waiting-and-feedback.md).
