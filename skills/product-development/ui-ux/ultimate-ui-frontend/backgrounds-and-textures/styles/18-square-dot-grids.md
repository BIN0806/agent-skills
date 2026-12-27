# 18 — Square-Dot Grids

**Visual Description:** Crisp Cartesian matrices of tiny square pixels (`2px × 2px` or `3px × 3px`) spaced evenly on a strict `16–24px` lattice—evoking precision plotter paper, hardware calibration mats, and digital telemetry.

## Appropriate Product Contexts
- Developer platforms, robotics/hardware telemetry, design token showcases, technical documentation headers, SaaS architecture canvases.

## Implementation Approaches
- **Pure CSS Linear-Gradient Matrix:**
  ```css
  background-image:
    linear-gradient(to right, rgba(15, 23, 42, 0.14) 2px, transparent 2px),
    linear-gradient(to bottom, transparent 14px, var(--surface) 14px);
  /* Or radial/conic pattern with sharp 2px square masks */
  ```
  Even cleaner via inline `20x20` SVG `<pattern>` containing `<rect width="2" height="2" fill="currentColor" opacity="0.18" />`.
- **Edge Fade Mask:** Combine with `mask-image: radial-gradient(circle at center, #000 35%, transparent 80%)` so dots frame focal widgets smoothly.

## Compatible Overall Aesthetics
- **Swiss design**, **Cybercore**, technical minimalism, crisp **Operate** dashboards (when masked to hero/canvas areas).

## Contrast Considerations
- Keep dot opacity `0.10–0.20` and fade behind dense text blocks so periods, commas, and `i`/`j` dots never collide visually with background dots.

## Performance Considerations
- Practically zero overhead via inline SVG `<pattern>` or CSS `conic-gradient`/`background-size`.

## Common Implementation Mistakes
- Making dots too bright (`opacity > 0.4`), causing distracting visual shimmer during vertical scroll.
- Putting square-dot grids behind every feature card regardless of brand world.

## References & Preview
- Gallery specimen: [`../../gallery/index.html#texture-18`](../../gallery/index.html)
- Layout grid alignment: [`../../layout-and-composition/grid-systems.md`](../../layout-and-composition/grid-systems.md)
