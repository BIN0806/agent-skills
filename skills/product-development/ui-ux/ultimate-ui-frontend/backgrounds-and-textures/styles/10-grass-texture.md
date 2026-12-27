# 10 — Grass Texture

**Visual Description:** Directional organic botanical fiber texture evoking woven sea-grass, dry meadow turf, or fine pressed botanical paper fibers—bringing tactile outdoor earthiness without photographic busyness.

## Appropriate Product Contexts
- Botanical/horticulture brands, eco-packaging, outdoor hospitality, golf/trail platforms, natural homegoods.

## Implementation Approaches
- **Directional Fiber SVG / CSS Layer:** Combine thin vertical/slightly angled (`±8deg`) layered short SVG fiber paths (`stroke-opacity: 0.08–0.16`) across a muted meadow olive or dried straw base (`#d8d4b8` or `#2c3a28`).
- **Organic Matte Raster:** Soften high-resolution photographic grass into a desaturated, low-variance duotone matte so foreground cards and headings remain calm.

## Compatible Overall Aesthetics
- **Bohemian**, **Wabi-sabi**, **Scrapbook**, organic editorial.

## Contrast Considerations
- Raw photographic grass has sharp high-frequency light/dark blade contrast that ruins text legibility; always reduce dynamic range or mount prose on solid linen/cream cards (`>= 4.5:1`).

## Performance Considerations
- Keep procedural grass blade counts low (`< 200` instanced paths inside a small repeating `<pattern>`) or ship a pre-compressed `WebP` tile.

## Common Implementation Mistakes
- Dropping unedited stock lawn photos behind white hero text.
- Oversaturating neon `#00ff00` greens instead of realistic botanical sage, olive, or dry straw tones.

## References & Preview
- Gallery specimen: [`../../gallery/index.html#texture-10`](../../gallery/index.html)
- Contrast isolation: [`../../color-and-surfaces/contrast.md`](../../color-and-surfaces/contrast.md)
