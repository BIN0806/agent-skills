# Typography Anti-Patterns

AI generators default to heavy, uniform, over-styled typography that strips pages of character and weakens readability.

## Common Tells & Fixes

1. **One default sans at weight `800` everywhere (`overused-font`):**
   - *Tell:* Unchosen `Inter`, `Roboto`, `Space Grotesk`, or `Geist` with every heading cranked to `700–900`.
   - *Fix:* Pick 1–2 product-fitted families (`Instrument Sans`, `DM Sans`, `IBM Plex Sans`, `Newsreader`, `Host Grotesk`, etc.) and set modern UI headings at weights **`400–500`** (`600` max, except CJK `600–700` or poster styles), letting size and contrast establish hierarchy.
2. **Tiny ALL-CAPS tracked labels (`kicker-above-heading`):**
   - *Tell:* `FEATURES`, `MORE SIGHTINGS`, `PAID THIS MONTH` with wide `letter-spacing` above every section and card.
   - *Fix:* Switch to natural **sentence case** at normal tracking (`Paid this month`); drop redundant eyebrow kickers.
3. **Oversized italic serif tell (`italic-serif-display`):**
   - *Tell:* Generic `Fraunces` or `Playfair` italic hero on warm cream `#F4F1EA` with terracotta `#D97757` (`frontend-design` calibration tell).
   - *Fix:* Ground palette and typeface specifically in the product brief rather than copying model defaults.
4. **Random single-word headline accenting:**
   - *Tell:* Putting one middle word of a headline in italic, accent color, or serif solely as a template trick.
   - *Fix:* Treat the headline coherently as one typographic unit.
5. **Flat `< 1.25×` type scales & wide line lengths (`> 80ch`):**
   - *Fix:* Ensure dominant headings exceed body size by `>= 1.25×` and clamp reading columns to `45–75ch`.
6. **Negative tracking on small text & mixed numeral formats:**
   - *Fix:* Keep small text tracking `>= 0`, apply `tabular-nums`, and standardize decimal precision (`$48,210` + `$124,860`, not `$124,860.40`).
7. **Latin-only fonts on CJK interfaces:**
   - *Fix:* Load real native CJK families (`Pretendard`, `Noto Sans JP/SC/TC`) with accurate `<html lang>` and zero faux italics.
