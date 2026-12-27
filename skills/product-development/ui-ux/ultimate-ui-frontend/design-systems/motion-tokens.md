# Motion Tokens

Untokenized numbers (`220ms` in one modal, `280ms` in another, inconsistent `ease-out` keywords) make interfaces feel disjointed. Centralize durations, curves, and springs alongside color and spacing tokens.

## Canonical Starter Token Set

```css
:root {
  /* Durations */
  --duration-press: 120ms;
  --duration-tooltip: 125ms;
  --duration-popover: 180ms;
  --duration-modal-in: 240ms;
  --duration-modal-out: 160ms;    /* 20–35% faster closing */
  --duration-page: 350ms;

  /* Easing curves */
  --ease-out: cubic-bezier(0.32, 0.72, 0, 1);
  --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);
}
```

## Spring Constants (JS / Motion)
```ts
export const MOTION_SPRINGS = {
  gesture: { type: "spring", duration: 0.5, bounce: 0 } as const,
  playful: { type: "spring", duration: 0.45, bounce: 0.18 } as const,
  lift: { type: "spring", duration: 0.15, bounce: 0 } as const,
};
```

Always pair named tokens with `@media (prefers-reduced-motion: reduce)` fallbacks (`../motion-and-animation/reduced-motion.md`).
