# Component Selection Strategy

Choose the lightest component architecture that satisfies accessibility, visual identity, and long-term ownership.

## Decision Hierarchy

1. **Use semantic native HTML first** (`<button>`, `<a href>`, `<dialog>`, `<details>`, `<input>`) whenever native browser behavior fits cleanly.
2. **Use headless accessible primitives (`Radix UI`, `Base UI`, `React Aria`) or copy-paste registries** for complex keyboard/focus-trap patterns (comboboxes, popovers, modal dialogs, menus, date pickers) so ARIA semantics and focus management are battle-tested.
3. **Prefer source-owned registry drop-ins over black-box UI kits:** Tools like `shadcn/ui`, `Watermelon UI`, `Cult UI`, `Kokonut UI`, and `Motion Primitives` copy editable `.tsx` files directly into the project—inspect and trim dependencies rather than blindly importing whole frameworks.
4. **Never copy an entire component library indiscriminately:** Install or adapt only the specific primitives needed for the project.
5. **Standardize on one motion engine:** Avoid mixing `GSAP`, `Anime.js`, `React Spring`, and `Motion` on interactive UI components unless isolating a specialized showcase section.

For upstream registry comparisons (`React Bits`, `Kokonut UI`, `Bklit UI`, `Apache ECharts`), see [`../upstream/ui-frontend/09-design-tools-references/component-and-motion-registries.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/09-design-tools-references/component-and-motion-registries.md).
