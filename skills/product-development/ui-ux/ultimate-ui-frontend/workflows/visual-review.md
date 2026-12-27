# Visual Review Workflow

Inspect rendered pixels—not just source code—to catch contrast, clipping, spacing, and mobile layout defects.

## Visual Inspection Protocol

1. **Capture Representative Viewports (when browser tooling is available):**
   - **Desktop:** `1440 × 900` (initial fold + full-page scroll through every section).
   - **Mobile:** `390 × 844` (initial fold + scrolled sections + interactive drawers/menus).
   - **Reduced Motion:** Enable `prefers-reduced-motion: reduce` and confirm state visibility and still fallbacks.
   - **Theme Polarity:** Inspect both light and dark modes if supported.
2. **Inspect Concrete Visual Failure Modes:**
   - Text occlusion, clipped display letters, colliding headline line-height, or lonely 1-word trailing lines.
   - Unintentional horizontal scrolling on `390px` mobile.
   - Busy texture/artwork bleeding behind unreadable copy (`< 4.5:1` contrast).
   - Empty dead vertical bands or mismatched multi-column fold heights.
   - Missing or invisible `:focus-visible` keyboard rings.
3. **Run the Two Aesthetic Sanity Checks:**
   - **Squint Test:** At thumbnail size, does one focal point, primary color, and primary CTA read instantly?
   - **Artwork-Hidden Test:** Mentally hide background illustrations/textures—does the typography, button, navigation, and spacing still communicate the intended brand/aesthetic?
4. **Strict Verification Honesty:**
   - **Never report visual checks as completed or passing unless browser rendering/screenshots were actually captured and inspected after the final edit.** When browser tools are unavailable, state clearly which checks remain pending manual browser verification.
