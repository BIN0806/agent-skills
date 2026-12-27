---
# Normative DESIGN.md Frontmatter (fill with target project values)
colors:
  bg-canvas: "#f7f6f3"
  bg-surface: "#ffffff"
  bg-elevated: "#ffffff"
  text-primary: "#141413"
  text-secondary: "#52514d"
  text-muted: "#76746e"
  border-hairline: "rgba(20, 20, 19, 0.08)"
  accent-primary: "#1f56d9"
  accent-ink: "#ffffff"
  status-success: "#177245"
  status-error: "#b91c1c"
typography:
  display:
    fontFamily: "Instrument Sans, system-ui, sans-serif"
    fontWeight: 500
    lineHeight: 1.12
    letterSpacing: "-0.025em"
  body:
    fontFamily: "Instrument Sans, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.6
  mono:
    fontFamily: "IBM Plex Mono, monospace"
    fontFeature: "tnum"
rounded:
  tag: "6px"
  control: "8px"
  card: "12px"
  panel: "16px"
spacing:
  unit: "4px"
  group-inner: "8px"
  group-outer: "24px"
  card-padding: "24px"
  section-gap: "96px"
components:
  button-primary:
    backgroundColor: "{colors.accent-primary}"
    textColor: "{colors.accent-ink}"
    rounded: "{rounded.control}"
    height: "44px"
    padding: "0 18px"
  card-default:
    backgroundColor: "{colors.bg-surface}"
    rounded: "{rounded.card}"
    padding: "{spacing.card-padding}"
---

# Design System Specification

## 1. Overview
- **Creative North Star:** *(One-sentence material & emotional metaphor grounded in the product world)*
- **Surface Mode:** *(Persuade | Operate | Read | Experience)*
- **Key Characteristics:** *(3 concrete traits; avoid vague words like "clean" or "sleek")*

## 2. Colors
- **Neutral Ramp & Tint:** Derived from the product's physical world; keeps operational chrome quiet.
- **Accent Policy:** Used sparingly (`~5%` of pixels) for primary action, active selection, and key focus states.
- **Contrast Floor:** `>= 4.5:1` for body/placeholder text; `>= 3.0:1` for large headings, icons, and focus rings.

## 3. Typography
| Role | Family | Size | Weight | Line Height | Tracking |
|---|---|---|---|---|---|
| Display H1 | `{typography.display}` | `clamp(2.25rem, 4vw, 3.75rem)` | `500` | `1.12` | `-0.025em` |
| Section H2 | `{typography.display}` | `clamp(1.5rem, 2.5vw, 2.25rem)` | `500` | `1.2` | `-0.015em` |
| Body | `{typography.body}` | `16px` | `400` | `1.6` | `0` |
| Numeric / Code | `{typography.mono}` | `14px` | `400–500` | `1.5` | `0` (`tabular-nums`) |

## 4. Layout
- **Spacing Grid:** Strict `4px` base (`4, 8, 12, 16, 24, 32, 48, 64, 96`).
- **Max Content Width:** `1280px` marketing / `1440–1600px` app shell (`240–280px` sidebar).
- **Prose Measure:** `45–75ch` (`65ch` default).
- **Breakpoints:** Desktop (`1440x900`), Tablet (`768px`), Mobile (`390x844`).

## 5. Elevation & Depth
- Light mode uses `1px solid {colors.border-hairline}` plus subtle offset neutral shadow (`0 2px 8px rgba(0,0,0,0.06)`); dark mode uses surface luminance steps and `60–75%` modal scrims.

## 6. Shapes
- Nested radius rule: `inner = outer - paddingBetween` (`>= 4px`). Avoid turning every badge, card, and field into full pills.

## 7. Components
- **Buttons:** One primary accent CTA (`44px`), at most one quiet secondary, `0.97` press scale, action-specific verbs.
- **Inputs:** Persistent `<label>`, blur-first inline validation, reserved error slot, tolerant formatting.
- **Navigation:** `32–36px` dense sidebar rows, solid sticky header, clear active state without neon glow.

## 8. Do's and Don'ts
- **Do:** Keep one focal visual moment per screen; write specific product-grounded copy; enforce `prefers-reduced-motion`.
- **Don't:** Add purple gradients, gradient text, neon glows, glossy decorative orbs, emoji nav icons, or nested card stacks.
