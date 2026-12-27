# Core Web Vitals & Frontend Performance

## 1. Visual Stability (`CLS <= 0.1`)
- Always specify explicit `width` and `height` or `aspect-ratio` on `<img>`, `<video>`, and async embed containers.
- Reserve `min-height` for skeleton slots and inline form validation error messages so content never jumps when async data resolves.
- Never inject banners or dynamic blocks above already-rendered interactive controls.
- Match fallback font `size-adjust` metrics to webfont metrics (`font-display: swap` / `optional`) and preload primary WOFF2 files.

## 2. Largest Contentful Paint (`LCP`)
- Mark the primary above-the-fold hero image `fetchpriority="high"` (and preload if critical); apply `loading="lazy"` strictly to images below the fold.
- Replace bloated animated GIFs with muted looping `<video autoplay muted loop playsinline>` (with still fallback under reduced motion).
- Preconnect to critical font/API origins (`<link rel="preconnect">`), subset fonts to rendered glyphs/weights, and avoid blocking render with unbundled client waterfalls.

## 3. Interaction to Next Paint (`INP`) & DOM Budgets
- Provide visual press acknowledgment within `<= 100ms` (`Doherty threshold <= 400ms`).
- Virtualize lists/tables exceeding `~50` items (`virtua`, `@tanstack/react-virtual`) or apply `content-visibility: auto`.
- Never interleave layout reads (`getBoundingClientRect`, `offsetHeight`) with DOM writes inside loops—batch measurements via FLIP or `requestAnimationFrame`.
- Offload heavy filtering, texture baking, or particle simulations off the main thread (`Web Workers`), cap Canvas DPR `<= 2`, and pause offscreen work with `IntersectionObserver`.

## 4. React & Next.js Performance Routing
For React/Next.js waterfall elimination, bundle splitting, RSC serialization, and re-render avoidance (70 prioritized rules), consult [`../../upstream/ui-frontend/08-frontend-engineering/react-performance-and-rendering.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/08-frontend-engineering/react-performance-and-rendering.md).
