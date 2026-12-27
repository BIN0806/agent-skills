# Light & Dark Mode

Dark mode is not mechanically inverted light mode (`#ffffff` swapped for `#000000`). Each polarity requires explicit surface hierarchy, scrim calibration, and native browser theming.

## Dark Theme Rules

1. **Elevate with luminance, not heavy drop shadows:** On dark backgrounds, shadows are barely visible—raise elevated panels, cards, and dragged items by stepping surface lightness slightly upward (`#121316` -> `#181a1f` -> `#20232a`) alongside crisp `6–10%` top/all-around hairlines.
2. **Deepen modal scrims:** Light themes dim cleanly with `rgba(0,0,0,0.32)`; dark themes require **`60–75%` black scrim opacity** so dialogs separate clearly from the page.
3. **Avoid pure `#000000` + `#ffffff` glare (unless intended):** Slightly softened deep inks (`#0d0d12` / `#f2f2f5`) reduce halation on long reading and coding tools, while compensating text weight/tracking slightly upward (`../typography/readability.md`).
4. **Invert dark-surface primary CTAs cleanly:** On dark themes, an off-white button from the neutral ramp with dark ink often looks sharper than a glowing colored fill, freeing the brand accent for selections and active indicators.
5. **Theme native browser surfaces:** Set `color-scheme: light dark` (or `dark`) on `<html>`, match `<meta name="theme-color">`, and explicitly style `<select>` `background-color`/`color` so native dropdowns remain legible across OSes.
6. **Switch themes instantaneously:** Suppress global CSS color transitions during a theme toggle (`charles-ux-animation` `theme switch` rule) so surfaces never lag at mismatched speeds across the page.
