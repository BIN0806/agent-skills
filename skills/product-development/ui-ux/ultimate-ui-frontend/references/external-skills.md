# External & Local Skills Installation Guide (Claude / Codex / Cursor / Antigravity)

Simply storing a `SKILL.md` file inside a repository directory **does not automatically register it** in every AI coding agent. Each client scans specific global or project-scoped skill directories (or plugin marketplaces).

All local routing skills in `ultimate-ui-frontend` follow the open [Agent Skills specification](https://agentskills.io/specification) (`name` matches parent directory, YAML frontmatter with `name` + `description`).

---

## 1. Quick Path Translation (`Claude` vs. `Codex` vs. Others)

- **Skill Directory (Global):**
  - **Claude Code:** `~/.claude/skills/<skill-name>/SKILL.md`
  - **OpenAI Codex:** `~/.agents/skills/<skill-name>/SKILL.md`
  - **Cursor:** `~/.agents/skills/<skill-name>/SKILL.md` (via `skills` CLI `-a cursor`)
  - **Google Antigravity / Gemini CLI:** `~/.gemini/config/skills/<skill-name>/SKILL.md`
- **Skill Directory (Project-Local):**
  - **Claude Code:** `.claude/skills/<skill-name>/SKILL.md`
  - **OpenAI Codex:** `.agents/skills/<skill-name>/SKILL.md`
  - **Cursor:** `.agents/skills/<skill-name>/SKILL.md`
  - **Google Antigravity / Gemini CLI:** `.agent/skills/<skill-name>/SKILL.md` or `.agents/skills/<skill-name>/SKILL.md`
- **Project Instructions Entry:**
  - **Claude Code:** `CLAUDE.md`
  - **OpenAI Codex:** `AGENTS.md`
  - **Cursor:** `.cursor/rules/` or `AGENTS.md`
  - **Google Antigravity / Gemini CLI:** `AGENTS.md`
- **Skill Invocation:**
  - **Claude Code:** `/<skill-name>` (or natural language)
  - **OpenAI Codex:** `$<skill-name>` (or natural language)

---

## 2. Connecting `ultimate-ui-frontend` Across Projects

Because the topic guides inside `ultimate-ui-frontend` link across sibling directories (`../workflows/design-discovery.md`, `../foundations/`, `../gallery/`), **install or clone the complete `ultimate-ui-frontend` directory cleanly** rather than copying isolated subfolders:

### Method A: Install from `BIN0806/agent-skills` (Self-Contained Skill Package)
Run from this catalog clone (or via Skills CLI in your project):
- **All agents (`.`/`.agents/skills/` via `install.sh`):** `./install.sh -c ui-ux /path/to/target-project` (or `./install.sh --skill ultimate-ui-frontend /path/to/target-project`)
- **Claude Code (`~/.claude/skills/` or `.claude/skills/`):** `npx skills add BIN0806/agent-skills -a claude-code --skill ultimate-ui-frontend`
- **OpenAI Codex (`~/.agents/skills/` or `.agents/skills/`):** `npx skills add BIN0806/agent-skills -a codex --skill ultimate-ui-frontend`

### Method B: Point Directly at Standalone `BIN0806/ultimate-ui-frontend`
Clone `ultimate-ui-frontend` once with submodules (`git clone --recurse-submodules https://github.com/BIN0806/ultimate-ui-frontend.git ~/tools/ultimate-ui-frontend`), then reference that path inside your target app:
- **Claude Code (`CLAUDE.md`):** Point to `~/tools/ultimate-ui-frontend/AGENTS.md` and `index/task-router.md`.
- **OpenAI Codex (`AGENTS.md`):** Point to `~/tools/ultimate-ui-frontend/AGENTS.md` and `index/task-router.md`.

### Registering the 4 Standalone Upstream Skills (`BIN0806/ui-frontend`)
The four standalone skills under [`BIN0806/ui-frontend`](https://github.com/BIN0806/ui-frontend/tree/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills) (`design-styles`, `ux-principles`, `text-animations`, `unslop-writing`) can also be copied directly from a submodule clone:
- **Claude Code:** `mkdir -p ~/.claude/skills && cp -R upstream/ui-frontend/11-ai-agent-skills-workflows/skills/* ~/.claude/skills/`
- **OpenAI Codex:** `mkdir -p ~/.agents/skills && cp -R upstream/ui-frontend/11-ai-agent-skills-workflows/skills/* ~/.agents/skills/`
- **Google Antigravity:** `mkdir -p ~/.gemini/config/skills && cp -R upstream/ui-frontend/11-ai-agent-skills-workflows/skills/* ~/.gemini/config/skills/`

---

## 3. Installing External Frontend Plugins, Skills & MCP Servers

> [!TIP]
> Avoid installing both a plugin version and a manual copy of the same skill simultaneously, or agents may load it twice.

### `heydamir/unslop` (Anti-AI-Slop Redline Audit & 9-Pass Cleanup)
- **Claude Code:** `claude plugin install unslop --marketplace heydamir/unslop` (or copy `skills/unslop` to `~/.claude/skills/`); invoke with `/unslop`.
- **OpenAI Codex:** `$skill-installer install https://github.com/heydamir/unslop/tree/main/skills/unslop` (or copy `skills/unslop` to `~/.agents/skills/`); invoke with `$unslop`.
- **Antigravity:** Copy `skills/unslop` to `~/.gemini/config/skills/` (or `.agents/skills/`).

### `LemonFace0309/charles-skills` (`charles-ux-animation`)
- **Claude Code:** `/plugin install design --marketplace LemonFace0309/charles-skills` or `npx skills add LemonFace0309/charles-skills --skill charles-ux-animation` (invoke with `/charles-ux-animation` or `/design:charles-ux-animation`).
- **OpenAI Codex:** `npx skills add LemonFace0309/charles-skills --skill charles-ux-animation` or copy `skills/design/charles-ux-animation` into `~/.agents/skills/` (invoke with `$charles-ux-animation`).

### Anthropic `frontend-design` (`anthropics/skills`)
- **Claude Code:** `/plugin marketplace add anthropics/skills` or `npx skills add https://github.com/anthropics/skills --skill frontend-design` (`~/.claude/skills/`).
- **OpenAI Codex:** `npx skills add https://github.com/anthropics/skills --skill frontend-design` or copy `skills/frontend-design` into `~/.agents/skills/`.
- **Cursor:** `npx skills add https://github.com/anthropics/skills --skill frontend-design -a cursor`.

### Vercel `web-design-guidelines` & `react-best-practices`
- **Claude Code / OpenAI Codex:**
  ```bash
  npx skills add vercel-labs/agent-skills --skill web-design-guidelines
  npx skills add vercel-labs/agent-skills --skill react-best-practices
  ```

### `pbakaus/impeccable` (24 Steering Commands & `impeccable detect`)
- **Claude Code / OpenAI Codex (run in target project root):**
  ```bash
  npx impeccable install
  ```

### Watermelon UI MCP Server (`https://mcp.watermelon.sh/mcp`)
- **Claude Code:** `claude mcp add --transport http watermelon https://mcp.watermelon.sh/mcp`
- **OpenAI Codex:** `codex mcp add watermelon --url https://mcp.watermelon.sh/mcp`

### Chrome DevTools MCP (`ChromeDevTools/chrome-devtools-mcp`)
- **Claude Code:** `claude mcp add chrome-devtools --scope user npx chrome-devtools-mcp@latest` (or `/plugin marketplace add ChromeDevTools/chrome-devtools-mcp` -> `/plugin install chrome-devtools-mcp@chrome-devtools-plugins`).
- **OpenAI Codex:** `codex mcp add chrome-devtools -- npx chrome-devtools-mcp@latest` (or `codex plugin marketplace add ChromeDevTools/chrome-devtools-mcp` -> `codex plugin add chrome-devtools-mcp@chrome-devtools-plugins`).
- **Gemini CLI / Antigravity:** `gemini extensions install --auto-update https://github.com/ChromeDevTools/chrome-devtools-mcp`.
