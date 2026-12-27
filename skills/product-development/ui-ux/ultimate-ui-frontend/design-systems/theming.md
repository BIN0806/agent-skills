# Theming

Support multiple visual modes (`light`, `dark`, high-contrast, or product-specific themes) through semantic token indirection rather than conditional component classes everywhere.

## Best Practices

1. **Swap semantic tokens at the root:** Components consume `--bg-surface` and `--text-primary`; theme selectors (`:root`, `[data-theme="dark"]`, `@media (prefers-color-scheme: dark)`) reassign token values cleanly.
2. **Set `color-scheme` properly:** Always declare `color-scheme: light` / `color-scheme: dark` on `<html>` so scrollbars, form controls, and native popovers match the active theme.
3. **Disable transitions during theme toggle:** Temporarily suppress CSS color/background transitions for one animation frame when toggling themes (`charles-ux-animation` `theme switch` rule) so different components never fade at mismatched durations.
4. **Test every custom state across both modes:** Hairline opacities (`6–10%`), shadow visibility vs elevated surface luminance steps, and scrim opacity (`32%` light vs `60–75%` dark) must be tuned independently per mode.
