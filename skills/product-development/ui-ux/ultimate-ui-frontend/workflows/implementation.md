# Implementation Workflow

Bridge approved design decisions cleanly into production code without dependency bloat or token drift.

## Execution Rules

1. **Inspect target stack first:** Read `package.json`, CSS/Tailwind config (`@theme` / `tailwind.config.*`), `DESIGN.md`, and existing primitives. Build in the project's existing styling and motion stack (CSS, Tailwind, React, Motion, etc.).
2. **Apply tokens before building screens:** Wire semantic CSS variables (`--bg-canvas`, `--bg-surface`, `--text-primary`, `--accent-solid`, `--ease-out`, `--duration-modal-in`) before styling individual components.
3. **Source components selectively:** Prefer native HTML or existing headless primitives (`Radix`, `Base UI`, `React Aria`). Pull copy-paste registry components (`Watermelon UI`, `Cult UI`) selectively only when needed and refactor them to match local tokens and reduced-motion rules.
4. **Implement all 9 states per component:** Never ship happy-path-only views; include hover (`@media (hover: hover)`), `:focus-visible`, `:active`, disabled, loading, empty, error, and success states.
5. **Respect progressive enhancement:** Guard newer CSS/JS features (`text-box`, `ViewTransition`, `animation-timeline`) cleanly so baseline layouts never break.
6. **Follow clean code discipline:** Extract shared variants once pattern repetition crosses `>= 3` identical-intent uses (`../design-systems/component-architecture.md`).
