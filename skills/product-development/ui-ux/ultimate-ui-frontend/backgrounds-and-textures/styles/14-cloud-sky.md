# 14 — Cloud Sky

**Visual Description:** Soft atmospheric sky gradients layered with diffused cloud banks, volumetric light haze, or surreal painted cumulus formations—creating weightless openness and calm breathing room for hero typography.

## Appropriate Product Contexts
- Travel and aviation, weather apps, wellness/meditation, imaginative experiential launches, dreamy creative portfolios.

## Implementation Approaches
- **Soft Gradient + Blurred SVG Clouds:** Combine a vertical sky gradient (`#5d8cb8` zenith to `#cde0ee` horizon) with layered overlapping `<ellipse>` groups softened via SVG `feGaussianBlur` or CSS `filter: blur(28px)` (`design-styles/SKILL.md` Surrealism / Ethereal patterns).
- **Generated Atmospheric Scene:** When using image generation, prompt for wide empty sky negative space on one side so real HTML headlines sit calmly without covering cloud edges.

## Compatible Overall Aesthetics
- **Surrealism**, **Ethereal**, calm **Editorial**.

## Contrast Considerations
- Cloud highlights swing brightly toward `#ffffff`; either keep dark deep navy/plum text (`#0d1a2e` / `#43205f`) over bright clouds or place white text strictly over the deeper upper sky band (`>= 4.5:1`).

## Performance Considerations
- Pre-blur static cloud SVG groups or render as a light `WebP` hero backdrop rather than animating multiple large Gaussian blurs every frame.

## Common Implementation Mistakes
- Floating sharp cartoonish cloud icons over flat cyan gradients instead of coherent light direction and depth.
- Placing dark gray body text half-across bright white clouds and half-across dark blue sky.

## References & Preview
- Gallery specimen: [`../../gallery/index.html#texture-14`](../../gallery/index.html)
- Upstream Surrealism & Ethereal art rules: [`../../upstream/ui-frontend/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md)
