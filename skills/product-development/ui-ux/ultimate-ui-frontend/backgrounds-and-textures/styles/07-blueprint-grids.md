# 07 — Blueprint Grids

**Visual Description:** Precision architectural and engineering coordinate planes built from major and minor orthogonal hairlines—either classic cyanotype blueprint blue (`#0c3b7a` + `#ffffff`/cyan rules) or neutral technical drafting grids.

## Appropriate Product Contexts
- CAD/3D software, developer infrastructure, system architecture visuals, hardware engineering sites, structural diagrams.

## Implementation Approaches
- **Layered CSS Multi-Scale Grid:**
  ```css
  background-image:
    linear-gradient(to right, rgba(255,255,255,0.12) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(255,255,255,0.12) 1px, transparent 1px),
    linear-gradient(to right, rgba(255,255,255,0.05) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(255,255,255,0.05) 1px, transparent 1px);
  background-size: 80px 80px, 80px 80px, 16px 16px, 16px 16px;
  ```
- **Masked Focus Zone:** Pair with `mask-image: radial-gradient(ellipse at 70% 45%, #000 20%, transparent 75%)` so lines frame diagrams rather than slicing under all prose.

## Compatible Overall Aesthetics
- **Conceptual sketch**, **Swiss design**, **Constructivism**, technical minimalism.

## Contrast Considerations
- Keep grid line alpha low (`0.05–0.14`) and fade out behind body copy so hairlines never fight horizontal/vertical letter strokes (`codex-grid-background` anti-slop guard).

## Performance Considerations
- Pure CSS gradients cost virtually zero memory and paint fast on GPU.

## Common Implementation Mistakes
- Slapping an unmasked hairline grid across the entire page purely as generic "AI devtool" filler (`codex-grid-background`). Always tie grid subdivisions (`16px`/`80px`) to real aligned diagrams or structural columns.

## References & Preview
- Anti-slop grid warning: [`../../upstream/ui-frontend/02-visual-design-aesthetics/anti-slop-visual-craft.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/02-visual-design-aesthetics/anti-slop-visual-craft.md)
- Gallery specimen: [`../../gallery/index.html#texture-07`](../../gallery/index.html)
