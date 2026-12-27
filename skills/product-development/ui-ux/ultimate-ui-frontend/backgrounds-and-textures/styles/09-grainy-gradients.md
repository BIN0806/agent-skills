# 09 — Grainy Gradients

**Visual Description:** Smooth, diffused multi-point color fields layered with crisp fine film or print grain that eliminates sterile digital smoothness and color-stop banding.

## Appropriate Product Contexts
- Creative SaaS landing heroes, brand storytelling, design portfolios, music/editorial cards.

## Implementation Approaches
- **Diffused Color Mesh + SVG Noise Overlay:** Layer 2–3 calm subject-grounded radial gradients (e.g., sage/amber/ivory or deep sea/slate) beneath an SVG `feTurbulence` (`baseFrequency="0.75"`, `numOctaves="3"`) layer set to `mix-blend-mode: overlay` or `soft-light` at `6–12%` opacity.
- **Anti-Slop Color Selection:** Pull colors directly from the product's physical world rather than defaulting to purple-to-cyan gradients.

## Compatible Overall Aesthetics
- **Ethereal**, **Editorial**, restrained modern brand launches.

## Contrast Considerations
- Verify `>= 4.5:1` contrast across the *brightest* and *darkest* points behind any overlaid headline; anchor text on a calm zone of the gradient rather than crossing vivid saturated seams.

## Performance Considerations
- Pre-render the grain pattern (`160x160` SVG/PNG) and keep `mix-blend-mode` on a static pseudo-element without animating `filter` properties.

## Common Implementation Mistakes
- Defaulting to purple-to-blue-to-pink grainy gradients (strong AI-slop tell).
- Applying grainy gradients across every card and button instead of reserving them for one calm hero backdrop.

## References & Preview
- Anti-slop color guidance: [`../../anti-ai-slop/visual-anti-patterns.md`](../../anti-ai-slop/visual-anti-patterns.md)
- Gallery specimen: [`../../gallery/index.html#texture-09`](../../gallery/index.html)
