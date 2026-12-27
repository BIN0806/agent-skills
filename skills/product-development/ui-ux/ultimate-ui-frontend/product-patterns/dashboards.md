# Dashboards Playbook

**Primary User Objective:** Monitor operational state, spot anomalies, compare periods, and act fast without visual fatigue (`Operate` mode).

## Recommended Information Hierarchy
1. **Persistent App Shell:** Compact navigation sidebar (`240–280px`) + contextual header (`"October 2026"` or workspace title, never `"Welcome back! 👋"`).
2. **KPI Summary Strip (`3–4` compact metrics):** Label + `tabular-nums` big figure + comparative delta (`+12% vs last month`).
3. **One Dominant Primary Chart + Secondary Breakdown:** One major trend/comparison visualization supported by a smaller ranked list or data table—never two equal competing charts.

## Layout, Aesthetics, Type & Spacing
- **Layout:** Full-viewport shell (`1440–1600px` max content width, never squashed into a narrow marketing column). Vary grid rhythm (stat row above wide chart + narrow sidebar table).
- **Aesthetics & Color:** Visually quiet neutral graphite or clean warm/cool off-white chrome; reserve saturated color exclusively for **semantic status**, **1 active selection/accent**, and **meaningful chart series** (`unslop` Pass 2).
- **Typography & Spacing:** `14–16px` readable UI copy, sentence case labels (zero `PAID THIS MONTH` tracked uppercase), `32–36px` dense nav rows, `16–24px` panel padding, strict `tabular-nums` & consistent decimals.
- **Motion Intensity:** Minimal & ultra-fast (`0ms` for keyboard/tab switches; `100–200ms` for popovers/drawers; omit decorative bounce and generated hero scenes).

## Key Components & Accessibility
- Sticky table headers (`position: sticky`), distinct row states (`header`, `in-use`, `hover`, `selected`, `:focus-visible`), virtualized lists `> 50` rows, `Bklit UI` or `Apache ECharts` (`../components/data-display.md`), non-color status indicators + `aria-live` updates.

## Common Mistakes
- Rainbow bar charts, miniature sparklines cluttering every KPI card, glowing dark-mode borders, nested cards inside cards, shrinking sidebar columns into unreadable mobile zooms.

## Routing & Review Criteria
- **Local directories:** [`../ux-psychology/`](../ux-psychology/README.md), [`../layout-and-composition/`](../layout-and-composition/README.md), [`../components/data-display.md`](../components/data-display.md), [`../color-and-surfaces/`](../color-and-surfaces/README.md).
- **Upstream references:** [`ux-principles/SKILL.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/ux-principles/SKILL.md), [`component-architecture-and-data-viz.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/05-ui-patterns-interaction-copy/component-architecture-and-data-viz.md).
- **Final Review:** Scanability, `CLS <= 0.1`, keyboard row navigation, empty/error/loading skeleton states, responsive mobile simplification (`>= 11px` floor).
