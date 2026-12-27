---
name: anti-ai-slop
description: Audit and transform generic, AI-generated ("vibecoded") interfaces into deliberate, product-specific designs. Integrates heydamir/unslop's 9-pass redline workflow, impeccable's 63 detector rules, and Murphmaxxing's 20 UI fixes. Do not invent fake metrics/reviews or redesign already-crafted screens unnecessarily.
license: MIT
metadata:
  role: orchestration-skill
  upstream_partners: unslop, impeccable, murphmaxxing-20-ui-tricks
---

# Anti-AI-Slop Guide

Slop spreads color and effects across chrome—backgrounds, borders, badges, headings, and empty blobs—while leaving the product itself generic. Craft keeps chrome quiet and concentrates richness into **one or two authentic product moments** (a real product preview, a purposeful chart, or a crafted object from the product's world).

## When NOT to Activate

- Backend-only or API tasks.
- Already well-crafted UI with zero slop tells (acknowledge the quality; offer at most 2–3 tiny tweaks without rewriting).
- When an explicit user brief or locked `DESIGN.md` intentionally specifies a bold style rule (e.g., hard Neo-brutalist shadows or Y2K gloss—verify craft rather than stripping the chosen style).

## Sequential Workflow (Orchestrating `heydamir/unslop`)

1. **Inspect visually first:** Read the rendering code and, when possible, inspect live screenshots at `1440x900` and `390x844` (or use `heydamir/unslop`'s `scripts/snapshot.mjs` for live URLs).
2. **Audit before changing anything:** List each detected tell from [`audit-checklist.md`](audit-checklist.md) and `impeccable`'s 63 rules ([`../upstream/ui-frontend/02-visual-design-aesthetics/anti-slop-visual-craft.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/02-visual-design-aesthetics/anti-slop-visual-craft.md)), naming where it lives. Check RTL (`rtl.md`) or CJK (`cjk.md`) first if applicable.
3. **Assess severity:**
   - **Heavy slop:** Run the full 5-line Direction + 9-Pass cleanup below.
   - **Light slop (Polish mode):** Fix only the flagged items while preserving existing brand palette, layout, and type.
   - **No slop:** Report cleanly and stop unless user requests specific enhancements.
4. **Establish the 5-line Direction (`heydamir/unslop`):** Confirm with the user before major rewrites:
   - **Product:** Plain 1-sentence description of what it does and for whom.
   - **Character:** 2–3 concrete adjectives (ban *clean, modern, sleek, minimal, premium*).
   - **World:** Material/place the product belongs to (sets neutral tint, accent, and visual).
   - **Moments:** 1–2 focal areas carrying color/detail (chart, rendered product artifact, world object).
   - **Signature:** 1 consistent detail unique to this product (e.g., keycaps, live dot, route line).
5. **Execute the 9 passes in strict order:**
   1. **Spacing** (`4px` grid, `2:1` proximity, aligned columns)
   2. **Color** (tinted neutral ramp, 3 text roles, 1 accent, strip glows/purple gradients)
   3. **Icons** (replace emojis with 1 uniform `16–18px` `1.5`-stroke icon set)
   4. **Copy** (`../copywriting/GUIDE.md` + concrete headlines, zero fake proof)
   5. **Type** (product-fitted font, weights `400–600`, sentence case, `tabular-nums`)
   6. **Layout** (asymmetric splits / real app proportions, keep section order)
   7. **Details** (nested radii `outer - padding`, keycaps, varied stat/chart rhythm)
   8. **Visuals** (replace glossy blobs with product preview or world object)
   9. **Motion** (remove unrequested loops/`transition: all`, 1 clean ease-out curve)
6. **Before-and-after verification:** Re-render and verify against [`../workflows/quality-assurance.md`](../workflows/quality-assurance.md). Keep existing product features and section order intact unless asked to change them.
