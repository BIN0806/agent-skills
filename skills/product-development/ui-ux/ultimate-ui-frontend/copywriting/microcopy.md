# Microcopy, Empty States & Honest Proof

Small interface strings determine whether a screen feels trustworthy or carelessly assembled.

## Action Labels & Controls
- **Name exact actions:** `"Create invoice"`, `"Delete 3 files"`, `"Export CSV"`, `"Save API key"`—never `"OK"`, `"Yes"`, `"Submit"`, or `"Continue"`.
- **Keep terminology locked across the flow:** If the button says `"Publish"`, the confirmation dialog says `"Publish article?"`, and the result toast says `"Published"`.
- **Short input placeholders:** `"Search"` or `"name@company.com…"`, never bloated `"Search anything you want to find..."`. Use real ellipsis `…` (`"Saving…"`).
- **Show units & comparative baselines:** Write `"+12% vs last month"`, `"8 deployments"`, `"64 KB"`, `"200 ms"` with `tabular-nums` alignment.

## Honest Proof & Realistic Preview Data
- **Product previews (`mock data`):** Use believable names, dates, and realistic domain figures instead of `[X]`, `Foo Bar`, or `123,456`.
- **Marketing proof (`social proof`):** **Never invent** customer counts (`"Loved by 10,000+ teams"`), fake 5-star ratings, avatar stacks, or unattributed quotes. Use only verified proof supplied by the user, or keep missing slots explicitly marked (e.g., `[customer count]`) and list them for the user to fill.

## Purposeful Empty States
Distinguish the cause and offer one clear recovery action:
- **First-run empty:** Explain briefly what goes here and provide the primary creation CTA (`"Create your first report"`).
- **Zero search/filter results:** Confirm the query/filter (`No invoices match "acme"`) and provide `"Clear filters"`.
- **Missing permissions:** State which role/access is required and who can grant it.
