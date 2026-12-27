# ultimate-ui-frontend

A modular, context-efficient UI/UX design intelligence, frontend engineering, and AI-agent skill orchestration repository for human developers and coding agents (Claude Code, Codex, Cursor, Gemini CLI, and Antigravity).

---

## 1. Repository Purpose

Instead of stuffing every rule into one massive `SKILL.md` file or copying entire external repositories, `ultimate-ui-frontend` serves as an **orchestration and knowledge layer** over verified design systems, UX laws, motion craft, component registries, and anti-AI-slop workflows.

Developers and AI agents can locate the exact guidance, numeric thresholds, specialized skills, and upstream tools required for a task without loading unrelated topics into context.

---

## 2. Core Philosophy

- **Progressive disclosure:** Start with the task router, load only the relevant discipline `README.md` and targeted guides, and pull specialized skills only when executing them.
- **Source-of-truth preservation:** Substantial upstream knowledge lives in [`upstream/ui-frontend/`](https://github.com/BIN0806/ui-frontend/tree/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a) via Git submodule, while single skills and component libraries use direct, verified references.
- **Local synthesis only where needed:** Original docs unify complementary principles, resolve rule conflicts, provide 22 surface/background treatments, and add product playbooks and discovery/QA workflows.
- **User-directed aesthetics:** Major new UIs or redesigns begin with structured discovery and preference persistence in the target project—never imposing unsolicited templates.
- **Hard accessibility & performance floor:** Contrast, semantic markup, keyboard support, `prefers-reduced-motion`, and layout stability supersede stylistic flourishes.

---

## 3. Quick Start

### Clone with Submodules

```bash
git clone --recurse-submodules https://github.com/BIN0806/ultimate-ui-frontend.git
cd ultimate-ui-frontend
```

If you already cloned without `--recurse-submodules`:

```bash
git submodule update --init --recursive
```

### Browse the Visual Gallery (Zero Build Dependencies)

Open [`gallery/index.html`](gallery/index.html) directly in a browser (or serve statically via `python3 -m http.server`) to inspect all 22 overall aesthetics, all 22 background and texture treatments, and live style-plus-texture combinations.

### Validate Repository Integrity

```bash
python3 scripts/validate-repository.py
```

---

## 4. Directory Tree

```text
ultimate-ui-frontend/
├── README.md                    # Entry point & task-based navigation
├── AGENTS.md                    # Progressive-disclosure protocol for AI coding agents
├── CONTRIBUTING.md              # Extending resources, skills, styles, and updating submodules
├── LICENSE                      # MIT License (original repository content)
├── CHANGELOG.md                 # Release history
├── index/                       # Intent router, decision tree, resource & skill JSON indexes
├── foundations/                 # Core design principles, hierarchy, composition, color, Gestalt
├── SKILL.md                     # Top-level Agent Skills entrypoint (ultimate-ui-frontend)
├── aesthetics/                  # Catalog A: 22 overall UI aesthetics + art direction + GUIDE.md
├── backgrounds-and-textures/    # Catalog B: 22 surface/background treatments + GUIDE.md
├── layout-and-composition/      # 4px spacing scale, grids, responsive/RTL, alignment, density
├── typography/                  # Font selection, scales, pairings, readability, expressive type
├── color-and-surfaces/          # Semantic palettes, WCAG contrast, dark/light mode, depth
├── ux-psychology/               # UX laws, cognitive load, decision-making, waiting perception + GUIDE.md
├── interaction-design/          # Forms, navigation, 9 UI states, gestures, micro-interactions
├── motion-and-animation/        # Timing, physics, choreography, reduced motion + GUIDE.md + text-animation/
├── components/                  # Component selection, patterns & libraries/ (Watermelon, Cult, Skiper)
├── design-systems/              # DESIGN.md spec, tokens, theming, DESIGN.template.md + GUIDE.md
├── copywriting/                 # UI writing, headlines, microcopy, error messages + GUIDE.md
├── anti-ai-slop/                # Visual/type/layout/motion/copy anti-patterns + audit + GUIDE.md
├── frontend-engineering/        # Accessibility, performance, responsive, browser compat, rendering, testing
├── product-patterns/            # Playbooks: SaaS, dashboards, landing pages, ecommerce, mobile, portfolios, editorial, onboarding
├── inspiration-and-tools/       # Design inspiration, Refero Styles, prototyping tools, optional AI builders (Manus)
├── workflows/                   # Discovery, new UI, redesign, audit, implementation, visual review, QA
├── preferences/                 # Target-project design preference JSON Schema & example
├── gallery/                     # Static HTML/CSS/JS visual gallery for aesthetics, textures & pairings
├── upstream/                    # Git submodules (BIN0806/ui-frontend)
├── references/                  # Centralized SOURCE_REGISTRY.md, LICENSES.md, upstream-manifest.json, external-skills.md
├── prompts/                     # Reusable prompt templates for new UIs, redesigns, audits & reviews
└── scripts/                     # Repository validation & index generation (Python stdlib)
```

---

## 5. What Are You Trying to Accomplish?

Consult this table first (or [`index/task-router.md`](index/task-router.md)) so you load only what the task needs:

| Task | Start Here | Specialized Resources |
|---|---|---|
| **Build a new frontend** | [`workflows/new-ui.md`](workflows/new-ui.md) | [`workflows/design-discovery.md`](workflows/design-discovery.md), [Anthropic `frontend-design`](https://github.com/anthropics/skills/tree/main/skills/frontend-design) |
| **Redesign an existing UI** | [`workflows/redesign.md`](workflows/redesign.md) | [`anti-ai-slop/`](anti-ai-slop/README.md), [`heydamir/unslop`](https://github.com/heydamir/unslop) |
| **Choose a visual aesthetic** | [`aesthetics/`](aesthetics/README.md) | [`aesthetics/aesthetic-catalog.md`](aesthetics/aesthetic-catalog.md), [`upstream/.../design-styles`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md) |
| **Select a background or texture** | [`backgrounds-and-textures/`](backgrounds-and-textures/README.md) | [`backgrounds-and-textures/selection-guide.md`](backgrounds-and-textures/selection-guide.md), [`gallery/`](gallery/index.html) |
| **Fix generic AI-looking UI** | [`anti-ai-slop/`](anti-ai-slop/README.md) | [`heydamir/unslop`](https://github.com/heydamir/unslop), [Murphmaxxing 20 UI Tricks](https://www.murphmaxxing.com/vault/20-ui-tricks-fix-ai-slop-website), `impeccable` |
| **Improve typography** | [`typography/`](typography/README.md) | [`upstream/.../04-typography-type-systems/`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/04-typography-type-systems/README.md) |
| **Improve spacing and layout** | [`layout-and-composition/`](layout-and-composition/README.md) | [`upstream/.../03-layout-spacing-composition/`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/03-layout-spacing-composition/README.md) |
| **Select colors and surfaces** | [`color-and-surfaces/`](color-and-surfaces/README.md) | [`upstream/.../color-systems-and-contrast.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/02-visual-design-aesthetics/color-systems-and-contrast.md) |
| **Improve a user flow** | [`ux-psychology/`](ux-psychology/README.md) | [`upstream/.../ux-principles`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/ux-principles/SKILL.md) |
| **Design a complex form** | [`interaction-design/forms-and-inputs.md`](interaction-design/forms-and-inputs.md) | [`components/forms.md`](components/forms.md), `ux-principles` (#14–#19) |
| **Create micro-interactions & UI motion** | [`motion-and-animation/`](motion-and-animation/README.md) | [`charles-ux-animation`](https://github.com/LemonFace0309/charles-skills/tree/main/skills/design/charles-ux-animation), `ux-principles` (#38–#56) |
| **Animate typography** | [`motion-and-animation/text-animation/`](motion-and-animation/text-animation/README.md) | [`upstream/.../text-animations`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/text-animations/SKILL.md) |
| **Find distinctive components** | [`components/libraries/cult-ui.md`](components/libraries/cult-ui.md) | [Cult UI](https://cult-ui.com) |
| **Find reusable blocks & dashboards** | [`components/libraries/watermelon-ui.md`](components/libraries/watermelon-ui.md) | [Watermelon UI](https://ui.watermelon.sh) (`mcp.watermelon.sh`) |
| **Explore uncommon animations** | [`components/libraries/skipper-ui.md`](components/libraries/skipper-ui.md) | Verification note on `skipper-ui.com` vs [Skiper UI](https://skiper-ui.com) |
| **Establish a design system** | [`design-systems/`](design-systems/README.md) | [`design-systems/DESIGN.template.md`](design-systems/DESIGN.template.md), [Refero Styles](https://styles.refero.design), `awesome-design-md` |
| **Improve website or UI copy** | [`copywriting/`](copywriting/README.md) | [`upstream/.../unslop-writing`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/unslop-writing/SKILL.md) + `clean.py` |
| **Improve accessibility** | [`frontend-engineering/accessibility/`](frontend-engineering/accessibility/README.md) | [`upstream/.../web-interface-and-a11y-guidelines.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/08-frontend-engineering/web-interface-and-a11y-guidelines.md) |
| **Improve rendering performance** | [`frontend-engineering/performance/`](frontend-engineering/performance/README.md) | [`upstream/.../react-performance-and-rendering.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/08-frontend-engineering/react-performance-and-rendering.md) |
| **Design a dashboard** | [`product-patterns/dashboards.md`](product-patterns/dashboards.md) | [`components/data-display.md`](components/data-display.md), [`layout-and-composition/`](layout-and-composition/README.md) |
| **Design a SaaS app, store, or landing page** | [`product-patterns/`](product-patterns/README.md) | Matching product playbook + [`workflows/design-discovery.md`](workflows/design-discovery.md) |
| **Conduct a visual audit** | [`workflows/design-audit.md`](workflows/design-audit.md) | [`anti-ai-slop/audit-checklist.md`](anti-ai-slop/audit-checklist.md), [`heydamir/unslop`](https://github.com/heydamir/unslop) |
| **Review a finished UI** | [`workflows/quality-assurance.md`](workflows/quality-assurance.md) | [`workflows/visual-review.md`](workflows/visual-review.md), [`frontend-engineering/testing/`](frontend-engineering/testing/README.md) |

---

## 6. Packaged Skill & Domain Guides

Inside `BIN0806/agent-skills`, [`SKILL.md`](SKILL.md) serves as the single self-contained Agent Skills entrypoint (`ultimate-ui-frontend`), routing progressively into seven domain `GUIDE.md` playbooks (preserved as separate `SKILL.md` files in standalone [`BIN0806/ultimate-ui-frontend`](https://github.com/BIN0806/ultimate-ui-frontend)):

| Skill | Location | Role | Primary Upstream Partner(s) |
|---|---|---|---|
| `aesthetics` | [`aesthetics/GUIDE.md`](aesthetics/GUIDE.md) | Overall UI style selection & art direction | `design-styles` (submodule), Anthropic `frontend-design` |
| `backgrounds-and-textures` | [`backgrounds-and-textures/GUIDE.md`](backgrounds-and-textures/GUIDE.md) | Selecting & building the 22 surface treatments safely | Original 22-treatment library + `unslop` `effects.md` |
| `ux-psychology` | [`ux-psychology/GUIDE.md`](ux-psychology/GUIDE.md) | Cognitive load, UX laws, flows, waiting & evaluation | `ux-principles` (submodule), `impeccable/critique` |
| `motion-and-animation` | [`motion-and-animation/GUIDE.md`](motion-and-animation/GUIDE.md) | Motion curves, physics, transitions & routing to text animation | `charles-ux-animation`, `ux-principles`, `text-animations` |
| `design-systems` | [`design-systems/GUIDE.md`](design-systems/GUIDE.md) | `DESIGN.md` creation, tokens, theming & brand adaptation | Refero Styles, `awesome-design-md`, `impeccable` |
| `copywriting` | [`copywriting/GUIDE.md`](copywriting/GUIDE.md) | Interface microcopy, error messages & prose unslopping | `unslop-writing` + `clean.py` (submodule), `clarify` |
| `anti-ai-slop` | [`anti-ai-slop/GUIDE.md`](anti-ai-slop/GUIDE.md) | Eliminating AI visual/type/layout/motion/copy clichés | `heydamir/unslop`, Murphmaxxing 20 UI Tricks, `impeccable` |

See [`index/skill-index.json`](index/skill-index.json) and [`references/external-skills.md`](references/external-skills.md) for cross-agent paths (`Claude: ~/.claude/skills/` or `.claude/skills/` | `Codex: ~/.agents/skills/` or `.agents/skills/` | `Antigravity: ~/.gemini/config/skills/` or `.agent/skills/`) and plugin/MCP installs.

---

## 7. External Resource Catalog

All upstream integrations are tracked in [`references/SOURCE_REGISTRY.md`](references/SOURCE_REGISTRY.md) and [`index/resource-index.json`](index/resource-index.json):

- **Git Submodule:** [`BIN0806/ui-frontend`](https://github.com/BIN0806/ui-frontend) (`upstream/ui-frontend/`) — 11 disciplines, 46 curated tools/showcases, and 4 verbatim skills.
- **Interaction & Motion:** [`charles-ux-animation`](https://github.com/LemonFace0309/charles-skills/tree/main/skills/design/charles-ux-animation) (`MIT`) — 6-question animation methodology, recipes, and timing curves.
- **Anti-AI-Slop & Visual Refinement:** [`heydamir/unslop`](https://github.com/heydamir/unslop) (`CC BY 4.0`) and [Murphmaxxing 20 UI Tricks](https://www.murphmaxxing.com/vault/20-ui-tricks-fix-ai-slop-website) (built on `unslop`).
- **Distinctive Visual Direction:** [Anthropic `frontend-design`](https://github.com/anthropics/skills/tree/main/skills/frontend-design) (`Apache-2.0`).
- **Component Libraries:** [Watermelon UI](https://ui.watermelon.sh) (`MIT`, 849 entries + MCP), [Cult UI](https://cult-ui.com) (`MIT`, 154+ components), and [Skiper UI](https://skiper-ui.com) (verified canonical URL for `skipper-ui.com`, documented in [`components/libraries/skipper-ui.md`](components/libraries/skipper-ui.md)).
- **Design System References:** [Refero Styles](https://styles.refero.design) (2,000+ `DESIGN.md` systems) alongside `awesome-design-md` / `getdesign.md` (upstream).
- **Optional External AI Builders:** [Manus](https://manus.im) — documented in [`inspiration-and-tools/ai-builders.md`](inspiration-and-tools/ai-builders.md) as an optional autonomous prototyping tool, never a required dependency.

---

## 8. Design Discovery & Target Preferences

When starting a new interface or major visual redesign without an approved design system, run [`workflows/design-discovery.md`](workflows/design-discovery.md) first:

1. Clarify product purpose, audience, emotional tone, surface mode, appearance (light/dark), motion intensity, and existing references.
2. Propose **3 to 5** suitable aesthetic + surface combinations (or accept a custom direction/delegation).
3. Persist approved choices in the **target project's** own configuration using [`preferences/schema.json`](preferences/schema.json) and [`design-systems/DESIGN.template.md`](design-systems/DESIGN.template.md)—never inside this shared repository.

Skip discovery for bug fixes, minor component edits, backend tasks, or projects with an existing approved `DESIGN.md`.

---

## 9. Instructions for AI Coding Agents

Read [`AGENTS.md`](AGENTS.md) before acting on a frontend request. Never bulk-load the repository. Follow progressive retrieval:

`README.md` -> `index/task-router.md` -> `<topic>/README.md` -> targeted guide / `SKILL.md` -> upstream reference -> target project `DESIGN.md` -> implement & verify.

**Agent-agnostic runtime rule:**
- **Claude Code:** Use `~/.claude/skills/` (or `.claude/skills/`), `CLAUDE.md`, `/skill-name`, `claude mcp add`, and `claude plugin install`.
- **OpenAI Codex:** Use `~/.agents/skills/` (or `.agents/skills/`), `AGENTS.md`, `$skill-name`, `codex mcp add`, and `$skill-installer` / `codex plugin`.
- **Cursor / Antigravity:** Follow the mapping table in [`AGENTS.md`](AGENTS.md) and [`references/external-skills.md`](references/external-skills.md).

---

## 10. Contributing & Licensing

- **Contributing:** See [`CONTRIBUTING.md`](CONTRIBUTING.md) for adding resources, skills, aesthetics, component libraries, updating `upstream/ui-frontend/`, and running validation checks.
- **License:** **`ultimate-ui-frontend` is licensed under the [MIT License](LICENSE).** External links and separate submodules retain their respective upstream attributions when installed into target projects (see [`references/LICENSES.md`](references/LICENSES.md)).
