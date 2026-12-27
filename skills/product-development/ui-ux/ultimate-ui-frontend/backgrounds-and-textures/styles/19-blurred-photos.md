# 19 — Blurred Photos

**Visual Description:** Authentic subject photography softened with large-radius Gaussian blur (`24–48px`) and a subtle tonal veil—turning complex real-world imagery into calm, cohesive color atmosphere.

## Appropriate Product Contexts
- Music/podcast players (album art aura), hospitality/travel hero backdrops, luxury retail, calm onboarding screens.

## Implementation Approaches
- **Pre-Blurred or Bounded CSS Backdrop:** Apply `filter: blur(32px) saturate(1.15); transform: scale(1.12);` (the `1.12` scale prevents pale transparent blur edge bleed inside `overflow: hidden`) topped by a semi-opaque tinted scrim (`rgba(10, 12, 16, 0.45)` or warm ivory `rgba(250, 248, 244, 0.72)`).
- **Static Pre-Rendered Low-Res Asset:** For full-page backgrounds, serve a tiny pre-blurred `WebP` (`~64px` wide upscaled cleanly) for near-instant LCP and zero runtime GPU blur cost.

## Compatible Overall Aesthetics
- **Ethereal**, **Luxury typography**, soft **Editorial**.

## Contrast Considerations
- Even blurred photos contain bright highlights and dark shadows; always apply a calibrated scrim or solid ink panel ensuring `>= 4.5:1` across the whole text zone (`buried-raster` check: keep image presence legible if intended as photo, or treat purely as ambient color field).

## Performance Considerations
- Never animate `filter: blur()` on scroll; pre-blur or upscale a tiny image so paint stays instantaneous.

## Common Implementation Mistakes
- Forgetting `transform: scale(1.12)` inside an `overflow: hidden` container, leaving awkward translucent faded borders around the blurred image.
- Letting bright white photographic highlights sit directly behind white overlay copy.

## References & Preview
- Gallery specimen: [`../../gallery/index.html#texture-19`](../../gallery/index.html)
- Scrim & contrast rules: [`../../color-and-surfaces/contrast.md`](../../color-and-surfaces/contrast.md)
