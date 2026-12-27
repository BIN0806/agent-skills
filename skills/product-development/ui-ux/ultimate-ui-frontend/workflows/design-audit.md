# Design Audit Workflow

Evaluate an existing codebase or live screen objectively without prematurely rewriting files.

## Multi-Layer Audit Process

1. **Technical & Automated Checks (`frontend-engineering`):**
   - Check semantic HTML, `:focus-visible`, contrast (`>= 4.5:1` / `>= 3:1`), `CLS`, broken images, and console errors (`../frontend-engineering/testing/verification-protocol.md`).
   - Run `npx impeccable detect` or inspect against `web-design-guidelines` if configured.
2. **Anti-AI-Slop Redline Scan (`anti-ai-slop`):**
   - Walk [`../anti-ai-slop/audit-checklist.md`](../anti-ai-slop/audit-checklist.md) and `heydamir/unslop` `signs.md` across surfaces, typography, spacing, layout, icons, copy, visuals, and motion.
3. **UX & Interaction Audit (`ux-psychology` & `motion-and-animation`):**
   - Check working memory (`<= 4` chunks), form validation timing, error recovery, `44px` touch targets, loading states (`300ms` spinner delay / `>1s` skeleton), and the 6 `charles-ux-animation` questions (`Should it move?` through `Can they finish?`).
4. **Structured Audit Report Format:**
   Present findings cleanly sorted by severity (**Broken** -> **Friction** -> **Polish**) rather than generic opinions:
   - **Severity:** Broken (a11y/input loss/bug) | Friction (slow/confusing/vague) | Polish (spacing/radius/motion nuance)
   - **Rule / Principle:** Exact rule violated (e.g., `Fitts's Law`, `contrast 4.5:1`, `4px spacing grid`)
   - **Location:** `file:line` or concrete screen region
   - **Before -> Recommended Fix:** Exact numeric or structural remedy
   - **Unverified Checks:** Explicitly note any runtime checks (e.g., mobile touch test, live DevTools trace) that could not be executed in the current environment.
