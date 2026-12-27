# Form Components

Combine clear structural grouping with low-friction native inputs (`Postel` & `Tesler`).

## Component Standards

- **Consistent height & radius:** Match text inputs and primary buttons in height (`40–44px` app UI, `44–48px` mobile/hero) and radius (`8–10px` typical, or square in flat editorial systems).
- **Group into <= 5 fields per section:** Break multi-part settings or checkouts into clear labeled fieldsets separated by generous whitespace rather than endless vertical walls of inputs.
- **Pick the right selector:**
  - `<= 4` mutually exclusive choices -> Visible radio group or segmented toggle (`Recognition > Recall`).
  - `5–15` choices -> Native or accessible `<select>` / dropdown (`transform-origin` anchored to trigger).
  - `15+` choices (countries, timezones, fonts) -> Search-first **Combobox** with instant filtering (`Hick's Law`).
- **Continuous label hit targets:** Wrap checkboxes and radio controls with their `<label>` in one gap-free clickable region (`>= 44px` tall on touch).
- **Date & formatted fields:** Use calendar pickers constrained to valid dates for booking ranges; use tolerant text fields (accepting messy formats and auto-formatting cleanly with `tabular-nums`) for known values like birthdays, phones, and cards.

See [`../interaction-design/forms-and-inputs.md`](../interaction-design/forms-and-inputs.md) for validation timing and ARIA wiring.
