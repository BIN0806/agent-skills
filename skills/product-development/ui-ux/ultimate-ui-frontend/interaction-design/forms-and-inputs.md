# Forms & Inputs

Forms fail when they punish messy human input, jump layout during validation, or hide labels behind vanishing placeholders.

## Input Tolerance & Assistance
- **Persistent `<label htmlFor>`:** Always attach a visible label closer to its own `<input>` than the input above (`2:1` proximity). Use placeholders only for short format hints ending in `…`, never as label replacements.
- **Accept messy formats (`Postel's Law`):** Strip spaces, dashes, dots, and parentheses from phone/card numbers, accept common date formats, trim pasted whitespace, and normalize cleanly on blur. Never block `onPaste`.
- **Smart auto-fill (`Tesler's Law`):** Provide accurate `name`, `autocomplete`, `type`, `inputmode`, and `spellCheck={false}` (on emails/codes/usernames). Auto-fill city/state from postcode or card scheme from leading digits while leaving fields editable.
- **Keep form groups focused:** Chunk sections to `<= 5` fields, disable impossible options with an inline reason rather than hiding controls abruptly, and keep submit buttons active until submission starts.

## Reward Early, Punish Late Validation
1. **Before blur:** Display constraints up front (e.g., `8+ chars, 1 number`) and tick off satisfied rules immediately with a subtle spring checkmark (`~260ms`). **Never show red errors while someone types in a field for the first time.**
2. **On blur / submit:** Validate cleanly; once an error is visible, re-validate live per keystroke so the red state disappears the instant it is fixed.
3. **Stability & accessibility:** Reserve error line height so nothing shifts, preserve typed text, connect messages via `aria-describedby`, and focus the first invalid field on failed submit.
4. **Guard unsaved edits:** Warn before accidental navigation (`beforeunload` or router guard).

See [`../upstream/ui-frontend/05-ui-patterns-interaction-copy/forms-validation-and-error-prevention.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/05-ui-patterns-interaction-copy/forms-validation-and-error-prevention.md).
