---
name: copywriting
description: Write and refine clear, product-specific headlines, marketing descriptions, onboarding flows, button microcopy, empty states, and error messages, or strip AI-writing clichés using upstream unslop-writing and clean.py. Do not alter verbatim quotes, legal text, or technical code identifiers.
license: MIT
metadata:
  role: routing-skill
  upstream_partner: unslop-writing
---

# Copywriting & UX Microcopy Guide

Words in an interface exist to clarify action and meaning—not fill space with hype or synthetic rhetorical tricks.

## When NOT to Activate

- Pure CSS/layout/animation fixes with no text changes.
- Verbatim quotes, lyrics, legal terms, or established product names.
- Plain, already direct prose that needs no rewriting (return unchanged).

## Progressive Workflow

1. **Distinguish the surface:**
   - **Functional interface copy** (buttons, errors, empty states, labels, settings) -> Read [`ui-writing.md`](ui-writing.md), [`microcopy.md`](microcopy.md), [`error-messages.md`](error-messages.md).
   - **Landing pages, marketing copy, onboarding, editorial** -> Read [`headlines.md`](headlines.md) and load [`../upstream/ui-frontend/11-ai-agent-skills-workflows/skills/unslop-writing/SKILL.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/unslop-writing/SKILL.md) to eliminate the **14 AI-writing signs**.
2. **Ground strictly in real facts:** Never invent customer counts, testimonials, 5-star badges, metrics, or unnamed "expert" studies. Leave unprovided proof visibly bracketed (e.g., `[clinic count]`) or omit it and notify the user.
3. **Preserve the user's intended tone:** Match casualness or technical precision to the product audience rather than flattening everything into generic corporate SaaS phrasing.
4. **Sanitize pasted or `.docx` text when requested:** Run the upstream sanitizer [`../upstream/ui-frontend/11-ai-agent-skills-workflows/skills/unslop-writing/scripts/clean.py`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/unslop-writing/scripts/clean.py) to strip zero-width joiners and Word author metadata.

## Quality Checklist

- Every CTA names the concrete outcome (`"Publish post"`, `"Delete 3 files"`), never `"OK"` or `"Submit"`.
- Zero unverified claims, zero exclamation marks in app UI, zero trailing periods on standalone buttons/labels/headings.
- Terminology stays consistent end-to-end (button `"Archive"` -> toast `"Archived"`).
- No remaining AI tropes (`"It's not X, it's Y"`, `"Supercharge"`, `"-ing"` significance tails, pseudo-deep closing sentences).
