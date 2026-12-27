---
name: aesthetics
description: Select, plan, and execute distinctive overall UI aesthetics and art direction for new branded websites, landing pages, portfolios, and major visual redesigns. Routes to the 22 verified style recipes in upstream design-styles and Anthropic frontend-design principles. Do not use for routine bug fixes or locked design systems.
license: MIT
metadata:
  role: routing-skill
  catalog: Catalog A (Overall UI Aesthetics)
---

# Aesthetics Routing Guide

Use this skill when establishing an interface's visual identity, exploring style directions during design discovery, or replacing generic defaults with a deliberate aesthetic.

## When NOT to Activate

- Routine bug fixes, API wiring, or minor copy/state edits.
- Projects with a locked, approved `DESIGN.md` where aesthetic exploration was not requested.
- Isolated micro-interaction tuning (use [`../motion-and-animation/GUIDE.md`](../motion-and-animation/GUIDE.md)) or pure surface texture picks (use [`../backgrounds-and-textures/GUIDE.md`](../backgrounds-and-textures/GUIDE.md)).

## Progressive Retrieval Protocol

1. **Confirm the brief first:** If product purpose, audience, emotional tone, or visual direction are missing, run [`../workflows/design-discovery.md`](../workflows/design-discovery.md) and recommend 3–5 fitting styles using [`style-selection.md`](style-selection.md).
2. **Consult [`aesthetic-catalog.md`](aesthetic-catalog.md)** to compare the 22 verified overall styles by mood, color language, typography, composition, surface treatment, and accessibility caveats.
3. **Pull full implementation recipes only for the chosen style:** Read the matching recipe section in [`../upstream/ui-frontend/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md) rather than loading all 22 hex/SVG specs indiscriminately.
4. **Apply art-direction planning:** Follow the two-pass subject-grounding process in [`art-direction.md`](art-direction.md) and Anthropic's [`frontend-design`](https://github.com/anthropics/skills/tree/main/skills/frontend-design) skill.
5. **Pair surface treatments intentionally:** If adding a texture or backdrop, check [`style-combinations.md`](style-combinations.md) and [`../backgrounds-and-textures/selection-guide.md`](../backgrounds-and-textures/selection-guide.md).

## Conflict Resolution & Quality Validation

- **Accessibility wins:** Even high-contrast or experimental styles (`Cyberpunk`, `Grunge`, `Ethereal`, `Acid graphics`) must preserve `>= 4.5:1` body contrast (`>= 3:1` large text/controls), real interactive `<button>`/`<a>`/`<input>` elements, visible focus rings, and `prefers-reduced-motion` static fallbacks.
- **Style lives in UI before artwork:** Verify the headline, navigation, button, and panel still read as the chosen style if background artwork is hidden.
- **Viewport & squint check:** Review desktop (`1440x900`) and mobile (`390x844`) layouts per [`../workflows/visual-review.md`](../workflows/visual-review.md), halving heavy borders, shadows, notches, and tilts on phones.
