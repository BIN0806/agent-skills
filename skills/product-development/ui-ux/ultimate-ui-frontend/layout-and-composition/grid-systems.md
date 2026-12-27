# Grid Systems & Layout Rhythm

Choose layout structures that clarify hierarchy rather than pouring every section into uniform three-column card templates.

## Core Layout Patterns

- **Full-Viewport App Shells (`Operate`):** Give applications and dashboards real viewport proportions—a `240–280px` sidebar plus fluid main workspace capped cleanly around `1440–1600px`, never squashed into a narrow centered marketing column.
- **Asymmetric Hero Splits (`Persuade`):** Pair left-aligned copy (`40–45%`) with a crisp product preview or real artifact (`>= 50%`), or place a wide scene hero with calm sky/empty space for text and the product view rising from the bottom edge.
- **Varied Bento & Data Rhythm:** Break monotonous equal-width card rows—pair 3–4 compact KPI figures over one wide primary chart, or pair a wide chart beside a narrow ranked list.
- **Prefer `gap` Over Margin Chains:** Use CSS Grid and Flexbox `gap` between siblings, and CSS Container Queries (`@container`) so reusable components adapt cleanly regardless of container placement.
- **Limit Container Nesting:** Keep boxed regions to `1` level (absolute max `2`); replace nested card-in-card-in-card stacks with whitespace and `6–10%` hairline rules.
- **First-Viewport Column Balance:** Avoid multi-column openings where one column overflows far below the fold while its sibling ends in dead empty space.

For visual stability (`CLS <= 0.1`), sticky headers, and scroll snap cues (`3.5` cards visible to avoid the illusion of completeness), see [`../upstream/ui-frontend/03-layout-spacing-composition/visual-stability-and-scroll-affordances.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/03-layout-spacing-composition/visual-stability-and-scroll-affordances.md).
