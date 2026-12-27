---
name: design-systems
description: Author, extract, and enforce DESIGN.md specifications, semantic CSS/Tailwind tokens, motion tokens, and light/dark theming. Integrates Refero Styles and awesome-design-md brand references without copying protected brand assets. Do not use for one-off copy edits or isolated bug fixes.
license: MIT
metadata:
  role: specialized-skill
  upstream_partners: refero-styles, awesome-design-md, impeccable
---

# Design Systems Guide

A clear `DESIGN.md` and token sheet prevent AI agents from guessing fonts, colors, spacing, and component geometry on every prompt.

## When NOT to Activate

- One-off bug fixes inside a codebase that already enforces clear tokens.
- Pure prose copywriting or backend tasks.
- Copying third-party trademarks, proprietary logos, or exact brand marketing copy (adopt structural grammar and visual relationships only).

## Workflow

1. **Check for an existing design system first:** Scan CSS custom properties, `tailwind.config.*` / `@theme`, token JSON, core UI primitives, and any existing `DESIGN.md` or `PRODUCT.md` in strict priority order ([`design-documentation.md`](design-documentation.md)).
2. **Use external references cleanly when exploring or mimicking a craft bar:**
   - Browse [Refero Styles](https://styles.refero.design) (2,000+ `DESIGN.md` extractions) or `VoltAgent/awesome-design-md` (`getdesign.md`, 134+ brands cataloged in [`../upstream/ui-frontend/07-design-systems-tokens/brand-design-systems-catalog.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/07-design-systems-tokens/brand-design-systems-catalog.md)).
   - Study structural proportions, contrast hierarchy, typography pairings, and spacing rhythm—then replace brand colors, names, logos, and assets with the target product's identity.
3. **Author `DESIGN.md` in the target project root** using [`DESIGN.template.md`](DESIGN.template.md) and the canonical 8-section + YAML frontmatter specification in [`../upstream/ui-frontend/07-design-systems-tokens/design-md-specification.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/07-design-systems-tokens/design-md-specification.md).
4. **Define complete semantic token layers:** Cover color roles ([`design-tokens.md`](design-tokens.md)), typography, 4px spacing, nested radii, elevation, and motion ([`motion-tokens.md`](motion-tokens.md)), plus clean light/dark overrides ([`theming.md`](theming.md)).
5. **Extract components carefully:** Follow the 3x repetition rule in [`component-architecture.md`](component-architecture.md) so shared tokens stay clean without premature over-abstraction.

## Validation

- Ensure normative YAML frontmatter values match prose examples inside `DESIGN.md`.
- Keep all interactive surfaces `>= 4.5:1` / `>= 3.0:1` WCAG AA contrast.
- Verify no drift between `DESIGN.md` and live CSS tokens (using `npx impeccable detect` when available).
