# External AI Builders (Optional Services)

External autonomous AI app-building platforms can accelerate early interactive prototyping—but they serve a fundamentally different role from reusable agent skills, component libraries, and local frontend knowledge repositories.

## Manus ([manus.im](https://manus.im))
**Verification Status:** Verified live HTTP 200 (`Manus 2.0`, `© 2026 Manus AI`, `2026-12-26`)  
**Role:** **Optional external hosted AI agent & rapid prototyping platform.**

### Verified Capabilities
- General autonomous AI execution engine supporting end-to-end web app/website generation, interactive prototypes, slide creation, game scaffolding, video/image design, and live hosted previews from prompts or specs.
- Integrates into collaborative workflows alongside tools such as Figma, Notion, Jira, and Slack.

### Clear Distinction from Local Frontend Architecture
| Dimension | `ultimate-ui-frontend` + Skills (`SKILL.md`, `DESIGN.md`) | Component Registries (`Watermelon`, `Cult UI`) | Optional AI Builders (`Manus`) |
|---|---|---|---|
| **What it is** | Versioned design intelligence, UX thresholds & engineering rules | Source-owned UI primitives copied into your repo | Hosted autonomous cloud execution environment |
| **Primary strength** | Deterministic quality, brand fidelity & maintainability inside existing codebases | Fast scaffolding of accessible React/Tailwind blocks | Rapid standalone throwaway prototypes or MVPs from scratch |
| **Dependency status** | Core repository | Optional per-project code drop-in | **Strictly optional external service—never a required dependency** |

> [!NOTE]
> Even when prototyping with an external builder like Manus, export or refactor the resulting UI through [`../workflows/design-audit.md`](../workflows/design-audit.md) and [`../anti-ai-slop/`](../anti-ai-slop/README.md) before shipping into a production codebase.
