# Depth & Materials

Depth tells users which layer sits in front, what can be grabbed, and where focus belongs.

## Depth Hierarchy

1. **Base canvas (Layer 0):** Calm neutral background or bounded hero surface treatment.
2. **Cards & panels (Layer 1):** Raised via `1` luminance step (dark mode) or subtle shadow + `6–10%` hairline (light mode). Keep internal cards flat or separated by whitespace (`<= 2` levels).
3. **Sticky headers & navigation (Layer 2):** Solid opaque background (never transparent text bleed-through while scrolling) plus crisp `1px` bottom hairline.
4. **Scrim & Modals (Layer 3):** Lock background scroll, dim backdrop (`32%` light / `60–75%` dark), and keep menus/popovers/toasts *free* of scrims since they do not block the whole view.
5. **Dragged / Elevated Items (Layer 4):** Scale `1.03–1.06×`, tilt `2–4deg`, deepen shadow (`0 24px 40px rgba(0,0,0,.6)`), and lighten dark-mode card luminance while picked up.

## Material Honesty
Match surface materiality to the product world: matte paper/plaster for tactile editorial, crisp opaque ink/paper for Swiss precision, glossy candy plastic strictly for Y2K, or translucent glass only over vivid focal media where refraction reads clearly (`../backgrounds-and-textures/styles/02-fluted-glass.md`).
