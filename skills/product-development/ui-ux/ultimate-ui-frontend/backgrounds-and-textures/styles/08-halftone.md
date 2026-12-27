# 08 — Halftone

**Visual Description:** Print-inspired dot matrices where evenly spaced ink circles grow or shrink in radius to express continuous tonal shading—evoking risograph posters, newsprint, and screen-printed zines.

## Appropriate Product Contexts
- Publishing platforms, creative agencies, music/culture sites, retro print e-commerce, expressive editorial illustrations.

## Implementation Approaches
- **CSS Radial Dot Screen (Gradient Fade):**
  ```css
  background-image: radial-gradient(currentColor 1.2px, transparent 1.2px);
  background-size: 8px 8px;
  mask-image: linear-gradient(180deg, #000 0%, transparent 85%);
  ```
- **Canvas Luminance-Radius Halftone:** Sample a loaded image once on an offscreen grid (`cell = 6–10px`), compute luminance `L`, and draw crisp vector `ctx.arc(..., r = L * cell / 2)` circles in one ink color over paper background (`heydamir/unslop` `effects.md`).

## Compatible Overall Aesthetics
- **Grunge**, **Swiss design**, **Memphis**, **Victorian**, **Editorial**.

## Contrast Considerations
- Never place small readable body prose directly across dense halftone dots; restrict halftones to illustration frames, hero corners, or faded divider bands.

## Performance Considerations
- Compute image-driven halftone dots **once on image load**, never per animation frame. Static CSS radial dot screens paint effortlessly.

## Common Implementation Mistakes
- Choosing sub-`4px` grid spacing that causes harsh moiré aliasing on standard non-Retina monitors.
- Mixing bright CMYK overlapping dots under interactive UI buttons, making hover/focus states illegible.

## References & Preview
- Canvas halftone reference: [`heydamir/unslop` `effects.md`](https://github.com/heydamir/unslop/blob/main/skills/unslop/references/effects.md) (`CC BY 4.0`)
- Gallery specimen: [`../../gallery/index.html#texture-08`](../../gallery/index.html)
