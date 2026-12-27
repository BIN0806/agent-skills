# Type Scales & Weight Discipline

Strong typographic hierarchy relies primarily on **size, spacing, and color contrast**—not cranking headings up to extra-bold weights.

## Numeric Baselines

| Property | Target Baseline | Guardrail / Exception |
|---|---|---|
| **Body Font Size** | `16px` (`1rem`) minimum floor (`18–22px` for spacious editorial desktop styles) | Avoid `< 12px` text anywhere; functional UI labels never `< 11px` |
| **Scale Step Ratio** | `>= 1.25×` between dominant heading and body text | `< 1.25×` creates flat, indistinguishable hierarchy (`flat-type-hierarchy`) |
| **Heading Weights** | `400–600` for most modern UI/editorial (`600–700` for dense CJK strokes) | Reserve `700–900` strictly for expressive poster styles (Bauhaus, Neo-brutalism, Constructivism) |
| **Display Clamp** | Responsive `clamp()` scaling cleanly from `390px` phone to `1440px+` desktop | Keep ordinary editorial heroes `<= 6rem` unless executing poster-scale style |
| **Line Height** | `1.5–1.7` for body prose (`1.1–1.25` for tight display headings) | `< 1.3×` on multi-line prose harms scanning (`tight-leading`); give serifs slightly more leading than sans |
| **Tracking** | Tight (`-0.02em` to `-0.04em`) strictly on large display; `0` to `0.02em` on body | Never apply negative tracking to small UI text (`unslop` Pass 5); cap body tracking `<= 0.05em` |

## Heading Outline Integrity
Keep semantic levels sequential (`h1` -> `h2` -> `h3`) without skipping levels for styling convenience; adjust visual size via CSS classes or tokens.
