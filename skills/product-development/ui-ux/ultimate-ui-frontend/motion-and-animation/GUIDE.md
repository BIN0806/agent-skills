---
name: motion-and-animation
description: Design, implement, and review purposeful UI motion, micro-interactions, spring physics, component transitions, spatial choreography, and reduced-motion accessibility. Orchestrates charles-ux-animation, upstream ux-principles motion rules, and routes kinetic text work to text-animation/. Do not animate keyboard actions or routine high-frequency toolbars.
license: MIT
metadata:
  role: orchestration-skill
  upstream_partners: charles-ux-animation, ux-principles, text-animations
---

# Motion & Animation Orchestration Guide

Motion answers six questions in strict order (adapted from [`charles-ux-animation`](https://github.com/LemonFace0309/charles-skills/tree/main/skills/design/charles-ux-animation)):
1. **Should it move?** (Frequency of use + meaning check)
2. **Does it answer at once?** (Doherty threshold, optimistic updates, spinner delays)
3. **Where should the eye go?** (Staging, stagger, Von Restorff, secondary action)
4. **How should it move?** (Timing, easing, springs, origin, arcs, interruptibility)
5. **Can people find, hit, and choose it?** (Hit areas, proximity, usability invariants)
6. **Can people finish?** (Progress, error recovery, peak-end)

The best curve on an unnecessary animation is still wrong.

## When NOT to Activate

- **Keyboard-driven navigation** (arrow keys, `Tab`, `⌘K` palette selection) -> must update on the very next frame with zero lag.
- **High-frequency daily controls** (lists, editor toolbars, app tabs clicked 50x/day) -> instant state change, no transition delay.
- **Static typography, spacing, color, or copy tasks** -> route to matching directories.
- **Routine button hover states** -> do NOT load `text-animations`.

## Resource Routing Distinction

Use the right upstream tool for the exact motion need:
- **Interaction & Component Motion (`modals, drawers, popovers, springs, arcs, FLIP, staggers, micro-interactions`):** Consult [`charles-ux-animation` `SKILL.md`](https://github.com/LemonFace0309/charles-skills/blob/main/skills/design/charles-ux-animation/SKILL.md), [`recipes.md`](https://github.com/LemonFace0309/charles-skills/blob/main/skills/design/charles-ux-animation/references/recipes.md), and [`techniques.md`](https://github.com/LemonFace0309/charles-skills/blob/main/skills/design/charles-ux-animation/references/techniques.md), alongside local guides [`timing-and-easing.md`](timing-and-easing.md), [`motion-physics.md`](motion-physics.md), [`choreography.md`](choreography.md), and [`transitions.md`](transitions.md).
- **Broad Screen Usability & Waiting Thresholds:** Pair with [`../ux-psychology/GUIDE.md`](../ux-psychology/GUIDE.md) (`ux-principles` #28–#58).
- **Expressive Hero Headlines, Odometer Counters & Kinetic Typography:** Route strictly to [`text-animation/README.md`](text-animation/README.md) (`text-animations` skill).

## Stack Matching & Conflict Rules

1. **Match the target project's animation engine:** Use CSS transitions for reversible UI states; use Motion (`framer-motion`), React Spring, or `<ViewTransition>` only where installed or needed for unmount exits, layout FLIP, or finger-driven springs. Never mix competing motion engines on the same element.
2. **Name tokens centrally:** Store durations, curves, and spring configurations in CSS custom properties or a shared constants module (`../design-systems/motion-tokens.md`).
3. **Hard Performance & A11y Floor:** Animate `transform`, `opacity`, `clip-path`, and `stroke-dashoffset` (`blur <= 20px`) only; never `transition: all` or layout properties (`width`, `height`, `top`, `left`, `margin`); always satisfy [`reduced-motion.md`](reduced-motion.md).

## Quality Verification Checklist

Before finalizing:
- Scrub slow animations in DevTools Animations panel: zero 1px end snap, zero layout shift.
- Interrupt every toggleable menu/drawer/modal mid-flight: must reverse cleanly from its current position.
- Confirm exits run `20–50%` faster than entrances and inactive hidden elements carry `inert` + `pointer-events: none`.
- Test with `prefers-reduced-motion: reduce` enabled (`<MotionConfig reducedMotion="user">` in Motion).
