# 17 — Stippled Gradients

**Visual Description:** Tonal gradients formed by organic, evenly distributed ink stipples (Poisson-disc or blue-noise dots) whose *spatial density*—rather than dot diameter—varies from sparse air to dense ink shadow.

## Appropriate Product Contexts
- Fine-art print brands, literary magazines, scientific/natural history illustrations, botanical apothecaries, architectural diagrams.

## Implementation Approaches
- **Static Blue-Noise Stipple Canvas/SVG:** Scatter uniform `1.5–2px` dots using probability proportional to target shadow density `1 - L`, producing crisp print-engraving gradations without harsh regular grid seams.
- **Multi-Pass Stipple Tile:** Export a compact seamless SVG dot pattern or lightweight masked raster vignette along section borders or illustration shadows.

## Compatible Overall Aesthetics
- **Conceptual sketch**, **Victorian**, **Swiss design**, **Wabi-sabi**.

## Contrast Considerations
- Keep stipple ink density `<= 15%` behind dark headlines on light paper (or fade stipples cleanly toward the text zone) so body prose stays crisp.

## Performance Considerations
- Generate stipple points once at build time or on initial Canvas draw; never regenerate thousands of random dots on scroll or resize.

## Common Implementation Mistakes
- Using purely uniform `Math.random()` white-noise scatter without minimum-distance spacing, causing unsightly clumping and bald patches.
- Confusing stippling (constant dot size, varying density) with halftone (constant grid spacing, varying dot size).

## References & Preview
- Gallery specimen: [`../../gallery/index.html#texture-17`](../../gallery/index.html)
- Print typography guidance: [`../../typography/readability.md`](../../typography/readability.md)
