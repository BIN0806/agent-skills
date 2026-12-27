# Motion & Animation

Purposeful UI motion, physical spring dynamics, spatial choreography, rendering performance, reduced-motion accessibility, and specialized kinetic typography routing.

## Activation Conditions

Read files in `motion-and-animation/` and activate [`GUIDE.md`](GUIDE.md) when:
- Implementing or reviewing component entrances, exits, popovers, modals, drawers, tabs, or page transitions.
- Tuning timing curves, springs, staggers, arcs, or drag-release physics.
- Auditing animation jank, layout thrashing, or `prefers-reduced-motion` accessibility.
- Animating headlines, counters, or expressive display text (route specifically to [`text-animation/`](text-animation/README.md)).

Do **not** activate for static layouts, palette picks, or keyboard/all-day power controls that should transition instantaneously without animation.

## Contents

- [`GUIDE.md`](GUIDE.md) — Agent Skills-compliant (`motion-and-animation`) orchestration skill integrating `charles-ux-animation`, `ux-principles`, and `text-animations`.
- [`timing-and-easing.md`](timing-and-easing.md) — Duration table, fast-closing ratios, named easing tokens, and brand-feel scaling.
- [`motion-physics.md`](motion-physics.md) — Disney's 12 animation principles mapped to UI, spring config, arcs, and 3D perspective depth.
- [`choreography.md`](choreography.md) — Frequency-of-use decision gate, staging, stagger caps, fluid morphs, and storyboards.
- [`transitions.md`](transitions.md) — Spatial model, origin awareness, shared elements (`layoutId`/`view-transition-name`), FLIP, scrims, and swap-in-place.
- [`animation-performance.md`](animation-performance.md) — Compositor-only properties, `will-change` discipline, interruptibility, and Safari/Canvas limits.
- [`reduced-motion.md`](reduced-motion.md) — Semantic `prefers-reduced-motion: reduce` degradation preserving state meaning.
- [`text-animation/`](text-animation/README.md) — Specialized sub-module routing to the 18 kinetic text animation specifications.
- [`references.md`](references.md) — Direct links to `charles-ux-animation`, upstream motion docs, DialKit, and 60fps.design.
