# Palettes & Semantic Color Roles

Build palettes around **functional UI roles** and **one coherent neutral ramp** before picking decorative flourishes.

## 1. Six Essential Color Roles

1. **Canvas & Surface Steps:** Base background, recessed wells (`-1` step), raised cards/popovers (`+1` step).
2. **Ink Hierarchy:** Three roles—primary, secondary, and muted—derived from the same tinted neutral ramp.
3. **Interactive Accent:** One primary accent taken from the product's world or brand, kept to ~5% of pixels (primary CTA, active selection, key metric).
4. **Hairline Borders:** Subtle structural edges derived from ink at `6–10%` opacity.
5. **Semantic States:** Harmonized `success`, `warning`, `error`, and `info` tones calibrated to fit the ramp's lightness and chroma.
6. **Data Visualization Scales:** Distinct series hues separated across both lightness and hue—never multi-colored rainbow bars for a single metric series.

## 2. Neutral Ramp & OKLCH Craft

- **Keep operational UI quiet:** Dashboards and apps seen for hours use neutral graphite or clean warm/cool paper grays so content and charts carry the color. Landing pages can tint neutrals further toward the product's physical world.
- **Work in `OKLCH`:** Adjust lightness (`L`) linearly across ramps and taper chroma (`C`) down near pure light/dark extremes so colors never look chalky or radioactive.
- **Avoid `gray-on-color`:** Derive secondary text sitting on a tinted or accent card directly from that card's hue/foreground—never paste neutral `#6b7280` gray onto colored backgrounds.
- **Exceptions:** Expressive Catalog A styles (`Memphis`, `Psychedelic`, `Neo-brutalism`) intentionally deploy saturated multi-color blocks as their core visual language while preserving contrast on every text label.
