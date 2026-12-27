# 21 — Impressionist Paintings

**Visual Description:** Expressive, light-drenched painterly surfaces built from visible directional brushstrokes, dappled sunlit reflections, and harmonious broken color—capturing warmth and human craft rather than sterile vector geometry.

## Appropriate Product Contexts
- Cultural museums, botanical gardens, hospitality/culinary storytelling, artisan wine/food brands, bespoke creative portfolios.

## Implementation Approaches
- **Curated / Generated Painterly Hero Canvas:** Use an authored or permitted painterly illustration wide enough to reserve calm open brushwork (sky, shadow water, or linen wall) under typography, paired with HTML UI controls.
- **Procedural Canvas Brushstrokes (Lightweight Demo):** Stamp short angled rounded strokes (`ctx.ellipse` / stroked curves) sampled from a calm 4–6 color sunlit palette once on mount, keeping directional light consistent.

## Compatible Overall Aesthetics
- **Bohemian**, **Surrealism**, warm **Editorial**.

## Contrast Considerations
- Directional brushstrokes introduce local hue/lightness jitter; mount navigation and paragraphs inside solid cream/parchment cards (`>= 4.5:1`) or over genuinely calm painted sky zones.

## Performance Considerations
- Render painterly artwork as a static pre-compressed `WebP`/`AVIF` hero image (`width`/`height` set, `fetchpriority="high"`) rather than executing heavy canvas brushstroke loops at runtime.

## Common Implementation Mistakes
- Using copyrighted museum or artist paintings without public-domain/CC0 verification or licensing clearance.
- Overlaying glassmorphic SaaS pricing tables across vibrant sunlit paintings where contrast breaks.

## References & Preview
- Gallery specimen: [`../../gallery/index.html#texture-21`](../../gallery/index.html)
- Hero composition & artwork rules: [`../../aesthetics/art-direction.md`](../../aesthetics/art-direction.md)
