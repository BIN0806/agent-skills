# 01 — Felt Texture

**Visual Description:** Soft matte wool-felt surface characterized by subtle micro-fibers, warm light diffusion, and quiet tactile grain with zero glossy specular reflection.

## Appropriate Product Contexts
- Tactile audio hardware, acoustic studio tools, consumer crafts, calm productivity apps, artisanal goods.

## Implementation Approaches
- **SVG Noise + Soft Fiber Overlay (Lightweight):** Layer an inline `data:image/svg+xml` `<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="4">` filter at `4–8%` opacity over a warm or muted felt base (`#d8d2c7`, `#3a403d`, `#c85a32`), paired with a subtle inner vignette (`inset 0 0 80px rgba(0,0,0,0.08)`).
- **CSS Micro-Weave Layer:** Combine two orthogonal `repeating-linear-gradient` hairlines (`45deg` and `-45deg`, `2px` spacing at `0.025` alpha) beneath the noise layer to mimic compressed fibers.

## Compatible Overall Aesthetics
- **Wabi-sabi**, **Bohemian**, **Scrapbook**, warm **Editorial Minimalism**.

## Contrast Considerations
- Keep grain amplitude under `8%` behind text; dark ink (`#1d1a16`) on pale oat felt (`#e8e2d5`) or warm cream (`#f5efe4`) on forest/charcoal felt preserves `>= 7:1` contrast cleanly.

## Performance Considerations
- Pre-encode the SVG noise tile or use a tiny repeating `128x128` PNG/WebP tile so the browser does not re-evaluate SVG `feTurbulence` filters on scroll or resize.

## Common Implementation Mistakes
- Over-cranking noise opacity (`> 18%`), turning warm felt into muddy concrete or TV static.
- Pairing felt with shiny drop shadows or neon glows, contradicting its matte wool character.

## References & Preview
- Gallery specimen: [`../../gallery/index.html#texture-01`](../../gallery/index.html)
- Filter pattern reference: [`../../upstream/ui-frontend/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md)
