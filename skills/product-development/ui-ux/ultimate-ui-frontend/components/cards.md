# Cards

Cards group related information cleanly (`Common Region`)—until overused into repetitive template scaffolding.

## Guidelines

- **Do not nest cards inside cards inside cards:** Cap boxed containment at `1` level (absolute max `2`). Use whitespace (`2:1` proximity) and `6–10%` ink hairlines inside cards instead of drawing boxes inside boxes.
- **Avoid the AI feature-card template:** Do not default every marketing section to three identical rounded cards topped by glowing gradient icon tiles and one vague marketing sentence. Vary card proportions (`wide chart + narrow ranked list`, `3–4 compact KPI stats above one chart`) and use real product details.
- **Consistent internal rhythm:** Card padding `20–24px` (`>= 12–16px` floor), inner corner radius `outerRadius - padding` (when rounded, typically `12–16px` cards containing `8–10px` inner buttons).
- **Hover without cursor flicker:** Never translate a card directly on `:hover`; attach `:hover` to a stationary outer wrapper and shift `.card-surface` inside (`translate: 0 -2px`), gated inside `@media (hover: hover) and (pointer: fine)`.
- **Clickable whole-card discipline:** When an entire card links to detail view, avoid burying separate conflicting links inside it or making text impossible to select—use the accessible stretched-link pattern or explicit trigger button.
