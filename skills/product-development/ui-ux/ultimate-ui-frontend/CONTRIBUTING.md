# Contributing to `ultimate-ui-frontend`

Thank you for helping keep this knowledge orchestration repository accurate, concise, and practical for both human developers and AI coding agents.

## Core Guidelines

1. **Preserve modularity and progressive disclosure.** Never merge topics into a monolithic `SKILL.md` or copy entire external repositories when direct references suffice.
2. **Verify upstream sources directly.** Inspect actual files, licensing, commit hashes, and live endpoints before documenting capabilities or installation commands. Never fabricate features, metrics, or unavailable URLs.
3. **Avoid duplicate knowledge.** If `upstream/ui-frontend/` or another verified upstream repository already holds an authoritative implementation recipe, link directly to it and write local guidance only for synthesis, selection criteria, or gap coverage.
4. **Follow documentation standards.** Keep prose concise, actionable, and free of hype or social-handle clutter after individual principles. Centralize provenance and attribution in `references/SOURCE_REGISTRY.md` and `references/LICENSES.md`.

---

## Common Maintenance Tasks

### 1. Add a New External Resource

1. Inspect the source repository or site (purpose, tech stack, license, commit SHA or verification date, availability).
2. Place a concise guide in the appropriate directory (e.g., `components/libraries/<name>.md` or `inspiration-and-tools/`).
3. Register the resource in [`index/resource-index.json`](index/resource-index.json) with verified metadata (`id`, `name`, `category`, `type`, `source`, `entrypoint`, `use_when`, `skip_when`, `integration`, `verified_commit`, `verification_status`, `license`).
4. Add provenance and license entries in [`references/SOURCE_REGISTRY.md`](references/SOURCE_REGISTRY.md) and [`references/LICENSES.md`](references/LICENSES.md).
5. Update [`index/task-router.md`](index/task-router.md) and the root [`README.md`](README.md) task table if it unlocks a new workflow.

### 2. Add a Specialized Skill

1. Create a `SKILL.md` inside the matching topic directory (ensuring the parent folder name matches the YAML `name` field per the [Agent Skills specification](https://agentskills.io/specification): lowercase `a-z`, `0-9`, single hyphens, max 64 chars).
2. Include `name` and a clear `description` (max 1024 chars) stating what it does and exact activation triggers.
3. Keep the `SKILL.md` concise: document scope, when *not* to activate, conflict resolution, and links to local/upstream references.
4. Register the skill in [`index/skill-index.json`](index/skill-index.json) and [`references/external-skills.md`](references/external-skills.md).

### 3. Add a Visual Aesthetic or Surface Treatment

- **Overall aesthetic (Catalog A):** Verify whether it belongs upstream in `design-styles` or as a local synthesis entry in [`aesthetics/aesthetic-catalog.md`](aesthetics/aesthetic-catalog.md) and [`aesthetics/style-combinations.md`](aesthetics/style-combinations.md).
- **Surface or background treatment (Catalog B):** Add a numbered file in `backgrounds-and-textures/styles/`, register it in [`backgrounds-and-textures/selection-guide.md`](backgrounds-and-textures/selection-guide.md), and add an interactive lightweight CSS/SVG/Canvas preview in [`gallery/`](gallery/README.md).

### 4. Add a Component Library

1. Create `components/libraries/<library-name>.md` covering purpose, categories, supported frameworks, installation/CLI/MCP access, license, when to use, compatibility caveats, and when *not* to use.
2. Add a comparison row in [`components/libraries/README.md`](components/libraries/README.md).
3. Register metadata in [`index/resource-index.json`](index/resource-index.json), [`references/SOURCE_REGISTRY.md`](references/SOURCE_REGISTRY.md), and [`references/LICENSES.md`](references/LICENSES.md).

### 5. Update an Upstream Submodule

```bash
# Inspect current submodule commit
git submodule status

# Update upstream/ui-frontend to the latest upstream commit
git -C upstream/ui-frontend fetch origin main
git -C upstream/ui-frontend checkout <verified-commit-sha>

# Record the new commit in manifests and registries
# Edit references/upstream-manifest.json, references/SOURCE_REGISTRY.md, and index/resource-index.json
```

Stage the updated submodule pointer along with the updated registry files before committing.

### 6. Refresh Pinned Sources

For direct-reference repositories (`charles-skills`, `unslop`, `anthropics/skills`, `cult-ui`):
1. Check latest commit SHA, license, and changed skill paths.
2. Update `verified_commit`, `verification_status`, and verification dates in `index/resource-index.json`, `references/SOURCE_REGISTRY.md`, and `references/upstream-manifest.json`.
3. Confirm all local deep links still resolve against the upstream branch/path.

### 7. Validate and Regenerate Indexes

Run these checks before opening a pull request or committing:

```bash
python3 scripts/generate-index.py --check
python3 scripts/validate-repository.py
```

Both scripts use Python 3 standard library only and require zero external packages.
