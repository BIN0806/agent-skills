# Frontend Verification Protocol

## 1. Automated & Static Scans
- **Anti-slop & token drift:** Run `npx impeccable detect <src-or-url>` when `impeccable` is configured in the target project.
- **Interface & React rules:** Check against `vercel-labs/agent-skills` (`web-design-guidelines` + `react-best-practices`).
- **Build & Typecheck:** Run the target project's native `typecheck`, `lint`, and unit/e2e test suite.

## 2. Live Browser & Visual Inspection
Where browser tooling (Playwright, built-in browser preview, or `chrome-devtools-mcp`) is available:
- Capture and inspect **desktop (`1440×900`)** and **mobile (`390×844`)** screenshots—checking full first screen plus scrolled sections.
- Test with **`prefers-reduced-motion: reduce`** enabled.
- Scrub complex animations slowly (`DevTools -> Animations`), interrupt transitions mid-flight, and test keyboard-only traversal (`Tab`, `Enter`, `Esc`, arrow keys).
- Stress test edge cases: empty datasets, long strings (`+30%` German/CJK/RTL), `4xx/5xx` network failures, slow `>1s` responses, and messy paste inputs.
- Check console errors, broken images, `LCP`, and `CLS`.

## 3. Honest Reporting Rule
> [!IMPORTANT]
> Never report visual screenshot verification, accessibility audits, or performance tests as passing unless you actually executed them after your final edit. If browser tooling or a running server was unavailable, explicitly list which runtime checks remain unverified and what each check covers.
