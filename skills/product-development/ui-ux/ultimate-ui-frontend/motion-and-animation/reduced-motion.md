# Reduced Motion Accessibility (`prefers-reduced-motion`)

Respecting `prefers-reduced-motion: reduce` prevents vestibular discomfort and motion sickness without erasing essential state feedback.

## Core Degradation Rules

1. **Preserve meaning—never blindly set `animation-duration: 0.01ms` globally:**
   - Replace spatial travel (`translate`), zooms (`scale`), flips (`rotate`), and multi-axis arcs with crisp **`150–200ms` opacity crossfades** or instant state swaps so users still see what opened, closed, or updated.
   - Replace odometer digit rolling with an instant tabular number update.
   - Replace kinetic headline splits (`text-animations`) with their settled final readable text immediately.
2. **Stop all unrequested & continuous motion:**
   - Halt parallax scrolling, smooth-scroll hijacking, marquee tickers, shimmer sweeps on skeleton screens, and ambient background loops (freeze looping visuals on their clearest frame).
   - Provide visible pause/stop controls on any autoplay animation or video lasting `> 5s`.
3. **Keep active work indicators visible:**
   - A frozen progress bar or frozen spinner looks like a crashed app—keep clean progress bars advancing accurately and subtle non-vestibular status feedback clear.
4. **Configure Motion library defaults explicitly:**
   - Wrap React apps using `Motion` (`framer-motion`) in `<MotionConfig reducedMotion="user">` at the root—its default `"never"` ignores OS reduced-motion preferences unless configured.

See [`../frontend-engineering/accessibility/`](../frontend-engineering/accessibility/README.md) for verification steps.
