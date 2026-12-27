# Design Discovery Workflow

Run this workflow **before writing UI code** whenever building a new interface or performing a major visual redesign—unless the project already has an approved `DESIGN.md` or design direction.

## When to Skip Discovery
Skip discovery immediately for:
- Routine bug fixes, API integrations, or backend work.
- Minor component edits inside an established design system.
- Target projects that already contain a committed `DESIGN.md`, `PRODUCT.md`, or `design-preferences.json`.
- Prompts where the user explicitly locked every visual decision upfront.

---

## Step 1: Gather Missing Context (11 Dimensions)

Inspect the prompt and existing repo files first; ask concise, grouped questions **only for what is missing**:
1. **Product purpose:** What does it do and what is the primary visitor/user job?
2. **Target audience:** Who uses it and in what environment?
3. **Desired emotional tone:** Concrete traits (e.g., *calm, exact, tactile* vs *playful, electric, editorial*—avoid vague *clean/modern/sleek*).
4. **Overall UI aesthetic (Catalog A):** Any preferred direction from [`../aesthetics/aesthetic-catalog.md`](../aesthetics/aesthetic-catalog.md), or open to recommendations?
5. **Optional background/texture treatment (Catalog B):** Clean neutral surface, or a specific texture/material from [`../backgrounds-and-textures/selection-guide.md`](../backgrounds-and-textures/selection-guide.md)?
6. **Color preferences:** Brand hues, neutral warmth/coolness, or constraints.
7. **Typography preferences:** Existing brand typefaces, or serif/grotesque/mono character.
8. **Appearance mode:** Light, dark, or dual theme switcher.
9. **Motion intensity:** Minimal/instant (`Operate`), balanced tactile, or choreographed (`Experience`).
10. **Existing reference websites:** Any URLs, `Refero Styles`, or `awesome-design-md` benchmarks to study?
11. **Existing brand / design system constraints:** Logos, existing CSS/Tailwind tokens, accessibility mandates, or component libraries already installed.

---

## Step 2: Recommend 3 to 5 Tailored Directions

Unless the user specified a single exact style, propose **3 to 5 appropriate directions**—never dump all 22 styles + 22 textures simultaneously unless explicitly asked.

For each recommended option, state briefly:
- **Overall Aesthetic (or System) + Optional Surface Pairing**
- **Why it fits this product's world and audience**
- **Key palette, typography, and motion feel**

Give the user clear agency to:
- Pick one proposed direction.
- Combine elements across styles (e.g., Swiss grid clarity + warm paper texture).
- Choose or swap a background treatment from Catalog B.
- Supply an existing design system / reference site (`Refero Styles` / `DESIGN.md`).
- Ask for a stronger or contrasting recommendation.
- Delegate the creative call cleanly (if delegated, state the chosen direction explicitly before building).

---

## Step 3: Persist Approved Preferences in the Target Project

> [!IMPORTANT]
> Persist approved design preferences inside the **target project's own configuration** (for example `.design/design-preferences.json` and root `DESIGN.md`), **never** inside this shared `ultimate-ui-frontend` repository.

Use [`../preferences/schema.json`](../preferences/schema.json) and [`../design-systems/DESIGN.template.md`](../design-systems/DESIGN.template.md) as the target-project templates.
