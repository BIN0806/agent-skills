# Components

Architecture, accessibility, and selection guidance for core UI primitives alongside evaluated external component libraries and registries.

## Activation Conditions

Read files in `components/` when:
- Choosing whether to build custom primitives, copy registry source files, or use headless accessible libraries.
- Designing buttons, cards, forms, navigation bars, modals/drawers, or tables/charts.
- Deciding between Watermelon UI, Cult UI, Skiper UI, or upstream registries (`Kokonut UI`, `React Bits`, `Motion Primitives`, `Bklit UI`, `Apache ECharts`).

## Contents

- [`component-selection.md`](component-selection.md) — Build vs registry vs headless primitive matrix and compatibility hygiene.
- [`buttons.md`](buttons.md) — Hierarchy, `44px` hit areas, `0.97` tactile press, optical vertical alignment, and async states.
- [`cards.md`](cards.md) — Anti-nested-card rules, varying visual density, stationary hover wrappers, and authentic data.
- [`forms.md`](forms.md) — Fieldset sizing, input types, search-first long pickers, and unified label-control hit targets.
- [`navigation.md`](navigation.md) — Header nav, `240–280px` sidebars, command palettes (`⌘K`), tabs, and mobile sheets.
- [`dialogs.md`](dialogs.md) — Modals vs drawers vs popovers vs confirmation dialogs (`inert`, focus trap, scrims, Poka-Yoke).
- [`data-display.md`](data-display.md) — Tables (`tabular-nums`, sticky headers, virtualization), KPI stat cards, and chart libraries.
- [`libraries/`](libraries/README.md) — Detailed evaluations of Watermelon UI, Cult UI, and Skipper/Skiper UI.
