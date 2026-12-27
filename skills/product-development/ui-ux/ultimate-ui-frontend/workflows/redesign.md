# Redesign Workflow

Structured workflow for transforming an existing vibecoded, cluttered, or outdated frontend while **preserving working features and core product functionality**.

## Steps

1. **Capture the Before Baseline:**
   - Record existing routes, interactive controls, forms, data bindings, and business logic that **must stay intact**.
   - Capture desktop (`1440×900`) and mobile (`390×844`) screenshots (or HTML snapshot via `heydamir/unslop` `snapshot.mjs`) before editing so before-and-after comparison is objective.
2. **Run a Baseline Audit:**
   - Execute [`design-audit.md`](design-audit.md) to catalog every **Broken** bug, **Friction** issue, and **AI-slop** tell.
3. **Confirm Direction & Scope:**
   - If the screen already works cleanly with minor issues -> **Polish mode** (keep existing brand palette/layout, fix flagged items).
   - If undergoing a major visual overhaul -> Run [`design-discovery.md`](design-discovery.md) (or write the 5-line `heydamir/unslop` Direction) and confirm with the user before rewriting.
4. **Execute Sequential Refactor Passes:**
   - Keep section order and core product functionality intact unless explicitly asked to restructure IA.
   - Run the 9 `unslop` passes in order (`Spacing -> Color -> Icons -> Copy -> Type -> Layout -> Details -> Visuals -> Motion`) via [`../anti-ai-slop/GUIDE.md`](../anti-ai-slop/GUIDE.md).
5. **Before-and-After Audit & Regression Check:**
   - Re-run tests, verify every preserved workflow still functions end-to-end, capture matching desktop/mobile after-screenshots, and compare directly against the baseline audit per [`visual-review.md`](visual-review.md) and [`quality-assurance.md`](quality-assurance.md).
