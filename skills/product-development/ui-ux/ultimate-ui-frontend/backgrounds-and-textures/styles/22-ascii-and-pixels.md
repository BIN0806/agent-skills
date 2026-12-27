# 22 — ASCII and Pixels

**Visual Description:** Imagery, portraits, or ambient landscapes reconstructed as crisp monospace glyph matrices (`. : / { } < > = # $ %`) or quantized micro-pixel cells where character density encodes brightness—ideally drawn from the product's own symbolic vocabulary.

## Appropriate Product Contexts
- Developer tools & terminals (`kenisbuilding.com` ASCII portrait style), fintech/invoicing visuals (`.:17408$%`), music/audio tools (`c d e g a ♭ ♯`), telemetry visualizations.

## Implementation Approaches
- **Offscreen Glyph-Atlas Canvas (`heydamir/unslop` `effects.md`):**
  1. Sample source image brightness once into `6–10px` grid cells on load (never `getImageData` inside the animation loop).
  2. Pre-render the character set (`chars = " .:-=+*#%@"`) into an offscreen glyph-atlas `<canvas>` using the project monospace font.
  3. Tint and draw only cells that change per tick (`8–12 fps` max), pausing automatically when off-screen via `IntersectionObserver` and capping `devicePixelRatio` at `2`.
- **Static Accessible `<pre aria-hidden="true">`:** For signature terminal portraits or headers, render static semantic HTML/CSS `<pre>` with crisp `line-height: 1.05` and proper `aria-hidden="true"` + visible `<h1>` alternative.

## Compatible Overall Aesthetics
- **Cyberpunk**, **Pixel art**, **Swiss design** (monospaced technical editions), minimal dark terminal systems.

## Contrast Considerations
- Never layer readable body prose over a shifting ASCII field. Give the ASCII artwork its own bounded column or frame, and always mark decorative `<pre>`/`<canvas>` elements `aria-hidden="true"` so screen readers do not announce hundreds of punctuation glyphs.

## Performance Considerations
- Follow `effects.md` strictly: read pixels once on load, throttle subtle shimmer updates to `8–12 steps/sec`, cap `dpr <= 2`, pause off-screen, and freeze cleanly under `prefers-reduced-motion: reduce`.

## Common Implementation Mistakes
- Calling `getImageData` inside `requestAnimationFrame` at `60 fps` (drops weak laptops to single-digit FPS).
- Exposing raw decorative ASCII art blocks to screen readers without `aria-hidden="true"`.

## References & Preview
- Offscreen glyph-atlas implementation: [`heydamir/unslop` `effects.md`](https://github.com/heydamir/unslop/blob/main/skills/unslop/references/effects.md) (`CC BY 4.0`)
- Terminal ASCII case study: [`../../upstream/ui-frontend/07-design-systems-tokens/minimal-terminal-system-case-study.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/07-design-systems-tokens/minimal-terminal-system-case-study.md)
- Gallery specimen: [`../../gallery/index.html#texture-22`](../../gallery/index.html)
