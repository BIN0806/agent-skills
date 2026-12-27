# Art Direction & Subject-Matter Grounding

Synthesized from Anthropic's [`frontend-design`](https://github.com/anthropics/skills/tree/main/skills/frontend-design) skill and the `design-styles` hero methodology.

## 1. Ground Everything in the Subject's World

Before choosing palettes or typography, define:
- **Concrete subject:** What tangible product, service, or artifact does this interface represent?
- **Audience:** Who uses it and in what environment (warehouse floor, quiet studio, high-frequency trading desk, storefront)?
- **Primary job:** What single decision or action matters most on first visit?

Distinctive visual choices emerge from the subject's real materials and vernacular—a ceramic studio suggests mineral clay, matte shadow, and serif craft; freight yard software suggests rugged telemetry, clear contrast, and functional clarity.

## 2. Two-Pass Design Planning (Anthropic `frontend-design`)

Before writing implementation code:

1. **Pass 1 — Draft a compact design plan:**
   - **Color:** 4–6 named hex/OKLCH values with explicit roles (background, surface, text, muted, accent).
   - **Type:** 1–2 distinct families with clear scale ratio and roles.
   - **Layout:** One-sentence layout concept + quick ASCII wireframe confirming alignment (left-aligned prose vs deliberate asymmetric focal split).
   - **Principles:** 2–3 points defining what makes this page belong specifically to this product.
2. **Pass 2 — Critique against defaults before coding:**
   - Check whether your plan drifted into common AI-generated clusters:
     - Warm cream `#F4F1EA` + serif + terracotta `#D97757` default
     - Near-black background + generic neon green/purple glow
     - Identical rounded SaaS-card kits with `rgba(0,0,0,0.1)` shadows and gradient washes
     - Tracked ALL-CAPS eyebrow labels above every heading, `A · B · C` metadata dots, `→` suffixes on buttons, or random single-word italic/color accents inside headlines
   - Revise any generic axis, document why, and only then write code.

## 3. Hero Subject Pairing & Artwork Rules

- **Pair headline + product object + working control:** Open with a tight 2–5 word headline directly tied to a real object from the subject's world plus one interactive control when relevant.
- **Image generation vs code art:** If generating imagery, request *only* clean, text-free background scenes leaving calm open space for HTML typography and real interactive controls. Without image generation, build one crisp, well-proportioned SVG/Canvas centerpiece with consistent lighting rather than scattering clip-art primitives.
- **Chanel rule of restraint:** Spend boldness in one focal place; strip decorative accessories that compete with the main story.
