# Frontend Engineering

Production engineering standards covering accessibility, Core Web Vitals performance, responsive touch ergonomics, browser compatibility, GPU/WebGL rendering, and browser verification protocols.

## Activation Conditions

Read subdirectories of `frontend-engineering/` when:
- Auditing or hardening accessibility, keyboard flows, ARIA, or internationalization.
- Debugging LCP, CLS, INP, React re-renders, or large bundle sizes.
- Resolving Safari/browser quirks, dark-mode native control bugs, or responsive touch/RTL issues.
- Running visual or runtime QA via browser tools (`chrome-devtools-mcp`).

## Contents

- [`accessibility/`](accessibility/README.md) — WCAG AA compliance, semantic HTML, focus rings, ARIA live regions, and screen-reader patterns.
- [`performance/`](performance/README.md) — Core Web Vitals (`LCP`, `CLS <= 0.1`, `INP`), virtualization, font/image delivery, and React performance routing.
- [`responsive-design/`](responsive-design/README.md) — Breakpoints, container queries, touch targets (`44px`), hover gating, safe areas, and RTL.
- [`browser-compatibility/`](browser-compatibility/README.md) — `color-scheme` dark fixes, progressive enhancement (`@supports`), and cross-engine rendering notes.
- [`rendering/`](rendering/README.md) — GPU compositor properties, Canvas DPR caps, `IntersectionObserver` pausing, and 3D/WebGL routing.
- [`testing/`](testing/README.md) — Desktop/mobile visual capture, reduced-motion checks, stress testing, and honest reporting invariants.
- [`references.md`](references.md) — Upstream Vercel, `impeccable`, `img2threejs`, and Chrome DevTools MCP references.
