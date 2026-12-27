# 04 — Water Ripples

**Visual Description:** Concentric or directional fluid surface wave rings distorting specular light and subtle refraction lines across calm water or liquid-mercury surfaces.

## Appropriate Product Contexts
- Wellness and mindfulness apps, marine/hydrology platforms, ambient creative portfolios, tactile interactive hero canvases.

## Implementation Approaches
- **Static Concentric Vector Caustics:** Layered translucent radial/elliptical SVG strokes and soft `feTurbulence` + `feDisplacementMap` refraction over a calm tonal backdrop.
- **Interactive 2D Heightfield / GLSL Ripple:** Damped wave equation on pointer click/move (emitting soft expanding rings), capping pixel resolution and pausing off-screen via `IntersectionObserver`.

## Compatible Overall Aesthetics
- **Ethereal**, **Surrealism**, calm organic minimalism.

## Contrast Considerations
- Water caustics produce bright specular streaks; keep background luminance within a narrow tonal window (`<= 12%` delta behind text) so typography maintains `>= 4.5:1`.

## Performance Considerations
- Restrict live displacement/shader canvases to `dpr <= 2`, pause via `IntersectionObserver`, and provide a crisp static ripple frame when `prefers-reduced-motion: reduce` is active.

## Common Implementation Mistakes
- Triggering aggressive continuous full-screen wobbling that induces motion sickness or obscures clickable buttons.
- High-contrast white caustic lines colliding directly behind thin body text.

## References & Preview
- Gallery specimen: [`../../gallery/index.html#texture-04`](../../gallery/index.html)
- Reduced-motion rules: [`../../motion-and-animation/reduced-motion.md`](../../motion-and-animation/reduced-motion.md)
