# Design Principles & Contextual Applicability

Good design rules are tools, not rigid dogma. Separate **hard invariants** (accessibility, legibility, functional honesty) from **contextual heuristics** that shift with product purpose and approved aesthetics.

---

## 1. Classify the Surface Mode First

Borrowing from `impeccable` (documented in [`upstream/ui-frontend`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/02-visual-design-aesthetics/README.md)), identify what the visitor is doing before picking layout density, color energy, or motion:

| Surface Mode | Typical Products | Primary Objective | Visual & Motion Stance |
|---|---|---|---|
| **Persuade** | Landing pages, launches, pricing | Decide and act | Bold focal point, concrete product preview, plain-language value |
| **Operate** | SaaS apps, dashboards, editors | Complete tasks fast | Quiet neutral chrome, high scanability, instant interactions |
| **Read** | Docs, editorial, blogs, indexes | Comprehend smoothly | Clear measure (`45–75ch`), clean hierarchy, minimal chrome |
| **Experience** | Portfolios, showcases, campaigns | Inhabit the brand world | Expressive art direction, spatial choreography, artifact leads |

---

## 2. Hard Invariants vs. Contextual Heuristics

### Hard Invariants (Never Compromise)
- **Contrast:** `>= 4.5:1` for normal body/placeholder text; `>= 3.0:1` for large text (`>=24px` or bold `>=18.67px`), icons, control boundaries, and `:focus-visible` outlines.
- **Accessibility & Semantics:** Real `<button>`, `<a>`, `<input>`, and `<label>` elements; keyboard reachability; `prefers-reduced-motion` support; `44×44px` comfortable touch targets.
- **Honesty:** No fabricated reviews, invented customer counts, fake stat banners, or deceptive defaults.

### Contextual Heuristics (Know When Exceptions Are Justified)

| Default Heuristic | Default Recommendation | When an Exception Is Justified |
|---|---|---|
| **Background surface** | Quiet tinted neutral canvas | Expressive gradients, textures, or scenes when matching an approved aesthetic or landing hero |
| **Spacing density** | Open marketing rhythm (`80–128px` sections) | Compact `Operate` dashboards and data tables (`240–280px` sidebars, `32–36px` nav rows) needing high information density |
| **Motion duration** | Fast `150–300ms` UI transitions | Longer `500–800ms` focal choreography on one-time onboarding or `Experience` showcases |
| **Shadows & borders** | Soft offset neutral shadows or `6–10%` hairlines | Hard zero-blur offset shadows (`16px 16px 0 #000`) inside genuine Neo-brutalist or Memphis systems |
| **Gradients** | Avoid purple-to-pink defaults & gradient text | Approved Y2K, Synthwave, Cybercore, or Ethereal aesthetics where gradients define the visual system |
| **Existing systems** | General typography/radius defaults | An active project `DESIGN.md` or established brand guidelines always take precedence |

---

## 3. Core Synthesis Principles

1. **Spend boldness in one place:** Keep navigation, inputs, and chrome quiet so the single focal element—whether a product preview, chart, or editorial headline—reads clearly.
2. **Real content over placeholder abstraction:** Use genuine subject-matter concepts and plausible domain data rather than generic templates.
3. **Preserve existing utility:** Never remove working capabilities or break familiar user expectations (`Jakob's Law`) purely for cosmetic novelty.
