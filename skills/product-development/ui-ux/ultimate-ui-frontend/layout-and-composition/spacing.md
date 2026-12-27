# Spacing Systems & Proximity

Consistent spacing replaces guesswork and decorative divider lines with clear visual hierarchy.

## 1. The 4-Point Base Grid
Use multiples of `4px` (`4, 8, 12, 16, 24, 32, 48, 64, 96, 128`) as the practical default (`2px` steps are acceptable strictly inside compact micro-controls or optical centering):
- **Tight internal group gaps:** `4–8px` (or `2–4px` between dense sidebar items).
- **Control & form row padding:** `12–16px` (`8px` minimum floor inside bordered boxes).
- **Card internal padding:** `20–24px` (page edge padding `24–32px`; compact sidebars `~16px`).
- **Landing page section gaps:** `80–128px`.

## 2. Structural Spacing Rules
- **2:1 Proximity Ratio:** Space *inside* a logical group must be at most half the space *between* groups. Place form labels significantly closer to their own `<input>` than to the field above.
- **Heading Rhythm:** Space above a heading must always exceed space below it so headings visually bind to the section they introduce.
- **Avoid Monotonous Spacing:** Using `16px` or `24px` between every element flattens hierarchy—contrast tight inner groupings with generous structural breaks.
- **Nested Corner Radius Geometry:** When rounding nested containers, compute `innerRadius = outerRadius - paddingBetween` (clamped at `>= 4px` when rounded; tags `4–6px`, inputs/buttons `8–10px`, cards `12–16px`, panels `14–20px` unless a deliberate square or pill style governs).

*Exception:* Existing `DESIGN.md` tokens or specialized styles (such as Neo-brutalism's `6px` square-corner grid or Pixel Art's `8px` block grid) supersede generic radii and gaps.
