# Cognitive Load Management

Reduce mental friction so users spend effort on their actual goal (**germane load**), never fighting the interface (**extraneous load**).

## 1. Three Types of Load
- **Intrinsic load:** Complexity inherent to the user's domain -> Break into clear steps, smart defaults, and visual chunking.
- **Extraneous load:** Cluttered chrome, jargon, hidden states, memory bridges -> **Eliminate completely.**
- **Germane load:** Learning and mastery -> Reinforce with consistent patterns, direct previews, and concise feedback.

## 2. Practical Working-Memory Rules
- **The 4-Item Ceiling:** At any single decision point, keep ungrouped choices `<= 4` (5–7 requires clear grouping; 8+ triggers scanning paralysis).
- **Recognition Over Recall:** Expose recent choices, autocomplete, and visible option labels instead of forcing users to memorize commands, IDs, or hidden gestures. Keep keyboard shortcuts as fast accelerators, never the sole mechanism.
- **Progressive Disclosure (`<= 2` Levels):** Surface the ~3 core settings most users modify upfront; place secondary options behind one descriptive disclosure (`"Advanced · 8 options"`). Never nest disclosures deeper than two levels, and never hide frequently used controls.
- **Chunking:** Auto-format card numbers, phone numbers, and verification codes cleanly as users type without jumping the cursor, and use `tabular-nums`.

## 3. Eight Common Violations to Audit
1. **Wall of options:** 10+ flat ungrouped controls -> Group under headings, highlight recommended, or add search.
2. **Memory bridge:** Making users remember info from Step 1 to finish Step 3 -> Keep summary context visible inline.
3. **Hidden navigation:** No active state/breadcrumbs -> Always highlight current location.
4. **Jargon barrier:** Exposing internal DB/system names (`webhook_config`) -> Use plain user vocabulary (`Notifications`).
5. **Visual noise floor:** Everything screaming with equal weight -> Establish 1 primary, 1–2 quiet secondary, muted chrome.
6. **Inconsistent patterns:** Same button style doing different things -> Standardize interaction grammar (`Law of Similarity`).
7. **Multi-task demand:** Simultaneous reading, comparing, and editing -> Sequence one decision per step.
8. **Context switch:** Forcing modal/tab hops to check reference facts -> Co-locate needed info beside the decision.

See [`../upstream/ui-frontend/01-design-principles-ux-psychology/cognitive-load-and-decision-making.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/01-design-principles-ux-psychology/cognitive-load-and-decision-making.md).
