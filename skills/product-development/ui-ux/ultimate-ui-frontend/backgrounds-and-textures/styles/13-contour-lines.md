# 13 — Contour Lines

**Visual Description:** Flowing topographic elevation isolines or concentric acoustic wave lines—clean thin vector strokes tracing smooth terrain ridges or mathematical saddle contours.

## Appropriate Product Contexts
- Geospatial mapping, outdoor/trail equipment, environmental/climate tech, acoustic modeling, scientific visualization heroes.

## Implementation Approaches
- **Static Vector Topographic SVG:** Generate smooth nested cubic Bezier contour loops (or marching-squares isolines from a 2D Perlin/simplex field) with hairline strokes (`stroke-width: 1–1.25px`, `stroke-opacity: 0.12–0.22`) and major index contours slightly emphasized (`0.25–0.35` opacity).
- **Masked Corner Placement:** Mask contours with a radial gradient so lines flow cleanly behind an edge or graphic rather than competing with center-page forms.

## Compatible Overall Aesthetics
- **Conceptual sketch**, **Swiss design**, **Wabi-sabi**, technical minimalism.

## Contrast Considerations
- Keep stroke opacity subtle (`<= 0.2`) behind interactive text or reserve clean empty sky inside the contour map where headlines sit.

## Performance Considerations
- Export static simplified `<path>` strings (`< 30` paths total); avoid recomputing marching-squares polygons on every resize or animation frame.

## Common Implementation Mistakes
- Rendering hundreds of jagged dense polyline segments that create visual moiré and bloated DOM weight.
- Animating all contour paths continuously as decorative noise.

## References & Preview
- Gallery specimen: [`../../gallery/index.html#texture-13`](../../gallery/index.html)
- Spatial layout guidance: [`../../layout-and-composition/grid-systems.md`](../../layout-and-composition/grid-systems.md)
