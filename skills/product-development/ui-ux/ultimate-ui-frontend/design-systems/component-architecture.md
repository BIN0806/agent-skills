# Component Architecture

Well-structured component systems scale smoothly without collapsing into rigid, bloated prop matrices.

## Architectural Principles

- **Compound components over prop explosion:** Prefer `<Card><Card.Header /><Card.Body /><Card.Footer /></Card>` or explicit slot composition over components accepting 25 boolean flags (`showHeaderBadge`, `hideFooterDivider`).
- **Separate headless behavior from visual styling:** Keep focus management, keyboard interactions, and ARIA state in accessible primitives (`Radix`, `Base UI`, `React Aria`) while keeping tokens and Tailwind/CSS classes cleanly localized.
- **The 3x Extraction Rule (`impeccable extract`):** Extract repeated UI blocks, hard-coded color strings, or layout patterns into shared components/tokens **only when used 3+ times with identical intent**. Two buttons that happen to look similar but serve distinct semantic roles should stay separate rather than prematurely unified.
- **React 19 conventions (`vercel/composition-patterns`):** Pass `ref` directly as a standard prop (avoiding unnecessary `forwardRef` wrappers), decouple shared state into lightweight context providers, and keep polymorphic slots explicit.
