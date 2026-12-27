---
name: ultimate-ui-frontend
description: "Design, build, review, and refine UI/UX and frontend interfaces using progressive disclosure across visual aesthetics, 22 surface textures, typography, layout, UX psychology, motion, design systems, anti-AI-slop audits, copywriting, and product playbooks."
license: MIT
---

# Ultimate UI & Frontend Knowledge System

Use this self-contained orchestration kit whenever creating, redesigning, auditing, or refining web and application interfaces. **Do not bulk-load the directory tree.** Route from the active task to the specific guides needed.

## Progressive Disclosure Workflow

1. **Classify the request first** using [`index/task-router.md`](index/task-router.md) and [`index/decision-tree.md`](index/decision-tree.md) (or inspect [`index/skill-index.json`](index/skill-index.json) and [`index/resource-index.json`](index/resource-index.json)).
2. **Respect the target codebase first.** Check the working repo's existing `DESIGN.md`, `PRODUCT.md`, CSS variables, Tailwind config, component primitives, and installed libraries before introducing tokens or components.
3. **Run discovery when direction is open:** For new interfaces or major visual redesigns without an approved design system, execute [`workflows/design-discovery.md`](workflows/design-discovery.md) first (propose 3–5 directions; record approved choices inside the target project matching [`preferences/schema.json`](preferences/schema.json)). **Skip discovery** for bug fixes, backend work, or locked design systems.
4. **Load only the relevant discipline guide(s):**

| Discipline | Guide / Entry | Use When |
|---|---|---|
| **Aesthetics (Catalog A)** | [`aesthetics/GUIDE.md`](aesthetics/GUIDE.md) | Selecting from 22 UI styles, landing pages, visual identity, art direction |
| **Backgrounds & Textures (Catalog B)** | [`backgrounds-and-textures/GUIDE.md`](backgrounds-and-textures/GUIDE.md) | Adding tactile backdrops (styles `01`–`22`) + contrast/FPS budgets |
| **UX Psychology** | [`ux-psychology/GUIDE.md`](ux-psychology/GUIDE.md) | Flows, forms, onboarding, cognitive load, waiting perception, 58 UX laws |
| **Motion & Animation** | [`motion-and-animation/GUIDE.md`](motion-and-animation/GUIDE.md) | Micro-interactions, springs, transitions, choreography, reduced motion, [`text-animation/`](motion-and-animation/text-animation/README.md) |
| **Design Systems** | [`design-systems/GUIDE.md`](design-systems/GUIDE.md) | Authoring `DESIGN.md` ([`DESIGN.template.md`](design-systems/DESIGN.template.md)), semantic tokens, theming, Refero Styles |
| **Copywriting & Microcopy** | [`copywriting/GUIDE.md`](copywriting/GUIDE.md) | Headlines, onboarding, button labels, errors, stripping 14 AI prose tells |
| **Anti-AI-Slop & Audits** | [`anti-ai-slop/GUIDE.md`](anti-ai-slop/GUIDE.md) | Diagnosing generic UI, 9-pass unslop cleanup, [`audit-checklist.md`](anti-ai-slop/audit-checklist.md) |

5. **Consult specialized foundations, components, engineering, or product playbooks on demand:**
   - Core craft & grids: [`foundations/`](foundations/README.md), [`layout-and-composition/`](layout-and-composition/README.md), [`typography/`](typography/README.md), [`color-and-surfaces/`](color-and-surfaces/README.md), [`interaction-design/`](interaction-design/README.md)
   - Components & libraries: [`components/`](components/README.md) ([Watermelon UI](components/libraries/watermelon-ui.md), [Cult UI](components/libraries/cult-ui.md), [Skiper UI](components/libraries/skipper-ui.md))
   - Engineering invariants: [`frontend-engineering/`](frontend-engineering/README.md) (accessibility, performance, responsive, browser compat, rendering, testing)
   - Product playbooks: [`product-patterns/`](product-patterns/README.md) (dashboards, SaaS, landing pages, ecommerce, mobile, portfolios, editorial, onboarding)
   - Lifecycle workflows & prompts: [`workflows/`](workflows/README.md), [`prompts/`](prompts/README.md), interactive visual reference in [`gallery/index.html`](gallery/index.html)
6. **Verify before reporting done:** Run [`workflows/quality-assurance.md`](workflows/quality-assurance.md) and [`workflows/visual-review.md`](workflows/visual-review.md). Only report browser screenshots, contrast, accessibility, or performance checks as passing if you executed them after your final edit.

## Precedence & External Resources

Resolve conflicts strictly in order: **(1)** User constraints, security, WCAG AA (`4.5:1` / `3:1`), keyboard reachability, and `prefers-reduced-motion` -> **(2)** Target project `DESIGN.md` & tokens -> **(3)** Usability & layout stability (`CLS <= 0.1`, `44x44px` touch targets) -> **(4)** Style defaults & anti-slop floor.

See [`AGENTS.md`](AGENTS.md) for the Claude Code / Codex / Cursor / Antigravity command & path map, [`upstream/README.md`](upstream/README.md) for the pinned [`BIN0806/ui-frontend`](https://github.com/BIN0806/ui-frontend/tree/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a) reference map, and [`references/LICENSES.md`](references/LICENSES.md) for MIT original licensing and upstream attributions (`heydamir/unslop` CC BY 4.0, `charles-ux-animation` MIT, Anthropic `frontend-design` Apache-2.0).
