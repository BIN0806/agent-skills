# UI Writing vs. Marketing Copy

Functional software text and marketing copy solve different problems and follow distinct grammatical rules.

| Dimension | Functional Interface Copy (`Operate`) | Marketing & Onboarding Copy (`Persuade`) |
|---|---|---|
| **Goal** | Fast clarity and accurate mental models | Explain concrete value to the right visitor |
| **Voice** | Active voice, second person (`"Save changes"`) | Plain conversational human voice matching brand tone |
| **Punctuation** | No exclamation marks; no trailing periods on titles, labels, buttons, or captions | Periods only on multi-sentence paragraphs; drop decorative `!!` |
| **Casing** | Sentence case everywhere (`"Paid this month"`) | Sentence case headlines (unless aesthetic specifies display caps) |
| **Vocabulary** | User's concepts (`"Notifications"`), never backend plumbing (`"Webhook config"`) | Concrete facts and actions, zero hype buzzwords |

## Localization & Tone Preservation
- **Do not concatenate translated fragments:** Write full parameterized sentences and leave `~30%` horizontal/vertical expansion headroom for longer locales (such as German).
- **Protect literal identifiers:** Wrap brand names, CLI commands, and code snippets with `translate="no"`.
- **Honor CJK & RTL conventions:** Notice that Japanese/Chinese full-sentence captions retain `。` and Korean polite forms retain periods (`unslop` `cjk.md`), whereas Latin UI labels omit trailing periods.
- **Preserve brand voice:** Technical devtools sound precise; playful indie apps can be warm—just remove synthetic fluff while keeping the author's real voice intact.
