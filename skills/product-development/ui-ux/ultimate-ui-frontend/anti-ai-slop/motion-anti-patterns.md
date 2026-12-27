# Motion Anti-Patterns

Automated UIs frequently bolt on noisy, lagging, or gratuitous animations that irritate daily users and fail accessibility tests.

## Common Tells & Fixes

1. **Unprompted looping motion (`animate-pulse`, `animate-ping`, floating cards, blinking cursors):**
   - *Fix:* Remove idle bobs, breathing glows, pulsing badges, and shimmering hero text. Motion answers user interaction or marks genuine live telemetry—never decorative wallpaper.
2. **Uniform fade-and-slide-up on every scroll section (`impeccable` tell):**
   - *Fix:* Commit to **one** authored focal moment (or genuine product feedback) instead of slapping `opacity: 0 -> 1, translateY(20px -> 0)` on every card and heading. Never leave text stuck at `opacity: 0` if JS errors (`content-hidden-at-rest`).
3. **Animating `transition: all` or layout properties (`width`, `height`, `top`, `left`, `margin`):**
   - *Fix:* Explicitly list `transform`, `opacity`, `background-color`, and `border-color`—never `transition: all` (which causes theme switches and layout updates to hitch).
4. **Over-slow UI & bouncy default springs (`bounce-easing`):**
   - *Fix:* Keep hover/press `100–150ms`, menus/popovers `150–250ms`, modals `200–300ms` (with faster exits), and use a crisp exponential `ease-out` (`cubic-bezier(0.32, 0.72, 0, 1)`) instead of bouncy rubber defaults.
5. **Animating keyboard actions & all-day navigation:**
   - *Fix:* Arrow keys, `Tab`, `⌘K`, and high-frequency sidebars update instantaneously (`0ms`).
6. **Non-interruptible keyframes & hover flicker:**
   - *Fix:* Use interruptible CSS transitions/springs on reversible controls; keep `:hover` on a stationary parent wrapper when lifting inner card surfaces; ignore `prefers-reduced-motion`? Never—degrade cleanly to short fades (`<MotionConfig reducedMotion="user">`).
