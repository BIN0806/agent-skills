# Visual Hierarchy

Visual hierarchy determines the exact order in which the eye processes an interface. When everything is styled loudly, nothing stands out.

## Core Mechanisms

1. **Single Primary Focal Point (Von Restorff):** Give one element per screen—the primary CTA, key metric, or hero visual—clear contrast via size, color, or spatial isolation. Two competing focal points neutralize each other.
2. **Scale Contrast Over Weight:** Separate headline, subhead, and body with meaningful size steps (`>= 1.25×` ratio) rather than making everything bold (`700–900`).
3. **Action Tiering:**
   - **Primary action:** One filled accent button (`44–48px` height in hero/mobile contexts).
   - **Secondary action:** At most one quiet outline/tonal button beside it.
   - **Tertiary / utility links:** Plain text links (e.g., `Log in`) or overflow menus.
4. **Structural Signal:** Use spacing, alignment, and typography to signal hierarchy before reaching for borders, background fills, badges, or `01 / 02 / 03` numerals (reserve numbers strictly for genuine sequences).

## The Two Verification Tests

- **The Squint Test:** Blur your vision or shrink the screenshot to a thumbnail. Can you immediately distinguish the primary headline/focal point, primary CTA, and major content groups?
- **The Skeleton Test:** Remove all copy and imagery. Does the remaining layout structure still reveal what matters most?

See [`../upstream/ui-frontend/03-layout-spacing-composition/grouping-proximity-and-rhythm.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/03-layout-spacing-composition/grouping-proximity-and-rhythm.md) for numeric spacing thresholds.
