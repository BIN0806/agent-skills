# Index & Task Routing

This directory provides fast human- and machine-readable routing so developers and AI agents load only the exact modules needed for a task.

## Contents

- [`task-router.md`](task-router.md) — Intent-based routing matrix specifying primary directories, skills, upstream links, prerequisites, outcomes, and exclusion rules.
- [`decision-tree.md`](decision-tree.md) — Step-by-step triage flow for discovery, surface modes, and conflict precedence.
- [`resource-index.json`](resource-index.json) — Machine-readable registry of external repositories, component libraries, references, and submodule resources.
- [`skill-index.json`](skill-index.json) — Machine-readable registry of local routing skills and upstream skills with `use_when` and `skip_when` metadata.

## Maintenance

Validate and inspect index consistency with:

```bash
python3 scripts/generate-index.py --check
python3 scripts/validate-repository.py
```

## Related Directories

- [`../README.md`](../README.md) — High-level repository overview
- [`../references/`](../references/README.md) — Complete provenance, license terms, and skill installation instructions
