# Design Tokens

Design tokens form the single source of truth linking design decisions in `DESIGN.md` to CSS variables and component styles.

## Token Hierarchy

1. **Primitive tokens (palette & scale):** Raw neutral ramps (`--neutral-50..950` in `oklch()`), 4px spacing steps (`--space-1` `4px` to `--space-32` `128px`), radius scale, font stacks.
2. **Semantic role tokens (preferred in components):**
   - Surfaces: `--bg-canvas`, `--bg-surface`, `--bg-elevated`, `--bg-scrim`
   - Text: `--text-primary`, `--text-secondary`, `--text-muted`
   - Borders: `--border-hairline`, `--border-control`
   - Actions: `--accent-solid`, `--accent-ink`, `--focus-ring`
   - Status: `--status-success`, `--status-warning`, `--status-error`
3. **Component tokens (sparingly):** Only where shared semantics need local overrides (e.g., `--btn-height-hero: 48px`, `--sidebar-width: 260px`).

## Tailwind v4 `@theme` & CSS Variables
Define semantic tokens in `:root` (and `[data-theme="dark"]` / `prefers-color-scheme: dark`) and map them cleanly into `@theme` so utilities (`bg-surface`, `text-muted`) stay synchronized with vanilla CSS rules. Keep primitive values out of component files wherever semantic tokens exist.
