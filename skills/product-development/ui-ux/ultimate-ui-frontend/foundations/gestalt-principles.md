# Gestalt Principles in UI Design

Human perception groups elements automatically before conscious reading begins. Apply Gestalt laws to reduce visual clutter and clarify relationships without extra boxes.

| Principle | Practical Interface Rule | Reference Threshold |
|---|---|---|
| **Proximity** | Elements that belong together sit closer to each other than to unrelated elements; labels sit closer to their own input than the input above | Inner group gap `<= 0.5×` outer group gap (`4–8px` inside vs `24–32px` between) |
| **Common Region** | Shared borders or background fills strongly unite items into one card or panel | Internal padding `>` outer sibling gap; max `1–2` nesting levels (never cards inside cards inside cards) |
| **Similarity** | Elements sharing color, shape, or size appear to function alike; distinct roles must look distinct | Keep link styling, destructive buttons, and card anatomy consistent across views |
| **Uniform Connectedness** | Lines, tracks, or containers bind sequential items (steppers, timelines, grouped metrics) more strongly than whitespace | Connect multi-step wizards or related form fields cleanly |
| **Prägnanz (Simplicity)** | Users interpret layouts in their simplest possible form; strip redundant borders, dividers, and decorative tiles when spacing already separates groups | Fewest alignment columns, font sizes, and colors required |
| **Common Fate** | Items moving at the same velocity and frame appear unified | Dragged multi-selections move in lockstep (`0ms` stagger); entering lists stagger instead |

Source synthesis grounded in [`upstream/ui-frontend/11-ai-agent-skills-workflows/skills/ux-principles/SKILL.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/ux-principles/SKILL.md) and [`charles-ux-animation`](https://github.com/LemonFace0309/charles-skills/tree/main/skills/design/charles-ux-animation).
