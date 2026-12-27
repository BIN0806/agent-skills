# 12 — Paper Texture

**Visual Description:** Subtle matte warm-ivory or cotton-rag paper surface combining fine organic grain, faint fiber flecks, and gentle edge shading—evoking archival stationery, newsprint, or museum book stock.

## Appropriate Product Contexts
- Long-form reading, journalism, publishing, craft stationery, architectural portfolios, specialty food/beverage sites.

## Implementation Approaches
- **Subtle Cotton-Paper SVG Overlay:** Place a light warm canvas (`#f6f3ec` or `#f3e9d6`) under a `3–6%` opacity SVG `feTurbulence` + `feDiffuseLighting` (or `256x256` seamless tile) noise layer with `pointer-events: none`.
- **Edge Vignette / Torn Backing:** Combine with `box-shadow: inset 0 0 90px rgba(60,40,20,0.06)` for gentle archival depth, keeping body text blocks clear of heavy surface tooth.

## Compatible Overall Aesthetics
- **Swiss design**, **Scrapbook**, **Victorian**, **Wabi-sabi**, **Conceptual sketch**, warm **Editorial**.

## Contrast Considerations
- Warm paper `#f6f3ec` paired with deep charcoal ink (`#191815`) achieves `~14:1` contrast; fade heavy lighting relief out completely behind small body text (`design-styles/SKILL.md` Wabi-sabi rule).

## Performance Considerations
- Avoid dynamic full-viewport `feDiffuseLighting` SVG filters on low-power phones during scroll—bake to a small static repeating pattern tile (`192x192`).

## Common Implementation Mistakes
- Using dingy yellowish-beige (`#e4cfa3`) with loud grunge contrast that drops body contrast or feels muddy.
- Applying paper texture inside dense SaaS data dashboards where crisp neutral surfaces belong.

## References & Preview
- Gallery specimen: [`../../gallery/index.html#texture-12`](../../gallery/index.html)
- Tactile style pairings: [`../../aesthetics/style-combinations.md`](../../aesthetics/style-combinations.md)
