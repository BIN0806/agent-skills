# Cult UI

**Website:** [cult-ui.com](https://www.cult-ui.com)  
**Repository:** [nolly-studio/cult-ui](https://github.com/nolly-studio/cult-ui)  
**Verified Commit:** `d71b1428b811c2779d46ea41b7ef8c9f9c9991c2` (`2026-10-29`)  
**Verification Status:** Verified live HTTP 200 & GitHub repository (`2026-12-26`)

## Purpose
A specialized `shadcn/ui`-compatible collection of **154+ animated components** built for design engineers—focusing on expressive visual personality, crafted product illustrations, interactive device mockups, and AI SDK UI patterns rather than plain CRUD controls.

## Component Categories
Verified from repository & homepage (`58` newly added + core collection):
- **Interactive Media & Illustrations:** Globe, Fluted glass, Circuit board, Merging bubbles, Security checkpoint.
- **Device & Workspace Mockups:** Mac screen, Apple Watch Ultra, Collab toolbar, Kanban board, Analytics chart.
- **Expressive Cards & Controls:** Shift card, Folded card, Shadow card, Dynamic island, Expandable/animated overlays.
- **AI SDK Patterns:** Agent suggest card stacks and multi-step AI workflow components.

## Supported Frameworks & Stack
- **React** & **Next.js** (TypeScript)
- **Tailwind CSS v4** & `shadcn/ui` theme tokens
- **Motion** (`motion.dev`) for physics and layout animations

## Installation & Usage
Install individual components directly into your codebase so you own the source:

```bash
npx shadcn@latest add https://www.cult-ui.com/r/shift-card.json
```

Or configure the `@cult-ui` registry namespace in `components.json`:

```json
{
  "registries": {
    "@cult-ui": "https://www.cult-ui.com/r/{name}.json"
  }
}
```

```bash
npx shadcn@latest add @cult-ui/shift-card
```

## Licensing
**MIT License** (verified in `nolly-studio/cult-ui` GitHub metadata and `package.json`—free for personal and commercial projects).

## Appropriate Use Cases
- Marketing pages, showcases, or product feature previews needing distinctive tactile cards, fluted glass frames, or device illustrations.
- Next.js AI applications needing polished interactive patterns around AI SDK agents.
- Situations where default `shadcn/ui` primitives feel too sterile and you want source-owned personality without building bespoke shaders/springs from scratch.

## Compatibility Considerations & When NOT to Use
- **Compatibility:** Requires Tailwind CSS v4, `shadcn/ui` CSS variables, and `Motion`; check per-component dependency lists in Cult UI docs before adding.
- **When NOT to use:**
  - Dense internal data-entry apps or boring high-frequency tables where flashy animated cards add visual clutter (`Operate` mode restraint).
  - Non-React stacks or static vanilla HTML pages.
  - Stacking multiple showcase components (e.g., Globe + Fluted Glass + Merging Bubbles) onto a single screen—use one focal highlight at a time (`anti-ai-slop`).
