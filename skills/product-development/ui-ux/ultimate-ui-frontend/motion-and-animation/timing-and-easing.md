# Timing & Easing

Duration sets 80% of how an interface feels: an identical popover feels crisp at `180ms` and sluggish at `400ms`.

## 1. Unified Timing Scale

| Interaction Type | Target Duration | Notes |
|---|---|---|
| **Press, hover, color/surface feedback** | `100–150 ms` | Immediate tactile response (`125ms` for first tooltip; `0ms` for adjacent tooltips) |
| **Dropdowns, popovers, selects** | `150–250 ms` | Keep below `250ms`; grow from trigger origin |
| **Modals, drawers, sheets, toasts, list reorders (FLIP)** | `200–300 ms` | Everything opened/closed frequently stays `<= 300ms` |
| **Page transitions, shared-element zooms, screen-spanning arcs** | `300–400 ms` (`400–500ms` max for full-screen shared zoom) | Larger elements and longer distances take the upper bound |
| **One-time choreographed focal moments** | `500–800 ms` per move (`<= 2.5s` sequence) | Reserved for onboarding, first success, or `Experience` hero reveals |

- **Fast Closing:** Make exits **`20–50%` shorter** and quieter than entrances (e.g., open `220–250ms`, close `110–160ms`). Users have finished with an element the moment they dismiss it.
- **Brand Feel Scaling (Marketing Surfaces Only):** Keep `Operate` product UI strictly fast per the table above. On marketing sites, speed-focused devtools lean toward the short end; calm/luxury brands may scale up to `1.5×` on softer `ease` curves.

## 2. Easing Curves (Never Generic CSS `ease-out`)

Built-in CSS `ease-out` and `ease-in-out` keywords are too gentle to feel crisp. Name and standardize custom curves:

```css
:root {
  /* Entering, exiting, and responding to input (strong deceleration) */
  --ease-out-ui: cubic-bezier(0.32, 0.72, 0, 1);        /* charles-ux-animation default */
  --ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1);       /* ux-principles crisp arrival */

  /* Moving or resizing between two visible on-screen positions */
  --ease-in-out-ui: cubic-bezier(0.77, 0, 0.175, 1);    /* charles-ux-animation quart */
  --ease-in-out-soft: cubic-bezier(0.65, 0, 0.35, 1);   /* ux-principles travel */
}
```

- **Avoid `ease-in` on UI appearances:** Slow starts read as lag. Use `ease-out` for entrances and snappy shorter `ease-out` (or brief `ease-in` on unobtrusive exits) so interactions feel immediate.
- **Use `linear` strictly** for spinners, determinate progress fills, marquees, and hold-to-confirm countdowns.
- **Never write `transition: all`:** Explicitly list properties (e.g., `transition: transform 200ms var(--ease-out-ui), opacity 160ms var(--ease-out-ui)`).
