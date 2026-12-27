# Color Theory for Interfaces

Color in software serves communication, hierarchy, and atmosphere—not arbitrary decoration.

## Foundations

1. **Derive palettes from semantic roles first:** Define roles before picking decorative swatches: canvas, elevated surface, primary/secondary/muted ink, borders, interactive accent, and semantic status (`success`, `warning`, `error`, `info`).
2. **Anchor in one neutral ramp:** Slightly tint grays toward the product world (warm paper/wood for hospitality or editorial; cool slate/graphite for developer tools and analytics). Keep operational dashboards visually quiet so data carries the color.
3. **Reserve accent saturation:** Limit high-chroma accents to ~5–10% of pixels (primary button, active selection, key data highlight).
4. **Work in perceptually uniform space (`OKLCH`):** Lightness steps in OKLCH stay predictable across hues, making accessible contrast ramps far easier to tune than HSL or arbitrary hex guessing. Reduce chroma near extreme light (`L > 92%`) and dark (`L < 18%`) ends.
5. **Never rely on color alone:** Pair status colors, charts, and selected states with icons, patterns, shape changes, or labels for color-vision accessibility.

For implementation thresholds, dark mode elevation, and contrast rules, see [`../color-and-surfaces/`](../color-and-surfaces/README.md).
