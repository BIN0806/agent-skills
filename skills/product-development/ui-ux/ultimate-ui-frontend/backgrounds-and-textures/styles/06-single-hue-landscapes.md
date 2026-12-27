# 06 — Single-Hue Landscapes

**Visual Description:** Atmospheric layered silhouettes—mountain ridges, dunes, coastal cliffs, or horizon planes—rendered strictly within a single monochromatic hue ramp from mist-tinted sky to deep foreground shadow.

## Appropriate Product Contexts
- Outdoor & travel brands, climate/terrain telemetry, serene productivity apps, luxury editorial storytelling, quiet developer launches.

## Implementation Approaches
- **Layered SVG Horizon Planes:** Stack 4–6 smooth Bezier terrain paths (`<path>`) using stepwise lightness values in one OKLCH hue (`oklch(0.88 0.03 230)` sky -> `oklch(0.24 0.05 230)` foreground ridge) separated by subtle atmospheric mist (`linear-gradient` fade at ridge bases).
- **Monochrome Matte Photography:** Desaturate terrain imagery and tint via CSS `mix-blend-mode: color` or SVG `feColorMatrix` duotone inside one hue family.

## Compatible Overall Aesthetics
- **Luxury typography**, **Wabi-sabi**, **Ethereal**, calm **Editorial**.

## Contrast Considerations
- Place headlines in the open upper mist/sky zone and anchor dark foreground UI over the deepest base ridge (or vice versa) so contrast stays `>= 4.5:1` across the seam.

## Performance Considerations
- Pure vector SVG terrain paths render crisp at any DPI in `< 4 KB` with zero raster network cost.

## Common Implementation Mistakes
- Introducing multi-hue sunsets that break single-hue calm.
- Adding heavy scroll parallax across every ridge layer that triggers nausea or layout jitter; keep layers static or restrict gentle parallax strictly to `@media (prefers-reduced-motion: no-preference)`.

## References & Preview
- Gallery specimen: [`../../gallery/index.html#texture-06`](../../gallery/index.html)
- Duotone CSS/SVG technique: [`heydamir/unslop` `effects.md`](https://github.com/heydamir/unslop/blob/main/skills/unslop/references/effects.md)
