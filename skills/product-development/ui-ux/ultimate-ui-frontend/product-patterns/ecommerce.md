# E-Commerce Playbook

**Primary User Objective:** Evaluate product quality visually, select variants confidently, and complete checkout with zero friction (`Persuade` -> `Operate`).

## Recommended Information Hierarchy
1. **Product Presentation:** High-clarity product photography/artifact first, crisp title, transparent price (`tabular-nums`), real availability/variant pickers (size/color), and **1** prominent Add-to-Bag primary CTA.
2. **Supporting Details (`Progressive Disclosure`):** Materials, sizing specs, shipping/returns clearly grouped without burying the buy box.
3. **Cart & Checkout Flow:** Single-decision steps, prefilled country/shipping city from postcode (`Tesler's Law`), tolerant phone/card chunking (`4-4-4-4` / `4-6-5`).

## Layout, Aesthetics, Type & Spacing
- **Layout:** Clean product gallery paired with sticky variant/purchase summary on desktop; immediate headline, product crop, and primary CTA within first `844px` on mobile.
- **Aesthetics:** Let genuine product photography/materials lead (`Luxury typography`, `Wabi-sabi`, `Bohemian`, `Neo-brutalism`, or `Swiss` depending on brand tier); keep store chrome crisp so product colors stay true.
- **Typography & Spacing:** `tabular-nums` on every price and discount calculation, clear contrast between original vs sale prices, `44px` minimum swatch/size picker buttons with shape/border + color selection indicators.
- **Motion Intensity:** Purposeful tactile feedback—smooth gallery snap (`scroll-snap-stop: always`), optional change-blindness cart arc (`~400ms` fly + single `1.16×` bag pop + `aria-live` announcement), instant quantity updates, fast checkout submission (`300ms` spinner delay -> clear confirmation).

## Key Components & Accessibility
- Accessible swatch pickers (text label + shape/border check, never color dot alone), disabled/crossed-out unavailable sizes with clear text, Undo toast for cart removal, honest error messages for declined cards (never humorous), non-fabricated reviews only.

## Common Mistakes
- Fabricating `"10,000+ 5-star reviews"`, pre-selecting paid shipping insurance or recurring subscriptions (`ethical defaults` violation), locking out paste on card/promo fields, resetting form inputs on validation failure.

## Routing & Review Criteria
- **Local directories:** [`../interaction-design/forms-and-inputs.md`](../interaction-design/forms-and-inputs.md), [`../ux-psychology/decision-making.md`](../ux-psychology/decision-making.md), [`../copywriting/microcopy.md`](../copywriting/microcopy.md).
- **Upstream references:** [`ux-principles/SKILL.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/ux-principles/SKILL.md) (#3, #14–#19, #36), [`charles-ux-animation`](https://github.com/LemonFace0309/charles-skills/tree/main/skills/design/charles-ux-animation) (add-to-bag arc example).
- **Final Review:** Checkout flow tested end-to-end with messy paste inputs, keyboard swatch selection, and cart `aria-live` announcements.
