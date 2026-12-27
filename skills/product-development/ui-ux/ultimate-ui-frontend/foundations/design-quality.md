# Design Quality Floor

Every shipped interface—regardless of aesthetic—must clear a deterministic baseline of craft and engineering integrity.

## Quality Floor Checklist

- **Complete UI States:** Design and test `default`, `hover`, `focus-visible`, `active`, `disabled`, `loading`, `empty`, `error`, and `success` states—never only the happy path.
- **Authentic Content & Data:** Use plausible domain names, metrics, and real product visuals in previews. Never leave `Lorem ipsum`, placeholder `[X]` counts, or fabricated testimonials/ratings.
- **Restrained Surface Chrome:** Theme native browser surfaces cleanly (`::selection`, `caret-color`, scrollbars, `color-scheme`, `:focus-visible` rings, `tabular-nums` on figures).
- **Layout Stability & Responsiveness:** Reserve media/async dimensions (`CLS <= 0.1`), prevent horizontal overflow, and verify both desktop (`1440×900`) and mobile (`390×844`) views.
- **Typography & Microcopy:** Maintain readable line lengths (`45–75ch`), clean wrapping (`text-wrap: balance`/`pretty`), and specific action-naming labels (`"Save changes"`, not `"OK"`).

For full automated audit rules and verification scripts, see [`../anti-ai-slop/`](../anti-ai-slop/README.md) and [`../workflows/quality-assurance.md`](../workflows/quality-assurance.md).
