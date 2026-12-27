# Compositing, Canvas & WebGL Rendering

## 1. Browser Compositor Discipline
- Animate strictly compositor-friendly properties (`transform`, `opacity`, `clip-path`, `stroke-dashoffset`).
- Apply `will-change: transform` selectively to active animated elements to avoid CPU/GPU handoff jitter—never apply globally.
- Pre-bake heavy SVG `feTurbulence` / `feDisplacementMap` surfaces to static tiles where possible instead of recomputing live filters across full-viewport scroll.

## 2. 2D Canvas Budgets (`unslop` `effects.md` Rules)
- Cap `devicePixelRatio` at `2` (`Math.min(window.devicePixelRatio || 1, 2)`).
- Read source image pixels via `getImageData` **once** on load—never inside `requestAnimationFrame`.
- Pre-render character atlases or static textures into offscreen canvases and draw with `drawImage`.
- Limit subtle live canvas motion to `8–12 steps/sec` and pause automatically via `IntersectionObserver` when off-screen.

## 3. 3D & WebGL Engineering Routing
For Three.js scenes, DRACO/KTX2 asset compression, zero-GC render loops, PBR materials, or reconstructing 3D models from photos (`img2threejs`), consult [`../../upstream/ui-frontend/08-frontend-engineering/3d-webgl-and-img2threejs.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/08-frontend-engineering/3d-webgl-and-img2threejs.md). Reserve 3D/WebGL for genuine `Experience` or product visualization needs—never bolt WebGL orbs onto ordinary SaaS UI.
