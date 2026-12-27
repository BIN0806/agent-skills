# Changelog

All notable changes to `ultimate-ui-frontend` are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this repository uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.2] - 2026-12-27

### Changed

- Added explicit side-by-side **Claude Code / OpenAI Codex / Cursor / Antigravity** path, invocation, plugin, and MCP command translations across `AGENTS.md`, `README.md`, `references/external-skills.md`, `components/libraries/watermelon-ui.md`, `prompts/README.md`, and `inspiration-and-tools/prototyping-tools.md`.

## [1.0.1] - 2026-12-27

### Fixed

- Resolved `skipper-ui.com` provenance via VeriSign WHOIS, DNS, and Wayback Machine checks: confirmed `skipper-ui.com` is an unregistered spelling variant of the active library at `https://skiper-ui.com` (registered `2025-01-01`).
- Standardized root `LICENSE` to pure MIT text for clean GitHub license detection and unified licensing guidance across `README.md` and `references/LICENSES.md`.
- Fixed visual and mobile layout defects in `gallery/` identified during live browser verification (`18-sqdots` SVG square-dot grid, edge-to-edge `.tex-layer` canvas sizing, full-width Bayer dither ramp, high-contrast backed `.mini-nav` over textures, mobile grid/composer `min-width: 0` overflow fix, tab scroll fade, and eager card painting).

## [1.0.0] - 2026-12-26

### Added

- Modular 21-directory frontend engineering, UI/UX design, motion, copywriting, and anti-slop knowledge architecture.
- Task-based routing system (`index/task-router.md`, `index/decision-tree.md`, `index/resource-index.json`, `index/skill-index.json`) and root `AGENTS.md` progressive-disclosure protocol.
- Git submodule integration for [`BIN0806/ui-frontend`](https://github.com/BIN0806/ui-frontend) under `upstream/ui-frontend/` (pinned to commit `4a974f5`).
- Primary-source inspection and routing for `charles-ux-animation`, `heydamir/unslop`, Anthropic `frontend-design`, Murphmaxxing's 20 UI tricks, Watermelon UI, Cult UI, Refero Styles, Manus, and transparent availability verification for `skipper-ui.com` vs `skiper-ui.com`.
- Agent Skills-compliant (`agentskills.io`) routing and specialized `SKILL.md` entry points across `aesthetics/`, `backgrounds-and-textures/`, `ux-psychology/`, `motion-and-animation/`, `design-systems/`, `copywriting/`, and `anti-ai-slop/`.
- Dual visual catalogs: Catalog A (22 overall UI aesthetics mapped to upstream `design-styles`) and Catalog B (all 22 surface and background treatments under `backgrounds-and-textures/styles/`).
- Reusable design discovery workflow (`workflows/design-discovery.md`), target-project preference schema (`preferences/schema.json`), and `DESIGN.template.md`.
- Eight product-specific playbooks (`product-patterns/`), structured QA/audit workflows (`workflows/`), copy-paste prompt templates (`prompts/`), and centralized provenance/licensing docs (`references/`).
- Lightweight, zero-build-step static HTML/CSS/JS visual gallery (`gallery/index.html`) featuring interactive specimens for Catalog A, Catalog B (all 22 textures), and aesthetic-texture combinations.
- Zero-dependency Python validation and index-generation tools (`scripts/validate-repository.py`, `scripts/generate-index.py`).
