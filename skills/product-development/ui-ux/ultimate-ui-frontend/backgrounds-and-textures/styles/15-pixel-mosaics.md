# 15 — Pixel Mosaics

**Visual Description:** Quantized square color tiles arranged on an exact integer lattice—producing vibrant retro tile mosaics, pixel-art terrain bands, or pixelated privacy/depth transitions.

## Appropriate Product Contexts
- Indie games, digital art tools, retro creative software, interactive hero badges, playful web experiments.

## Implementation Approaches
- **Crisp SVG Tile Grid:** Render `<rect>` blocks with `shape-rendering="crispEdges"` snapped to a consistent pixel unit (`8px` or `12px`) from a curated 5–7 color flat palette (`design-styles/SKILL.md` Pixel art).
- **Canvas Image Mosaic:** Sample a source scene into `N x M` averaged color blocks once on load and render solid squares with optional `1px` grout gap.

## Compatible Overall Aesthetics
- **Pixel art**, **Y2K**, playful **Memphis**.

## Contrast Considerations
- Busy multi-color mosaics destroy foreground legibility; isolate prose inside solid flat notched panels (`#fff3d6` or `#141218`) with `>= 4.5:1` text contrast.

## Performance Considerations
- Static Canvas or simplified SVG `<rect>` arrays render cleanly; avoid creating thousands of individual DOM `<div>` nodes for mosaic tiles.

## Common Implementation Mistakes
- Mixing anti-aliased blurred gradients or soft `12px` rounded corners on top of sharp pixel mosaics—keep geometry stepped consistently.
- Varying pixel sizes across the same viewport.

## References & Preview
- Gallery specimen: [`../../gallery/index.html#texture-15`](../../gallery/index.html)
- Pixel Art system recipe: [`../../upstream/ui-frontend/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md)
