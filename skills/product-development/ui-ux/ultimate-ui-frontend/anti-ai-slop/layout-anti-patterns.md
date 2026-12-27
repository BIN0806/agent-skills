# Layout Anti-Patterns

Predictable layout scaffolding immediately signals an unedited template even when colors and fonts look acceptable.

## Common Tells & Fixes

1. **Center-stacking everything:**
   - *Tell:* Nav pill + badge + centered H1 + centered paragraph + 2 centered buttons + centered mockup down the spine.
   - *Fix:* Left-align text and pair with an asymmetric split (product view taking `>= 50%` width) or place headline in calm upper space of a full scene hero with product rising from the bottom edge.
2. **Identical 3-card feature grids & equal stat rows:**
   - *Tell:* Three identical side-by-side rounded boxes with identical icon + title + 1-line blurb (`monotonous-spacing`).
   - *Fix:* Vary proportions (3–4 compact stats above 1 wide chart; wide chart paired with narrow list; direct tabular layouts without card boxes).
3. **Nested cards inside cards (`nested-cards`):**
   - *Tell:* Rounded bordered panels placed inside rounded bordered cards inside a bordered section.
   - *Fix:* Limit containment to `1` level (`2` max); separate inner content using `2:1` spacing and `6–10%` ink hairlines.
4. **Arbitrary non-grid spacing (`mt-[13px]`, `gap-[22px]`):**
   - *Fix:* Quantize spacing strictly to the **`4px` scale** (`4, 8, 12, 16, 24, 32, 48, 64, 96`), tightening inner gaps and widening section separations (`80–128px` on landing pages).
5. **Pill-rounding everything (`border-radius: 9999px` on inputs, tags, cards, buttons):**
   - *Fix:* Size radius proportionally (`4–6px` tags, `8–10px` buttons/inputs, `12–16px` cards, `14–20px` panels) and compute `inner = outer - paddingBetween`.
6. **Shrinking dashboards into narrow centered marketing columns:**
   - *Fix:* Give `Operate` dashboards full viewport shell proportions (`240–280px` sidebar + `1440–1600px` max fluid content).
7. **Dead empty first-screen bands or overhanging multi-column mismatches (`first-viewport-column-overflow`):**
   - *Fix:* Compose `1440×900` and `390×844` viewports cleanly so content invites scroll without awkward gaps.
