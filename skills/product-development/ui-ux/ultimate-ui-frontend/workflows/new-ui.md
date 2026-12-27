# New UI Workflow

End-to-end execution sequence for creating a new web application, dashboard, portfolio, or landing page from scratch.

## Steps

1. **Discover & Lock Direction:**
   - Check if the target project already defines `DESIGN.md` / `PRODUCT.md`.
   - If not, execute [`design-discovery.md`](design-discovery.md) and persist the approved direction into the target project's `design-preferences.json` + `DESIGN.md`.
   - Load the matching product playbook from [`../product-patterns/`](../product-patterns/README.md).
2. **Plan Art Direction & Structure (Two-Pass Check):**
   - Apply [`../aesthetics/art-direction.md`](../aesthetics/art-direction.md) and Anthropic's [`frontend-design`](https://github.com/anthropics/skills/tree/main/skills/frontend-design): establish 4–6 hex/OKLCH tokens, 1–2 fonts, layout wireframe, and focal hero concept.
   - Verify the plan does not collapse into generic AI defaults (`../anti-ai-slop/`).
3. **Establish Tokens & Components:**
   - Create CSS custom properties / Tailwind `@theme` tokens (`../design-systems/design-tokens.md` + `motion-tokens.md`).
   - Pick only the components needed (`../components/component-selection.md`), sourcing from installed primitives or vetted MIT registries (`Watermelon UI`, `Cult UI`) where appropriate.
4. **Author Copy & Content:**
   - Write real product-specific headlines, action-naming buttons, and helpful error/empty states (`../copywriting/GUIDE.md`), passing prose through `unslop-writing` checks. Never invent reviews, stats, or claims.
5. **Implement Layout, Interaction & Motion:**
   - Enforce `4px` spacing rhythm, `2:1` proximity, `45–75ch` reading measure, all 9 UI states (`../interaction-design/feedback-and-states.md`), `1:1` direct gestures, and purposeful motion (`../motion-and-animation/GUIDE.md`).
6. **Review & Validate:**
   - Run [`visual-review.md`](visual-review.md) and [`quality-assurance.md`](quality-assurance.md) across `1440×900`, `390×844`, keyboard traversal, and `prefers-reduced-motion: reduce`.
