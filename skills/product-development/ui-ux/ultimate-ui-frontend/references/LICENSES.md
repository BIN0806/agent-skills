# Licensing

**`ultimate-ui-frontend` is licensed under the [MIT License](../LICENSE).**

All documentation, routing indexes, JSON schemas, agent `SKILL.md` routers, `DESIGN.template.md`, prompt templates, validation scripts, and static `gallery/` code authored in this repository are released under the **MIT License**.

## External Links & Submodule Hygiene

Because `ultimate-ui-frontend` orchestrates resources via hyperlinks and a separate Git submodule rather than copying third-party codebases into its source tree, the repository itself stays cleanly under **MIT** while respecting external authors' terms whenever you install or adapt linked resources into a target project:

| Referenced External Resource | Relationship | Upstream Terms / Required Attribution When Used |
|---|---|---|
| [`BIN0806/ui-frontend`](https://github.com/BIN0806/ui-frontend) (`upstream/ui-frontend/`) | Separate Git submodule (`4a974f5`) | Linked via Git submodule, not merged into this repo's source files; preserves Kenneth Lee (`kenisbuilding.com/resources`) attributions |
| [`LemonFace0309/charles-skills`](https://github.com/LemonFace0309/charles-skills) (`charles-ux-animation`) | External link | `MIT` (include MIT notice if copying files) |
| [`heydamir/unslop`](https://github.com/heydamir/unslop) & [Murphmaxxing 20 UI Tricks](https://www.murphmaxxing.com/vault/20-ui-tricks-fix-ai-slop-website) | External link | `CC BY 4.0` (credit Damir Sokolovsky / `heydamir.design` when copying or adapting) |
| [`anthropics/skills` (`frontend-design`)](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | External link | `Apache-2.0` (preserve notice if redistributing upstream `SKILL.md`) |
| [Watermelon UI](https://ui.watermelon.sh) & [Cult UI](https://cult-ui.com) | External link | `MIT` |
| [Skiper UI (`skiper-ui.com`)](https://skiper-ui.com) | External link | Mixed Free + Paid commercial tiers (`skiper-ui.com/docs/terms-of-service`); do not redistribute |
| [Refero Styles](https://styles.refero.design) & [Manus](https://manus.im) | External link | Hosted service terms; never copy third-party trademarks, logos, or brand copy |

External CLI packages and MCP servers are not bundled into this repository. Install them into target projects only after confirming compatibility with that project's license and stack.
