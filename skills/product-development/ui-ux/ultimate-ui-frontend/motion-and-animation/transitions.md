# Transitions & Spatial Continuity

Good transitions explain *where* an element came from, *what* changed, and *where* it went—preventing disorienting visual cuts.

## Core Transition Patterns

1. **Spatial Model (`ux-principles` #38):**
   - Forward drill-down slides in from the right (`~350ms`); backward navigation pops out to the right (supporting edge swipe; mirrored in RTL).
   - Sheets and modals rise from bottom or screen center.
   - **Never slide lateral tab switches**—sibling tabs have no spatial hierarchy, so crossfade or swap directly.
2. **Origin Awareness (`ux-principles` #40):**
   - Grow popovers, dropdowns, selects, and tooltips from their anchor (`--radix-popover-content-transform-origin` / `--transform-origin`), never screen center.
   - **Never start from `scale(0)`:** Start popovers/menus at `scale(0.95)` and modals/tooltips at `scale(0.97)` paired with `opacity: 0`.
3. **Shared Element / Fluid Morphs (`ux-principles` #39 & `charles-ux-animation`):**
   - Morph a single persistent element (`view-transition-name`, Motion `layoutId`) from card to detail bounds over `300–400ms` (`400–500ms` for full-screen zoom), re-cropping media via `object-fit: cover` and crossfading mismatched internal copy through a subtle `4px` blur so imagery never stretches.
4. **Object Constancy (`FLIP`):**
   - When lists sort, filter, or delete rows, slide surviving rows cleanly from old coordinates to new coordinates (`250–400ms ease-out` or Motion `layout`) with stable keys so rows never teleport.
5. **Swap in Place:**
   - Replace states in the same bounding box simultaneously (`AnimatePresence mode="popLayout"` or CSS grid cell overlay) through a `2px` blur (`scale 0.3 -> 1` for icon swaps) so containers never jump or wait twice as long.
6. **Scrim & Elevation Alignment:**
   - Pair dialog + scrim on the exact same duration and easing curve (`32%` black light / `60–75%` black dark); mark closed persistent mounts `inert` and `pointer-events: none`.
   - On drag pickup, lift `1.03–1.06×` (`<= 1.08×`), tilt `2–4deg`, deepen shadow, and lighten dark surface luminance (`~150ms` spring).
