---
name: backgrounds-and-textures
description: Select and implement intentional background and surface treatments across 22 curated styles (felt, fluted glass, thermal gradients, ripples, graphite, single-hue landscapes, blueprints, halftone, grainy gradients, grass, dithering, paper, contours, cloud sky, pixel mosaics, lens distortion, stipple, square-dot grids, blurred photos, iridescence, impressionist brushwork, ASCII/pixels) while preserving contrast and frame rate. Do not use on dense tables or plain utilitarian UI unless requested.
license: MIT
metadata:
  role: specialized-skill
  catalog: Catalog B (Surface and Background Treatments)
---

# Backgrounds & Textures Guide

Surface treatments give a hero, showcase, or physical card tactile depth. Misused, they destroy text legibility and drop mobile frame rates.

## When NOT to Activate

- Dense operational dashboards, tables, code editors, or complex forms where background texture creates noise and fatigue.
- Routine bug fixes or existing `DESIGN.md` systems committed to flat neutral canvases.
- When a plain solid background communicates the product more clearly.

## Workflow

1. **Confirm surface need:** Verify a textured or atmospheric surface actually serves the product's world and [`selection-guide.md`](selection-guide.md) rather than decorating filler space.
2. **Select treatment & aesthetic pairing:** Pick 1 treatment from `styles/01-*.md` to `styles/22-*.md` and verify compatibility with the active Catalog A aesthetic ([`../aesthetics/style-combinations.md`](../aesthetics/style-combinations.md)).
3. **Inspect the single target file:** Load only the chosen `styles/<NN>-<name>.md` file (do not load all 22 files).
4. **Enforce contrast isolation:** Fade textures smoothly behind typography (`mask-image`, calm negative space) or place text/controls inside solid opaque panels guaranteeing `>= 4.5:1` body contrast and `>= 3.0:1` UI contrast.
5. **Enforce rendering & reduced-motion budgets:**
   - Pre-bake pixel/dither/halftone/noise canvases once on load (never call `getImageData` inside `requestAnimationFrame`).
   - Cap canvas device pixel ratio at `2`, throttle dynamic cell effects to `8–12 fps`, and pause off-screen loops via `IntersectionObserver`.
   - Under `prefers-reduced-motion: reduce`, freeze motion on a clean static frame.
   - Keep decorative backgrounds marked `aria-hidden="true"`.
