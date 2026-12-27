# Alignment

Clean alignment cuts visual noise (`Law of Prägnanz`) so interfaces feel crisp and effortless to scan.

## Alignment Guidelines

- **Left-align by default:** Long headlines, body copy, form stacks, and feature descriptions should share one clean left edge. Do not center-stack badges, headlines, paragraphs, buttons, and cards down the middle unless executing an intentionally short centered focal composition.
- **Align icon, label, and metric columns:** Inside navigation sidebars and lists, give every icon container one fixed width (`16–18px` icon + consistent `8–10px` gap) so text labels start on a single vertical ruler.
- **Right-align comparable numbers:** Align numeric table columns, prices, and financial figures to the right using `font-variant-numeric: tabular-nums` and consistent decimal precision (`$48,210` vs `$124,860`, not mixed `$48,210` and `$124,860.40`).
- **Eliminate stray offsets:** Never patch misaligned layouts with random negative margins or ad-hoc `translateY(1px)` tweaks—fix line-height, box sizing, or optical cap-height trim (`text-box: trim-both`).
- **Match DOM order to visual order:** Keep keyboard Tab navigation flowing smoothly in the same left-to-right, top-to-bottom sequence seen on screen.
