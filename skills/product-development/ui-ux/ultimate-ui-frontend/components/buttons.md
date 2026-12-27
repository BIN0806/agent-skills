# Buttons

Buttons anchor primary user actions (`Von Restorff`). Keep button hierarchy strict and tactile feedback immediate.

## Specification & Rules

- **Hierarchy cap per view:** One filled accent **primary** button (`44–48px` height in hero/mobile views), at most one quiet **secondary** button, and plain text links for tertiary actions (`Log in`). Never stack two or three competing gradient primary buttons.
- **Action-specific copy:** Label exactly what happens (`"Save API key"`, `"Delete 3 files"`), never vague `"OK"`, `"Submit"`, or `"Continue"` (`../copywriting/microcopy.md`). Skip trailing decorative arrows (`→`) and emojis unless the brand design explicitly specifies them.
- **Accessible hit area (`Fitts's Law`):** Minimum `44×44px` on touch (`40×40px` desktop mouse-only). If an icon button is visually `16–24px`, grow its clickable footprint using a centered `::before` pseudo-element.
- **Optical label alignment:** Apply `text-box: trim-both cap alphabetic` on an inner `<span>` rather than the `inline-flex` button wrapper (`../typography/readability.md`).
- **Tactile press & async safety:** Scale `0.97` on `:active` (`100–150ms ease-out`), keep enabled until clicked (then set `aria-busy="true"` and block duplicate submits), delay spinner appearance `~300ms`, and hold once shown `>= 500ms`.
- **Theme polarity:** On dark themes, an off-white neutral primary button with dark ink often reads cleaner than neon fills; always verify `>= 4.5:1` label contrast.
