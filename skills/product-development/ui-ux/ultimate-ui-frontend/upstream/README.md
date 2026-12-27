# Upstream Repositories

External knowledge bases and companion skills integrated into this skill package are linked at pinned revisions rather than duplicated inside `BIN0806/agent-skills`.

## Pinned Knowledge Base (`BIN0806/ui-frontend`)

| Resource | Repository | Pinned Commit | Purpose | Direct Reference |
|---|---|---|---|---|
| `BIN0806/ui-frontend` | [`BIN0806/ui-frontend`](https://github.com/BIN0806/ui-frontend) | `4a974f5a2681d21ea1580c0d595fc7b53e4aa76a` | 11 frontend design disciplines, `INDEX.md` / `INDEX.json`, `SOURCE_REGISTRY.md`, and 4 verbatim skills (`design-styles`, `ux-principles`, `text-animations`, `unslop-writing` + `clean.py`) | [`ui-frontend/README.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/README.md) |

## Activation & Usage

- **Inside `BIN0806/agent-skills` (this installed skill package):** Discipline docs link directly to the pinned files in [`BIN0806/ui-frontend`](https://github.com/BIN0806/ui-frontend/tree/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a) ([`INDEX.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/INDEX.md) · [`INDEX.json`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/INDEX.json)).
- **Standalone full repository with checked-out submodule:** If you want `upstream/ui-frontend/` checked out locally offline alongside all scripts, clone the standalone [`BIN0806/ultimate-ui-frontend`](https://github.com/BIN0806/ultimate-ui-frontend) repository:

```bash
git clone --recurse-submodules https://github.com/BIN0806/ultimate-ui-frontend.git
```

## Direct Upstream Skills & Registries

Single-skill repositories and component registries (`charles-ux-animation`, `heydamir/unslop`, Anthropic `frontend-design`, Cult UI, Watermelon UI, Skiper UI, and Refero Styles) are integrated via pinned hyperlinks in [`../references/SOURCE_REGISTRY.md`](../references/SOURCE_REGISTRY.md) and [`../index/resource-index.json`](../index/resource-index.json).

## Related Directories

- [`../index/`](../index/README.md) — Task routing and machine-readable resource indexes
- [`../references/`](../references/README.md) — Provenance, licenses, and external skill installation instructions
