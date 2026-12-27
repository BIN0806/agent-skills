# Readability & Micro-Typography

Clean macro scales still fail if line measure, wrapping, optical centering, and punctuation are sloppy.

## Readability Rules

- **Line Measure:** Keep body copy between **`45–75ch`** (`65–75ch` optimal prose, never exceeding `80ch`; serif faces tolerate slightly longer lines than geometric sans).
- **Modern Wrapping:** Set `text-wrap: balance` on headings and short centered titles, and `text-wrap: pretty` on body copy to prevent orphaned trailing words. Avoid hardcoded `<br>` line breaks that break awkwardly on narrow screens.
- **Sentence Case Over Tracked Caps:** Write navigation items, table headers, eyebrows, and metric labels in natural sentence case (`"Paid this month"` rather than `"PAID THIS MONTH"`). Unnecessary tiny tracked uppercase labels (`kicker-above-heading`) are one of the loudest AI-slop tells.
- **Dark-Surface Perceptual Compensation:** Light text on dark surfaces blooms optically; slightly increase line height, loosen tracking by `+0.005–0.01em`, and step weight up slightly when thin fonts look spindly.
- **Optical Button Alignment (`text-box`):** Apply `text-box: trim-both cap alphabetic` to a `<span>` wrapping button text—never on the outer `inline-flex` container where anonymous flex children ignore trim.
- **Punctuation & Numbers:** Use `font-variant-numeric: tabular-nums` for counters, prices, and tables; use true typographic ellipses (`…`), curly quotes (`“` `”`), and `&nbsp;` between values and units (`10&nbsp;MB`, `⌘&nbsp;K`).

See [`../upstream/ui-frontend/04-typography-type-systems/typographic-hierarchy-and-readability.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/04-typography-type-systems/typographic-hierarchy-and-readability.md) for complete detector mappings.
