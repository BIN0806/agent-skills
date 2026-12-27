# 20 — Iridescent Shapes

**Visual Description:** Pearlescent, thin-film optical interference gradients sweeping across crisp geometric or liquid-chrome forms—combining icy white specular highlights with subtle cyan, lilac, mint, and rose shifts.

## Appropriate Product Contexts
- Creative AI interfaces, spatial audio/synth software, speculative consumer hardware, beauty/fragrance digital flagships.

## Implementation Approaches
- **Layered Conic + Linear Chrome Gradients:** Nest an outer iridescent specular frame (`linear-gradient(135deg, #ffffff 0%, #a9dcff 28%, #cfd8ff 52%, #ff9be8 76%, #ffffff 100%)`) around a crisp, opaque inset working panel (`design-styles/SKILL.md` Cybercore technique).
- **SVG Thin-Film Blobs / Ribbons:** Pair clean specular vector highlights (`stroke: #fff`, soft blur) with restrained iridescent shapes kept strictly away from text chrome.

## Compatible Overall Aesthetics
- **Cybercore**, **Y2K**, **Ethereal**.

## Contrast Considerations
- Keep iridescence on borders, frames, and hero objects—place interface text on clean icy white (`#f3f5ff`) with deep indigo ink (`#120a78`) or solid obsidian (`#0d0e14`) with crisp white ink (`>= 4.5:1`).

## Performance Considerations
- Static multi-stop CSS/SVG gradients render smoothly; avoid animating `conic-gradient` angles via custom `@property` every frame across large surfaces.

## Common Implementation Mistakes
- Confusing bright icy iridescence with dark muddy purple neon blobs (`ai-color-palette` slop).
- Dropping low-contrast white text directly across pale cyan/pink iridescent bands.

## References & Preview
- Gallery specimen: [`../../gallery/index.html#texture-20`](../../gallery/index.html)
- Cybercore recipe: [`../../upstream/ui-frontend/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md)
