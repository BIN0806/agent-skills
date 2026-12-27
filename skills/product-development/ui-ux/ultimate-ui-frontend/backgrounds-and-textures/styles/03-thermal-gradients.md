# 03 — Thermal Gradients

**Visual Description:** Infrared heat-map color transitions moving from cool deep indigo or slate through ember orange, amber, and electric crimson—resembling thermal imaging cameras or glowing optical heat plumes.

## Appropriate Product Contexts
- Hardware thermal telemetry, audio synthesis interfaces, climate/energy analytics, creative festival campaigns, experimental AI showcases.

## Implementation Approaches
- **Layered CSS Radial Plumes:** Stack 3–4 offset `radial-gradient` ellipses (`#120f2d` base -> `#2b3cff` -> `#ff5a1f` -> `#ffd15c` core) softened with `filter: blur(36px)` inside an `overflow: hidden` container, plus `3–5%` fine grain to prevent color banding.
- **Shader / Canvas Heat Field:** Use simplex-noise temperature mapping (`t in [0,1]`) onto a calibrated thermal palette ramp, freezing smoothly under `prefers-reduced-motion`.

## Compatible Overall Aesthetics
- **Synthwave**, **Acid graphics**, **Cybercore**, high-contrast dark **Editorial**.

## Contrast Considerations
- Infrared hues swing rapidly from dark (`#120f2d`) to bright (`#ffd15c`); keep typography in a calm dark or light region of the gradient or inside solid high-contrast surface cards.

## Performance Considerations
- Large `blur()` filters animate sluggishly if animated via `filter` directly; instead animate `transform: translate3d()` on pre-blurred static gradient layers or keep static.

## Common Implementation Mistakes
- Defaulting to cliché generic AI purple-to-pink washes and mislabeling them "thermal"—true thermal ramps pair deep cool shadows with crisp orange/amber/white heat peaks.
- Leaving visible 8-bit gradient banding without subtle dithering or noise.

## References & Preview
- Gallery specimen: [`../../gallery/index.html#texture-03`](../../gallery/index.html)
- Color roles guidance: [`../../color-and-surfaces/palettes.md`](../../color-and-surfaces/palettes.md)
