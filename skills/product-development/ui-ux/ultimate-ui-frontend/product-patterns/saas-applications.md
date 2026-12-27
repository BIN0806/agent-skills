# SaaS Applications Playbook

**Primary User Objective:** Complete recurring multi-step workflows reliably, configure workspaces, and collaborate with minimal cognitive overhead (`Operate` mode).

## Recommended Information Hierarchy
1. **Predictable Shell (`Jakob's Law`):** Fixed sidebar navigation, top search / `⌘K` command palette, contextual view header with **1** primary action (`Von Restorff`).
2. **Primary Workspace View:** Task-focused list, canvas, or editor using progressive disclosure (`~3` core options upfront, secondary settings behind `<= 2` levels).
3. **Contextual Inspectors / Drawers:** Secondary details slide out cleanly without forcing full context-loss page hops.

## Layout, Aesthetics, Type & Spacing
- **Layout:** Clean `1`-level surface containment (`6–10%` hairline borders + subtle surface luminance steps), `16–24px` panel padding, `4px` spacing rhythm.
- **Aesthetics:** Established project `DESIGN.md` or clean product-tinted neutral system (`Refero Styles` / `awesome-design-md` SaaS benchmarks such as Linear/Stripe/Vercel grammar).
- **Typography & Spacing:** `14–16px` interface text, `400–500` heading weights, sentence case, keycap shortcut chips (`⌘ K`).
- **Motion Intensity:** Crisp & restrained (`0ms` on `⌘K`/arrows/tabs; `150–250ms` popovers/drawers with `20–30%` faster exits; `4–10s` Undo toasts instead of repetitive confirm modals).

## Key Components & Accessibility
- Tolerant validated forms (`../interaction-design/forms-and-inputs.md`), Poka-Yoke typed confirmation for destructive deletion, `Watermelon UI` blocks/dashboards or `Radix`/`Base UI` primitives, URL-synced filters/tabs, `40–44px` hit targets, `beforeunload` unsaved edit guards.

## Common Mistakes
- Hiding core daily actions inside nested menus, `"Are you sure?"` modals on reversible deletes, exposing internal backend schema names (`webhook_payload`) instead of user concepts, animating `⌘K` menus slowly on every keystroke.

## Routing & Review Criteria
- **Local directories:** [`../ux-psychology/`](../ux-psychology/README.md), [`../interaction-design/`](../interaction-design/README.md), [`../design-systems/`](../design-systems/README.md), [`../components/`](../components/README.md).
- **Upstream references:** [`ux-principles/SKILL.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/ux-principles/SKILL.md), [`brand-design-systems-catalog.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/07-design-systems-tokens/brand-design-systems-catalog.md), [`Watermelon UI`](https://ui.watermelon.sh).
- **Final Review:** All 9 UI states complete, keyboard shortcuts + pointer parity, zero layout shift, honest action copy.
