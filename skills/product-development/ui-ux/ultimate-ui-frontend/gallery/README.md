# Visual Reference Gallery

A zero-build-dependency static HTML, CSS, SVG, and vanilla JavaScript gallery for inspecting visual differences across **Catalog A (22 Overall UI Aesthetics)**, **Catalog B (22 Background & Texture Treatments)**, and **Compatible Aesthetic + Texture Combinations**.

## Usage

Open [`index.html`](index.html) directly in a browser, serve it locally, or publish via GitHub Pages:

```bash
python3 -m http.server 4173 --directory gallery
# Visit http://localhost:4173
```

## Consistent Interface Specimen Elements

Every Catalog A preview and live Combination specimen renders the same 8 interface parts so structural differences stand out cleanly:
1. Navigation element
2. Background treatment
3. Card container
4. Heading
5. Supporting text
6. Input field
7. Primary button
8. Accent treatment

## Contents

- [`index.html`](index.html) — Main accessible tabbed showcase (Overall Aesthetics, Backgrounds & Textures, Compatible Combinations).
- [`assets/gallery.css`](assets/gallery.css) — Responsive `4px`-grid layout, accessible contrast, reduced-motion safeguards, and specimen styling.
- [`assets/gallery.js`](assets/gallery.js) — Specimen data, interactive Composer, Bayer dithering / halftone / blue-noise stipple / ASCII glyph canvas renderers (with `IntersectionObserver` pausing).
- [`aesthetics/README.md`](aesthetics/README.md) — Notes on Catalog A specimen organization and upstream recipe links.
- [`textures/README.md`](textures/README.md) — Notes on Catalog B surface texture rendering and contrast checks.
