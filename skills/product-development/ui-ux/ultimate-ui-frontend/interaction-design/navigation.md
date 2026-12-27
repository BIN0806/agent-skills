# Navigation Patterns

Navigation should orient users immediately without forcing memorization (`Jakob's Law`) or flashing accidental hover menus.

## Placement & Hierarchy
- **Standard conventions:** Logo top-left -> home; search at top; account/cart top-right; command palette `⌘K` / `Ctrl+K`; `Esc` closes top active layer; swipe from left edge pops back on iOS.
- **Top-level simplicity:** Limit primary nav links to `<= 5–7` clear items. Keep `Log in` as a quiet text link beside one primary CTA button (`unslop`).
- **Sidebars (`Operate` mode):** `240–280px` width, `32–36px` row height, `2–4px` gap between sibling items, `16–18px` monochrome icon column aligned vertically, `24px` above section headers vs `8px` below. Always show an unmistakable active state (`surface step + subtle hairline`, never neon glow) and keyboard `:focus-visible` ring.

## Submenus, Hover Aim & URL State
- **Menu Aim (`safePolygon`):** When moving diagonally from a parent menu row into an open submenu, keep the submenu open inside the cursor-to-submenu triangle for `~300ms` so crossing adjacent rows does not snap the submenu shut. On touch screens, open submenus on tap.
- **URL Synchronization:** Mirror tabs, filters, sorting, and pagination in URL query parameters (`nuqs` or router search params) and use real `<a>`/`<Link>` tags so Cmd/Ctrl-click and browser Back/Forward work natively.
- **Mobile Navigation:** Collapse horizontal links cleanly into one accessible menu drawer or bottom sheet; respect `env(safe-area-inset-*)` and avoid sticky headers taller than necessary.
