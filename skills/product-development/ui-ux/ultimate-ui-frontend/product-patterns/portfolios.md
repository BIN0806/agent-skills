# Portfolios Playbook

**Primary User Objective:** Communicate distinctive creative taste immediately through selected work while keeping navigation effortless (`Experience` mode).

## Recommended Information Hierarchy
1. **Immediate Statement & Artifact Lead:** Concise identity statement (who you are + what you build) paired directly with your strongest work or interactive signature piece—do not hide work behind tall generic hero slogans.
2. **Curated Work Index (`3–6` strong projects):** One clear decision per screen (choose a project to inspect) rather than simultaneous filter + sort + tag matrices (`<= 4` chunk cognitive ceiling).
3. **Project Case Studies & Direct Contact:** Problem -> craft decisions -> real outcomes + unmistakable contact link/availability indicator.

## Layout, Aesthetics, Type & Spacing
- **Layout:** Asymmetric editorial compositions, bold spatial contrast, or clean minimal terminal/grid indexes (`kenisbuilding.com` terminal case study vs `Luxury typography` / `Surrealism` / `Swiss design`). Let the portfolio pieces breathe; UI chrome recedes.
- **Aesthetics:** Run discovery to pick an authentic personal POV (`aesthetics/aesthetic-catalog.md`), optionally layered with 1 signature Catalog B surface treatment (`12-paper-texture`, `22-ascii-and-pixels`, `02-fluted-glass`, `19-blurred-photos`).
- **Typography & Spacing:** Expressive display typography paired with disciplined `45–75ch` case-study reading width; avoid generic centered SaaS templates.
- **Motion Intensity:** Moderate-to-high where earned—shared-element card-to-case-study transitions (`view-transition-name` / `layoutId`), subtle `text-on-a-path` badges, or deliberate `mask-rise` hero title, always cleanly paused under `prefers-reduced-motion`.

## Key Components & Accessibility
- Real `<a href>` links for every project card (enabling Cmd/Ctrl-click new tabs), keyboard-navigable media/lightboxes, meaningful `alt` descriptions on work samples, `IntersectionObserver` pausing for any canvas/WebGL loops (`React Bits`, `Cult UI`, `img2threejs`).

## Common Mistakes
- Over-engineered WebGL intros that stall weak laptops or block seeing actual work for 5 seconds, vague buzzword bios (*"Crafting digital magic"*), broken mobile scroll traps, omitting `aria-hidden` on decorative ASCII/SVG flourishes.

## Routing & Review Criteria
- **Local directories:** [`../aesthetics/`](../aesthetics/README.md), [`../motion-and-animation/`](../motion-and-animation/README.md), [`../backgrounds-and-textures/`](../backgrounds-and-textures/README.md), [`../inspiration-and-tools/`](../inspiration-and-tools/README.md).
- **Upstream references:** [`10-website-inspiration-case-studies/`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/10-website-inspiration-case-studies/README.md), [`minimal-terminal-system-case-study.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/07-design-systems-tokens/minimal-terminal-system-case-study.md).
- **Final Review:** Work visible within first viewport, fast LCP, smooth reduced-motion fallback, Squint Test pass.
