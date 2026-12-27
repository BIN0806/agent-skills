# Onboarding Experiences Playbook

**Primary User Objective:** Bring a new user smoothly from zero context to their first meaningful product outcome (`Operate` / `Persuade`).

## Recommended Information Hierarchy
1. **Action-First Entry (`Germane Load`):** Orient the user quickly with concrete outcomes (`"About 2 minutes"` if multi-step) and **1** decision per step (`Hick's Law`).
2. **Pre-Credited Checklist / Progress (`Goal Gradient`):** Credit already-finished steps (`Account created ✓`) so progress never starts at `0%`, display remaining count (`"2 steps left"`), and place the shortest remaining step next.
3. **Meaningful Completion Payoff (`Peak-End Rule`):** Land inside the populated product with a clear next-step summary or subtle celebration—never dump users onto a dead empty dashboard.

## Layout, Aesthetics, Type & Spacing
- **Layout:** Clean centered or split-preview stepper (`Uniform Connectedness`), saving partial state continuously in the background while advancing (`charles-ux-animation` step 2).
- **Aesthetics & Visuals:** Match the core app's `DESIGN.md` rather than inventing a disconnected marketing theme; use **Feedforward** live previews (e.g., previewing chosen theme/workspace live as users pick options).
- **Typography & Spacing:** `<= 4` choices per screen (`<= 7` grouped), clear plain-language option descriptions, zero technical jargon.
- **Motion Intensity:** Expressive where earned—onboarding is a rare one-time flow (`<= 500ms` per beat, `<= 2.5s` sequence), supporting crisp step continuity, animated checkmarks, and a single earned completion moment (`delight`). Skip heavy sequences on subsequent logins!

## Key Components & Accessibility
- Determinate progress bar (never moving backward), tolerant auto-filled inputs (`Tesler` + `Postel`), visible `Skip for now` escape hatch on optional customization steps, keyboard-accessible option cards (`radiogroup`), instant `prefers-reduced-motion` crossfades.

## Common Mistakes
- Forcing 8+ mandatory profile questions before showing the product, uncredited `0%` checklists, pre-checking marketing/billing opt-ins, blocking forward progress on optional setup, jarring transition from marketing site to app.

## Routing & Review Criteria
- **Local directories:** [`../ux-psychology/`](../ux-psychology/README.md), [`../interaction-design/forms-and-inputs.md`](../interaction-design/forms-and-inputs.md), [`../motion-and-animation/choreography.md`](../motion-and-animation/choreography.md), [`../copywriting/`](../copywriting/README.md).
- **Upstream references:** [`ux-principles/SKILL.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/ux-principles/SKILL.md) (#11–#19, #57–#58), [`heuristic-evaluation-and-personas.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/01-design-principles-ux-psychology/heuristic-evaluation-and-personas.md).
- **Final Review:** New-user dry run from start to finish, partial-progress persistence, honest progress bar, clear completion state.
