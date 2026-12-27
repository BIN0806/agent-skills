# Feedback & Complete State Design

Never design only the populated default state. Every interactive component and screen must handle all **9 states** intentionally.

## The 9 UI States
1. **Default / Rest:** Clear hierarchy and affordances.
2. **Hover (`@media (hover: hover) and (pointer: fine)`):** Subtle surface/contrast elevation—gated from touch screens so taps never leave sticky hover states.
3. **Focus-Visible (`:focus-visible`):** Distinct `>= 3:1` focus ring (`outline-offset: -2px` inside cut-corner styles); never `outline: none` without a replacement.
4. **Active / Pressed:** Immediate `<= 100ms` tactile press (`scale(0.97)` for buttons; surface tint shift for cards `> 200px` wide or dense toolbars).
5. **Disabled:** Reduced opacity/contrast visually distinct from active buttons, paired with reason text when unclear.
6. **Loading / Pending:** Disable double-submit (`aria-busy="true"`), apply `300ms` spinner delay (`500ms` minimum hold), or render geometry-matched skeletons past `1s`.
7. **Empty:** Differentiate first-run, zero search results, active filters, and missing permissions—each offering a clear recovery action (`"Clear filters"`, `"Create first project"`).
8. **Error:** Inline message explaining what failed and exact recovery next step without wiping input (`../copywriting/error-messages.md`).
9. **Success / Undo:** Clear confirmation; reversible deletes skip modal confirmations in favor of a `4–10s` Undo toast.

## Tooltips & Toast Stacking
- **Tooltips (`ux-principles` #23 & `charles-ux-animation`):** Wait `500–700ms` before opening the first tooltip on hover, then open adjacent tooltips instantaneously (`0ms` delay & transition) while moving within `~300ms`. Keyboard focus shows tooltips immediately; never hide essential info exclusively in tooltips.
- **Toast Stacking (`Sonner` baseline):** Cap visible stack at `3`, newest in front (`14px` upward step, `5%` scale down per older toast), `~356px` wide, `4–5s` lifetime (paused on hover), inside `aria-live="polite"` clear of primary CTAs.
- **Async Shape-Morphing Buttons:** Shrink label into spinner circle (`200ms ease-in-out`) around fixed center while `aria-busy="true"`; if `< 1s`, jump straight to checkmark (`180ms` stroke draw).
