# 02 — Fluted Glass

**Visual Description:** Architectural ribbed-glass refraction effect built from vertical or diagonal cylindrical ridges that stretch, blur, and subtly shift underlying imagery or gradients into rhythmic light bands.

## Appropriate Product Contexts
- Optical/audio hardware launches, architectural studios, premium SaaS media frames, editorial hero backdrops.

## Implementation Approaches
- **CSS Ribbed Overlay (Zero-JS / Fast):** Overlay a repeating vertical prism gradient (`repeating-linear-gradient(90deg, rgba(255,255,255,0.16) 0 1px, rgba(255,255,255,0.03) 2px 10px, rgba(0,0,0,0.08) 10px 12px)`) over a `backdrop-filter: blur(12px)` surface sitting above vivid art or photography.
- **SVG Displacement / WebGL Refraction (High Craft):** Use a cylindrical normal-map `feDisplacementMap` or Three.js fragment shader to refract underlying pixels horizontally per flute rib.

## Compatible Overall Aesthetics
- **Cybercore**, **Luxury typography**, **Swiss design**, clean dark architectural SaaS.

## Contrast Considerations
- Never place small body text behind the un-flattened fluted ribs; either confine fluted glass to an image frame/accent pane or place a smooth tinted frosted card over it for text.

## Performance Considerations
- Live SVG `feDisplacementMap` over animated video or multiple stacked `backdrop-filter` panes can drop frames in Safari; isolate to one bounded hero frame and pause shader animations off-screen.

## Common Implementation Mistakes
- Applying fluted ribs over empty flat white backgrounds (refraction needs underlying light/color contrast to read as glass).
- Making flutes too narrow (`< 6px`), creating moiré shimmer when scrolling.

## References & Preview
- Component implementation: [Cult UI Fluted Glass](https://www.cult-ui.com/docs/components/fluted-glass) (`MIT`)
- Gallery specimen: [`../../gallery/index.html#texture-02`](../../gallery/index.html)
