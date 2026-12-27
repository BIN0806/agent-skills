# Anti-AI-Slop Audit Checklist (25-Point Pre-Ship Check)

Synthesized from [`heydamir/unslop`](https://github.com/heydamir/unslop), [Murphmaxxing's 20 UI Tricks](https://www.murphmaxxing.com/vault/20-ui-tricks-fix-ai-slop-website), and [`impeccable`'s Craft Floor](https://github.com/pbakaus/impeccable).

Rate each violation as **Broken** (a11y, missing states, layout bugs), **Friction** (confusing flow, vague copy, sluggish motion), or **Polish** (spacing, radii, typography).

## Surfaces & Color
- [ ] **1.** No unsolicited purple-to-blue or purple-to-pink gradients; neutrals are subtly tinted toward the product's world (or neutral graphite for apps).
- [ ] **2.** No shimmering gradient text on headlines, logos, or stat counters.
- [ ] **3.** Zero neon/colored `box-shadow` glows; depth uses surface luminance steps and `6–10%` ink hairlines.
- [ ] **4.** No floating glossy 3D blobs, nebulas, or decorative orbs behind the hero.
- [ ] **5.** One clear accent color (`~5%` area) meeting `>= 4.5:1` text contrast (`>= 3:1` large/controls); no generic `gray-on-color`.

## Layout, Spacing & Geometry
- [ ] **6.** All spacing adheres to a `4px` grid (`4, 8, 12, 16, 24, 32, 48, 64, 96`); `2:1` outer-vs-inner proximity holds.
- [ ] **7.** Icons, labels, and right-aligned tabular numbers line up cleanly in vertical columns.
- [ ] **8.** No nested cards inside cards (`<= 1–2` levels); sections break monotonous 3-card identical grids.
- [ ] **9.** Headlines and copy are not blindly center-stacked down the middle; hero uses scene space or asymmetric split cleanly.
- [ ] **10.** Corner radii scale by size (`4–6px` tags, `8–10px` controls, `12–16px` cards) with matching nested math (`inner = outer - padding`), not pill-rounding everything.

## Typography & Icons
- [ ] **11.** Font family fits the product world (not unchosen `Inter`/`weight 800`), headings use weights `400–600`, scale step `>= 1.25×`.
- [ ] **12.** No tiny ALL-CAPS tracked labels (`FEATURES`, `OVERVIEW`) or unrequested hero announcement pills above H1.
- [ ] **13.** Prose width stays `45–75ch`, negative tracking is absent on small text, and `tabular-nums` + consistent decimals govern numbers.
- [ ] **14.** Zero emojis masquerading as UI icons; one uniform `16–18px` `1.5`-stroke icon set in muted/secondary ink.
- [ ] **15.** Drop rounded gradient icon tiles above every card title.

## Copy & Proof
- [ ] **16.** Headlines say specifically what the product does for whom; zero hype words (*supercharge, seamless, unlock, AI-powered*) or `!`.
- [ ] **17.** Zero fabricated testimonials, fake star ratings, unmeasured `"10x · 99.9%"` stat banners, or greeting headers.
- [ ] **18.** One primary button (`44–48px` hero height) and at most one quiet secondary; buttons name exact actions (`"Save key"`, not `"Submit"`).
- [ ] **19.** No remaining AI rhetorical tropes (negative parallelism, hypophora, `-ing` tails, pseudo-deep closers).

## Visuals, Motion & Quality Floor
- [ ] **20.** Hero features one authentic product preview or world-grounded visual—not filler—and passes the **Squint Test** (if you swap the brand name for a competitor, the screen shouldn't still fit).
- [ ] **21.** Zero unprompted looping animations (`animate-pulse`, floating cards) or uniform scroll fade-ups on every section.
- [ ] **22.** Named ease-out curve, `transition` lists explicit properties (zero `transition: all`), exits faster than entrances, keyboard actions instant.
- [ ] **23.** All 9 UI states handled (default, hover, focus-visible, active, disabled, loading, empty, error, success).
- [ ] **24.** Desktop (`1440×900`) and mobile (`390×844`) layouts checked with zero horizontal overflow or unreadable tiny text (`>= 16px` body).
- [ ] **25.** `prefers-reduced-motion: reduce` and keyboard navigation verified before claiming completion.
