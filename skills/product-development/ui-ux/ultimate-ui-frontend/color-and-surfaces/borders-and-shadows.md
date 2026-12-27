# Borders & Shadows

Borders and shadows define spatial separation—not neon light shows.

## Guidelines

- **Hairline borders:** Use quiet borders derived from the text ink color at **`6–10%` opacity** (`rgba(15,23,42,0.08)` light / `rgba(255,255,255,0.08)` dark) instead of thick solid gray lines.
- **Neutral, directional soft shadows:** Real shadows have a vertical Y offset and soft blur in neutral dark tint (e.g., `0 2px 8px rgba(0,0,0,0.08)`), never zero-offset colored neon halos (`box-shadow: 0 0 20px #8b5cf6` is an immediate AI-slop tell).
- **Avoid accent side-bars on rounded boxes:** Do not stick a thick colored `border-left` tab onto a rounded card (`side-tab` antipattern).
- **Hard offset shadow exception:** Unblurred offset shadows (`16px 16px 0 #000`, `9px 9px 0 #000`) belong exclusively to explicit Neo-brutalist or Memphis visual styles—never drop them randomly into clean corporate UI.
- **Subtle neutral-tone row gradients:** Only gentle same-hue tonal shifts (e.g., active sidebar row `#2b2b2b -> #1f1f1f`) belong in operational chrome; save multi-hue surface gradients for approved expressive hero styles.
