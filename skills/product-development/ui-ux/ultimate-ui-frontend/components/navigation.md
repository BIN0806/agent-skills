# Navigation Components

Navigation components must remain predictable, keyboard-navigable, and synchronized with browser history.

## Component Patterns

- **Top Navigation Bar:** Logo top-left (`<a>` home), `<= 5–7` clear links, 1 primary CTA, and quiet `Log in` text link. Use solid opaque background on sticky headers (`position: sticky; top: 0`) so scrolling text never bleeds through.
- **Sidebar (`240–280px`):** `32–36px` dense rows, `2–4px` sibling gap, fixed-width icon column (`16–18px`), section headers with `24px` above / `8px` below, and distinct surface-step + hairline active highlight. Collapses cleanly into an accessible mobile drawer below tablet width.
- **Tabs & Segmented Controls:** Switch tab panels instantaneously (`0ms` or quick subtle crossfade—**never slide tab panels laterally**, as siblings share no depth hierarchy). Use arrow-key roving `tabindex` (`role="tablist"` / `role="tab"`).
- **Command Palette (`⌘K` / `Ctrl+K`):** Zero entrance delay on frequent invocation; lead with search input and recent items (`Recognition`).
- **Breadcrumbs & Pagination:** Use native `<a href>` / `<Link>` with `aria-current="page"` and URL query state so users can open tabs in new windows and navigate back seamlessly.
