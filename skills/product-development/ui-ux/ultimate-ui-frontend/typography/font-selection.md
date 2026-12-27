# Font Selection

Typography carries a product's voice before a visitor reads a single paragraph.

## Principles

1. **Escape unchosen defaults:** Do not blindly default every project to `Inter`, `Roboto`, `Geist`, `Space Grotesk`, or `Fraunces` italic unless the brand genuinely calls for it—and avoid setting every heading at generic `weight 800` in one default sans.
2. **Choose from the product's world:**
   - Warm editorial / craft: `Instrument Sans`, `DM Sans`, `Newsreader`, `Source Serif 4`
   - Technical / engineering: `IBM Plex Sans` + `IBM Plex Mono`, `Host Grotesk`, `Chakra Petch`
   - Expressive style recipes: use exact Google Fonts weights/axes specified in [`../aesthetics/aesthetic-catalog.md`](../aesthetics/aesthetic-catalog.md) (e.g., `Bodoni Moda` `opsz`, `Anybody` variable width, `Shippori Mincho`).
3. **Cap font families at 1–2:** Use one versatile family across UI + display, or pair *at most* one interface family with one distinct display or monospace partner.
4. **Draw native scripts properly (`unslop` CJK rule):** Never feed Korean, Japanese, or Chinese UI through a Latin-only font (`Inter`/`Geist`), which forces jarring system fallbacks per glyph. Choose dedicated families with real weights (`Pretendard` / `Noto Sans KR`, `Noto Sans JP` / `Zen Kaku Gothic New`, `Noto Sans SC` / `Noto Sans TC`), set `<html lang="ko|ja|zh-Hans|zh-Hant">`, and avoid synthetic italic slant on CJK glyphs.
5. **Optimize font delivery:** Preload critical display/body WOFF2 faces (`<link rel="preload" as="font">`), subset character ranges, load only weights actually rendered, and match fallback `size-adjust` metrics to prevent CLS shifts.
