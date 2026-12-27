# Watermelon UI

**Website:** [ui.watermelon.sh](https://ui.watermelon.sh)  
**GitHub Organization:** [WatermelonCorp](https://github.com/WatermelonCorp) (`watermellon-registry`, `watermelon-platform`)  
**Machine-Readable Agent Surfaces:** [`/llms.txt`](https://ui.watermelon.sh/llms.txt) · [`/api/catalog/summary`](https://ui.watermelon.sh/api/catalog/summary) · Hosted MCP: `https://mcp.watermelon.sh/mcp`  
**Verification Status:** Verified live HTTP 200 (`2026-12-26`)

## Purpose
An open-source component, animated interaction, full page-block, and dashboard catalog structured so developers and AI agents can move quickly from realistic compositions to editable local source files.

## Verified Catalog Breakdown
From `/api/catalog/summary` (`849` total entries):
- **Components:** `516`
- **Animated components:** `131`
- **Page blocks (sections):** `189`
- **Dashboards:** `12`
- **Full templates:** `1`

## Supported Frameworks & Stack
- **React 19** & **TypeScript**
- **Tailwind CSS v4**
- **Motion** (Framer Motion) & **Radix UI** primitives
- **shadcn CLI** compatible copy-paste registry

## Installation & Agent Usage
- **Individual component/block via shadcn CLI:**
  ```bash
  npx shadcn@latest add https://registry.watermelon.sh/r/<component-name>.json
  ```
- **Hosted unauthenticated Streamable HTTP MCP (zero API key required):**
  - **Claude Code:** `claude mcp add --transport http watermelon https://mcp.watermelon.sh/mcp`
  - **OpenAI Codex:** `codex mcp add watermelon --url https://mcp.watermelon.sh/mcp`
  Exposed MCP tools (`llms.txt`): `search`, `get_inspiration`, `get_component`, `compose_page`, `list_categories`.

## Licensing
**MIT License** across both `WatermelonCorp/watermellon-registry` and `WatermelonCorp/watermelon-platform` (free for personal and commercial projects, no sign-up required).

## Appropriate Use Cases
- Building complete SaaS landing page blocks, hero/pricing sections, or realistic dashboard starters rather than assembling isolated primitives from zero.
- Querying verified component code via MCP or `/llms.txt` instead of letting an agent hallucinate component props.

## Compatibility Considerations & When NOT to Use
- **Compatibility:** Targets React + Tailwind CSS v4 + Motion ecosystems (`shadcn/ui` project structure). After installing blocks, tune CSS theme variables, typography, and `prefers-reduced-motion` (`<MotionConfig reducedMotion="user">`) to fit your project's `DESIGN.md`.
- **When NOT to use:**
  - Non-React codebases (Vue, Svelte, vanilla HTML/CSS) where porting React + Motion overhead is unnecessary.
  - Ultra-minimal custom editorial layouts or strict existing corporate design systems where third-party blocks introduce stylistic drift.
  - Never install the full catalog wholesale—pull only the exact components or blocks required.
