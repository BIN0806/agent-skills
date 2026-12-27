# Visual Anti-Patterns

The fastest way to spot an unsteered AI-generated page is decorative chrome standing in for a real visual idea.

| AI-Slop Tell | How to Spot It | Concrete Fix | Valid Exception |
|---|---|---|---|
| **Purple/pink/cyan gradients** | Violet-to-blue or purple-to-pink washes on backgrounds, cards, or CTAs (`ai-color-palette`) | Neutral canvas subtly tinted toward the product's world + 1 deliberate accent (`~5%` screen area) | Explicit Y2K, Synthwave, or Ethereal brand system |
| **Gradient text** | Headlines, logos, or big stats wrapped in `background-clip: text` rainbows (`gradient-text`) | Crisp solid text in primary ink (`#141413` / `#f2f2f5`), using scale and spacing for emphasis | Intentional `Gradient flow` text-animation centerpiece when asked |
| **Colored neon glows** | Fuzzy `box-shadow: 0 0 20px purple` halos on buttons, cards, and borders (`dark-glow`) | Delete glows; build depth from `1`-step lighter dark surfaces and `6–10%` ink hairlines | Explicit Cyberpunk/Synthwave neon-tube theme |
| **Floating glossy blobs/orbs** | Decorative 3D spheres, nebulas, holographic brains, or blurred radial blobs behind heroes | Show the real product interface with plausible data, or one real object from its world (plain canvas beats a blob) | None in functional UI |
| **Emoji in nav & titles** | `✨ Features`, `💼 Solutions`, `🚀 Get started` | Plain words alone, or 1 consistent line-icon set (`16–18px`, `1.5` stroke) in secondary/muted ink | Explicitly playful consumer emoji picker / reaction UI |
| **Icon tiles on every card** | Rounded gradient/tinted square boxes holding an icon stacked above every feature title (`icon-tile-stack`) | Drop the boxes; use bare inline icons only where they genuinely aid scanning | App launcher icon grids |
| **Hero announcement pill** | Pulsing `"✨ Introducing X 2.0 →"` badge glued above every hero H1 (`hero-eyebrow-chip`) | Delete it; if genuine news exists, render a quiet text link | Real status indicator tied to live state |
| **Decorative stat clutter** | Mini sparklines, tallies, or `01 / 02 / 03` sequence numbers on non-sequential cards | Stat cards hold number + label + comparison delta only; number items only when sequence matters | True step-by-step timelines or sparkline-specific finance rows |
