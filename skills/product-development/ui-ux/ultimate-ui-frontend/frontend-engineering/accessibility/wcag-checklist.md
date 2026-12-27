# WCAG AA & Semantic Accessibility Checklist

Accessibility invariants supersede aesthetic styling choices (`AGENTS.md` precedence rule #1).

## Core Engineering Requirements

1. **Semantic HTML First:** Use native `<button>`, `<a href>`, `<input>`, `<label htmlFor>`, `<table>`, and `<dialog>` before adding ARIA roles. Never attach `onClick` handlers to bare `<div>` or `<span>` elements without full keyboard/role semantics.
2. **Keyboard Navigation & Focus Management:**
   - Every interactive control must be reachable via `Tab` and operable via `Enter`/`Space`/`Esc`/arrows matching WAI-ARIA patterns.
   - Maintain crisp visible `:focus-visible` outlines (`>= 3:1` contrast); **never** write `outline: none` without a visible replacement.
   - Trap focus inside open modal dialogs, restore focus on close, mark closed pre-mounted drawers/dialogs `inert`, and ensure sticky headers never overlap focused controls (`scroll-margin-top`).
   - Provide a `"Skip to main content"` link and strict heading order (`h1 -> h2 -> h3`, no skipped levels).
3. **Screen Readers & Dynamic Regions:**
   - Icon-only buttons require `aria-label`; decorative icons/SVG illustrations/ASCII art require `aria-hidden="true"`.
   - Images require meaningful `alt` text (`alt=""` when purely decorative).
   - Connect form validation errors via `aria-describedby`, mark async buttons `aria-busy="true"`, and wrap live toasts/cart updates in `aria-live="polite"`.
   - For split kinetic text (`text-animations`), keep the complete string in `aria-label` on the parent and mark character/word spans `aria-hidden="true"`.
4. **Contrast, Touch & Drag Alternatives:**
   - Text `>= 4.5:1`; large text (`>=24px` or bold `>=18.67px`), icons, and control borders `>= 3.0:1`; never rely solely on color for state.
   - Touch hit targets `>= 44×44px` (`24×24px` WCAG 2.2 SC 2.5.8 floor); every drag/swipe gesture must include a single-tap or keyboard alternative (WCAG 2.2 SC 2.5.7).
5. **Reduced Motion & Localization:**
   - Honor `prefers-reduced-motion: reduce` (`<MotionConfig reducedMotion="user">`) and expose pause/stop controls on autoplay media `> 5s`.
   - Declare accurate `<html lang>` and `dir="rtl"` where applicable.
