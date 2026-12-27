# Quality Assurance Workflow

Complete pre-ship verification checklist spanning visual craft, interaction behavior, accessibility, performance, and functional preservation.

## 21-Point Frontend QA Checklist

1. **Visual hierarchy:** One clear focal point per view (`Von Restorff`), primary vs secondary action clearly tiered.
2. **Typography:** Deliberate font voice, `>= 1.25×` heading-to-body ratio, `45–75ch` prose measure, `tabular-nums` on figures, sentence case UI labels.
3. **Color consistency:** Coherent tinted neutral ramp, restrained single accent, harmonized semantic colors, zero `gray-on-color`.
4. **Contrast:** `>= 4.5:1` normal body/placeholder text; `>= 3.0:1` large text, icons, control edges, and `:focus-visible` outlines; non-color state redundancy.
5. **Spacing:** `4px` base scale throughout, `2:1` proximity grouping, heading space above > below.
6. **Alignment:** Left-aligned prose/forms, aligned sidebar icon/label columns, right-aligned comparable table numbers.
7. **Component consistency:** Unified radius scale (`inner = outer - padding`), `<= 1–2` container nesting levels, uniform stroke icon set.
8. **Responsive behavior:** Clean adaptation across `1440×900` desktop, tablet, and `390×844` mobile with zero horizontal overflow and `>= 16px` mobile body text.
9. **Keyboard navigation:** Full `Tab` / `Shift+Tab` / `Enter` / `Space` / `Esc` / arrow-key support matching visual DOM order; focus trapped inside modals and restored on close.
10. **Focus states:** Distinct `:focus-visible` indicator on every interactive element, never hidden behind sticky bars.
11. **Screen reader accessibility:** Semantic HTML, icon button `aria-label`, `aria-hidden="true"` on decorative icons/split-text spans, `aria-describedby` on field errors, `aria-live="polite"` on toasts/cart updates, `inert` on closed overlays.
12. **Reduced-motion preferences:** `prefers-reduced-motion: reduce` swaps travel/zoom for crisp `150–200ms` crossfades, stops loops/autoplay, configures `<MotionConfig reducedMotion="user">`, and preserves active progress clarity.
13. **Loading states:** Immediate `<= 100ms` press feedback, `300ms` spinner delay (`500ms` hold), geometry-matched skeletons `> 1s`, determinate progress + Cancel `> 10s`.
14. **Empty states:** Clear distinction between first-run, zero search results, active filters, and permission gaps—with direct recovery CTAs.
15. **Error states:** Helpful 3-part messages (what failed + why + how to fix), preserved user input, blur-first live-clear form validation, Postel-tolerant parsing.
16. **Success states:** Explicit confirmation naming outcome; reversible actions execute immediately with `4–10s` Undo toast instead of repetitive confirmation popups.
17. **Interaction feedback:** Interruptible reversible motion, fast exits (`20–50%` shorter), `44×44px` touch hit targets, hover gated inside `@media (hover: hover)`, drag `1:1` with tap/keyboard fallback.
18. **Rendering performance:** Compositor-only animations (`transform`/`opacity`), zero `transition: all`, virtualized lists `> 50` items, preloaded/subsetted fonts, explicit image dimensions + `fetchpriority`.
19. **Layout stability:** `CLS <= 0.1`, reserved error/skeleton/async slot heights, zero hover shift flicker.
20. **Product-specific visual identity:** Passes the brand-swap check (cannot pass for an unrelated generic product) with authentic non-fabricated content.
21. **Preservation of existing functionality:** In redesigns, all pre-existing routes, controls, forms, and workflows remain tested and working.

> [!CAUTION]
> Only report items as verified if you actually ran the checks after your final code modification. Clearly distinguish verified checks from manual/browser checks not executed in the current environment.
