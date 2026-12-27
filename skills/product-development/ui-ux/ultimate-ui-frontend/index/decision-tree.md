# Routing Decision Tree

Use this decision tree before loading guides or asking design questions.

```text
START: Frontend or UI/UX Request
│
├── 1. Is this a routine bug fix, backend change, or small edit inside an existing DESIGN.md?
│     ├── YES ──▶ Skip Design Discovery (`workflows/design-discovery.md`).
│     │           Respect target project tokens. Route straight to the single needed topic:
│     │           • Modal / transition / hover / animation bug ──▶ motion-and-animation/ + frontend-engineering/accessibility/
│     │           • Form validation / error state              ──▶ interaction-design/forms-and-inputs.md + copywriting/error-messages.md
│     │           • Contrast / color token fix                 ──▶ color-and-surfaces/contrast.md
│     │           • Slow render / CLS / layout jump            ──▶ frontend-engineering/performance/ + layout-and-composition/
│     └── NO ──▶ Continue to Step 2.
│
├── 2. Is this a new UI, landing page, product screen, or major visual redesign?
│     ├── YES ──▶ Does the target project already have an approved DESIGN.md or design-preferences.json?
│     │           ├── YES ──▶ Respect existing tokens; verify with anti-ai-slop/ & workflows/quality-assurance.md.
│     │           └── NO  ──▶ Run workflows/design-discovery.md FIRST.
│     │                       Determine Surface Mode:
│     │                       • Persuade   (Landing/Marketing)  ──▶ aesthetics/ + copywriting/ + product-patterns/landing-pages.md
│     │                       • Operate    (SaaS/Dashboard/App) ──▶ ux-psychology/ + layout-and-composition/ + components/ + product-patterns/
│     │                       • Read       (Docs/Editorial)     ──▶ typography/ + layout-and-composition/ + product-patterns/editorial-websites.md
│     │                       • Experience (Portfolio/Showcase) ──▶ aesthetics/ + motion-and-animation/ + backgrounds-and-textures/
│     └── NO ──▶ Continue to Step 3.
│
├── 3. Is the user asking to review, audit, polish, or "unslop" an existing screen?
│     └── YES ──▶ workflows/design-audit.md + anti-ai-slop/SKILL.md (+ heydamir/unslop 9 passes).
│                 Check whether issue is Broken (a11y/bugs), Friction (UX/flows), or Polish (spacing/visual/motion).
│
└── 4. Does the task involve component or reference selection?
      ├── Need reusable SaaS blocks/dashboards/React 19 ──▶ components/libraries/watermelon-ui.md
      ├── Need expressive animated shadcn components     ──▶ components/libraries/cult-ui.md
      ├── Need uncommon niche motion patterns           ──▶ components/libraries/skipper-ui.md (note skipper-ui.com vs skiper-ui.com)
      ├── Need an established brand DESIGN.md reference ──▶ design-systems/ + Refero Styles / awesome-design-md
      └── Need autonomous external MVP prototyping      ──▶ inspiration-and-tools/ai-builders.md (Manus, optional)
```

## Precedence Check

Before finalizing any visual or interaction choice:

1. **Explicit user constraints & WCAG AA accessibility** always win.
2. **Existing target project `DESIGN.md` / `PRODUCT.md`** wins over generic style defaults.
3. **Functional usability & performance** override decorative aesthetics.
4. **Anti-AI-slop rules** prevent generic defaults when visual direction axes are left open.
