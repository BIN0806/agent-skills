(() => {
  const AESTHETICS = [
    { id: "bauhaus", name: "Bauhaus", cat: "geometric", nav: "Studio · Works", tag: "Geometric", h: "Form builds function.", p: "Primary blocks anchored by thick black dividers and geometric shape buttons.", cta: "Explore", placeholder: "Search archive…" },
    { id: "swiss-design", name: "Swiss design", cat: "geometric", nav: "01 Index · Grid", tag: "Swiss", h: "1957 Precision Grid", p: "Monumental black ink typography locked to strict columns and a single Swiss red CTA.", cta: "Submit", placeholder: "Query index…" },
    { id: "constructivism", name: "Constructivism", cat: "geometric", nav: "Factory / Spec", tag: "-13° Tilt", h: "BUILD THE FRAME", p: "Three-color red, black, and cream geometry angled cleanly for industrial launches.", cta: "Launch", placeholder: "Unit code…" },
    { id: "memphis", name: "Memphis", cat: "geometric", nav: "Shapes · Drops", tag: "Pattern", h: "Playful Geometry", p: "Cream terrazzo pattern ground paired with bold outlines and pastel shapes.", cta: "Mix", placeholder: "Pick motif…" },
    { id: "neo-brutalism", name: "Neo-brutalism", cat: "geometric", nav: "Catalog · Cart", tag: "Hard Shadow", h: "BOLD BY DEFAULT", p: "Zero-blur black offset shadows, 6px borders, and high-voltage flat fills.", cta: "Order", placeholder: "Enter email…" },
    { id: "luxury-typography", name: "Luxury typography", cat: "quiet", nav: "Collection · Book", tag: "Bodoni 500", h: "ATELIER", p: "Monumental editorial serif contrast over obsidian ground and quiet tabular schedules.", cta: "Reserve", placeholder: "Guest name…" },
    { id: "wabi-sabi", name: "Wabi-sabi", cat: "quiet", nav: "Kiln · Notes", tag: "Kintsugi", h: "Mended in Gold", p: "Warm plaster surfaces, natural clay tiles, and one visible honest seam.", cta: "Inspect", placeholder: "Glaze batch…" },
    { id: "ethereal", name: "Ethereal", cat: "quiet", nav: "Scent · Mist", tag: "Pastel Fog", h: "Weightless light.", p: "Ultra-light display type, pastel halo gradients, and crisp deep-plum readability.", cta: "Breathe", placeholder: "Select note…" },
    { id: "conceptual-sketch", name: "Conceptual sketch", cat: "quiet", nav: "Draft · Sheet 4", tag: "CAD Ink", h: "Measured Blueprint", p: "Technical drafting paper, double-stroked frames, and one safety-orange callout.", cta: "Measure", placeholder: "Tolerance mm…" },
    { id: "scrapbook", name: "Scrapbook", cat: "tactile", nav: "Journal · Keepsakes", tag: "Torn Fiber", h: "Collected Notes", p: "Kraft paper backdrop with torn-fiber cards, masking tape, and tilted stamps.", cta: "Pin note", placeholder: "Date / place…" },
    { id: "grunge", name: "Grunge", cat: "tactile", nav: "Zine · Tracks", tag: "Photocopy", h: "SCANNER SLIP", p: "Distressed photocopy edges, sliced display type, and high-contrast crimson actions.", cta: "Listen", placeholder: "Issue #…" },
    { id: "bohemian", name: "Bohemian", cat: "tactile", nav: "Loom · Market", tag: "Woven", h: "Sunlit Tapestry", p: "Warm linen, saturated terracotta stitches, and arched handcrafted frames.", cta: "Browse", placeholder: "Natural dye…" },
    { id: "victorian", name: "Victorian", cat: "tactile", nav: "Apothecary · Ledger", tag: "Gilded", h: "Heritage Craft", p: "Deep oxblood framing, parchment plaques, antique gold rules, and engraved line art.", cta: "Acquire", placeholder: "Tincture…" },
    { id: "maximalism", name: "Maximalism", cat: "tactile", nav: "Festival · Shop", tag: "Gilt Trim", h: "Layered Prints", p: "Clashing plum, stripes, and patterns anchored cleanly by solid cream gold-trimmed labels.", cta: "Claim", placeholder: "VIP code…" },
    { id: "surrealism", name: "Surrealism", cat: "tactile", nav: "Room · Horizon", tag: "Vanishing Pt", h: "Sky Inside Doors", p: "Believable daylight perspective with one surreal rule bent around realistic brass labels.", cta: "Enter", placeholder: "Key word…" },
    { id: "psychedelic", name: "Psychedelic", cat: "tactile", nav: "Tour · Poster", tag: "Sine Type", h: "Liquid Horizon", p: "Flat royal purple and electric canary curves with zero drop shadows or tie-dye mush.", cta: "Tickets", placeholder: "City name…" },
    { id: "cybercore", name: "Cybercore", cat: "retro", nav: "DSP · Patchbay", tag: "Icy Chrome", h: "Liquid Iridescence", p: "Bright lilac metallic panels, chamfered cuts, and crisp cobalt controls.", cta: "Synthesize", placeholder: "Preset name…" },
    { id: "y2k", name: "Y2K", cat: "retro", nav: "Player · Skins", tag: "Gloss 2001", h: "Candy Plastic", p: "Opaque saturated sky/pink plastics with crisp white top specular highlights.", cta: "Play", placeholder: "Track ID…" },
    { id: "pixel-art", name: "Pixel art", cat: "retro", nav: "Quest · Map", tag: "8px Grid", h: "PIXEL WORLD", p: "Stepped borders, crispEdges sprite blocks, and integer grid typography.", cta: "Start", placeholder: "Hero name…" },
    { id: "synthwave", name: "Synthwave", cat: "retro", nav: "Tracks · Grid", tag: "Outrun", h: "NEON HORIZON", p: "Segmented sunset glow, perspective grid floor, and high-contrast cyan instruments.", cta: "Drive", placeholder: "Frequency…" },
    { id: "acid-graphics", name: "Acid graphics", cat: "retro", nav: "Rave · Output", tag: "#8DFF00", h: "HIGH VOLTAGE", p: "Flat dominant acid green panels over stark black wireframe chaos without glow blur.", cta: "Trigger", placeholder: "BPM sync…" },
    { id: "cyberpunk", name: "Cyberpunk", cat: "retro", nav: "Sector · HUD", tag: "#FCEE0A", h: "NIGHT TERMINAL", p: "Electric yellow focal CTA, cyan/magenta chamfered frames, and sliced glitch type.", cta: "Execute", placeholder: "Node IP…" }
  ];

  const TEXTURES = [
    { id: "01-felt", num: "01", name: "Felt texture", cat: "tactile", pairs: ["wabi-sabi", "bohemian", "scrapbook"], cls: "tex-01-felt", desc: "Matte compressed wool micro-fibers; keep grain <= 8% behind text." },
    { id: "02-fluted", num: "02", name: "Fluted glass", cat: "optical", pairs: ["cybercore", "luxury-typography", "swiss-design"], cls: "tex-02-fluted", desc: "Cylindrical vertical prism refraction; keep small prose in frosted panels." },
    { id: "03-thermal", num: "03", name: "Thermal gradients", cat: "optical", pairs: ["synthwave", "acid-graphics", "cybercore"], cls: "tex-03-thermal", desc: "Infrared blue-to-amber-crimson plumes; pair with quiet neutral chrome." },
    { id: "04-ripples", num: "04", name: "Water ripples", cat: "optical", pairs: ["ethereal", "surrealism"], cls: "tex-04-ripples", desc: "Concentric fluid wave rings; settle cleanly under reduced motion." },
    { id: "05-graphite", num: "05", name: "Speckled graphite", cat: "tactile", pairs: ["conceptual-sketch", "swiss-design", "grunge"], cls: "tex-05-graphite", desc: "Fine slate carbon mineral dust for dark engineering surfaces." },
    { id: "06-landscape", num: "06", name: "Single-hue landscapes", cat: "optical", pairs: ["luxury-typography", "wabi-sabi", "ethereal"], cls: "tex-06-landscape", desc: "Layered monochromatic vector horizon silhouettes leaving calm sky." },
    { id: "07-blueprint", num: "07", name: "Blueprint grids", cat: "grid", pairs: ["conceptual-sketch", "swiss-design", "constructivism"], cls: "tex-07-blueprint", desc: "16px/64px architectural drafting lines; mask cleanly behind text." },
    { id: "08-halftone", num: "08", name: "Halftone", cat: "grid", pairs: ["grunge", "swiss-design", "memphis", "victorian"], cls: "tex-08-halftone", desc: "Print dot screen encoding brightness via circle diameter." },
    { id: "09-grainy", num: "09", name: "Grainy gradients", cat: "optical", pairs: ["ethereal", "luxury-typography", "bohemian"], cls: "tex-09-grainy", desc: "Subject-grounded diffused gradients softened with film noise." },
    { id: "10-grass", num: "10", name: "Grass texture", cat: "tactile", pairs: ["bohemian", "wabi-sabi", "scrapbook"], cls: "tex-10-grass", desc: "Directional organic botanical fibers; keep prose in opaque cards." },
    { id: "11-dithered", num: "11", name: "Dithered images", cat: "digital", pairs: ["pixel-art", "grunge", "swiss-design"], canvas: "dither", desc: "4x4 Bayer ordered dither quantized to crisp 2-tone palette." },
    { id: "12-paper", num: "12", name: "Paper texture", cat: "tactile", pairs: ["swiss-design", "scrapbook", "victorian", "wabi-sabi"], cls: "tex-12-paper", desc: "Warm cotton-rag archival paper tone; ideal for editorial reading." },
    { id: "13-contours", num: "13", name: "Contour lines", cat: "grid", pairs: ["conceptual-sketch", "swiss-design", "wabi-sabi"], svg: "contours", desc: "Topographic vector isolines with restrained hairline opacity." },
    { id: "14-clouds", num: "14", name: "Cloud sky", cat: "optical", pairs: ["surrealism", "ethereal"], cls: "tex-14-clouds", desc: "Diffused volumetric daylight clouds leaving calm sky negative space." },
    { id: "15-mosaic", num: "15", name: "Pixel mosaics", cat: "digital", pairs: ["pixel-art", "y2k", "memphis"], canvas: "mosaic", desc: "Integer-locked quantized color tiles rendered with crisp edges." },
    { id: "16-lens", num: "16", name: "Lens distortion", cat: "optical", pairs: ["cyberpunk", "acid-graphics", "synthwave"], cls: "tex-16-lens", desc: "Subtle optical edge vignette and chromatic fringing away from text." },
    { id: "17-stippled", num: "17", name: "Stippled gradients", cat: "grid", pairs: ["conceptual-sketch", "victorian", "swiss-design"], canvas: "stipple", desc: "Stochastic dot density shading fading smoothly across ink paper." },
    { id: "18-sqdots", num: "18", name: "Square-dot grids", cat: "grid", pairs: ["swiss-design", "cybercore"], cls: "tex-18-sqdots", desc: "Precision Cartesian 2px square markers on a 16px lattice." },
    { id: "19-blurred", num: "19", name: "Blurred photos", cat: "optical", pairs: ["ethereal", "luxury-typography"], cls: "tex-19-blurred", desc: "Soft diffused color photography scaled 1.12x inside scrim bounds." },
    { id: "20-iridescent", num: "20", name: "Iridescent shapes", cat: "optical", pairs: ["cybercore", "y2k", "ethereal"], cls: "tex-20-iridescent", desc: "Bright thin-film prismatic chrome gradients on icy neutral canvas." },
    { id: "21-impressionist", num: "21", name: "Impressionist paintings", cat: "tactile", pairs: ["bohemian", "surrealism"], canvas: "impressionist", desc: "Directional sunlit broken-color brushwork on canvas." },
    { id: "22-ascii", num: "22", name: "ASCII and pixels", cat: "digital", pairs: ["cyberpunk", "pixel-art", "swiss-design"], canvas: "ascii", desc: "Monospace glyph matrix animated <= 10fps via offscreen atlas & paused off-screen." }
  ];

  const PRESETS = [
    { label: "Swiss + Paper Texture", aesthetic: "swiss-design", texture: "12-paper" },
    { label: "Conceptual Sketch + Blueprint", aesthetic: "conceptual-sketch", texture: "07-blueprint" },
    { label: "Grunge + Halftone", aesthetic: "grunge", texture: "08-halftone" },
    { label: "Wabi-sabi + Felt Texture", aesthetic: "wabi-sabi", texture: "01-felt" },
    { label: "Cybercore + Iridescent", aesthetic: "cybercore", texture: "20-iridescent" },
    { label: "Pixel Art + Bayer Dither", aesthetic: "pixel-art", texture: "11-dithered" }
  ];

  const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  // Theme studio toggle
  const themeBtn = document.getElementById("theme-toggle");
  themeBtn.addEventListener("click", () => {
    const isDark = document.documentElement.getAttribute("data-studio-theme") === "dark";
    if (isDark) {
      document.documentElement.removeAttribute("data-studio-theme");
      themeBtn.setAttribute("aria-pressed", "false");
      themeBtn.textContent = "Switch to dark studio";
    } else {
      document.documentElement.setAttribute("data-studio-theme", "dark");
      themeBtn.setAttribute("aria-pressed", "true");
      themeBtn.textContent = "Switch to light studio";
    }
  });

  // Accessible tabs with roving arrow-key navigation
  const tabs = Array.from(document.querySelectorAll('[role="tab"]'));
  const panels = Array.from(document.querySelectorAll('[role="tabpanel"]'));

  function activateTab(targetTab, moveFocus = false) {
    tabs.forEach((tab) => {
      const selected = tab === targetTab;
      tab.setAttribute("aria-selected", String(selected));
      tab.tabIndex = selected ? 0 : -1;
    });
    panels.forEach((panel) => {
      const isHidden = panel.id !== targetTab.dataset.panel;
      panel.hidden = isHidden;
      if (!isHidden) hydrateCanvases(panel);
    });
    targetTab.scrollIntoView({ block: "nearest", inline: "nearest" });
    if (moveFocus) targetTab.focus();
  }

  tabs.forEach((tab, idx) => {
    tab.addEventListener("click", () => activateTab(tab));
    tab.addEventListener("keydown", (e) => {
      let nextIdx = null;
      if (e.key === "ArrowRight") nextIdx = (idx + 1) % tabs.length;
      if (e.key === "ArrowLeft") nextIdx = (idx - 1 + tabs.length) % tabs.length;
      if (e.key === "Home") nextIdx = 0;
      if (e.key === "End") nextIdx = tabs.length - 1;
      if (nextIdx !== null) {
        e.preventDefault();
        activateTab(tabs[nextIdx], true);
      }
    });
  });

  // Build consistent 8-part mini UI HTML
  function buildSpecimenHTML(a, textureObj = null) {
    const texMarkup = textureObj ? buildTextureLayerHTML(textureObj, true) : "";
    const stageClass = textureObj ? `mini-stage style-${a.id} has-texture` : `mini-stage style-${a.id}`;
    return `
      <div class="${stageClass}">
        ${texMarkup}
        <nav class="mini-nav" aria-label="Sample navigation for ${a.name}">
          <span>${a.nav}</span>
          <span class="mini-accent-tag">${a.tag}</span>
        </nav>
        <div class="mini-card">
          <h3>${a.h}</h3>
          <p>${a.p}</p>
          <div class="mini-controls">
            <input class="mini-input" type="text" aria-label="Sample input for ${a.name}" placeholder="${a.placeholder}" />
            <button class="mini-btn" type="button">${a.cta}</button>
          </div>
        </div>
      </div>
    `;
  }

  function buildTextureLayerHTML(tex, asBackgroundLayer = false) {
    const cls = asBackgroundLayer ? "tex-layer" : "texture-canvas";
    if (tex.svg === "contours") {
      return `
        <svg class="${cls} tex-13-contours" viewBox="0 0 320 200" preserveAspectRatio="none" aria-hidden="true">
          <g fill="none" stroke="#364639" stroke-width="1.2" opacity="0.28">
            <path d="M-10,160 C60,120 120,170 190,115 C245,72 285,95 335,60" />
            <path d="M-10,130 C70,90 125,140 195,88 C250,48 290,70 335,34" />
            <path d="M-10,100 C72,62 125,108 200,58 C255,22 295,42 335,8" />
            <path d="M25,195 C95,155 145,192 225,140 C270,110 300,128 335,96" />
            <ellipse cx="220" cy="110" rx="54" ry="28" />
            <ellipse cx="220" cy="110" rx="30" ry="15" />
          </g>
        </svg>`;
    }
    if (tex.id === "06-landscape") {
      return `
        <svg class="${cls} tex-06-landscape" viewBox="0 0 320 200" preserveAspectRatio="none" aria-hidden="true">
          <path d="M0,120 Q80,92 160,115 T320,105 L320,200 L0,200 Z" fill="#5b7d99" />
          <path d="M0,145 Q95,118 190,140 T320,132 L320,200 L0,200 Z" fill="#3a5975" />
          <path d="M0,168 Q120,148 220,166 T320,158 L320,200 L0,200 Z" fill="#1e364c" />
        </svg>`;
    }
    if (tex.canvas) {
      return `<canvas class="${cls}" data-canvas-kind="${tex.canvas}" aria-hidden="true"></canvas>`;
    }
    return `<div class="${cls} ${tex.cls || ""}" aria-hidden="true"></div>`;
  }

  // Deterministic lightweight Canvas texture painters
  const activeAsciiCleanups = new WeakMap();

  function paintCanvas(canvas) {
    const kind = canvas.dataset.canvasKind;
    const host = canvas.parentElement || canvas;
    const rect = host.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const w = Math.max(160, Math.round((rect.width || 320) * dpr));
    const h = Math.max(120, Math.round((rect.height || 196) * dpr));
    if (canvas.width !== w || canvas.height !== h) {
      canvas.width = w;
      canvas.height = h;
    }
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    if (kind === "dither") {
      const bayer = [
        [0, 8, 2, 10],
        [12, 4, 14, 6],
        [3, 11, 1, 9],
        [15, 7, 13, 5]
      ];
      const cell = Math.max(2, Math.round(2 * dpr));
      ctx.fillStyle = "#f4efe2";
      ctx.fillRect(0, 0, w, h);
      ctx.fillStyle = "#1c1c20";
      for (let y = 0; y < h; y += cell) {
        for (let x = 0; x < w; x += cell) {
          const lum = 0.14 + 0.56 * (x / w) + 0.16 * Math.sin((y / h) * Math.PI);
          const threshold = (bayer[(y / cell) & 3][(x / cell) & 3] + 0.5) / 16;
          if (lum < threshold) ctx.fillRect(x, y, cell, cell);
        }
      }
    } else if (kind === "mosaic") {
      const palette = ["#ffd400", "#2546f0", "#3fa34d", "#ff4f6a", "#fff3d6", "#2b1012"];
      const step = Math.round(16 * dpr);
      for (let y = 0; y < h; y += step) {
        for (let x = 0; x < w; x += step) {
          const idx = ((x / step) * 7 + (y / step) * 13) % palette.length;
          ctx.fillStyle = palette[idx];
          ctx.fillRect(x, y, step - 1, step - 1);
        }
      }
    } else if (kind === "stipple") {
      ctx.fillStyle = "#f7f3e9";
      ctx.fillRect(0, 0, w, h);
      ctx.fillStyle = "#1e1b18";
      let seed = 42;
      const rand = () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296);
      const count = 1800;
      for (let i = 0; i < count; i++) {
        const x = rand() * w;
        const y = rand() * h;
        const prob = 1 - x / w;
        if (rand() < prob) {
          ctx.beginPath();
          ctx.arc(x, y, 1.2 * dpr, 0, Math.PI * 2);
          ctx.fill();
        }
      }
    } else if (kind === "impressionist") {
      ctx.fillStyle = "#dfe7ea";
      ctx.fillRect(0, 0, w, h);
      const colors = ["#5c7e9e", "#8eb4cb", "#e6c37b", "#6f8d58", "#c86d51", "#f4eed8"];
      let seed = 91;
      const rand = () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296);
      for (let i = 0; i < 240; i++) {
        const x = rand() * w;
        const y = rand() * h;
        ctx.save();
        ctx.translate(x, y);
        ctx.rotate((rand() - 0.5) * 0.6);
        ctx.fillStyle = colors[Math.floor(rand() * colors.length)];
        ctx.globalAlpha = 0.72;
        ctx.beginPath();
        ctx.ellipse(0, 0, 14 * dpr, 5 * dpr, 0, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
      }
      ctx.globalAlpha = 1;
    } else if (kind === "ascii") {
      if (activeAsciiCleanups.has(canvas)) {
        activeAsciiCleanups.get(canvas)();
      }
      const chars = " .:-=+*#%@";
      const cell = Math.round(10 * dpr);
      const cols = Math.floor(w / cell);
      const rows = Math.floor(h / cell);
      const atlas = document.createElement("canvas");
      atlas.width = cell * chars.length;
      atlas.height = cell;
      const actx = atlas.getContext("2d");
      actx.font = `600 ${cell}px ui-monospace, monospace`;
      actx.textAlign = "center";
      actx.textBaseline = "middle";
      actx.fillStyle = "#8dff00";
      [...chars].forEach((ch, idx) => actx.fillText(ch, idx * cell + cell / 2, cell / 2));

      let step = 0;
      let visible = true;
      let rafId = 0;
      let last = 0;

      const draw = (t) => {
        ctx.fillStyle = "#0b0d10";
        ctx.fillRect(0, 0, w, h);
        for (let r = 0; r < rows; r++) {
          for (let c = 0; c < cols; c++) {
            const wave = (Math.sin(c * 0.35 + t * 0.25) + Math.cos(r * 0.45 - t * 0.15) + 2) / 4;
            const idx = Math.min(chars.length - 1, Math.floor(wave * chars.length));
            ctx.drawImage(atlas, idx * cell, 0, cell, cell, c * cell, r * cell, cell, cell);
          }
        }
      };

      draw(0);
      if (prefersReducedMotion.matches) return;

      const obs = new IntersectionObserver(([entry]) => {
        visible = entry.isIntersecting;
      });
      obs.observe(canvas);

      const tick = (now) => {
        rafId = requestAnimationFrame(tick);
        if (!visible || now - last < 120) return;
        last = now;
        draw(step++);
      };
      rafId = requestAnimationFrame(tick);
      activeAsciiCleanups.set(canvas, () => {
        cancelAnimationFrame(rafId);
        obs.disconnect();
      });
    }
  }

  function hydrateCanvases(scope = document) {
    scope.querySelectorAll("canvas[data-canvas-kind]").forEach((canvas) => paintCanvas(canvas));
  }

  // Render Catalog A grid
  const aestheticsGrid = document.getElementById("aesthetics-grid");
  function renderAesthetics(filter = "all") {
    const items = filter === "all" ? AESTHETICS : AESTHETICS.filter((a) => a.cat === filter);
    aestheticsGrid.innerHTML = items
      .map(
        (a) => `
      <article class="specimen-card">
        ${buildSpecimenHTML(a)}
        <div class="specimen-meta">
          <div class="meta-top">
            <h2>${a.name}</h2>
            <span class="cat-badge">${a.cat}</span>
          </div>
          <p class="meta-note">${a.p}</p>
          <div class="meta-actions">
            <a class="meta-link" href="../aesthetics/aesthetic-catalog.md">Spec &amp; tokens</a>
            <button type="button" class="compose-btn" data-pick-aesthetic="${a.id}">Pair with texture</button>
          </div>
        </div>
      </article>`
      )
      .join("");
  }

  // Render Catalog B grid
  const texturesGrid = document.getElementById("textures-grid");
  function renderTextures(filter = "all") {
    const items = filter === "all" ? TEXTURES : TEXTURES.filter((t) => t.cat === filter);
    texturesGrid.innerHTML = items
      .map(
        (t) => `
      <article class="texture-card" id="texture-${t.num}">
        <div class="texture-stage">
          ${buildTextureLayerHTML(t, false)}
          <span class="texture-chip">${t.num} · ${t.name}</span>
        </div>
        <div class="texture-meta">
          <div class="meta-top">
            <h2>${t.num}. ${t.name}</h2>
            <span class="cat-badge">${t.cat}</span>
          </div>
          <p class="meta-note">${t.desc}</p>
          <div class="meta-actions">
            <a class="meta-link" href="../backgrounds-and-textures/selection-guide.md">Guide &amp; CSS</a>
            <button type="button" class="compose-btn" data-pick-texture="${t.id}">Test in composer</button>
          </div>
        </div>
      </article>`
      )
      .join("");
    hydrateCanvases(texturesGrid);
  }

  // Filters
  document.querySelectorAll("[data-filter]").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("[data-filter]").forEach((b) => {
        b.classList.toggle("is-active", b === btn);
        b.setAttribute("aria-pressed", String(b === btn));
      });
      renderAesthetics(btn.dataset.filter);
    });
  });

  document.querySelectorAll("[data-tex-filter]").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("[data-tex-filter]").forEach((b) => {
        b.classList.toggle("is-active", b === btn);
        b.setAttribute("aria-pressed", String(b === btn));
      });
      renderTextures(btn.dataset.texFilter);
    });
  });

  // Composer setup
  const selAesthetic = document.getElementById("select-aesthetic");
  const selTexture = document.getElementById("select-texture");
  const composerStage = document.getElementById("composer-stage");
  const pairingGuidance = document.getElementById("pairing-guidance");
  const presetButtons = document.getElementById("preset-buttons");

  AESTHETICS.forEach((a) => {
    const opt = document.createElement("option");
    opt.value = a.id;
    opt.textContent = a.name;
    selAesthetic.appendChild(opt);
  });

  TEXTURES.forEach((t) => {
    const opt = document.createElement("option");
    opt.value = t.id;
    opt.textContent = `${t.num}. ${t.name}`;
    selTexture.appendChild(opt);
  });

  presetButtons.innerHTML = PRESETS.map(
    (p) => `<button type="button" class="filter-pill" data-preset-a="${p.aesthetic}" data-preset-t="${p.texture}">${p.label}</button>`
  ).join("");

  function updateComposer() {
    const a = AESTHETICS.find((x) => x.id === selAesthetic.value) || AESTHETICS[0];
    const t = TEXTURES.find((x) => x.id === selTexture.value) || TEXTURES[0];
    composerStage.innerHTML = buildSpecimenHTML(a, t);
    hydrateCanvases(composerStage);

    const compatible = t.pairs.includes(a.id);
    pairingGuidance.innerHTML = compatible
      ? `<strong>Compatible pairing:</strong> <em>${a.name}</em> works naturally with <em>${t.name}</em>. Keep card panels opaque (` +
        `>= 4.5:1 contrast) and let the surface texture frame the outer hero rather than crossing body prose.`
      : `<strong>Contrast advisory:</strong> <em>${t.name}</em> is typically paired with <em>${t.pairs.join(", ")}</em>. If combining with <em>${a.name}</em>, keep the card container opaque so text and buttons retain full clarity.`;
  }

  selAesthetic.addEventListener("change", updateComposer);
  selTexture.addEventListener("change", updateComposer);

  presetButtons.addEventListener("click", (e) => {
    const btn = e.target.closest("[data-preset-a]");
    if (!btn) return;
    selAesthetic.value = btn.dataset.presetA;
    selTexture.value = btn.dataset.presetT;
    updateComposer();
  });

  document.addEventListener("click", (e) => {
    const aBtn = e.target.closest("[data-pick-aesthetic]");
    if (aBtn) {
      selAesthetic.value = aBtn.dataset.pickAesthetic;
      const match = TEXTURES.find((t) => t.pairs.includes(aBtn.dataset.pickAesthetic));
      if (match) selTexture.value = match.id;
      activateTab(document.getElementById("tab-combinations"), true);
      updateComposer();
    }
    const tBtn = e.target.closest("[data-pick-texture]");
    if (tBtn) {
      const tex = TEXTURES.find((t) => t.id === tBtn.dataset.pickTexture);
      selTexture.value = tBtn.dataset.pickTexture;
      if (tex && tex.pairs[0]) selAesthetic.value = tex.pairs[0];
      activateTab(document.getElementById("tab-combinations"), true);
      updateComposer();
    }
  });

  // Initial render
  renderAesthetics("all");
  renderTextures("all");
  selAesthetic.value = "swiss-design";
  selTexture.value = "12-paper";
  updateComposer();

  let resizeTimer = 0;
  window.addEventListener("resize", () => {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(() => {
      panels.forEach((p) => {
        if (!p.hidden) hydrateCanvases(p);
      });
    }, 120);
  });
})();
