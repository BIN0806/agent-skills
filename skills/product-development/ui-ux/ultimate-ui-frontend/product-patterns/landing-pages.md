# Landing Pages Playbook

**Primary User Objective:** Understand what the product does, whom it serves, and take one clear primary action (`Persuade` mode).

## Recommended Information Hierarchy
1. **Above-the-fold Hero:** Quiet navigation (logo, concise links, 1 CTA + quiet login) -> concrete headline (2–5 words or 1 clear sentence) -> 1–2 sentence support -> primary CTA + optional secondary -> one authentic product preview or world-grounded visual.
2. **Product Proof & Mechanics:** Show how it works with real UI states or domain workflows (`3–5` varied sections spaced `80–128px` apart).
3. **Pricing / Logistics / FAQ & Closing CTA:** Transparent numbers/terms + repeat the primary action at page end.

## Layout, Aesthetics, Type & Spacing
- **Layout:** Asymmetric hero split (`>= 50%` product visual) or wide scene hero with calm sky for left-aligned text and product preview rising from bottom edge (`unslop`). Vary section shapes rather than stacking 3 identical feature cards everywhere.
- **Aesthetics:** Run [`../workflows/design-discovery.md`](../workflows/design-discovery.md); match brand world (`Swiss`, `Wabi-sabi`, `Luxury typography`, `Neo-brutalism`, or bespoke `DESIGN.md`). Pair optionally with 1 restrained Catalog B surface treatment in the hero.
- **Typography & Spacing:** `16–20px` body, scale ratio `>= 1.35×`, `4px` grid (`80–128px` section breaks), `44–48px` hero CTA height.
- **Motion Intensity:** Moderate—**one** authored focal moment (or kinetic hero text if warranted) + fast `150–250ms` interactive transitions; zero unprompted pulsing badges.

## Key Components & Accessibility
- Primary CTA + quiet secondary (`../components/buttons.md`), interactive product sandbox/preview (`Cult UI` / `Watermelon UI` blocks if React), accessible contrast across any hero art (`>= 4.5:1`), `prefers-reduced-motion` static hero state.

## Common Mistakes
- Purple-to-pink gradients, floating 3D blobs, *"Supercharge X with AI ✨"* headlines, hero `"Introducing v2.0 →"` pills, fake `"10,000+ users"` claims, center-stacking every element.

## Routing & Review Criteria
- **Local directories:** [`../aesthetics/`](../aesthetics/README.md), [`../copywriting/`](../copywriting/README.md), [`../anti-ai-slop/`](../anti-ai-slop/README.md), [`../backgrounds-and-textures/`](../backgrounds-and-textures/README.md).
- **Upstream references:** [`design-styles/SKILL.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md), Anthropic [`frontend-design`](https://github.com/anthropics/skills/tree/main/skills/frontend-design), [`heydamir/unslop`](https://github.com/heydamir/unslop).
- **Final Review:** Passes Squint Test, artwork-hidden style check, zero fabricated proof, `1440×900` + `390×844` layout clarity, [`../workflows/quality-assurance.md`](../workflows/quality-assurance.md).
