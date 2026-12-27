# Aesthetic Catalog (Catalog A: 22 Overall UI Styles)

Every style below is verified directly against the upstream **`design-styles`** skill ([`design-styles/SKILL.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md)) and [`visual-style-taxonomy.md`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/02-visual-design-aesthetics/visual-style-taxonomy.md).

Rather than duplicating full hex tables and SVG filter recipes here, use this catalog to evaluate fit and jump directly to the exact upstream recipe section.

---

## 1. Geometric & Modernist Grids

### 1. Bauhaus
- **Visual identity:** Primary geometric color blocks divided by thick off-center black bars; flat controls shaped as circle, square, and quarter-circle.
- **Use cases:** Cultural institutions, creative tools, design education, architecture studios.
- **Color & typography:** Warm cream paper, deep ink, vermilion red, golden yellow, cobalt blue; lowercase geometric sans (`Jost` 800/600).
- **Composition & surface:** Giant cropped circle overlapped by headline; subtle `feTurbulence` paper grain over flat geometric SVG shapes.
- **Interaction & accessibility:** Geometric shapes invert/fill solid black on selection; maintain `4.5:1` text contrast against primary color blocks and 22px dividers on phones.
- **Upstream recipe:** [`design-styles/SKILL.md#bauhaus`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md) (avoid small scattered Mondrian rectangles).

### 2. Swiss design
- **Visual identity:** High-impact International Typographic Style with monumental flush-left numerals (`~566px`), strict grid columns, and `4px`/`8px` black rules.
- **Use cases:** Engineering firms, architectural practices, editorial tech, fintech analytics.
- **Color & typography:** Pure white ground, solid black ink, single Swiss red (`#e30613`) CTA/active highlight; tight grotesque (`Host Grotesk` 700/600).
- **Composition & surface:** Flat square geometry; flush red arrow input buttons; SVG quarter-circle `80px` arc strips.
- **Interaction & accessibility:** Crisp instant state inversions; avoid polite low-contrast gray body text—keep ink black for high WCAG readability.
- **Upstream recipe:** [`design-styles/SKILL.md#swiss-design`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 3. Constructivism
- **Visual identity:** Steep `-13deg` tilted layout (headline, form, cards, meters) with stark stacked diagonal bars against a level navigation bar.
- **Use cases:** Industrial hardware, developer infrastructure launches, bold editorial campaigns.
- **Color & typography:** Strictly three colors—signal red, charcoal black, warm cream paper; condensed heavy uppercase display (`Big Shoulders` 900/800).
- **Composition & surface:** Square flat corners, `20px` slanted nav ends, polygonal technical gear/lattice SVG art; avoid political symbols.
- **Interaction & accessibility:** Halve tilt to `-7deg` on individual mobile blocks so horizontal overflow never occurs; keep cream/red type large and bold for contrast.
- **Upstream recipe:** [`design-styles/SKILL.md#constructivism`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 4. Memphis
- **Visual identity:** Playful 1980s Italian postmodern geometry mixing arch, zigzag, and stepped card tops with black-and-cream terrazzo/squiggle SVG patterns.
- **Use cases:** Consumer brands, creative agencies, playful SaaS, event microsites.
- **Color & typography:** Cream pattern ground, bold black outlines, bubblegum pink, butter yellow, mint teal, coral accents; expressive display (`Dela Gothic One`) + rounded geometric (`Outfit`).
- **Composition & surface:** Patterned side panel, `5px` borders, `14px`/`7px` hard offset shadows, mixed round and square controls.
- **Interaction & accessibility:** Keep copy inside solid cream/white containers over patterned grounds so text legibility never degrades.
- **Upstream recipe:** [`design-styles/SKILL.md#memphis`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 5. Neo-brutalism
- **Visual identity:** High-contrast bold yellow/primary surfaces, `6–7px` black outlines, zero-blur hard shadows (`16px 16px 0 #000`), and one oversized outlined SVG object.
- **Use cases:** Gen-Z commerce, indie developer tools, direct-to-consumer product drops.
- **Color & typography:** Bright yellow ground, hot pink bands, electric blue selection, lime primary CTA, black ink; heavy display (`Archivo Black`) + `Work Sans` 700.
- **Composition & surface:** Contiguous boxed nav cells split by `7px` rules, option grids with `6px` gaps, pink diagonal slash for unavailable options.
- **Interaction & accessibility:** Press translates button into its hard shadow; halve thick borders and shadows on `390px` screens.
- **Upstream recipe:** [`design-styles/SKILL.md#neo-brutalism`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

---

## 2. Quiet, Luxury & Material Craft

### 6. Luxury typography
- **Visual identity:** Monumental thick-and-thin serif word (`560–760px` wide) joined by a `4px` hairline over atmospheric twilight ridges, paired with calm bottom tables.
- **Use cases:** Boutique hospitality, fashion, fine dining, fragrance, architecture.
- **Color & typography:** Deep obsidian ground, warm cream ink (`#fbeedb`), muted umber glow, tiny warm amber highlights; `Bodoni Moda` 500 + italic labels.
- **Composition & surface:** Square flat corners, full-width cream CTA with thin arrow, `1.5px` ruled tables that invert cleanly on selection.
- **Interaction & accessibility:** Stack monumental word cleanly in two lines on mobile; avoid shrinking into cliché centered gold serif capitals.
- **Upstream recipe:** [`design-styles/SKILL.md#luxury-typography`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 7. Wabi-sabi
- **Visual identity:** Tactile plaster wall and clay-tile controls celebrating one honest visible mend (gold kintsugi seam, stitch, or wooden key) on a close-cropped product.
- **Use cases:** Artisan goods, ceramics, specialty coffee/tea, mindful wellness, sustainable brands.
- **Color & typography:** Warm plaster taupe, pale clay tiles, espresso ink, rust rims, muted gold mend; literary serif (`Shippori Mincho` 800) + calm gothic (`Zen Kaku Gothic New`).
- **Composition & surface:** `feTurbulence`/`feDiffuseLighting` clay relief, uneven tile rims, soft natural shadows; plaster grain fades out completely behind body text.
- **Interaction & accessibility:** Calm unhurried settling transitions; ensure text tiles remain crisp and untextured behind prose.
- **Upstream recipe:** [`design-styles/SKILL.md#wabi-sabi`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 8. Ethereal
- **Visual identity:** Ultra-lightweight thin headline paired with a glowing translucent object ringed by a pale rainbow halo floating above soft pastel fog.
- **Use cases:** Fragrance, ambient audio, wellness apps, digital art exhibitions.
- **Color & typography:** Soft lilac-rose sky, misty white fog, deep plum text (`#43205f`/`#4a2468`), lavender-pink-peach pastel glows; ultra-thin `Jost` 100–200 display + 400 body.
- **Composition & surface:** Feather-soft radial choices vanishing by 71%, luminous glowing pill CTAs; never place dark plum controls on bright white fog alone—keep choices on tinted sky.
- **Interaction & accessibility:** Maintain dark plum ink contrast (`>=4.5:1`) over pastel gradients; avoid turning into dark-mode purple tech glassmorphism.
- **Upstream recipe:** [`design-styles/SKILL.md#ethereal`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 9. Conceptual sketch
- **Visual identity:** Industrial designer's drafting sheet with double-stroked SVG containers (`9px` corner overshoots), dimension callouts, arrows, and one highlighted orange component.
- **Use cases:** Hardware products, CAD/engineering software, architectural design tools, technical explainers.
- **Color & typography:** Warm drafting paper (`#f6f5f1`), charcoal ink lines, safety orange CTA/callout (`#ff6a13`), limited blue/green/yellow swatch dots; `Caveat Brush` + `Architects Daughter`.
- **Composition & surface:** Accurate technical product drawing with clipped hatching and `feTurbulence` pencil texture running off the right edge; hand-drawn marker fill on buttons.
- **Interaction & accessibility:** Ensure handwritten fonts stay `>= 16–18px` for clean legibility and pair drawn ticks/rings with real semantic checkboxes/radios.
- **Upstream recipe:** [`design-styles/SKILL.md#conceptual-sketch`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

---

## 3. Tactile, Analog & Ornate Heritage

### 10. Scrapbook
- **Visual identity:** Kraft-paper board layered with torn-fiber paper scraps (`feDisplacementMap` + white backing fiber), masking tape, stamps, and tilted keepsake photos.
- **Use cases:** Personal publications, event invites, craft goods, indie journals, nostalgia products.
- **Color & typography:** Kraft brown, cream paper scraps, deep navy ink, forest green primary strip, crimson stamp accent; `Caveat Brush` + `Special Elite` + `Caveat`.
- **Composition & surface:** Irregular `border-radius` hand-cut inputs, `-1.5deg` to `4deg` organic scrap tilts with soft layered `drop-shadow`.
- **Interaction & accessibility:** Keep torn-edge buttons >=44px tall and avoid placing interactive body text over busy stamp graphics.
- **Upstream recipe:** [`design-styles/SKILL.md#scrapbook`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 11. Grunge
- **Visual identity:** High-contrast photocopied halftone/threshold art, scanner-slipped sliced headlines (`clip-path` horizontal shifts), torn paper strips, and misaligned red overprints.
- **Use cases:** Independent music labels, streetwear, underground zines, skate/culture releases.
- **Color & typography:** Charcoal ink, aged off-white paper, crimson spot color; uppercase `Anton` display + `Special Elite` body + `Permanent Marker` annotations.
- **Composition & surface:** Roughened `feTurbulence` red buttons, taped corners, hand-drawn `4px` checkboxes with red X marks.
- **Interaction & accessibility:** Keep horizontal scanner-slice offsets small enough that headlines remain immediately legible; never sacrifice form label clarity.
- **Upstream recipe:** [`design-styles/SKILL.md#grunge`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 12. Bohemian
- **Visual identity:** Sunlit clay-walled room where the interface hangs as a woven textile tapestry on a wooden rod, complete with stepped diamond patterns and knotted SVG fringe.
- **Use cases:** Artisanal homewares, textiles, botanical studios, boutique eco-hospitality.
- **Color & typography:** Warm linen panel, terracotta bands/stitches, ochre selection, olive botanical accents, deep espresso ink; `Rakkas` display + `Averia Serif Libre` 700.
- **Composition & surface:** `9px` zigzag serrated button ends, `3px` dashed terracotta dividers, arched photo thumbnails, warm directional room shadow.
- **Interaction & accessibility:** Maintain strong espresso-on-linen or cream-on-terracotta contrast; keep woven patterns clear of text paragraphs.
- **Upstream recipe:** [`design-styles/SKILL.md#bohemian`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 13. Victorian
- **Visual identity:** Rich gilded print broadsheet with oxblood frame, arched `textPath` stacked-shadow headline, engraved contour illustration, and scooped plaque corners.
- **Use cases:** Craft spirits, apothecary/botanical brands, heritage retailers, theater/events.
- **Color & typography:** Deep oxblood frame, aged parchment gradient, antique gold rules, forest-green CTA, dark sepia ink; `Abril Fatface`, `Diplomata SC`, `IM Fell English` (>=20px), `Pinyon Script`.
- **Composition & surface:** Double-bordered SVG plaques with `14–30px` scooped corners and mirrored corner scrolls; engraved line art with zero smooth gradients.
- **Interaction & accessibility:** Keep `IM Fell English` >=20px for crisp vintage serif readability; split arched headline cleanly onto two short lines on mobile.
- **Upstream recipe:** [`design-styles/SKILL.md#victorian`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 14. Maximalism
- **Visual identity:** Rich clashing surface prints (trellis, stripes, leopard spots, scalloped edges) unified by repeated ink-and-gold borders and solid cream readable plaques.
- **Use cases:** Bold lifestyle retail, festivals, expressive cultural brands, editorial spotlights.
- **Color & typography:** Deep plum panel, espresso ink, solid cream labels, metallic gold trim, bubblegum selection, crimson stripes; `Elsie Swash Caps` 900 + `Outfit` 600.
- **Composition & surface:** Sticker-style layered stroke headline, ornate gold shell frame around primary task, `30–40px` pill controls on patterned rows.
- **Interaction & accessibility:** *Always* sit readable text and controls inside solid cream/plum framed plaques so background prints never destroy contrast.
- **Upstream recipe:** [`design-styles/SKILL.md#maximalism`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 15. Surrealism
- **Visual identity:** Perspective room painted in sky and clouds where physical room objects serve as the interface controls and one ordinary object replaces a headline letter.
- **Use cases:** Experiential launches, interactive storytelling, avant-garde portfolios.
- **Color & typography:** Cerulean sky, soft cloud gray, warm wood plank floor, deep navy ink, unexpected chartreuse green mat CTA, metallic brass plaques; `Playwrite DK Loopet` + `Karla` 600.
- **Composition & surface:** Believable single vanishing-point lighting and shadow with one deliberate reality-bending rule (e.g., an object tilted 7deg floating above its shadow).
- **Interaction & accessibility:** Ensure interactive room objects expose real semantic `<button>` / `<a>` roles, accessible labels, and clear focus rings.
- **Upstream recipe:** [`design-styles/SKILL.md#surrealism`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 16. Psychedelic
- **Visual identity:** Sinous warped headline lettering filling the lower viewport between two SVG sine curves, paired with melting striped vector art and wobbly blob buttons.
- **Use cases:** Music festivals, craft beverages, experimental creative campaigns.
- **Color & typography:** Deep royal purple ground, electric canary yellow lettering/CTA, tangerine orange, hot magenta bands, crisp white details; `Spicy Rice` + `Darker Grotesque` 800.
- **Composition & surface:** Zero drop shadows; every edge curves via wavy triple dividers and `13px` round-capped sine sliders using flat high-contrast fills (not tie-dye gradients).
- **Interaction & accessibility:** Keep body copy in large `Darker Grotesque` on flat unwarped purple/solid blocks so readability remains effortless.
- **Upstream recipe:** [`design-styles/SKILL.md#psychedelic`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

---

## 4. Retro-Digital, Futuristic & Tech Worlds

### 17. Cybercore
- **Visual identity:** Bright, icy metallic-lilac environment featuring liquid iridescent chrome frames (`clip-path` chamfered corners) around clean grid-lined working controls.
- **Use cases:** Audio DSP plugins, AI creative utilities, next-gen fintech/consumer tech.
- **Color & typography:** Icy lilac ground (`#f1f2ff`), deep indigo ink (`#120a78`), electric cobalt actions (`#2b2bff`), cyan/pink chrome glints; `Michroma` display + `Chakra Petch` 600/700.
- **Composition & surface:** Nested iridescent outer frame + `14px` inset data panel with `34px` faint grids and `43px` cut opposite corners; avoid dark neon clichés.
- **Interaction & accessibility:** High-contrast indigo text on bright `#f1f2ff`/`#f3f5ff` keeps forms crisp and legible.
- **Upstream recipe:** [`design-styles/SKILL.md#cybercore`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 18. Y2K
- **Visual identity:** Opaque candy-plastic 2000s consumer hardware aesthetic with glossy pill buttons showing a crisp white specular top shine (`42%`) and silver chrome orbit headline.
- **Use cases:** Pop consumer apps, social/music toys, nostalgic brand campaigns.
- **Color & typography:** Electric sky blue, hot candy pink CTA, lime accent, tangerine icons, deep navy ink, aqua screen fill; skewed `Audiowide` + `M PLUS Rounded 1c` 800.
- **Composition & surface:** `34px` plastic panels with inset borders, silver nav pill, four-point vector sparkles and glossy bubbles on opaque plastic (never murky glass).
- **Interaction & accessibility:** Use dark `#06296b` or crisp `#ffffff` with `#d3006f` contrast shadows carefully so button labels pass AA contrast.
- **Upstream recipe:** [`design-styles/SKILL.md#y2k`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 19. Pixel art
- **Visual identity:** Everything—including stepped `box-shadow` notched borders, `crispEdges` SVG sprites, and 8px-multiple typography—locked strictly to one coherent pixel grid.
- **Use cases:** Indie games, retro developer tools, interactive sandboxes, hardware toys.
- **Color & typography:** Warm cream sky (`#fff3d6`), dark cocoa outlines (`#2b1012`), cobalt buttons, terracotta headline shadow, sunny yellow/meadow green sprites; `Press Start 2P` at multiples of `8px` + crisp `16px` (`1.8` leading) body.
- **Composition & surface:** Stepped bevel buttons (`inset 0 10px` / `-10px`), dithered sun and pixel ground strip; switch to `6px` pixel grid steps on phones.
- **Interaction & accessibility:** Keep body copy short and >=16px (`Press Start 2P` is wide; reserve for headers/short UI labels or pair with clean mono for long reading).
- **Upstream recipe:** [`design-styles/SKILL.md#pixel-art`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 20. Synthwave
- **Visual identity:** Dark indigo night landscape featuring chrome horizon-cut typography overlapping a segmented setting sun and glowing perspective grid floor.
- **Use cases:** Audio synthesizers, retro gaming, night-life/music events, creative demos.
- **Color & typography:** Deep midnight plum (`#16042f`), neon magenta grid/glow, electric cyan secondary text, sunset yellow/coral gradient; `Exo 2` italic 900 + `Mr Dafoe` + `Oxanium` 600.
- **Composition & surface:** Double-ringed neon-tube panels (`18px` radius), subtle horizontal scanlines, yellow-to-pink sunset CTA with dark plum ink.
- **Interaction & accessibility:** Keep actionable UI copy in bright `#7df6ff` or `#ffffff` over dark `#1b0438` panels; honor `prefers-reduced-motion` on grid motion.
- **Upstream recipe:** [`design-styles/SKILL.md#synthwave`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 21. Acid graphics
- **Visual identity:** High-voltage flat acid-green (`#8dff00`) pinched star-cornered panel over chaotic black wireframe spheres, mesh waves, and variable-height stretched type.
- **Use cases:** Electronic music, experimental creative tools, avant-garde streetwear.
- **Color & typography:** Dominant flat `#8dff00`, stark black `#000000`, crisp hard-stop metallic chrome; stretched variable `Anybody` (900 @ 150% width / 750 @ 125% width).
- **Composition & surface:** Inward-curving SVG panels with thick `20px` chrome + `60px` black frames, 10-point spiky radial dials; avoid fuzzy neon glow.
- **Interaction & accessibility:** Black text on flat `#8dff00` achieves exceptional contrast; keep critical controls well inside pinched corner bounds.
- **Upstream recipe:** [`design-styles/SKILL.md#acid-graphics`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).

### 22. Cyberpunk
- **Visual identity:** High-speed dystopian street HUD anchored by a yellow (`#fcee0a`) glitch-sliced slanted headline, cyan/magenta `26px` chamfered panels, and rain-streaked city scene.
- **Use cases:** Gaming hardware, mobility/delivery tech, developer platforms with bold sci-fi positioning.
- **Color & typography:** Obsidian `#07060d` base, `#fcee0a` electric yellow lead, `#19f0ff` cyan borders, `#ff1fa8` magenta dividers, `#ffffff` body; `Chakra Petch` 700 italic/500 + `Dela Gothic One`.
- **Composition & surface:** Slanted parallelogram nav tabs, chamfered panels with negative `outline-offset` focus rings tucked cleanly inside cut corners.
- **Interaction & accessibility:** Yellow leads visually while white text on `#07060df5` panels provides sharp legibility; suppress continuous glitch bursts under reduced motion.
- **Upstream recipe:** [`design-styles/SKILL.md#cyberpunk`](https://github.com/BIN0806/ui-frontend/blob/4a974f5a2681d21ea1580c0d595fc7b53e4aa76a/11-ai-agent-skills-workflows/skills/design-styles/SKILL.md).
