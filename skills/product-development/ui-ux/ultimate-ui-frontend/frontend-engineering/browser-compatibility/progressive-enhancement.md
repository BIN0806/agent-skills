# Progressive Enhancement & Browser Quirks

Ship crisp baselines everywhere while enhancing progressively with modern CSS and browser APIs.

## Critical Cross-Browser Safeguards

- **Dark Mode Native Controls:**
  - Declare `color-scheme: dark` (or `light dark`) on `<html>` so OS scrollbars, date pickers, and validation popups match the theme.
  - Explicitly set `background-color` and `color` on `<select>` and `<option>` elements—Windows browsers frequently render illegible white-on-white or black-on-black native dropdown lists otherwise.
- **Modern CSS Progressive Enhancement (`@supports` / fallback):**
  - `text-box: trim-both cap alphabetic`: safely ignored where unsupported; ensure parent button padding still looks balanced without trim.
  - `animation-timeline: view()` / Scroll-driven animations: wrap enhanced scroll effects in `@supports (animation-timeline: view())` so unsupported browsers show readable settled states (`opacity: 1`).
  - `ViewTransition` / `document.startViewTransition`: always guard with `if (document.startViewTransition)` and fall back to standard state updates cleanly.
- **Safari / WebKit Rendering Caveats:**
  - Keep `filter: blur()` values `<= 20px` on dynamic animations (`charles-ux-animation`)—heavy dynamic blurs drop frames heavily in Safari.
  - Prevent `1px` edge snap on GPU/CPU transitions with targeted `will-change: transform` only on the moving element.
  - Use `overscroll-behavior: contain` on scrollable modal/drawer containers; reserve `overscroll-behavior: none` on `<html>` inside `@media (pointer: fine)` to avoid blocking mobile rubber-band expectations.
