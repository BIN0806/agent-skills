# 11 — Dithered Images

**Visual Description:** Continuous-tone photography or gradients quantized into a strict 2- or 3-color palette using spatial dot patterns (Bayer ordered matrix or Floyd-Steinberg error diffusion)—producing crisp early-Mac, terminal, and zine print grit.

## Appropriate Product Contexts
- Developer tools, retro hardware sites, experimental AI/creative sandboxes, low-bandwidth editorial aesthetics, indie games.

## Implementation Approaches
- **Bayer 4x4 Ordered Dither (Deterministic & Fast):** Map normalized luminance `L in [0,1]` against a `4x4` threshold matrix `B[y % 4][x % 4] / 16` and snap pixels to palette ramp colors (dark ink vs warm paper/accent).
- **Floyd-Steinberg Diffusion:** Run once on image load onto an offscreen canvas (`imageRendering: pixelated` when scaled 2x for crisp edges), never inside `requestAnimationFrame`.

## Compatible Overall Aesthetics
- **Pixel art**, **Grunge**, **Swiss design**, retro-digital tech.

## Contrast Considerations
- High-contrast 1-bit dithered photos carry sharp visual frequency; never place body text directly over dithered imagery without a clean masked empty sky or solid backdrop card.

## Performance Considerations
- Pre-process dithered assets at build time or execute Canvas pixel dithering **once** when the image loads (`heydamir/unslop` `effects.md`).

## Common Implementation Mistakes
- Scaling a dithered image with bilinear browser smoothing (`image-rendering: auto`), turning sharp dither dots into muddy blur. Always set `image-rendering: pixelated` when upscaling.
- Running error diffusion every frame on hover or scroll.

## References & Preview
- Dithering guidance: [`heydamir/unslop` `effects.md`](https://github.com/heydamir/unslop/blob/main/skills/unslop/references/effects.md) (`CC BY 4.0`)
- Gallery specimen: [`../../gallery/index.html#texture-11`](../../gallery/index.html)
