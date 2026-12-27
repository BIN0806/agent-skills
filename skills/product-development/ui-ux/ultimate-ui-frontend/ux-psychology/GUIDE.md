---
name: ux-psychology
description: Apply cognitive load limits, UX laws (Fitts, Hick, Miller, Jakob, Tesler, Postel, Doherty, Peak-End), waiting perception thresholds, and heuristic usability evaluation when designing or auditing user flows, forms, onboarding, navigation, and dashboards. Do not use for static visual styling alone or decorative text animations.
license: MIT
metadata:
  role: routing-skill
  upstream_partner: ux-principles
---

# UX Psychology Guide

Ground interactive flows and screens in measurable human perception and decision limits rather than guesswork.

## When NOT to Activate

- Pure palette, typography pairing, or surface texture selection (`../aesthetics/`, `../backgrounds-and-textures/`).
- Decorative hero text animations (`../motion-and-animation/text-animation/`).
- Backend logic or isolated CSS styling fixes with no user flow impact.

## Progressive Retrieval Workflow

1. **Identify the UX challenge:**
   - Choice overload, messy forms, or navigation confusion -> [`cognitive-load.md`](cognitive-load.md) + [`decision-making.md`](decision-making.md)
   - Slow perceived loading, missing feedback, or weak completion flow -> [`attention-and-perception.md`](attention-and-perception.md)
   - Quantitative rule lookup -> [`ux-laws.md`](ux-laws.md)
2. **Load upstream verbatim 58-rule reference when building or auditing a full screen:** Consult [`../upstream/ui-frontend/11-ai-agent-skills-workflows/skills/ux-principles/SKILL.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/ux-principles/SKILL.md). Pick the 4–5 rules most relevant to the screen rather than forcing all 58 indiscriminately.
3. **Pair with interaction & motion specs where needed:**
   - Input, gesture, and component state patterns -> [`../interaction-design/`](../interaction-design/README.md)
   - Micro-interaction curves and spatial transitions -> [`../motion-and-animation/GUIDE.md`](../motion-and-animation/GUIDE.md) (powered by `charles-ux-animation`)

## Distinction from `charles-ux-animation` & `text-animations`

- **`ux-psychology` / `ux-principles`:** Governs information architecture, choices, forms, waiting thresholds, and broad screen usability across 58 rules.
- **`charles-ux-animation` (in `motion-and-animation/`):** Governs frame-by-frame interaction timing, spring physics, fluid morphs, origin awareness, and motion choreography.
- **`text-animations`:** Governs 18 kinetic display typography effects exclusively for hero headlines, counters, and dramatic reveals.

## Audit & Output Expectations

When reviewing an interface:
- Cite the exact UX law or heuristic violated, the concrete location (`file:line` or screen element), why it creates friction, and the specific threshold fix.
- Verify keyboard reachability, error preservation (never wipe user input), and non-color state redundancy.
