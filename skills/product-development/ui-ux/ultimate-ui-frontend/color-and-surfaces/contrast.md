# Contrast & Accessibility

Readable contrast is a hard engineering invariant—no aesthetic or texture overrides it.

## WCAG AA Contrast Floors

| Element | Minimum Ratio | Notes |
|---|---|---|
| **Normal body text, inputs & placeholders** | **`4.5 : 1`** | Verify across rest, `:hover`, `:focus-visible`, and selected states |
| **Large text** (`>=24px` or bold `>=18.67px`) | **`3.0 : 1`** | Applies to oversized display headlines across all visual styles |
| **UI controls, active icons, focus rings & input borders** | **`3.0 : 1`** | Ensure interactive boundaries remain clearly distinguishable against adjacent surfaces |

## Non-Color Redundancy & Textured Surfaces

- **Never rely on color alone:** Pair error/success states, active tabs, selected chips, and chart series with icons, shape fills, underlines, borders, or text labels.
- **Text over artwork or textures:** Fade textures out behind prose, place copy in open calm regions, or sit typography inside opaque/high-contrast panels rather than floating bare text over noisy photography or gradients.
- **Check primary accent buttons:** When brand accents are bright yellow, cyan, or lime (`Neo-brutalism`, `Acid graphics`, `Cyberpunk`), use deep dark ink on top rather than unreadable white text.
