# Anti-AI-Slop

Systematic detection and remediation of generic "vibecoded" AI interface tells across visuals, typography, layout, motion, and copy—integrating [`heydamir/unslop`](https://github.com/heydamir/unslop), [`pbakaus/impeccable`](https://github.com/pbakaus/impeccable), and [Murphmaxxing's 20 UI Tricks](https://www.murphmaxxing.com/vault/20-ui-tricks-fix-ai-slop-website).

## Activation Conditions

Read files in `anti-ai-slop/` and activate [`GUIDE.md`](GUIDE.md) when:
- Auditing an existing website, dashboard, or prototype that looks generic or "AI-generated".
- Running a structured redesign or pre-ship craft pass.
- Checking new UI proposals before implementation to prevent default LLM habits.

Do **not** force cosmetic rewrites onto well-crafted interfaces that already reflect their product identity (`unslop` "No slop" rule: say so and suggest at most 2–3 minor tweaks).

## Contents

- [`GUIDE.md`](GUIDE.md) — Agent Skills-compliant (`anti-ai-slop`) orchestration skill for auditing and running the 9 sequential cleanup passes.
- [`visual-anti-patterns.md`](visual-anti-patterns.md) — Gradients, gradient text, neon glows, glossy blobs, icon tiles, fake proof, and visual remedies.
- [`typography-anti-patterns.md`](typography-anti-patterns.md) — Default `Inter`/weight-800 habits, flat scales, ALL-CAPS kickers, italic tells, and CJK fallbacks.
- [`layout-anti-patterns.md`](layout-anti-patterns.md) — Center-everything syndrome, identical 3-card kits, nested cards, arbitrary spacing, pill overuse.
- [`motion-anti-patterns.md`](motion-anti-patterns.md) — Unprompted loops/pulses, `transition: all`, bounce easings, uniform scroll fades, layout-thrash animation.
- [`copy-anti-patterns.md`](copy-anti-patterns.md) — Generic AI slogans, hype words, unverified counts, greeting headers, and rhetorical tropes.
- [`audit-checklist.md`](audit-checklist.md) — Actionable 25-point pre-ship audit checklist with concrete target replacements.
- [`references.md`](references.md) — Direct links to `heydamir/unslop`, `murphmaxxing`, `impeccable`, and upstream craft rules.
