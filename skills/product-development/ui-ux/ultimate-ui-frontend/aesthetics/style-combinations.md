# Combining Overall Aesthetics with Surface & Background Treatments

Catalog A ([`aesthetic-catalog.md`](aesthetic-catalog.md)) defines **how the entire interface behaves and speaks**—typefaces, controls, geometry, layout, and color roles. Catalog B ([`../backgrounds-and-textures/`](../backgrounds-and-textures/README.md)) defines **localized surface and backdrop materials**.

Think of Catalog A as the architectural blueprint and Catalog B as the paper stock, glass, or lighting finish applied behind hero scenes or selected panels.

## Compatible Pairing Examples (Illustrative, Not Mandatory)

| Overall Aesthetic (Catalog A) | Complementary Surface Treatments (Catalog B) | Design Rationale |
|---|---|---|
| **Swiss design** | `12-paper-texture`, `18-square-dot-grids`, `08-halftone` | Crisp print lineage without softening strict grid geometry or high-contrast black ink |
| **Technical minimalism / Cybercore** | `07-blueprint-grids`, `13-contour-lines`, `02-fluted-glass`, `20-iridescent-shapes` | Reinforces precision schematics, optical refractions, and icy metallic surfaces |
| **Editorial / Luxury typography** | `08-halftone`, `12-paper-texture`, `19-blurred-photos`, `06-single-hue-landscapes` | Adds atmospheric depth behind large display serif headlines while keeping text calm |
| **Wabi-sabi / Organic minimalism** | `01-felt-texture`, `12-paper-texture`, `05-speckled-graphite`, `10-grass-texture` | Tactile mineral, fiber, and organic surface warmth matching physical craft |
| **Ethereal / Atmospheric** | `14-cloud-sky`, `09-grainy-gradients`, `20-iridescent-shapes`, `04-water-ripples` | Weightless light diffusion, soft color transitions, and subtle wave refractions |
| **Retro digital / Pixel art / Grunge** | `11-dithered-images`, `15-pixel-mosaics`, `22-ascii-and-pixels`, `17-stippled-gradients` | Grid-quantized raster processing, scanner grain, and bitmap material truth |
| **Experimental / Psychedelic / Synthwave** | `03-thermal-gradients`, `16-lens-distortion`, `21-impressionist-paintings` | Chromatic energy and optical warping confined strictly to focal artwork |

## Pairing Guardrails

1. **Keep operational controls clear:** Even when using an expressive background behind a hero, fade texture opacity out behind body prose (`>=4.5:1` contrast) and keep dashboards/tables on clean flat surfaces.
2. **Avoid fighting visual languages:** Do not layer glossy `20-iridescent-shapes` onto `Wabi-sabi` clay, or soft `14-cloud-sky` mist onto crisp `Neo-brutalism`.
3. **Budget rendering cost:** Combine at most *one* canvas/shader treatment per viewport; pair static CSS/SVG treatments (`07-blueprint-grids`, `12-paper-texture`, `18-square-dot-grids`) for multi-section pages.

Test live combinations interactively in [`../gallery/index.html`](../gallery/index.html).
