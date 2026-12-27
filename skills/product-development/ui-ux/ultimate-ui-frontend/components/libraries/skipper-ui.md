# Skiper UI Verification & Domain Resolution (`skipper-ui.com` -> `skiper-ui.com`)

## Domain Investigation Summary (`2026-12-26` / `2026-12-27`)

Direct VeriSign WHOIS, DNS (`dig`), and Wayback Machine checks resolved why `https://skipper-ui.com` failed to load:

- **`https://skipper-ui.com` (double `p`):** Not taken down or replaced—VeriSign WHOIS reports `No match for domain "SKIPPER-UI.COM"`, DNS returns zero records, and the Internet Archive Wayback Machine has zero snapshots (`{}`). It is simply an **unregistered spelling typo**.
- **`https://skiper-ui.com` (single `p`):** The **canonical live website**, registered since `2025-01-01` (valid through `2029-01-01`), actively archived (`2026-12-21`), and serving **HTTP 200** at `216.198.79.1`.

## Verified Library Profile: Skiper UI (`https://skiper-ui.com`)

- **Creator:** Gxuri (`hello@skiper-ui.com`)
- **Purpose:** Collection of **106+ uncommon single-file components**, scroll-triggered animations, dynamic islands, image reveals, hover cards, cursor trails, and niche interactive patterns built for `shadcn/ui`.
- **Supported Stack & Prerequisites:** Next.js, React, Tailwind CSS, `framer-motion` (Motion), `gsap`, `lucide-react`, `react-use-measure`, `clsx`, `tailwind-merge`.
- **Installation & Usage:** Uses the standard `shadcn` registry CLI to drop standalone `.tsx` files into your codebase (`src/components/ui/skiper-ui/`):
  ```bash
  npx shadcn add @skiper-ui/skiper40
  ```
- **Observed Component Examples:**
  - *Free tier:* Dynamic island (`@skiper-ui` free items)
  - *Premium tier:* Image reveal, Hover members, Things drag and scroll, Devouring details sign-in, Vercel tooltip, Aave token swap, Image cursor trail
- **Licensing & Terms:** Mixed **Free + Paid Commercial** model (Pro `$129` one-time, Exclusive `$549` one-time). Per [`https://skiper-ui.com/docs/terms-of-service`](https://skiper-ui.com/docs/terms-of-service), website materials may not be republished, sold, sub-licensed, or redistributed wholesale.

## Appropriate Use Cases & When NOT to Use

- **Use when:** You explicitly want an uncommon animation or showcase interaction from Skiper UI's free tier (or hold a Pro/Exclusive license) and your project already uses Next.js + Tailwind + Motion/GSAP.
- **Do NOT use when:**
  - You require strict MIT/Apache-2.0 open-source licensing across all UI code without commercial tier restrictions.
  - Standard accessible form controls, tables, or CRUD dialogs are needed (use `Radix` / `Base UI` / MIT `Watermelon UI`).
  - Mixing `GSAP` + `Motion` introduces redundant animation overhead for simple CSS transitions.
