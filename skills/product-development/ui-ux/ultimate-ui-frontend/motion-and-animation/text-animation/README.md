# Text Animation

Specialized guidance and routing for **18 kinetic typography effects**—covering hero headlines, metric counters (odometers), rotating hero words, scroll-driven copy reveals, and expressive before/after typography transitions.

## Activation Conditions

Activate this directory **only** when implementing:
- Animated hero or video titles (`mask rise`, `word stagger`, `3D extrude`, `text mask`, `outline to fill`).
- Live metric counters (`number count-up / odometer`).
- Kinetic status badges or playful highlights (`split-flap`, `typewriter`, `scramble decode`, `marker highlight`, `squiggle underline`, `text on a path`, `strike and replace`, `rotating word`, `variable weight`, `gradient flow`, `rgb glitch`, `scroll reveal`).

**Do NOT use for:** ordinary button hover states, routine navigation/tab labels, form validation errors, or dense operational dashboard copy. Route general UI motion to [`../SKILL.md`](../GUIDE.md).

## Canonical Verbatim Skill & Synthesized Reference

Rather than duplicating all 18 full recipes here, consult:
- **Verbatim 18-Effect Specification:** [`../../upstream/ui-frontend/11-ai-agent-skills-workflows/skills/text-animations/SKILL.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/text-animations/SKILL.md)
- **Quick Selection Matrix & Engineering Constraints:** [`../../upstream/ui-frontend/06-motion-animation/kinetic-typography-and-text-effects.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/06-motion-animation/kinetic-typography-and-text-effects.md)

## Non-Negotiable Safeguards

1. **Screen-reader integrity:** Keep full readable text in `aria-label` on the parent heading/element and mark split character or word `<span>` elements `aria-hidden="true"` so screen readers never spell text letter-by-letter.
2. **Prevent horizontal layout jitter:** Reserve character/word width upfront for `typewriter` (hidden trailing characters), `split-flap`/`scramble` (monospace fixed slots), `odometer` (`tabular-nums`), and `rotating word` (explicit measured slot width interpolation).
3. **Viewport-triggered & accessible:** Trigger hero reveals once on entry via `IntersectionObserver` (not off-screen on load) and show the settled end state under `prefers-reduced-motion: reduce`.
4. **Duration window:** Main text transitions run `500–800ms` (never `< 350ms` for a hero centerpiece, or viewers miss it; `25–40ms` per letter, `120–150ms` per word).

## Contents

- [`README.md`](README.md) — Activation gates, safety invariants, and routing to upstream `text-animations`.
- [`references.md`](references.md) — Upstream skill, React/JS motion primitives, and tuning references.
