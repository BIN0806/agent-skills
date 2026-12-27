# Foundations

Core cross-cutting UI/UX design fundamentals that apply regardless of framework, aesthetic direction, or surface type.

## Activation Conditions

Read files in `foundations/` when:
- Establishing baseline visual hierarchy, composition, color theory, or Gestalt grouping for a new interface.
- Resolving conflicting design heuristics across aesthetics, product density, or existing design systems.
- Auditing whether a layout communicates structure cleanly before adding decorative styling.

Skip `foundations/` when executing a narrow CSS bug fix or applying an already-specified token from an existing `DESIGN.md`.

## Contents

- [`design-principles.md`](design-principles.md) — Surface modes, contextual heuristics vs universal invariants, and conflict resolution rules.
- [`visual-hierarchy.md`](visual-hierarchy.md) — Focal points, scale contrast, primary/secondary actions, and the squint test.
- [`composition.md`](composition.md) — Spatial rhythm, framing product artifacts, optical centering, and figure-ground separation.
- [`color-theory.md`](color-theory.md) — Perceptual color roles, neutral tinting, temperature harmony, and semantic meaning.
- [`gestalt-principles.md`](gestalt-principles.md) — Proximity (2:1), common region, similarity, Prägnanz, uniform connectedness, and common fate.
- [`design-quality.md`](design-quality.md) — State completeness, content realism, accessibility floor, and product-fit verification.

## Relationship to Other Directories

- Visual styling & named directions -> [`../aesthetics/`](../aesthetics/README.md)
- Spatial layout & grids -> [`../layout-and-composition/`](../layout-and-composition/README.md)
- Behavioral UX laws -> [`../ux-psychology/`](../ux-psychology/README.md)
- Upstream primary-source synthesis -> [`../upstream/ui-frontend/01-design-principles-ux-psychology/`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/01-design-principles-ux-psychology/README.md)
