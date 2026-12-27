# Dialogs, Drawers & Overlays

Overlay components interrupt flow—choose the least disruptive layer that fits the task.

## Choosing the Right Overlay

| Overlay Type | Use When | Scrim | Entrance / Exit |
|---|---|---|---|
| **Popover / Dropdown** | Contextual choices, filters, small date pickers | None | Grow from trigger (`scale 0.95 -> 1`, `150–250ms` in, faster out) |
| **Tooltip** | Non-essential short label on icon/shortcut | None | Wait `500–700ms` first, `0ms` neighbor (`125ms`, `scale 0.97 -> 1`); instant on keyboard focus |
| **Sheet / Drawer** | Mobile pickers, detail inspectors, contextual forms | `32%` light / `60–75%` dark | Slide from bottom/edge (`200–300ms`), fling-dismiss (`> 25%` height or `0.4px/ms`) + close button |
| **Modal Dialog** | Blocking multi-field action or irreversible Poka-Yoke confirm | `32%` light / `60–75%` dark | Center scale (`0.97 -> 1`, `200–250ms` in, `120–160ms` out) |
| **Toast / Snackbar** | Non-blocking feedback & `4–10s` reversible **Undo** | None | Stack max `3` (`aria-live="polite"`), pause timers on hover, clear of CTAs |

## Mandatory Safety & Accessibility
- **Do not use confirmation modals for reversible actions:** Execute immediately and offer Undo in a toast. Reserve confirm dialogs for irreversible destruction (`Cancel` focused by default, typed resource name match for high-risk deletion, explicit button verb `"Delete project"`).
- **Focus & Scroll Lock:** Trap Tab focus inside open modals, restore focus to the trigger element on close, close on `Esc`, lock background scroll (`overscroll-behavior: contain`), and keep closed pre-mounted overlays marked `inert` + `pointer-events: none`.
