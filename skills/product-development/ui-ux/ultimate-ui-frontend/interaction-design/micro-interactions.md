# Micro-Interactions & Tactile Feedback

Micro-interactions confirm physical responsiveness without slowing down frequent workflows.

## Patterns & Thresholds

- **Tactile Press (`0.97` rule):** Scale discrete buttons, icon buttons, and chips to `scale(0.97)` on `:active` (`100–150ms ease-out`, never below `0.95`). For wide surfaces (`> 200px`, like cards/list rows) or all-day dense toolbar controls, shift background color instead of scaling (`charles-ux-animation`).
- **Stationary Hover Wrapper:** When lifting/shifting a card on hover, listen for `:hover` on an unmoving outer wrapper and transform an inner surface (`.card:hover .card-inner { translate: 0 -2px; }`) so the box never slides out from under the cursor and flickers.
- **In-Place Icon & State Swaps:** Stack old and new icons inside one grid cell (`AnimatePresence mode="popLayout"` in Motion) and swap simultaneously (`0.3 -> 1` scale through a `2px` blur) instead of waiting for exit before entrance.
- **Per-Digit Odometer Roll:** Roll only changed digits (`font-variant-numeric: tabular-nums`, `overflow: hidden` digit columns, `~300ms` per digit, `~30ms` right-to-left stagger). Always move *all* changed digits in the numeric value's direction (including `9 -> 0` carries), never queue intermediate rapid steps, and replace with instant swap in rapid-ticking tables or under `prefers-reduced-motion`.
- **Optimistic Updates:** Reflect toggles, likes, reorders, and favorites on the very first frame; silently reconcile or roll back with a clear toast on server error.
- **Optional UI Audio:** For tactile consumer toys, launches, or audio apps, subtle sound cues (`uisfx.com`, `buttons.joshwcomeau.com`) enhance confirmation—never autoplay audio unconsented and always provide a mute/respect OS silent cues.
