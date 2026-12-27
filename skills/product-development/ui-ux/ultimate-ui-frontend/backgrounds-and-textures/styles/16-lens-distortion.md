# 16 — Lens Distortion

**Visual Description:** Optical camera-lens effects including subtle barrel/pincushion curvature, edge chromatic RGB fringing, and radial depth-of-field blur—imparting physical glass-optics realism.

## Appropriate Product Contexts
- Camera/optics hardware, video editing tools, creative VFX studios, gaming/cyberpunk showcases, music releases.

## Implementation Approaches
- **CSS Edge Chromatic Offset (Lightweight):** Layer faint red/cyan offset shadows or clipped duplicates (`1–3px` horizontal shift) along optical frame edges, paired with a subtle radial vignette.
- **SVG / WebGL Barrel Displacement:** Apply a radial barrel distortion map via `<feDisplacementMap>` or a WebGL post-processing fragment pass only to a bounded hero media container.

## Compatible Overall Aesthetics
- **Cyberpunk**, **Acid graphics**, **Synthwave**, editorial cinema showcases.

## Contrast Considerations
- Never apply RGB color splitting or lens warp to readable body paragraphs or form labels; confine distortion strictly to background visuals or brief burst states (`text-animations` RGB glitch).

## Performance Considerations
- Full-viewport WebGL barrel shaders consume GPU battery on mobile laptops—keep bounded to one hero frame, cap DPR `<= 2`, pause off-screen, and remove dynamic warping under `prefers-reduced-motion: reduce`.

## Common Implementation Mistakes
- Smearing chromatic aberration (`> 6px`) over UI text and buttons, inducing eye strain and failing accessibility.
- Leaving continuous pointer-tracking warp running when the section is scrolled out of view.

## References & Preview
- Gallery specimen: [`../../gallery/index.html#texture-16`](../../gallery/index.html)
- Text glitch burst reference: [`../../upstream/ui-frontend/11-ai-agent-skills-workflows/skills/text-animations/SKILL.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/text-animations/SKILL.md)
