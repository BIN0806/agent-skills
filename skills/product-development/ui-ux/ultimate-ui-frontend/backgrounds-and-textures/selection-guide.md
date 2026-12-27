# Background & Texture Selection Guide (22 Treatments)

Choose a surface treatment based on **product materiality, rendering cost, and foreground legibility**. A plain neutral surface remains valid whenever content or data needs zero visual competition.

| # | Treatment | File | Primary Technique | Best Surface Fit | Compatible Aesthetics | Render Cost |
|---|---|---|---|---|---|---|
| 01 | Felt texture | [`01-felt-texture.md`](styles/01-felt-texture.md) | SVG `feTurbulence` + soft micro-fiber overlay | Tactile consumer, audio hardware, craft stationery | Wabi-sabi, Bohemian, Scrapbook | Low (CSS/SVG) |
| 02 | Fluted glass | [`02-fluted-glass.md`](styles/02-fluted-glass.md) | Repeating vertical refraction stripes / SVG `feDisplacementMap` / WebGL | Architectural SaaS, optical hardware, media showcases | Cybercore, Luxury typography, Swiss | Medium–High |
| 03 | Thermal gradients | [`03-thermal-gradients.md`](styles/03-thermal-gradients.md) | Multi-stop infrared radial/mesh gradients + subtle noise | Audio, scientific sensing, sports, experimental launches | Synthwave, Acid graphics, Cybercore | Low–Medium |
| 04 | Water ripples | [`04-water-ripples.md`](styles/04-water-ripples.md) | Concentric SVG displacement or damped 2D wave shader | Wellness, hydro/climate tech, ambient portfolios | Ethereal, Surrealism | Medium–High |
| 05 | Speckled graphite | [`05-speckled-graphite.md`](styles/05-speckled-graphite.md) | Fine mineral/carbon grain over cool slate neutral | Developer tools, drafting apps, dark instruments | Conceptual sketch, Swiss, Grunge | Low |
| 06 | Single-hue landscapes | [`06-single-hue-landscapes.md`](styles/06-single-hue-landscapes.md) | Layered SVG/PNG atmospheric ridge silhouettes in one hue ramp | Travel, storytelling, outdoor gear, quiet SaaS heroes | Luxury typography, Wabi-sabi, Ethereal | Low |
| 07 | Blueprint grids | [`07-blueprint-grids.md`](styles/07-blueprint-grids.md) | CSS multi-scale `linear-gradient` grid (`16px`/`80px`) | Engineering, CAD, architecture, technical docs | Conceptual sketch, Swiss, Constructivism | Very Low |
| 08 | Halftone | [`08-halftone.md`](styles/08-halftone.md) | CSS radial dot screen or canvas luminance-radius dots | Editorial zines, print shops, music posters | Grunge, Swiss, Memphis, Victorian | Low (CSS) / Med (Canvas) |
| 09 | Grainy gradients | [`09-grainy-gradients.md`](styles/09-grainy-gradients.md) | Soft radial color clouds masked with SVG `feTurbulence` noise | Modern brand heroes, creative tools (avoid purple cliché) | Ethereal, Contemporary Editorial | Low |
| 10 | Grass texture | [`10-grass-texture.md`](styles/10-grass-texture.md) | Organic directional fiber strokes / botanical matte raster | Agriculture, outdoor sports, eco-sustainability | Bohemian, Wabi-sabi, Scrapbook | Low–Medium |
| 11 | Dithered images | [`11-dithered-images.md`](styles/11-dithered-images.md) | Bayer 4x4 ordered or Floyd-Steinberg error-diffusion canvas | Retro hardware, indie dev tools, low-bandwidth print | Pixel art, Grunge, Swiss | Low (baked once) |
| 12 | Paper texture | [`12-paper-texture.md`](styles/12-paper-texture.md) | Warm cellulose fiber `feTurbulence` + subtle vignette | Publishing, journalism, craft retail, stationery | Swiss, Scrapbook, Victorian, Wabi-sabi | Low |
| 13 | Contour lines | [`13-contour-lines.md`](styles/13-contour-lines.md) | Topographic vector paths or Perlin isolines | Geospatial, outdoors, climate, acoustic tools | Conceptual sketch, Swiss, Wabi-sabi | Low |
| 14 | Cloud sky | [`14-cloud-sky.md`](styles/14-cloud-sky.md) | Layered blurred volumetric ellipses / soft daylight gradients | Aviation, weather, calm wellness, experiential heroes | Surrealism, Ethereal | Low–Medium |
| 15 | Pixel mosaics | [`15-pixel-mosaics.md`](styles/15-pixel-mosaics.md) | Quantized color-cell grid (`crispEdges` SVG or Canvas) | Gaming, digital art, generative tools, pixel badges | Pixel art, Y2K | Low |
| 16 | Lens distortion | [`16-lens-distortion.md`](styles/16-lens-distortion.md) | Chromatic aberration / barrel refraction shader or SVG filter | Photography, optics, cinema, experimental showcases | Cyberpunk, Acid graphics, Synthwave | Medium–High |
| 17 | Stippled gradients | [`17-stippled-gradients.md`](styles/17-stippled-gradients.md) | Stochastic dot density shading (blue-noise / Poisson stippling) | Editorial illustration, heritage craft, technical print | Conceptual sketch, Victorian, Swiss | Low (static SVG/Canvas) |
| 18 | Square-dot grids | [`18-square-dot-grids.md`](styles/18-square-dot-grids.md) | Crisp square micro-markers on strict `16–24px` lattice | Telemetry, hardware spec sheets, developer portals | Swiss, Cybercore, Minimalism | Very Low |
| 19 | Blurred photos | [`19-blurred-photos.md`](styles/19-blurred-photos.md) | Subject photography softened via Gaussian blur + tinted scrim | Ambient media players, hospitality, soft hero backdrops | Ethereal, Luxury typography, Editorial | Low |
| 20 | Iridescent shapes | [`20-iridescent-shapes.md`](styles/20-iridescent-shapes.md) | Prismatic multi-stop specular gradients + crisp rim highlights | Audio DSP, creative AI tools, speculative hardware | Cybercore, Y2K, Ethereal | Low–Medium |
| 21 | Impressionist paintings | [`21-impressionist-paintings.md`](styles/21-impressionist-paintings.md) | Directional painterly brushstroke canvas/generated matte | Art museums, culture, botanical, wine/hospitality | Bohemian, Surrealism, Editorial | Low (static asset) |
| 22 | ASCII and pixels | [`22-ascii-and-pixels.md`](styles/22-ascii-and-pixels.md) | Character-luminance grid (glyphs from product material) | Developer tools, finance, music, terminal showcases | Cyberpunk, Pixel art, Technical Swiss | Medium (8–12fps cap) |

## Universal Safeguards

1. **Text isolation:** Never float raw small body copy directly across noisy textures (`01`, `08`, `10`, `11`, `21`, `22`); mask out noise under text or mount copy in solid panels.
2. **One texture per screen:** Mixing multiple heavy procedural backdrops (e.g., fluted glass over halftone over animated ASCII) causes visual mud and GPU overload.
3. **Respect reduced motion:** Animated ripples, thermal drifts, lens warps, and glyph animations must settle to a calm static frame under `prefers-reduced-motion: reduce`.
