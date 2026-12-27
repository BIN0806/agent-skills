# Repository Maintenance Scripts

Zero-dependency Python 3 standard-library utilities for validating repository integrity and verifying index consistency.

## Activation Conditions
Run these tools before committing changes, after updating `upstream/ui-frontend`, or when adding new skills, aesthetics, textures, or external resources.

## Contents

- [`validate-repository.py`](validate-repository.py) — Validates internal Markdown and HTML links, JSON syntax, required index metadata, duplicate resource IDs, Agent Skills `SKILL.md` frontmatter, directory `README.md` presence, empty/placeholder checks, Git submodule configuration, and documentation hygiene.
- [`generate-index.py`](generate-index.py) — Audits or updates skill and topic catalog metadata across `index/skill-index.json` and `backgrounds-and-textures/selection-guide.md`.

## Usage

```bash
python3 scripts/validate-repository.py
python3 scripts/generate-index.py --check
```
