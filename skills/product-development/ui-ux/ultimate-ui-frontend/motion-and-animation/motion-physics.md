# Motion Physics & Disney's 12 Principles for UI

Applying classical animation craft from *The Illusion of Life* alongside modern spring physics makes digital objects feel cohesive rather than mechanical.

## Classical Principles Applied to Software

| Principle | Practical UI Implementation | Numeric Guardrails & Limits |
|---|---|---|
| **Slow In, Slow Out** | Exponential deceleration (`cubic-bezier`) or spring physics | Zero linear motion except spinners/marquees |
| **Squash & Stretch** | Area-preserving impact flex (`scaleX * scaleY ~ 1`, e.g., `1.1 × 0.9`) on playful physical toggles, likes, or dragged badges | `80–150ms` settle (`<= 250ms`); small round thumbs `<= 1.3 × 0.85`, larger items `<= 15%`. **Never squash text, numbers, or inputs** |
| **Anticipation** | Brief reverse wind-up before a major launch/throw | `60–200ms` (`5–25%` opposite travel or `scale(0.95)`); save strictly for rare moments, never ordinary buttons |
| **Follow-Through** | Inner non-text accessories (toast icon, sheet handle, avatar) settle slightly behind the parent | `20–60ms` lag or softer spring (`damping ratio 0.7–0.85`, overshoot `< 4%`); text arrives rigidly as one unit |
| **Arcs** | Diagonal moves `> 40px` across both X and Y follow a curved trajectory by assigning distinct X/Y easings or a `10–20%` path bulge | Scale mid-air peak `<= 1.3` with growing drop shadow (`0 2px 4px -> 0 24px 32px`); 1-axis drawers stay straight |
| **Secondary Action** | Quiet supporting flourish (heart fill + counter tick, ring pulse `1 -> 1.4` fade) | Starts within `100ms` of primary, moves `<= 1/3` as much; delete if it competes for attention |
| **Pose-to-Pose** | Author explicit start/end/state poses (`closed`, `open`, `pressed`) and let transitions/springs interpolate | Use frame-by-frame updates *only* for continuous pointer drag or scroll-linked input |
| **Solid Drawing** | True 3D depth on cards/flips (`perspective: 600–1200px`, `transform-style: preserve-3d`, `backface-visibility: hidden`), subtle `10–15deg` tilt, edge lighting | Never fake 3D flips with `scaleX`; place press scale on outer wrapper so transforms don't collide |
| **Exaggeration** | Sharp emphasis strictly for failure (`translateX` 3-cycle error shake over `300–360ms`) or peak celebration | Never apply on blur or neutral menu/tab switches |
| **Timing & Staging** | Speed conveys mass/frequency; one focal action leads while neighbors recede | See [`timing-and-easing.md`](timing-and-easing.md) and [`choreography.md`](choreography.md) |
| **Straight Ahead (Input-Driven)** | Real-time 1:1 tracking under pointer drag or scroll scrubbing | Zero easing lag during `pointermove` |
| **Appeal** | Cohesive named tokens, zero 1px jank, complete edge states | Achieved by discipline across all principles above |

## Spring Baseline (Gesture & Physics)
For elements thrown, dragged, or redirected mid-gesture (`Motion`):
`{ type: "spring", duration: 0.5, bounce: 0 }` (use `bounce: 0.1–0.3` strictly for intentionally playful physical widgets; never default everything to bouncy springs).
