# 05 — Speckled Graphite

**Visual Description:** Matte carbon-pencil and mineral-speckle texture sitting over cool charcoal, slate, or warm drafting paper—reminiscent of finely textured anodized metal or heavy graphite dust.

## Appropriate Product Contexts
- Precision engineering tools, IDE/terminal marketing, industrial hardware, fintech dashboards (hero banners or device backdrops), dark-mode portfolios.

## Implementation Approaches
- **Dual-Scale Mineral Speckle:** Combine a base subtle `1–2%` tonal vertical gradient (`#18191c` to `#121316`) with a fine monochrome noise tile (`256x256` SVG/Canvas speckles mixing sparse light `#ffffff` at `3%` and dark `#000000` at `6%` alpha).
- **Light Graphite Paper Mode:** Sparse dark `#1c1e24` micro-specks (`2–4%`) over `#edece8` stone paper.

## Compatible Overall Aesthetics
- **Conceptual sketch**, **Swiss design**, **Grunge** (when amplified), dark technical minimalism.

## Contrast Considerations
- Graphite's strength is low noise variance—keep speckle contrast subtle so `12–16px` UI copy and hairline borders (`rgba(255,255,255,0.08)`) read cleanly without shimmering.

## Performance Considerations
- Very cheap when baked into a repeating CSS background tile (`background-size: 180px 180px`); avoid live per-frame canvas generation.

## Common Implementation Mistakes
- Scaling noise up (`background-size: 600px`) until individual pixels look blurry rather than mineral crisp.
- Mixing warm brownish noise speckles over cool slate dark mode.

## References & Preview
- Gallery specimen: [`../../gallery/index.html#texture-05`](../../gallery/index.html)
- Dark surface elevation: [`../../color-and-surfaces/light-and-dark-mode.md`](../../color-and-surfaces/light-and-dark-mode.md)
