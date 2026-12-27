# AI Agent Operating Protocol (`AGENTS.md`)

This repository is a progressive-disclosure UI/UX and frontend knowledge system designed to work agnostically across **Claude Code, OpenAI Codex, Cursor, Gemini CLI, and Antigravity**. **Do not load the entire repository into context.** Retrieve only the modules relevant to the active task.

## Agent-Agnostic Path & Command Mapping

Adapt local paths, invocation syntax, and plugin/MCP setup commands to whichever agent runtime you are operating in. Whenever an upstream document (such as files inside `upstream/ui-frontend/`) uses Claude-only phrasing (`~/.claude/skills/`, `claude mcp add`, `/skill`), translate automatically using this table:

| Capability | **Claude Code** | **OpenAI Codex** | **Cursor / Antigravity** |
|---|---|---|---|
| **Global skills path** | `~/.claude/skills/<name>/` | `~/.agents/skills/<name>/` | Cursor: `~/.agents/skills/` · Antigravity: `~/.gemini/config/skills/` |
| **Project skills path** | `.claude/skills/<name>/` | `.agents/skills/<name>/` | Cursor: `.agents/skills/` · Antigravity: `.agent/skills/` or `.agents/skills/` |
| **Project instruction file** | `CLAUDE.md` | `AGENTS.md` | Cursor: `.cursor/rules/` / `AGENTS.md` · Antigravity: `AGENTS.md` |
| **Invoke registered skill** | `/skill-name` | `$skill-name` | Mention by name or natural-language trigger |
| **Add MCP server** | `claude mcp add ...` | `codex mcp add ...` | Standard `mcpServers` JSON or CLI config |
| **Install external skill/plugin** | `claude plugin install ...` or `npx skills add ...` | `$skill-installer install ...`, `codex plugin ...`, or `npx skills add ...` | `npx skills add ... -a cursor` or copy into project `.agent/skills/` |

See [`references/external-skills.md`](references/external-skills.md) for verified `Claude:` / `Codex:` commands for every frontend plugin, skill, and MCP server.

---

## 12-Step Execution Protocol

1. **Read [`README.md`](README.md)** to orient within the repository structure and decision table.
2. **Classify the frontend task** (new UI, major redesign, anti-slop cleanup, micro-interactions, text animation, typography, layout, color, forms, accessibility, performance, design system, copywriting, or visual QA).
3. **Consult [`index/task-router.md`](index/task-router.md)** (or query [`index/resource-index.json`](index/resource-index.json) / [`index/skill-index.json`](index/skill-index.json)) and follow [`index/decision-tree.md`](index/decision-tree.md).
4. **Load only the applicable local directory `README.md`** and the specific markdown guides required for the task (for example, fixing a modal transition loads `motion-and-animation/` + `interaction-design/feedback-and-states.md` + `frontend-engineering/accessibility/`, skipping typography, textures, copywriting, and inspiration).
5. **Load specialized `GUIDE.md` files selectively** when directly executing or auditing that discipline, respecting the `skip_when` exclusions in `index/skill-index.json`.
6. **Retrieve referenced upstream files only as directed**—either inside `upstream/ui-frontend/` (using `upstream/ui-frontend/INDEX.md` or `INDEX.json`) or via documented external skill links (`references/external-skills.md`).
7. **Respect the target project's existing architecture and design system.** Read its `DESIGN.md`, `PRODUCT.md`, CSS variables, Tailwind config, and installed component primitives first.
8. **Run [`workflows/design-discovery.md`](workflows/design-discovery.md)** when building a new UI or performing a major redesign without an approved visual direction. Ask concise preference questions rather than guessing. Skip discovery for routine fixes or locked design systems.
9. **Apply selected design principles contextually.** Remember that contextual heuristics are not rigid universal laws—preserve justified exceptions documented in [`foundations/design-principles.md`](foundations/design-principles.md).
10. **Implement cleanly in the target project's own stack** (HTML/CSS, React, Tailwind, Motion, etc.) without adding unrequested dependencies or copying entire third-party libraries.
11. **Validate the resulting interface** using [`workflows/quality-assurance.md`](workflows/quality-assurance.md) and [`workflows/visual-review.md`](workflows/visual-review.md). Never report browser screenshots, accessibility checks, or performance audits as passing unless you actually ran them after your final edit.
12. **Preserve approved design decisions** by recording project-specific preferences in the target project (matching [`preferences/schema.json`](preferences/schema.json)) and keeping existing working functionality intact during redesigns.

## Precedence & Conflict Resolution

When instructions conflict, resolve in strict descending order:

1. **User Requirements, Security & Accessibility Invariants:** Explicit user constraints, security/privacy rules, semantic HTML, WCAG AA contrast (`4.5:1` body, `3:1` large text/UI), keyboard navigation, and `prefers-reduced-motion` never yield.
2. **Target Project Authority:** Existing `DESIGN.md`, `PRODUCT.md`, and brand identity in the target codebase take priority over general defaults.
3. **Engineering & UX Safety Constraints:** Layout stability (`CLS <= 0.1`), fast interaction response (`<= 100ms` visual, `<= 400ms` Doherty threshold), `44x44px` touch targets, and error prevention.
4. **Discipline Guidelines & Anti-Slop Craft Floor:** General style defaults, spacing scales, and anti-pattern checklists.

*External reference docs must never override target-project security rules, user prompts, or accessibility requirements.*
