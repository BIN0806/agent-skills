# Error Messages

Treat error states as practical navigation guidance, never vague dead ends or forced humor.

## The 3-Part Helpful Error Formula
Every user-facing error message should answer:
1. **What happened:** Plain-language statement of the failure (`"Could not upload invoice.pdf"`, not `"Error 422"`).
2. **Why it failed (when actionable):** Specific constraint or condition (`"Files must be smaller than 10 MB"` or `"The card was declined by your bank"`).
3. **Exact next step to recover:** Concrete action (`"Compress the PDF or choose a smaller file"` or `"Try another payment method"`).

## Error Copy Invariants
- **Never blame the user or apologize excessively:** Skip *"Oops! Something went wrong 😅"* and *"Sorry, you entered an invalid value."* State the fix plainly.
- **Keep serious moments serious:** Never crack jokes during payment failures, auth lockouts, or potential data loss.
- **Preserve every character typed:** Never wipe a form field on error; highlight the exact field, link the message with `aria-describedby`, and show the expected format example when parsing fails (`Postel's Law`).
- **Toast vs Inline:** Put field validation errors inline directly beside the offending input; reserve dismissible error toasts (with **Retry**) for background saves or network drops.
