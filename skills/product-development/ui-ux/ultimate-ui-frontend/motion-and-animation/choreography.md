# Motion Choreography

Choreography controls *when* and *in what order* elements move so attention stays focused rather than splintering across competing effects.

## 1. Frequency-of-Use Gate (Should It Animate?)
- **Keyboard shortcuts & arrow navigation (`Tab`, `⌘K`, listbox arrows):** **0 ms**—never trail behind rapid key presses.
- **All-day high-frequency chrome (app sidebars, editor toolbars, workspace tabs):** Instant or `100–150ms` micro-color shifts only—hover/tab animations feel charming once and irritating by the 100th use.
- **Occasional session UI (modals, popovers, drawers, saves):** Crisp `150–300ms` spatial transitions.
- **First-run / Rare milestones (onboarding, major checkout completion, hero spotlight):** Full choreography allowed (`<= 500ms` per beat, `<= 2.5s` sequence).

## 2. Staging & Chaining
- **One primary motion leads:** Dim surrounding noise (`40–50%` dark / `32%` light modal scrim) or lower sibling opacity; chain distinct multi-part reactions sequentially (item flies to cart -> *then* badge bumps) rather than firing simultaneously.
- **Skip unprompted page-load entrances in apps:** In Motion `AnimatePresence`, use `initial={false}` around dynamic toggles/tabs so pages don't replay arrival animations on every reload or back-navigation. Reserve a single authored focal entrance (`on-scroll` or `hero reveal`) for `Persuade`/`Experience` pages rather than animating every section identically.

## 3. Stagger Rules
- **Sibling lists/cards:** Offset items by **`30–70 ms`** (longer `~60–70ms` for 3–4 items, tighter `~30–40ms` for 5–6 items), keeping the **total cascade `<= 300 ms`**.
- **Cap stagger count:** Offset only the first **`6–8` items**; reveal remaining items simultaneously with the 6th/8th item so users never wait on long lists.
- **Moving containers:** Content inside an already-animating drawer or modal moves as one piece with the container—never stagger items inside a moving sheet.

## 4. Storyboards for Complex Sequences
Whenever an interaction spans `>= 3` choreographed stages, write a millisecond timeline table before coding (e.g., `0ms` press -> `120ms` arc flight -> `380ms` cart bump) so phases stay tunable in one constants file (`charles-ux-animation` `techniques.md#storyboards`).
