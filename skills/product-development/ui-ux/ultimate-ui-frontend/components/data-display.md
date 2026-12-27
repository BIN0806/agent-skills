# Data Display, Tables & Charts

Operational data display prioritizes legibility, scan speed, and truthful encoding over decorative flourishes.

## 1. Tables & Dense Lists
- **Tabular Figures:** Apply `font-variant-numeric: tabular-nums` on every numeric column and right-align comparable currency/metric cells using one consistent decimal format.
- **Sticky Headers & State Contrast:** Use opaque `position: sticky; top: 0` headers and make row states clearly distinguishable: header, active/in-use value, hover, selected, and `:focus-visible` (`unslop` checklist).
- **Virtualize Long Sets:** Virtualize lists/tables `> 50` rows (`virtua`, `@tanstack/react-virtual`) or apply `content-visibility: auto`.
- **Empty & Overflow Handling:** Use `min-w-0` + `truncate` or controlled wrapping inside flex/grid cells, and design distinct empty states for zero data vs zero filter matches.

## 2. KPI Stat Cards
- **Numbers carry the card:** Label + large tabular figure + clear comparison delta (`+12% vs last month`, never bare `+12%`).
- **Strip decorative clutter:** Omit fake mini sparklines, tally marks, and arbitrary corner icon tiles (`unslop` Pass 7). Only include a rendered artifact if it directly illustrates the figure (e.g., an invoice thumbnail or card summary).

## 3. Charts (`Bklit UI` vs `Apache ECharts`)
- **Chart Hierarchy:** Feature **one** clear primary chart per dashboard screen; pair supporting data in smaller, structurally distinct formats (ranked progress list or compact table) rather than two equal rival charts.
- **Color Discipline:** Highlight one tracked series or current period in the accent color while keeping historical comparisons muted gray; use multi-hue series strictly when distinguishing independent categories.
- **Engine Choice:**
  - Composable `shadcn/ui` React/Next.js dashboards -> [**Bklit UI**](https://ui.bklit.com) (D3 + Motion + Tailwind).
  - Massive datasets (10,000+ points), live streams, 3D globes, or complex geo plots -> [**Apache ECharts**](https://echarts.apache.org) (Canvas mode).
