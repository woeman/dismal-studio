/* The Dismal Studio comic reader.
   Plain JavaScript, no framework. Every word is laid over the art from each comic's comic.json,
   so it stays sharp, can be corrected in seconds and is read out by screen readers. */
(() => {
  "use strict";

  const STUDIO = "The Dismal Studio";
  const main = document.getElementById("main");
  const body = document.body;

  /* ---------- Small helpers ---------- */
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
  const clamp = (n, a, b) => Math.max(a, Math.min(b, n));
  const reduceMotion = () => window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  const store = {
    get(key, fallback) { try { const v = localStorage.getItem("dismal:" + key); return v == null ? fallback : JSON.parse(v); } catch { return fallback; } },
    set(key, value) { try { localStorage.setItem("dismal:" + key, JSON.stringify(value)); } catch { /* private mode: fine */ } },
  };

  /* ---------- House themes: the look of the shelf, frames and page stone, chosen in Settings ---------- */
  const THEMES = [
    { id: "obsidian", name: "Obsidian", display: "Cinzel", ui: "EB Garamond",
      colours: { bg: "#08080a", bg2: "#17171b", ink: "#ece3d0", muted: "#9b907d", accent: "#c9a25e" } },
    { id: "kintsugi", name: "Kintsugi", display: "Cormorant Garamond", ui: "Cardo",
      colours: { bg: "#111010", bg2: "#22201d", ink: "#ede4d2", muted: "#a59a86", accent: "#d4a64a" } },
    { id: "nero-marble", name: "Nero Marble", display: "Playfair Display SC", ui: "EB Garamond",
      colours: { bg: "#0b0b0c", bg2: "#1c1c1e", ink: "#f2f0ec", muted: "#a3a3a6", accent: "#d9dcdf" } },
  ];
  const settings = Object.assign({ textSize: 1, fade: true, motion: true, theme: THEMES[0].id, mode: "scroll" }, store.get("settings", {}));
  const house = () => THEMES.find((t) => t.id === settings.theme) || THEMES[0];
  function applyHouse() {
    const h = house();
    body.dataset.house = h.id;
    const r = document.documentElement.style;
    r.setProperty("--f-display", `'${h.display}', 'EB Garamond', Georgia, serif`);
    r.setProperty("--f-ui", `'${h.ui}', Georgia, serif`);
  }
  function applySettings() {
    applyHouse();
    body.dataset.mode = settings.mode === "page" ? "page" : "scroll";
    document.documentElement.style.setProperty("--ts", settings.textSize);
    body.dataset.fade = settings.fade ? "on" : "off";
    body.dataset.motion = settings.motion && !reduceMotion() ? "on" : "off";
    store.set("settings", settings);
    Atmos.refresh();
  }

  const ICON = {
    back: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>',
    list: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M5 7h14M5 12h14M5 17h9"/></svg>',
    type: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 18L9 6l5 12M5.8 14h6.4M15 18l3-7.5 3 7.5M16 16h4"/></svg>',
    close: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>',
    home: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M4 20V6.5L12 4l8 2.5V20M9 20v-6h6v6"/></svg>',
  };

  /* ---------- Data ---------- */
  let shelf = null;
  const comics = {};
  async function loadShelf() {
    if (shelf) return shelf;
    const res = await fetch("comics/index.json", { cache: "no-cache" });
    if (!res.ok) throw new Error("Couldn't load the shelf");
    shelf = await res.json();
    return shelf;
  }
  async function loadComic(slug) {
    if (comics[slug]) return comics[slug];
    const res = await fetch(`comics/${encodeURIComponent(slug)}/comic.json`, { cache: "no-cache" });
    if (!res.ok) throw new Error("Couldn't load that comic");
    const c = await res.json();
    c.slug = c.slug || slug;
    comics[slug] = c;
    return c;
  }

  /* ---------- Theme: each story brings its own colours and type ---------- */
  const DEFAULT_THEME = { colours: { bg: "#0d0b09", bg2: "#1a1511", ink: "#ece3d0", muted: "#9b907d", accent: "#b8925a" }, fonts: {} };
  const CAP_ADJ = { "Cormorant Garamond": 1.13, "IM Fell English": 1.04, "Cardo": .96, "Old Standard TT": .95 };
  const SPEECH_ADJ = { "Marcellus": .97, "Alegreya": .98, "Old Standard TT": .95 };
  function fontStack(name, fallback) { return name ? `'${name}', ${fallback}` : null; }
  let storyTheme = null;
  function applyTheme(theme) {
    storyTheme = theme || null;
    const t = theme || { colours: house().colours, fonts: {} };
    const c = t.colours || {};
    const r = document.documentElement.style;
    const set = (k, v) => v ? r.setProperty(k, v) : r.removeProperty(k);
    set("--bg", c.bg); set("--bg2", c.bg2); set("--ink", c.ink); set("--muted", c.muted); set("--accent", c.accent);
    set("--panel-bg", c.panelBg); set("--caption-bg", c.captionBg); set("--caption-ink", c.captionInk); set("--caption-edge", c.captionEdge);
    set("--bubble-bg", c.bubbleBg); set("--bubble-ink", c.bubbleInk); set("--bubble-edge", c.bubbleEdge);
    const f = t.fonts || {};
    set("--f-title", fontStack(f.title, "Georgia, serif"));
    set("--f-caption", fontStack(f.caption, "Georgia, serif"));
    set("--f-speech", fontStack(f.speech, "Georgia, serif"));
    set("--f-inscription", fontStack(f.inscription, "Georgia, serif"));
    set("--f-sfx", fontStack(f.sfx, "Georgia, serif"));
    set("--cap-adj", CAP_ADJ[f.caption] || null);
    set("--speech-adj", SPEECH_ADJ[f.speech] || null);
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.content = c.bg || "#0d0b09";
    body.dataset.atmos = (t.atmosphere) || "none";
    Atmos.set(t.atmosphere, c);
  }
  function coverVars(theme) {
    const c = (theme && theme.colours) || DEFAULT_THEME.colours;
    const f = (theme && theme.fonts) || {};
    return `--c-bg:${c.bg};--c-bg2:${c.bg2};--c-ink:${c.ink};--c-accent:${c.accent};--c-f-title:${fontStack(f.title, "Georgia, serif") || "Georgia, serif"}`;
  }

  /* ---------- Covers, drawn in code until real cover art arrives ---------- */
  function motifSVG(motif, c) {
    const a = c.accent, ink = c.ink;
    const svg = (inner) => `<svg class="motif" viewBox="0 0 200 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${inner}</svg>`;
    const rnd = (seed) => () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    switch (motif) {
      case "gate": {
        const r = rnd(7);
        const sparks = Array.from({ length: 34 }, () => { const x = 52 + r() * 96, y = 70 + r() * 190, s = r(); return `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(s * 1.1 + .25).toFixed(2)}" fill="#ffc48a" opacity="${(s * .7 + .15).toFixed(2)}"/>`; }).join("");
        return svg(`<defs>
          <radialGradient id="gt-fire" cx="50%" cy="88%" r="62%"><stop offset="0" stop-color="#ffd7a0"/><stop offset=".12" stop-color="#ff8a3a"/><stop offset=".38" stop-color="#b8320c" stop-opacity=".85"/><stop offset=".75" stop-color="#3a0c05" stop-opacity=".6"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
          <linearGradient id="gt-stone" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="${ink}" stop-opacity=".08"/><stop offset=".5" stop-color="${ink}" stop-opacity=".55"/><stop offset="1" stop-color="${ink}" stop-opacity=".08"/></linearGradient>
          <linearGradient id="gt-shade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".75"/><stop offset=".5" stop-color="#000" stop-opacity="0"/></linearGradient>
          <filter id="gt-blur"><feGaussianBlur stdDeviation="6"/></filter></defs>
          <rect width="200" height="300" fill="url(#gt-shade)"/>
          <path d="M56 300V136C56 96 76 66 100 50C124 66 144 96 144 136V300Z" fill="#050302"/>
          <path d="M56 300V136C56 96 76 66 100 50C124 66 144 96 144 136V300Z" fill="url(#gt-fire)"/>
          <ellipse cx="100" cy="262" rx="58" ry="40" fill="#ff7a2e" opacity=".35" filter="url(#gt-blur)"/>
          <g fill="none" stroke="url(#gt-stone)" stroke-width=".7">
            <path d="M40 300V130C40 82 66 46 100 28C134 46 160 82 160 130V300"/>
            <path d="M48 300V133C48 89 71 56 100 39C129 56 152 89 152 133V300"/>
            <path d="M56 300V136C56 96 76 66 100 50C124 66 144 96 144 136V300" stroke-width="1.1"/>
            ${[0, 1, 2, 3, 4, 5, 6].map((i) => { const t = (i + 1) / 8, ang = Math.PI * (1 - t); const cx = 100, cy = 136, rx = 52, ry = 96; const x1 = cx + Math.cos(ang) * 44, y1 = cy - Math.sin(ang) * 86, x2 = cx + Math.cos(ang) * 60, y2 = cy - Math.sin(ang) * 106; return `<path d="M${x1.toFixed(1)} ${y1.toFixed(1)}L${x2.toFixed(1)} ${y2.toFixed(1)}"/>`; }).join("")}
          </g>
          <g stroke="${ink}" stroke-opacity=".28" stroke-width=".6">${[0, 1, 2].map((i) => `<path d="M${68 + i * 2} ${104 + i * 5}H${132 - i * 2}" stroke-dasharray="${[5, 2, 9, 3, 4, 2][i] || 4} 2"/>`).join("")}</g>
          ${sparks}`);
      }
      case "moon": {
        const swell = Array.from({ length: 16 }, (_, i) => { const y = 196 + i * 6.5 + i * i * .25; return `<path d="M-10 ${y.toFixed(1)}q30 -${(2.6 - i * .1).toFixed(2)} 60 0t60 0t60 0t60 0" fill="none" stroke="#d7ece6" stroke-opacity="${(.22 - i * .012).toFixed(3)}" stroke-width=".55"/>`; }).join("");
        return svg(`<defs>
          <radialGradient id="mn-halo" cx="64%" cy="24%" r="46%"><stop offset="0" stop-color="#e6f3ef" stop-opacity=".42"/><stop offset=".35" stop-color="#9cc7c0" stop-opacity=".14"/><stop offset="1" stop-color="#9cc7c0" stop-opacity="0"/></radialGradient>
          <radialGradient id="mn-disc" cx="40%" cy="38%" r="70%"><stop offset="0" stop-color="#fbf8ee"/><stop offset=".7" stop-color="#dfe3d8"/><stop offset="1" stop-color="#b9c3bd"/></radialGradient>
          <mask id="mn-m"><rect width="200" height="300" fill="#fff"/><circle cx="140" cy="64" r="22" fill="#000"/></mask>
          <linearGradient id="mn-path" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8f2ee" stop-opacity=".5"/><stop offset="1" stop-color="#e8f2ee" stop-opacity="0"/></linearGradient>
          <linearGradient id="mn-bird" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f7f2"/><stop offset="1" stop-color="#9fb4b0"/></linearGradient><filter id="mn-soft"><feGaussianBlur stdDeviation="1.6"/></filter></defs>
          <rect width="200" height="300" fill="url(#mn-halo)"/>
          <circle cx="128" cy="72" r="25" fill="url(#mn-disc)" mask="url(#mn-m)"/>
          <circle cx="128" cy="72" r="25" fill="none" stroke="#e6f3ef" stroke-opacity=".12" stroke-width="10" mask="url(#mn-m)" filter="url(#mn-soft)"/>
          <path d="M104 196L118 196L150 300L74 300Z" fill="url(#mn-path)" opacity=".35"/>
          ${swell}
          <path d="M48 142C64 133 78 131 91 136C95 138 98 139 101 138.4C104 137.6 107 135.6 111 133C125 125 142 121 160 123C145 126 131 131 119 139C113 143 107 145.6 101 146.2C97 146.6 93 145 89 143C76 137.4 63 138 48 142Z" fill="url(#mn-bird)" opacity=".82"/>
          <path d="M84 196L90 160L91 160L92 196M76 182Q90 176 104 182L92 172Z" fill="#020607" opacity=".85"/>`);
      }
      case "ram": {
        const key = (y) => `<g fill="none" stroke="${a}" stroke-width=".8" stroke-opacity=".75">${Array.from({ length: 12 }, (_, i) => `<path d="M${i * 18 - 4} ${y + 10}V${y}h12v7h-7v-3h3"/>`).join("")}<path d="M-10 ${y - 4}H210M-10 ${y + 14}H210" stroke-width=".5"/></g>`;
        const rays = Array.from({ length: 48 }, (_, i) => { const t = (i / 48) * Math.PI * 2, r1 = 17, r2 = 28; return `<path d="M${(100 + Math.cos(t) * r1).toFixed(1)} ${(146 + Math.sin(t) * r1).toFixed(1)}L${(100 + Math.cos(t) * r2).toFixed(1)} ${(146 + Math.sin(t) * r2).toFixed(1)}"/>`; }).join("");
        return svg(`<defs>
          <radialGradient id="rm-glow" cx="50%" cy="49%" r="40%"><stop offset="0" stop-color="${a}" stop-opacity=".38"/><stop offset="1" stop-color="${a}" stop-opacity="0"/></radialGradient>
          <radialGradient id="rm-iris" cx="45%" cy="40%" r="60%"><stop offset="0" stop-color="#f0a060"/><stop offset=".6" stop-color="${a}"/><stop offset="1" stop-color="#5a2208"/></radialGradient>
          <clipPath id="rm-lid"><path d="M30 146Q100 92 170 146Q100 200 30 146Z"/></clipPath></defs>
          <rect width="200" height="300" fill="url(#rm-glow)"/>
          ${key(44)}
          <path d="M30 146Q100 92 170 146Q100 200 30 146Z" fill="#0b0604"/>
          <g clip-path="url(#rm-lid)">
            <circle cx="100" cy="146" r="30" fill="url(#rm-iris)"/>
            <g stroke="#1a0a03" stroke-opacity=".55" stroke-width=".6">${rays}</g>
            <circle cx="100" cy="146" r="12" fill="#070302"/>
            <circle cx="93" cy="139" r="3.2" fill="#fbe6cc" opacity=".9"/>
          </g>
          <g fill="none" stroke="${a}" stroke-opacity=".9" stroke-width=".9"><path d="M30 146Q100 92 170 146Q100 200 30 146Z"/><path d="M22 146Q100 80 178 146" stroke-opacity=".45" stroke-width=".6"/><path d="M26 152Q100 210 174 152" stroke-opacity=".3" stroke-width=".5"/></g>`);
      }
      case "tripod": {
        const r = rnd(11);
        const rain = Array.from({ length: 70 }, () => { const x = r() * 240 - 30, y = r() * 300, l = 10 + r() * 22; return `<path d="M${x.toFixed(1)} ${y.toFixed(1)}l${(l * .22).toFixed(1)} ${l.toFixed(1)}"/>`; }).join("");
        return svg(`<defs>
          <radialGradient id="tp-fire" cx="50%" cy="100%" r="75%"><stop offset="0" stop-color="#ff5a3c" stop-opacity=".8"/><stop offset=".35" stop-color="${a}" stop-opacity=".45"/><stop offset="1" stop-color="${a}" stop-opacity="0"/></radialGradient>
          <radialGradient id="tp-flash" cx="80%" cy="8%" r="60%"><stop offset="0" stop-color="#e9e4ff" stop-opacity=".35"/><stop offset="1" stop-color="#e9e4ff" stop-opacity="0"/></radialGradient>
          <filter id="tp-glow"><feGaussianBlur stdDeviation="1.4"/></filter></defs>
          <rect width="200" height="300" fill="url(#tp-flash)"/>
          <rect y="120" width="200" height="140" fill="url(#tp-fire)"/>
          <g stroke="#e8e6f2" stroke-opacity=".13" stroke-width=".5">${rain}</g>
          <g fill="none" stroke-linecap="round"><path d="M168 0L160 26L166 30L150 66L154 70L142 96M160 26L176 44M150 66L138 72" stroke="#c9bcff" stroke-width="2.4" stroke-opacity=".5" filter="url(#tp-glow)"/><path d="M168 0L160 26L166 30L150 66L154 70L142 96M160 26L176 44M150 66L138 72" stroke="#fbfaff" stroke-width=".7"/></g>
          <g fill="#030303">
            <path d="M80 106Q100 88 122 104Q126 108 122 112L80 114Q74 110 80 106Z"/>
            <path d="M84 113L52 252L54.5 252L88 114ZM100 114L101 252L103.5 252L104 114ZM116 112L152 248L154.5 248L120 112Z"/>
            <path d="M90 115Q84 140 72 154M110 115Q118 136 130 146" stroke="#030303" stroke-width="1" fill="none"/>
          </g>
          <path d="M80 106Q100 88 122 104" fill="none" stroke="#ff8a6a" stroke-opacity=".35" stroke-width=".7"/>
          <rect x="94" y="107" width="14" height="1.6" fill="#ff4a2a"/><rect x="90" y="106" width="22" height="3.5" fill="#ff4a2a" opacity=".3" filter="url(#tp-glow)"/>
          <path d="M0 252Q40 244 80 250T150 246T200 250V300H0Z" fill="#020202"/>`);
      }
      default: return svg(`<rect width="200" height="300" fill="${c.bg}"/>`);
    }
  }
  function coverHTML(c, big = false) {
    const t = c.theme || DEFAULT_THEME;
    const dir = c.dir || `comics/${esc(c.slug)}`;
    const small = c.coverSmall ? `${dir}/${esc(c.coverSmall)}` : "";
    const art = c.soon ? "" : c.cover
      ? `<img class="cover-art" src="${small || `${dir}/${esc(c.cover)}`}"${small ? ` srcset="${small} 600w, ${dir}/${esc(c.cover)} 1200w" sizes="${big ? "(min-width: 860px) 420px, 78vw" : "(min-width: 760px) 260px, 46vw"}"` : ""} alt="" decoding="async">`
      : motifSVG(t.motif, t.colours || DEFAULT_THEME.colours);
    return `<div class="cover${big ? " big" : ""}" data-motif="${esc(t.motif || "")}" style="${coverVars(t)}">
      ${art}
      ${c.soon ? '<span class="c-flag soon">Coming soon</span>' : ""}
      <div class="c-text"><p class="c-series">${esc(c.work || c.series)}</p><h3 class="c-title">${esc(c.title)}</h3><p class="c-author">${esc(c.author)}</p></div>
    </div>`;
  }

  /* ---------- Atmosphere either side of the column ---------- */
  const Atmos = (() => {
    const canvas = $(".atmos-canvas");
    const ctx = canvas.getContext("2d");
    let kind = null, colours = {}, parts = [], raf = 0, last = 0, flash = 0, nextFlash = 0;
    function size() { const d = Math.min(window.devicePixelRatio || 1, 2); canvas.width = innerWidth * d; canvas.height = innerHeight * d; ctx.setTransform(d, 0, 0, d, 0, 0); }
    function seed() {
      parts = [];
      if (kind === "embers") for (let i = 0; i < 46; i++) parts.push({ x: Math.random() * innerWidth, y: Math.random() * innerHeight, r: Math.random() * 1.8 + .5, v: Math.random() * 14 + 6, w: Math.random() * 6.28, a: Math.random() * .6 + .2 });
      if (kind === "rain") for (let i = 0; i < 120; i++) parts.push({ x: Math.random() * innerWidth, y: Math.random() * innerHeight, l: Math.random() * 16 + 8, v: Math.random() * 380 + 520, a: Math.random() * .16 + .05 });
    }
    function frame(t) {
      raf = requestAnimationFrame(frame);
      const dt = Math.min((t - last) / 1000, .05); last = t;
      ctx.clearRect(0, 0, innerWidth, innerHeight);
      if (kind === "embers") {
        for (const p of parts) {
          p.y -= p.v * dt; p.w += dt * .8; p.x += Math.sin(p.w) * .25;
          if (p.y < -10) { p.y = innerHeight + 10; p.x = Math.random() * innerWidth; }
          const flick = .6 + Math.sin(t / 300 + p.w * 3) * .4;
          ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.283);
          ctx.fillStyle = `rgba(255, ${120 + (p.r * 30) | 0}, 50, ${p.a * flick})`;
          ctx.shadowColor = "rgba(255,110,40,.9)"; ctx.shadowBlur = 8; ctx.fill();
        }
        ctx.shadowBlur = 0;
      } else if (kind === "rain") {
        ctx.lineWidth = 1;
        for (const p of parts) {
          p.y += p.v * dt; p.x += p.v * dt * .18;
          if (p.y > innerHeight + 20) { p.y = -20; p.x = Math.random() * (innerWidth + 200) - 200; }
          ctx.strokeStyle = `rgba(230,230,240,${p.a})`;
          ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(p.x + p.l * .18, p.y + p.l); ctx.stroke();
        }
        if (t > nextFlash) { flash = 1; nextFlash = t + 9000 + Math.random() * 14000; }
        if (flash > 0) { ctx.fillStyle = `rgba(235,235,255,${flash * .07})`; ctx.fillRect(0, 0, innerWidth, innerHeight); flash -= dt * 2.2; }
      }
    }
    function start() { stop(); if (!kind || !["embers", "rain"].includes(kind) || body.dataset.motion === "off") { ctx.clearRect(0, 0, canvas.width, canvas.height); return; } size(); seed(); last = performance.now(); nextFlash = last + 5000; raf = requestAnimationFrame(frame); }
    function stop() { cancelAnimationFrame(raf); raf = 0; }
    addEventListener("resize", () => { if (raf) { size(); seed(); } });
    document.addEventListener("visibilitychange", () => { document.hidden ? stop() : start(); });
    return { set(k, c) { if (k === kind) return; kind = k; colours = c || {}; start(); }, refresh: start };
  })();

  /* ---------- Shelf ---------- */
  // The shelf opens on every story at once, as a row of title pages. No story is picked for you:
  // a fresh visit starts on a different title each time, and coming back from a story returns you to it.
  const workKey = (w) => String(w || "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
  let lastWork = null; // kept only while the app is open, so a fresh visit has no favourite
  async function loadWorks() {
    const list = await loadShelf();
    const items = await Promise.all(list.comics.map((e) => loadComic(e.slug).catch(() => null)));
    const books = items.map((c, i) => c && Object.assign(c, { soon: list.comics[i].status === "soon" })).filter(Boolean);
    const labels = list.tabLabels || {};
    const works = [];
    for (const c of books) {
      const work = c.work || c.series || c.title;
      let g = works.find((x) => x.work === work);
      if (!g) works.push(g = { work, key: workKey(work), label: labels[work] || work, author: c.author, books: [] });
      g.books.push(c);
    }
    for (const g of works) {
      g.lead = g.books.find((c) => !c.soon && c.cover) || g.books.find((c) => !c.soon) || g.books[0];
      g.ready = g.books.filter((c) => !c.soon).length;
    }
    return { list, works };
  }
  function shelfHead() {
    return `<header class="shelf-head fade-up">
          <img class="studio-mark" src="assets/icons/mark.webp" alt="" width="81" height="120">
          <h1 class="studio"><span class="the">The</span>Dismal Studio</h1>
          <i class="house-divider" aria-hidden="true"></i>
          <p class="shelf-sub">Comics adapted from great stories that belong to everyone.</p>
        </header>`;
  }
  function shelfFoot() {
    return `<footer class="shelf-foot">
          <nav><a class="btn" href="#/about">About these comics</a><button class="btn" type="button" data-open="settings">Settings</button></nav>
          <p>${esc(STUDIO)} · Stories from the public domain · Artwork made with AI</p>
        </footer>`;
  }
  function workArt(g, sizes) {
    const c = g.lead, dir = `comics/${esc(c.slug)}`;
    if (c.soon || !c.cover) return motifSVG((c.theme || {}).motif, (c.theme && c.theme.colours) || DEFAULT_THEME.colours);
    const small = c.coverSmall ? `${dir}/${esc(c.coverSmall)}` : "";
    return `<img class="cover-art" src="${small || `${dir}/${esc(c.cover)}`}"${small ? ` srcset="${small} 600w, ${dir}/${esc(c.cover)} 1200w" sizes="${sizes}"` : ""} alt="" decoding="async">`;
  }
  const partsLabel = (g) => `${g.ready} ${g.ready === 1 ? "part" : "parts"}${g.ready < g.books.length ? ` · ${g.books.length - g.ready} to come` : ""}`;

  async function viewShelf() {
    applyTheme(null);
    body.dataset.view = "shelf";
    document.title = STUDIO;
    const { list, works } = await loadWorks();
    const n = works.length;
    const back = works.findIndex((g) => g.key === lastWork);
    const start = back >= 0 ? back : Math.floor(Math.random() * n);
    main.innerHTML = `
      <div class="wrap">
        ${shelfHead()}
        <section aria-labelledby="shelf-label" class="fade-up" style="animation-delay:.12s">
          <div class="rule shelf-label" id="shelf-label"><span>${esc(list.shelfTitle || "The shelf")}</span></div>
          <div class="tshelf" role="region" aria-roledescription="carousel" aria-label="Stories">
            <button type="button" class="ts-arrow prev" aria-label="Previous story">${ICON.back}</button>
            <ul class="ts-track" tabindex="0" aria-label="Stories, ${n} on the shelf">
              ${works.map((g, i) => `<li class="ts-slide" aria-roledescription="slide" aria-label="${i + 1} of ${n}: ${esc(g.label)}">
                <a class="ts-card cover" href="#/w/${esc(g.key)}" data-motif="${esc((g.lead.theme || {}).motif || "")}" style="${coverVars(g.lead.theme)}">
                  ${workArt(g, "(min-width: 900px) 220px, 74vw")}
                  <div class="ts-text"><p class="ts-count">${esc(partsLabel(g))}</p><h2 class="ts-title">${esc(g.label)}</h2><p class="ts-author">${esc(g.author)}</p></div>
                </a>
              </li>`).join("")}
            </ul>
            <button type="button" class="ts-arrow next" aria-label="Next story">${ICON.back}</button>
          </div>
          <div class="ts-dots" role="group" aria-label="Choose a story">
            ${works.map((g, i) => `<button type="button" class="ts-dot" data-i="${i}" aria-label="${esc(g.label)}" style="${coverVars(g.lead.theme)}">${workArt(g, "60px")}<span>${esc(g.label.replace(/^The /, ""))}</span></button>`).join("")}
          </div>
        </section>
        ${shelfFoot()}
      </div>`;
    bindCommon();
    const track = $(".ts-track", main);
    const slides = $$(".ts-slide", main);
    const dots = $$(".ts-dot", main);
    const prev = $(".ts-arrow.prev", main), next = $(".ts-arrow.next", main);
    let cur = start;
    const centreOf = (el) => el.offsetLeft + el.offsetWidth / 2 - track.clientWidth / 2;
    // On a wide screen every title fits side by side: nothing to scroll, no title singled out.
    const allShown = () => track.scrollWidth <= track.clientWidth + 2;
    function mark(i) {
      cur = i;
      const whole = allShown();
      main.querySelector(".tshelf").classList.toggle("whole", whole);
      prev.hidden = next.hidden = whole;
      slides.forEach((s, k) => s.classList.toggle("on", whole || k === i));
      dots.forEach((d, k) => whole ? d.removeAttribute("aria-current") : d.setAttribute("aria-current", String(k === i)));
    }
    function go(i, smooth = true) {
      i = (i + n) % n;
      track.scrollTo({ left: centreOf(slides[i]), behavior: smooth && body.dataset.motion === "on" ? "smooth" : "auto" });
      mark(i);
    }
    let tick = 0;
    track.addEventListener("scroll", () => {
      cancelAnimationFrame(tick);
      tick = requestAnimationFrame(() => {
        let best = 0, bestD = Infinity;
        slides.forEach((s, k) => { const d = Math.abs(centreOf(s) - track.scrollLeft); if (d < bestD) { bestD = d; best = k; } });
        if (best !== cur) mark(best);
      });
    }, { passive: true });
    prev.addEventListener("click", () => go(cur - 1));
    next.addEventListener("click", () => go(cur + 1));
    // Thumbnails: tap one to bring it forward, tap the one in front (or any, when all fit) to open it.
    dots.forEach((d, i) => d.addEventListener("click", () => {
      if (allShown() || i === cur) location.hash = `#/w/${works[i].key}`;
      else go(i);
    }));
    track.addEventListener("keydown", (e) => {
      const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!step || allShown()) return;
      e.preventDefault(); go(cur + step);
    });
    onShelfResize = () => { if (track.isConnected) go(cur, false); };
    go(start, false);
  }
  let onShelfResize = null;
  addEventListener("resize", () => { if (onShelfResize && body.dataset.view === "shelf") onShelfResize(); });

  /* ---------- One story's parts ---------- */
  async function viewWork(key) {
    applyTheme(null);
    body.dataset.view = "shelf";
    const { works } = await loadWorks();
    const i = works.findIndex((g) => g.key === key);
    if (i < 0) { location.replace("#/"); return; }
    const g = works[i], n = works.length;
    const before = works[(i - 1 + n) % n], after = works[(i + 1) % n];
    lastWork = g.key;
    document.title = `${g.label} · ${STUDIO}`;
    main.innerHTML = `
      <a class="icon-btn back-link" href="#/" aria-label="Back to every title">${ICON.back}</a>
      <div class="wrap work-page">
        <header class="work-head fade-up">
          <a class="ts-arrow work-prev" href="#/w/${esc(before.key)}" aria-label="Previous story: ${esc(before.label)}">${ICON.back}</a>
          <div class="work-name">
            <p class="work-count">${esc(partsLabel(g))} · ${i + 1} of ${n}</p>
            <h1 class="work-title">${esc(g.label)}</h1>
            <p class="work-author">${esc(g.author)}</p>
          </div>
          <a class="ts-arrow work-next" href="#/w/${esc(after.key)}" aria-label="Next story: ${esc(after.label)}">${ICON.back}</a>
        </header>
        ${(() => {
          // One obvious next step: carry on where you stopped, or start the first part you haven't finished.
          const ready = g.books.filter((c) => !c.soon);
          const going = ready.find((c) => { const pl = savedPlace(c.slug); return pl && !pl.finished; });
          const first = going || ready.find((c) => !(savedPlace(c.slug) || {}).finished) || ready[0];
          if (!first) return "";
          const label = going ? `Continue ${first.title}` : `Start with ${first.title}`;
          return `<p class="work-go fade-up" style="animation-delay:.05s"><a class="btn primary" href="#/c/${esc(first.slug)}/read">${esc(label)}</a></p>`;
        })()}
        <p class="work-hint"><a href="#/">Every title</a><span aria-hidden="true"> · </span><span class="work-swipe">Swipe for the next story</span></p>
        <ul class="shelf fade-up" style="animation-delay:.08s">
          ${g.books.map((c) => c.soon
            ? `<li><div class="book soon" aria-label="${esc(c.title)}, coming soon">${coverHTML(c)}<h2 class="book-title">${esc(c.title)}</h2><p class="book-by">${esc(c.work || c.author)} · Coming soon</p></div></li>`
            : `<li><a class="book" href="#/c/${esc(c.slug)}">${coverHTML(c)}<h2 class="book-title">${esc(c.title)}</h2><p class="book-by">${esc((c.theme && c.theme.tagline) || c.author)} · ${c.panels.length} panels</p></a></li>`).join("")}
        </ul>
        ${shelfFoot()}
      </div>`;
    bindCommon();
    // A sideways swipe anywhere on the page moves to the next or previous story.
    let sx = 0, sy = 0, st = 0;
    const page = $(".work-page", main);
    page.addEventListener("touchstart", (e) => { const t = e.touches[0]; sx = t.clientX; sy = t.clientY; st = Date.now(); }, { passive: true });
    page.addEventListener("touchend", (e) => {
      const t = e.changedTouches[0], dx = t.clientX - sx, dy = t.clientY - sy;
      if (Date.now() - st < 700 && Math.abs(dx) > 70 && Math.abs(dx) > Math.abs(dy) * 2) location.hash = `#/w/${(dx < 0 ? after : before).key}`;
    }, { passive: true });
    addEventListener("keydown", function arrows(e) {
      if (body.dataset.view !== "shelf" || !page.isConnected) { removeEventListener("keydown", arrows); return; }
      if (e.target.closest && e.target.closest("input, textarea, [role=dialog]")) return;
      const step = { ArrowRight: after, ArrowLeft: before }[e.key];
      if (step) location.hash = `#/w/${step.key}`;
    });
  }

  /* ---------- Title page ---------- */
  function savedPlace(slug) { return store.get("place:" + slug, null); }
  function panelNumber(c, id) { const i = c.panels.findIndex((p) => p.id === id); return i < 0 ? null : i + 1; }
  async function viewTitle(slug) {
    const c = await loadComic(slug);
    applyTheme(c.theme);
    body.dataset.view = "title";
    document.title = `${c.title} · ${STUDIO}`;
    const place = savedPlace(slug);
    const n = place && panelNumber(c, place.panel);
    const done = place && place.finished;
    const minutes = Math.max(2, Math.round(c.panels.reduce((s, p) => s + p.words.reduce((t, w) => t + w.text.split(/\s+/).length, 0), 0) / 200 + c.panels.length * .12));
    main.innerHTML = `
      <a class="icon-btn back-link" href="#/w/${esc(workKey(c.work || c.series || c.title))}" aria-label="Back to the shelf">${ICON.back}</a>
      <div class="wrap title-page">
        <div class="title-grid">
          <div class="fade-up">${coverHTML(c, true)}</div>
          <div class="fade-up" style="animation-delay:.1s">
            <p class="t-series">${esc(c.series)}</p>
            <h1 class="t-title">${esc(c.title)}</h1>
            <p class="t-author">${esc(c.author)}</p>
            <p class="t-source">${esc(c.source)}</p>
            ${c.blurb ? `<p class="t-blurb">${esc(c.blurb)}</p>` : ""}
            <p class="t-meta">${c.sampler ? "A sampler scene · " : ""}${c.panels.length} panels · about ${minutes} minutes</p>
            <div class="t-actions">
              ${n && !done && n > 1 ? `<a class="btn primary" href="#/c/${esc(slug)}/read?p=${esc(place.panel)}">Continue from panel ${n}</a><a class="btn" href="#/c/${esc(slug)}/read?p=start">Start again</a>`
                : `<a class="btn primary" href="#/c/${esc(slug)}/read">${done ? "Read again" : "Begin reading"}</a>`}
              <button class="btn" type="button" data-open="contents">Contents</button>
            </div>
          </div>
        </div>
      </div>
      ${contentsHTML(c, place && place.panel)}`;
    bindCommon(c);
  }

  /* ---------- Contents drawer ---------- */
  function firstWords(p) {
    const w = p.words.find((x) => x.type !== "sfx");
    if (!w) return `<em>${esc(p.see.split(/[.;]/)[0])}</em>`;
    const t = w.text.replace(/ \/ /g, " ");
    return esc(t.length > 64 ? t.slice(0, 62).replace(/\s+\S*$/, "") + "…" : t);
  }
  function contentsHTML(c, here) {
    const parts = c.parts && c.parts.length ? c.parts : [{ title: c.title, start: c.panels[0].id }];
    let html = "";
    parts.forEach((part, pi) => {
      const startI = c.panels.findIndex((p) => p.id === part.start);
      const endI = pi + 1 < parts.length ? c.panels.findIndex((p) => p.id === parts[pi + 1].start) : c.panels.length;
      html += `<div class="toc-part">${esc(part.title)}</div><div class="toc">` +
        c.panels.slice(startI, endI).map((p, i) => `<a href="#/c/${esc(c.slug)}/read?p=${esc(p.id)}" data-panel="${esc(p.id)}" class="${p.id === here ? "here" : ""}"><span class="n">${startI + i + 1}</span><span class="s">${firstWords(p)}</span></a>`).join("") + `</div>`;
    });
    return `<div class="scrim" data-close></div>
      <aside class="drawer" id="contents" aria-label="Contents" aria-hidden="true">
        <header><h2>Contents</h2><button class="icon-btn" type="button" data-close aria-label="Close contents">${ICON.close}</button></header>
        <div class="body">${html}</div>
      </aside>`;
  }

  /* ---------- Settings sheet ---------- */
  function settingsHTML() {
    const sizes = [[1, "Standard"], [1.18, "Large"], [1.36, "Larger"]];
    return `<div class="scrim" data-close></div>
      <section class="sheet" id="settings" role="dialog" aria-modal="true" aria-labelledby="settings-h" aria-hidden="true">
        <div class="grab"></div>
        <h2 id="settings-h">Settings</h2>
        <div class="setting">
          <span class="label" id="th-l">Theme</span>
          <div class="themes" role="group" aria-labelledby="th-l">${THEMES.map((t) => `<button type="button" class="theme-pick" data-theme="${t.id}" aria-pressed="${t.id === house().id}" style="background-image:url('assets/themes/${t.id}/shelf-wide.webp');--pick-font:'${t.display}', serif"><span>${esc(t.name)}</span></button>`).join("")}</div>
        </div>
        <div class="setting">
          <span class="label" id="md-l">Reading</span>
          <div class="seg two" role="group" aria-labelledby="md-l">${[["scroll", "Scroll down"], ["page", "Page by page"]].map(([v, l]) => `<button type="button" data-mode="${v}" aria-pressed="${(settings.mode || "scroll") === v}">${l}</button>`).join("")}</div>
          <span class="hint">Page by page shows one panel at a time. Tap or click the right side for the next and the left side to go back, swipe (on a phone, a trackpad, or by dragging with the mouse), or use the arrow keys.</span>
        </div>
        <div class="setting">
          <span class="label" id="ts-l">Text size</span>
          <div class="seg" role="group" aria-labelledby="ts-l">${sizes.map(([v, l], i) => `<button type="button" class="a${i + 1}" data-ts="${v}" aria-pressed="${Math.abs(settings.textSize - v) < .01}">${l}</button>`).join("")}</div>
          <div class="preview words"><div class="caption">The words in every caption and bubble change size.</div><div class="bubble">Like this!</div></div>
        </div>
        <div class="setting"><div class="switch-row"><span class="label" id="fade-l" style="margin:0">Words fade in as each panel arrives</span><button type="button" class="switch" role="switch" data-toggle="fade" aria-labelledby="fade-l" aria-checked="${settings.fade}"></button></div></div>
        <div class="setting"><div class="switch-row"><span class="label" id="mo-l" style="margin:0">Moving pictures</span><button type="button" class="switch" role="switch" data-toggle="motion" aria-labelledby="mo-l" aria-checked="${settings.motion}"></button></div>
          <span class="hint">Embers, fog and rain either side of the page, and fire, water and sound words that move in the panels. Your device's reduce-motion setting always switches these off.</span></div>
      </section>`;
  }

  /* ---------- Opening and closing overlays ---------- */
  let lastFocus = null;
  function openPanel(id) {
    let el = document.getElementById(id);
    if (!el && id === "settings") { main.insertAdjacentHTML("beforeend", settingsHTML()); el = document.getElementById("settings"); bindSettings(el); }
    if (!el) return;
    lastFocus = document.activeElement;
    const scrim = el.previousElementSibling;
    el.classList.add("open"); el.setAttribute("aria-hidden", "false");
    if (scrim && scrim.classList.contains("scrim")) scrim.classList.add("open");
    const f = el.querySelector("a.here, button, a"); if (f) f.focus({ preventScroll: true });
  }
  function closePanels() {
    $$(".drawer.open, .sheet.open").forEach((el) => { el.classList.remove("open"); el.setAttribute("aria-hidden", "true"); });
    $$(".scrim.open").forEach((s) => s.classList.remove("open"));
    if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true });
  }
  function bindSettings(el) {
    el.addEventListener("click", (e) => {
      const ts = e.target.closest("[data-ts]");
      if (ts) { settings.textSize = parseFloat(ts.dataset.ts); $$("[data-ts]", el).forEach((b) => b.setAttribute("aria-pressed", b === ts)); applySettings(); Reader.relayout(); }
      const md = e.target.closest("[data-mode]");
      if (md) { settings.mode = md.dataset.mode; $$("[data-mode]", el).forEach((b) => b.setAttribute("aria-pressed", b === md)); applySettings(); Reader.setMode(); }
      const th = e.target.closest("[data-theme]");
      if (th) { settings.theme = th.dataset.theme; $$("[data-theme]", el).forEach((b) => b.setAttribute("aria-pressed", b === th)); applySettings(); if (!storyTheme) applyTheme(null); }
      const tg = e.target.closest("[data-toggle]");
      if (tg) { const k = tg.dataset.toggle; settings[k] = !settings[k]; tg.setAttribute("aria-checked", settings[k]); applySettings(); if (k === "fade") $$(".panel").forEach((p) => p.classList.add("seen")); }
    });
  }
  function bindCommon() {
    main.addEventListener("click", onMainClick);
  }
  function onMainClick(e) {
    const o = e.target.closest("[data-open]");
    if (o) { e.preventDefault(); openPanel(o.dataset.open); return; }
    if (e.target.closest("[data-close]")) { closePanels(); return; }
    const link = e.target.closest(".drawer a[data-panel]");
    if (link && body.dataset.view === "read") { e.preventDefault(); closePanels(); Reader.goTo(link.dataset.panel, true); history.replaceState(null, "", link.getAttribute("href")); }
  }
  addEventListener("keydown", (e) => { if (e.key === "Escape") closePanels(); });

  /* ---------- Living panels: fire, water, smoke and things that move ----------
     A panel's "fx" list in comic.json names parts of its picture and how they move.
     The artwork files are never changed: each effect is a masked copy of the panel's own picture,
     or a part of it lifted out onto a canvas over a patch of the background colour.
     Everything stops with "Moving pictures" off or the device's reduce-motion setting,
     and pauses while the panel is off screen. Points are percentages of the picture. */
  const FX = (() => {
    const LIFT = ["rock", "sway", "shake", "gesture", "ghost", "vision", "emerge", "smoke", "lines", "storm", "drift", "waver", "bob", "flash"];
    const CLONE = ["water", "whirl", "fire", "churn", "tilt"];
    const num = (v, d) => (v == null || isNaN(+v) ? d : +v);
    const ptsOf = (L) => {
      if (L.poly) return L.poly;
      if (L.box) { const [x, y, w, h] = L.box; return [[x, y], [x + w, y], [x + w, y + h], [x, y + h]]; }
      if (L.at && L.r) {
        const [cx, cy] = L.at, out = [];
        for (let k = 0; k < 28; k++) { const a = k / 28 * Math.PI * 2; out.push([+(cx + Math.cos(a) * L.r).toFixed(2), +(cy + Math.sin(a) * L.r * num(L.ry, 1)).toFixed(2)]); }
        return out;
      }
      return [[0, 0], [100, 0], [100, 100], [0, 100]];
    };
    const bbox = (pts) => {
      const xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]);
      const x = Math.max(0, Math.min(...xs)), y = Math.max(0, Math.min(...ys));
      return { x, y, w: Math.min(100, Math.max(...xs)) - x, h: Math.min(100, Math.max(...ys)) - y };
    };
    /* A soft-edged mask in the shape of the region, drawn as a small SVG */
    function maskURL(pts, feather) {
      const svg = `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' preserveAspectRatio='none'><filter id='b' x='-50%' y='-50%' width='200%' height='200%'><feGaussianBlur stdDeviation='${num(feather, 1.2)}'/></filter><polygon fill='white' filter='url(%23b)' points='${pts.map((p) => p.join(",")).join(" ")}'/></svg>`;
      return `url("data:image/svg+xml,${svg.replace(/"/g, "'").replace(/</g, "%3C").replace(/>/g, "%3E")}")`;
    }
    function cloneImg(c, p) {
      const files = Object.entries(p.art.files).map(([w, src]) => [+w, `comics/${esc(c.slug)}/${esc(src)}`]).sort((a, b) => a[0] - b[0]);
      return `<img src="${files[0][1]}" srcset="${files.map(([w, s]) => `${s} ${w}w`).join(", ")}" sizes="(min-width: 800px) 760px, 100vw" alt="" decoding="async">`;
    }
    function html(c, p) {
      if (!Array.isArray(p.fx) || !p.fx.length || !(p.art && p.art.files)) return "";
      return p.fx.map((L, i) => {
        const k = String(L.kind || "");
        const pts = ptsOf(L), b = bbox(pts);
        const vars = `--a:${num(L.amp, 1)};--s:${num(L.speed, 1)};--d:${num(L.delay, 0)}s;--ry:${num(L.ry, 1)};--deg:${num(L.deg, 2)}deg;`;
        if (CLONE.includes(k)) {
          const o = L.origin || L.at || (k === "fire" ? [b.x + b.w / 2, b.y + b.h] : [b.x + b.w / 2, b.y + b.h / 2]);
          const m = maskURL(pts, L.feather);
          let extra = "";
          if (k === "fire") extra = `<i class="glow" style="left:${o[0]}%;top:${b.y + b.h * .6}%;width:${Math.max(b.w, b.h * .7) * 2}%"></i>` +
            [0, 1, 2, 3].map((e) => `<i class="ember" style="left:${(b.x + b.w * (.28 + e * .15)).toFixed(2)}%;top:${(b.y + b.h * .45).toFixed(2)}%;--e:${e}"></i>`).join("");
          return `<div class="fx fx-clone fx-${k}" aria-hidden="true" style="${vars}--ox:${o[0]}%;--oy:${o[1]}%"><div class="fx-m" style="-webkit-mask-image:${m};mask-image:${m}"><div class="fx-x">${cloneImg(c, p)}</div></div>${extra}</div>`;
        }
        if (LIFT.includes(k)) {
          const pv = L.pivot || [b.x + b.w / 2, b.y + b.h];
          const ox = b.w ? (pv[0] - b.x) / b.w * 100 : 50, oy = b.h ? (pv[1] - b.y) / b.h * 100 : 50;
          return `<div class="fx fx-lift fx-${k}" aria-hidden="true" data-fx="${i}" style="${vars}left:${b.x}%;top:${b.y}%;width:${b.w}%;height:${b.h}%;--ox:${ox.toFixed(1)}%;--oy:${oy.toFixed(1)}%;--deg:${num(L.deg, 2)}deg"><div class="fx-mv"></div></div>`;
        }
        if (k === "steam") {
          const [x, y] = L.at || [50, 50];
          return `<div class="fx fx-steam" aria-hidden="true" style="${vars}left:${x}%;top:${y}%">${[0, 1, 2, 3, 4].map((e) => `<i style="--e:${e}"></i>`).join("")}</div>`;
        }
        if (k === "rain") return `<div class="fx fx-rain" aria-hidden="true" style="${vars}"></div>`;
        return "";
      }).join("");
    }
    /* Lift a part of the picture onto its own canvas, over a patch in the background colour.
       On dark vase painting, dark pixels become see-through, so only the drawn figure moves. */
    /* The region's mask as 0..1 values, blurred by r pixels (two passes of a box blur) */
    function softEdge(md, w, h, r) {
      let a = new Float32Array(w * h);
      for (let i = 0; i < a.length; i++) a[i] = md[i * 4 + 3] / 255;
      if (r < 1) return a;
      const pass = (src, horiz) => {
        const out = new Float32Array(src.length), n = horiz ? w : h, m = horiz ? h : w;
        for (let j = 0; j < m; j++) {
          const at = (k) => (horiz ? j * w + k : k * w + j);
          let sum = 0;
          const v = (k) => (k < 0 || k >= n ? 0 : src[at(k)]);
          for (let k = -r; k <= r; k++) sum += v(k);
          for (let k = 0; k < n; k++) {
            out[at(k)] = sum / (2 * r + 1);
            sum += v(k + r + 1) - v(k - r);
          }
        }
        return out;
      };
      for (let t = 0; t < 2; t++) a = pass(pass(a, true), false);
      return a;
    }
    async function wake(fig, p) {
      if (!p || fig.dataset.fxReady || !Array.isArray(p.fx)) return;
      const lifts = $$(".fx-lift", fig);
      fig.dataset.fxReady = "1";
      if (!lifts.length) return;
      const img = fig.querySelector(".art img");
      if (!img) return;
      if (!img.complete || !img.naturalWidth) await new Promise((r) => { img.addEventListener("load", r, { once: true }); img.addEventListener("error", r, { once: true }); });
      const W = img.naturalWidth, H = img.naturalHeight;
      if (!W || !H) return;
      lifts.forEach((el) => {
        const L = p.fx[+el.dataset.fx]; if (!L) return;
        const pts = ptsOf(L), b = bbox(pts);
        const bx = Math.round(b.x / 100 * W), by = Math.round(b.y / 100 * H);
        const bw = Math.max(1, Math.round(b.w / 100 * W)), bh = Math.max(1, Math.round(b.h / 100 * H));
        /* Room round the region for its soft edge, kept inside the picture */
        const r = Math.round(num(L.soft, .9) / 100 * W), pad = r * 2;
        const sx = Math.max(0, bx - pad), sy = Math.max(0, by - pad);
        const sw = Math.min(W, bx + bw + pad) - sx, sh = Math.min(H, by + bh + pad) - sy;
        const place = `inset:auto;left:${(sx - bx) / bw * 100}%;top:${(sy - by) / bh * 100}%;width:${sw / bw * 100}%;height:${sh / bh * 100}%`;
        try {
          const path = (ctx) => { ctx.beginPath(); pts.forEach(([x, y], k) => ctx[k ? "lineTo" : "moveTo"](x / 100 * W - sx, y / 100 * H - sy)); ctx.closePath(); };
          const sprite = document.createElement("canvas"); sprite.width = sw; sprite.height = sh; sprite.className = "fx-sprite";
          const sc = sprite.getContext("2d", { willReadFrequently: true });
          sc.drawImage(img, sx, sy, sw, sh, 0, 0, sw, sh);
          const px = sc.getImageData(0, 0, sw, sh), d = px.data;
          const mk = document.createElement("canvas"); mk.width = sw; mk.height = sh;
          const mc = mk.getContext("2d", { willReadFrequently: true }); mc.fillStyle = "#fff"; path(mc); mc.fill();
          /* Soften the cut-out's edge, so a ship's oars fade into the moving water instead of ending in a hard line */
          const ma = softEdge(mc.getImageData(0, 0, sw, sh).data, sw, sh, r);
          let br = 0, bg = 0, bb = 0, cnt = 0;
          const lo = num(L.lo, 34), hi = num(L.hi, 80), keep = L.keep === "all";
          for (let q = 0, i = 0; q < d.length; q += 4, i++) {
            const lum = Math.max(d[q], d[q + 1], d[q + 2]);
            if (ma[i] > .8 && lum < lo * .7) { br += d[q]; bg += d[q + 1]; bb += d[q + 2]; cnt++; }
            const a = keep ? 1 : clamp((lum - lo) / (hi - lo), 0, 1);
            d[q + 3] = Math.round(a * ma[i] * 255);
          }
          sc.putImageData(px, 0, 0);
          const patch = document.createElement("canvas"); patch.width = sw; patch.height = sh; patch.className = "fx-patch";
          if (L.patch !== "none") {
            const soft = mc.createImageData(sw, sh), sd = soft.data;
            for (let i = 0; i < ma.length; i++) { sd[i * 4] = sd[i * 4 + 1] = sd[i * 4 + 2] = 255; sd[i * 4 + 3] = Math.round(ma[i] * 255); }
            mc.putImageData(soft, 0, 0);
            const pc = patch.getContext("2d");
            pc.fillStyle = L.patch || (cnt ? `rgb(${Math.round(br / cnt)},${Math.round(bg / cnt)},${Math.round(bb / cnt)})` : "#000");
            pc.fillRect(0, 0, sw, sh);
            pc.globalCompositeOperation = "destination-in"; pc.drawImage(mk, 0, 0);
          }
          sprite.style.cssText = patch.style.cssText = place;
          el.prepend(patch);
          el.querySelector(".fx-mv").append(sprite);
          el.classList.add("ready");
        } catch { el.remove(); }
      });
    }
    return { html, wake };
  })();

  /* ---------- The reader ---------- */
  const Reader = (() => {
    let comic = null, io = null, ro = null, saveT = 0, current = null, lastY = 0, quietUntil = 0;
    let pages = [], pageI = 0, touch = null, drag = null, dragged = false, wheelX = 0, wheelLock = 0, wheelT = 0;
    const paged = () => body.dataset.mode === "page";
    function placeholderClass(c, p) {
      const kind = (c.theme && c.theme.placeholder) || "hatch";
      const L = (p.light || "").toLowerCase();
      let mood = "";
      if (kind === "hatch") mood = L.includes("vermilion") ? "vermilion" : (L.includes("orange") ? "ember" : "");
      if (kind === "wash") mood = L.includes("ice") ? "ice" : L.includes("calm") || L.includes("sunset") || L.includes("red") ? "calm" : L.includes("night") ? "night" : "moon";
      if (kind === "storm") mood = L.includes("violet") ? "violet" : L.includes("flash") ? "flash" : L.includes("red") ? "red" : "dark";
      if (kind === "storm" && L.includes("green")) mood += " green";
      return `ph ${kind} ${mood}`;
    }
    function aspect(p) {
      if (p.art && p.art.width && p.art.height) return `${p.art.width} / ${p.art.height}`;
      return (p.aspect || "3:2").replace(":", " / ");
    }
    function artHTML(c, p, n) {
      if (p.art && p.art.files) {
        const files = Object.entries(p.art.files).map(([w, src]) => [+w, `comics/${esc(c.slug)}/${esc(src)}`]).sort((a, b) => a[0] - b[0]);
        const srcset = files.map(([w, src]) => `${src} ${w}w`).join(", ");
        return `<div class="art"><img src="${files[0][1]}" srcset="${srcset}" sizes="(min-width: 800px) 760px, 100vw" alt="${esc(p.see)}" loading="${n < 3 ? "eager" : "lazy"}" decoding="async" width="${p.art.width}" height="${p.art.height}">${p.art.sample ? '<span class="sample-tag">Sample art</span>' : ""}</div>`;
      }
      const z = p.quietZone || ""; const zoneBottom = z.startsWith("bottom");
      return `<div class="art"><div class="${placeholderClass(c, p)}${zoneBottom ? " zone-bottom" : ""}${z.includes("middle") ? " zone-mid" : ""}" role="img" aria-label="Not yet drawn: ${esc(p.see)}"><span class="ph-num" aria-hidden="true">Panel ${n}</span><p class="ph-see" aria-hidden="true">${esc(p.see)}</p></div></div>`;
    }
    /* Small screens can have their own spot for a bubble or sound, chosen against the picture */
    function phoneVars(b) {
      const ph = b.phone || {};
      return ["x", "y", "w"].filter((k) => ph[k] != null).map((k) => `--p${k}:${+ph[k]}%;`).join("");
    }
    function sfxAnim(w) {
      if (["slam", "spell", "tremble", "pop"].includes(w.anim)) return w.anim;
      const t = String(w.text).toUpperCase();
      if (/BOOM|KOOM|CRASH|KRASH|BANG|THUD|SMASH|CRACK/.test(t)) return "slam";
      if (/S{2,}|HISS|SIZZ|WHOO|SHH/.test(t)) return "spell";
      if (/AR+GH|A{3,}|ROAR|NO+|EE+/.test(t)) return "tremble";
      return "pop";
    }
    function speakerName(c, id) { return (c.speakers && c.speakers[id]) || id || ""; }
    function panelHTML(c, p, n) {
      const top = [], bottom = [], over = [], insc = [], topClear = [], bottomClear = [];
      let inscBox = null;
      let order = 0, hit = -1;
      p.words.forEach((w, wi) => {
        const b = w.box || {};
        const i = order++;
        const text = esc(w.text).replace(/ \/ /g, "\n");
        if (w.type === "caption") {
          /* A caption only sits over the art when its spot has been checked against the picture
             and marked clear. Anything else goes above or below the art, where it can't hide a face. */
          const html = `<div class="caption w${b.clear ? " clear" : ""}" data-band="${b.band || "top"}" data-voice="${esc(w.voice || "narrator")}" style="--x:${b.x ?? 3}%;--w:${b.w ?? 67}%;--i:${i}">${text}</div>`;
          (b.band === "bottom" ? bottom : top).push(html);
          (b.band === "bottom" ? bottomClear : topClear).push(!!b.clear);
        } else if (w.type === "speech" && b.outside) {
          /* No clear space in the picture: the speech goes under the art, with the speaker's name */
          bottomClear.push(false);
          bottom.push(`<div class="caption said w" data-band="bottom" style="--x:${b.x ?? 3}%;--w:${b.w ?? 67}%;--i:${i}"><span class="who">${esc(speakerName(c, w.speaker))}</span>${text}</div>`);
        } else if (w.type === "speech") {
          over.push(`<div class="bubble w" data-w="${wi}" style="--x:${b.x ?? 5}%;--y:${b.y ?? 5}%;--w:${b.w ?? 46}%;${phoneVars(b)}--i:${i}"><span class="sr">${esc(speakerName(c, w.speaker))}${w.offPanel ? ", off panel" : ""}: </span>${text}</div>`);
        } else if (w.type === "inscription") {
          const all = p.words.filter((x) => x.type === "inscription");
          const last = all.length > 1 && all[all.length - 1] === w;
          insc.push(`<div class="inscription w${last ? " final" : ""}" style="--i:${i}">${insc.length ? "" : '<span class="sr">Carved in the stone: </span>'}${text}</div>`);
          if (!inscBox) inscBox = b;
        } else if (w.type === "sfx") {
          /* In a comic with living panels each letter is its own piece, so the word can slam in, spell itself out or tremble */
          if (!c.livingPanels) { over.push(`<div class="sfx w" style="--x:${b.x ?? 52}%;--y:${b.y ?? 44}%;--r:${b.rotate ?? -7}deg;${phoneVars(b)}--i:${i}"><span class="sr">Sound: </span>${text}</div>`); return; }
          const anim = sfxAnim(w);
          const letters = [...String(w.text)].map((ch, k) => `<span class="l" style="--k:${k}">${ch === " " ? "&nbsp;" : esc(ch)}</span>`).join("");
          over.push(`<div class="sfx w" data-anim="${anim}" style="--x:${b.x ?? 52}%;--y:${b.y ?? 44}%;--r:${b.rotate ?? -7}deg;${phoneVars(b)}--i:${i};--n:${[...String(w.text)].length}"><span class="sr">Sound: ${text}</span><span class="ltrs" aria-hidden="true">${letters}</span></div>`);
          if (anim === "slam") hit = i;
        }
      });
      if (insc.length) over.push(`<div class="insc" style="--x:${inscBox.x ?? 6}%;--y:${inscBox.y ?? 30}%;--w:${inscBox.w ?? 88}%">${insc.join("")}</div>`);
      const [aw, ah] = aspect(p).split("/").map(Number);
      return `<figure class="panel${p.fx && p.fx.length ? " has-fx" : ""}" id="${esc(p.id)}" data-n="${n}"${hit >= 0 ? ` data-hit` : ""} style="--arn:${(aw / ah).toFixed(4)};--hit:${hit}">
        <div class="panel-inner words">
          ${top.length ? `<div class="cap-band top${topClear.every(Boolean) ? " over" : ""}">${top.join("")}</div>` : ""}
          <div class="stage" style="--ar:${aspect(p)}">
            ${artHTML(c, p, n)}
            ${FX.html(c, p)}
            <div class="overlay"><svg class="tails under" aria-hidden="true"></svg>${over.join("")}<svg class="tails over" aria-hidden="true"></svg></div>
          </div>
          ${bottom.length ? `<div class="cap-band bottom${bottomClear.every(Boolean) ? " over" : ""}">${bottom.join("")}</div>` : ""}
        </div>
        ${p.passage ? `<details class="passage"><summary>Original text</summary><div class="passage-text">${esc(p.passage)}</div></details>` : ""}
      </figure>`;
    }

    /* Bubble tails: a short curved wedge from the bubble's edge towards the speaker.
       The tail always shows, never runs further than a short way across the picture,
       and leaves a boxed bubble from a straight side, clear of its rounded corners. */
    function drawTails(fig) {
      const p = comic.panels.find((x) => x.id === fig.id);
      if (!p) return;
      const ov = fig.querySelector(".overlay");
      const W = ov.clientWidth, H = ov.clientHeight;
      if (!W || !H) return;
      const under = ov.querySelector(".tails.under"), over = ov.querySelector(".tails.over");
      under.setAttribute("viewBox", `0 0 ${W} ${H}`); over.setAttribute("viewBox", `0 0 ${W} ${H}`);
      const s = Math.min(W, H), minLen = Math.max(12, s * .05), maxLen = Math.max(minLen + 6, s * .15);
      const f = (n) => n.toFixed(1);
      let u = "", o = "";
      $$(".bubble", ov).forEach((el) => {
        const w = p.words[+el.dataset.w];
        if (!w || !w.tail) return;
        const bx = el.offsetLeft, by = el.offsetTop, bw = el.offsetWidth, bh = el.offsetHeight;
        const cx = bx + bw / 2, cy = by + bh / 2, rx = bw / 2, ry = bh / 2;
        const tx = w.tail.x / 100 * W, ty = w.tail.y / 100 * H;
        const box = el.classList.contains("tall");
        const hw = clamp(Math.min(bw, bh) * .11, 6, 12);      /* half the width of the tail where it leaves the bubble */
        let ex, ey, nx, ny;                                     /* where the tail leaves the bubble, and the outward normal there */
        if (box) {
          const r = parseFloat(getComputedStyle(el).borderTopLeftRadius) || 16;
          const dx = tx - cx, dy = ty - cy;
          /* leave from the side that faces the speaker; a speaker level with the bubble takes a side, otherwise the top or bottom */
          const side = Math.abs(dy) - ry > Math.abs(dx) - rx ? (dy > 0 ? "b" : "t") : (dx > 0 ? "r" : "l");
          if (side === "b" || side === "t") {
            ey = side === "b" ? by + bh : by; nx = 0; ny = side === "b" ? 1 : -1;
            ex = clamp(tx, bx + r + hw, bx + bw - r - hw);
            if (bw < 2 * (r + hw)) ex = cx;
          } else {
            ex = side === "r" ? bx + bw : bx; ny = 0; nx = side === "r" ? 1 : -1;
            ey = clamp(ty, by + r + hw, by + bh - r - hw);
            if (bh < 2 * (r + hw)) ey = cy;
          }
        } else {
          let a = Math.atan2((ty - cy) / ry, (tx - cx) / rx);
          ex = cx + Math.cos(a) * rx; ey = cy + Math.sin(a) * ry;
          nx = Math.cos(a) / rx; ny = Math.sin(a) / ry;
          const k = Math.hypot(nx, ny); nx /= k; ny /= k;
        }
        /* point at the speaker, but never back into the bubble */
        let dx = tx - ex, dy = ty - ey, d = Math.hypot(dx, dy);
        if (!d || dx * nx + dy * ny < d * .25) { dx = nx; dy = ny; d = 1; }
        dx /= d; dy /= d;
        const len = clamp(Math.hypot(tx - ex, ty - ey), minLen, maxLen);
        const px = ex + dx * len, py = ey + dy * len;            /* the tip */
        const qx = -ny, qy = nx;                                 /* along the bubble's edge */
        const x1 = ex - qx * hw - nx * 3, y1 = ey - qy * hw - ny * 3, x2 = ex + qx * hw - nx * 3, y2 = ey + qy * hw - ny * 3;
        const bend = .18;                                        /* a slight curve, like a drawn tail */
        const m1x = (x1 + px) / 2 + (py - y1) * bend * .3, m1y = (y1 + py) / 2 - (px - x1) * bend * .3;
        const m2x = (x2 + px) / 2 + (py - y2) * bend * .3, m2y = (y2 + py) / 2 - (px - x2) * bend * .3;
        const i = el.style.getPropertyValue("--i");
        u += `<path style="--i:${i}" d="M${f(x1)} ${f(y1)} Q${f(m1x)} ${f(m1y)} ${f(px)} ${f(py)} Q${f(m2x)} ${f(m2y)} ${f(x2)} ${f(y2)} Z"/>`;
        /* a patch of bubble colour over the bubble's own border, so the tail joins it without a line */
        const iw = hw - 1.5, ox = nx * 1.5, oy = ny * 1.5, inx = nx * 6, iny = ny * 6;
        o += `<path style="--i:${i}" d="M${f(ex - qx * iw - inx)} ${f(ey - qy * iw - iny)} L${f(ex - qx * iw + ox)} ${f(ey - qy * iw + oy)} L${f(ex + qx * iw + ox)} ${f(ey + qy * iw + oy)} L${f(ex + qx * iw - inx)} ${f(ey + qy * iw - iny)} Z"/>`;
      });
      under.innerHTML = u; over.innerHTML = o;
    }
    /* Fit the bubbles. A speech of three lines or more gets a rounded box in place of an oval.
       No bubble may sit on another: later ones move down, in reading order. If that runs them
       off the bottom of the panel, the speech text steps down in size until they fit. */
    function separate(fig) {
      const ov = fig.querySelector(".overlay");
      const bubbles = $$(".bubble", fig);
      if (!ov || !bubbles.length) return;
      const W = ov.clientWidth, H = ov.clientHeight;
      if (!W || !H) return;
      const gap = 6;
      for (let fit = 1; ; fit = Math.round((fit - .06) * 100) / 100) {
        ov.style.setProperty("--fit", fit);
        bubbles.forEach((b) => { b.style.marginTop = "0px"; b.style.width = ""; b.style.left = ""; b.classList.remove("tall"); });
        bubbles.forEach((b) => {
          /* An oval only holds two lines: the corners of a third spill out of it */
          const lines = () => { const cs = getComputedStyle(b); return Math.round((b.clientHeight - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom)) / parseFloat(cs.lineHeight)); };
          if (lines() > 2) b.classList.add("tall");
        });
        const placed = [];
        let bottom = 0;
        bubbles.forEach((b) => {
          const l = b.offsetLeft, w = b.offsetWidth, h = b.offsetHeight, base = b.offsetTop;
          let t = base, moved = true;
          while (moved) {
            moved = false;
            for (const r of placed) {
              if (l < r.l + r.w + gap && r.l < l + w + gap && t < r.t + r.h + gap && r.t < t + h + gap) { t = r.t + r.h + gap; moved = true; }
            }
          }
          if (t !== base) b.style.marginTop = (t - base) + "px";
          placed.push({ l, t, w, h });
          bottom = Math.max(bottom, t + h);
        });
        if (bottom <= H - 4 || fit <= .7) break;
      }
    }
    function layout(fig) { separate(fig); drawTails(fig); }
    function wakePanel(fig) { if (comic && !fig.dataset.fxReady && fig.classList.contains("has-fx")) FX.wake(fig, comic.panels.find((x) => x.id === fig.id)); }
    function relayout() { $$(".panel").forEach(layout); }

    function render(c, startAt) {
      comic = c;
      body.dataset.view = "read";
      document.title = `${c.title} · ${STUDIO}`;
      main.innerHTML = `
        <div class="progress" aria-hidden="true"></div>
        <header class="bar" role="banner">
          <a class="icon-btn" href="#/c/${esc(c.slug)}" aria-label="Back to the title page">${ICON.back}</a>
          <div class="bar-mid"><div class="bar-title">${esc(c.title)}</div><div class="where hide" aria-live="polite"></div></div>
          <button class="icon-btn" type="button" data-open="settings" aria-label="Settings and text size">${ICON.type}</button>
          <button class="icon-btn" type="button" data-open="contents" aria-label="Contents">${ICON.list}</button>
        </header>
        <article class="story" aria-label="${esc(c.title)}">
          <header class="opening">
            <div class="o-series">${esc(c.series)}</div>
            <h1>${esc(c.title)}</h1>
            <p class="o-by">${esc(c.author)}</p>
            <p class="o-src">${esc(c.source)}</p>
            <div class="scroll-cue" aria-hidden="true"><span class="cue-scroll">Scroll</span><span class="cue-page">Swipe, tap or press →</span><i></i></div>
          </header>
          <div class="panels">${c.panels.map((p, i) => panelHTML(c, p, i + 1)).join("")}</div>
          <footer class="ending">
            <i class="house-divider" aria-hidden="true"></i>
            <p class="fin">Finis</p>
            <p>${c.sampler ? "That's the end of this sampler scene. The full comic comes later." : "The end."}</p>
            <div class="t-actions" style="margin-top:28px">${nextHTML(c)}<a class="btn" href="#/w/${esc(workKey(c.work || c.series || c.title))}">Back to the shelf</a></div>
          </footer>
        </article>
        <button class="pg prev" type="button" aria-label="Previous panel">${ICON.back}</button>
        <button class="pg next" type="button" aria-label="Next panel">${ICON.back}</button>
        ${contentsHTML(c, startAt)}`;
      bindCommon();
      // Tap the page to show or hide the top bar, as in most reading apps
      // Page by page: tap the right side for the next panel, the left for the one before.
      $(".story").addEventListener("click", (e) => {
        if (e.target.closest("a, button, .passage")) return;
        if (dragged) { dragged = false; return; }
        if (paged()) { showPage(pageI + (e.clientX < innerWidth * .33 ? -1 : 1), e.clientX < innerWidth * .33 ? -1 : 1); return; }
        const bar = $(".bar"); if (bar) bar.classList.toggle("hide");
      });
      $(".pg.prev").addEventListener("click", () => showPage(pageI - 1, -1));
      $(".pg.next").addEventListener("click", () => showPage(pageI + 1, 1));
      const st = $(".story");
      st.addEventListener("touchstart", (e) => { touch = e.touches.length === 1 ? { x: e.touches[0].clientX, y: e.touches[0].clientY, t: Date.now() } : null; }, { passive: true });
      st.addEventListener("touchend", (e) => {
        if (!touch || !paged()) return;
        const dx = e.changedTouches[0].clientX - touch.x, dy = e.changedTouches[0].clientY - touch.y;
        if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.4 && Date.now() - touch.t < 700) {
          if (e.cancelable) e.preventDefault();
          showPage(pageI + (dx < 0 ? 1 : -1), dx < 0 ? 1 : -1);
        }
        touch = null;
      });
      // On a computer: drag with the mouse, or swipe sideways with two fingers on a trackpad
      st.addEventListener("pointerdown", (e) => { if (e.pointerType === "mouse" && e.button === 0 && paged() && !e.target.closest("a, button, .passage")) drag = { x: e.clientX, y: e.clientY }; });
      st.addEventListener("pointermove", (e) => { if (drag && Math.abs(e.clientX - drag.x) > 8) st.classList.add("dragging"); });
      addEventListener("pointerup", onDragEnd);
      st.addEventListener("dragstart", (e) => { if (paged()) e.preventDefault(); });
      st.addEventListener("wheel", (e) => {
        if (!paged()) return;
        const now = Date.now();
        if (Math.abs(e.deltaX) <= Math.abs(e.deltaY) * 1.2) { if (now - wheelT > 200) wheelX = 0; return; }
        e.preventDefault();
        if (now - wheelT > 260) wheelX = 0;
        wheelT = now;
        if (now < wheelLock) return; // let the trackpad's glide finish before the next turn
        wheelX += e.deltaX;
        if (Math.abs(wheelX) > 70) { const d = wheelX > 0 ? 1 : -1; wheelX = 0; wheelLock = now + 650; showPage(pageI + d, d); }
      }, { passive: false });
      pages = [$(".opening"), ...$$(".panel"), $(".ending")];
      const panels = $$(".panel");
      ro = new ResizeObserver((entries) => entries.forEach((e) => layout(e.target.closest(".panel"))));
      panels.forEach((f) => ro.observe(f.querySelector(".stage")));
      io = new IntersectionObserver((entries) => {
        entries.forEach((e) => {
          const el = e.target;
          if (e.isIntersecting && e.intersectionRatio > .35) { el.classList.add("seen", "play"); wakePanel(el); }
          /* moving parts only run while the panel is on screen, and sound words replay on the next visit */
          el.classList.toggle("live", e.isIntersecting);
          if (!e.isIntersecting) el.classList.remove("play");
          else if (el.classList.contains("has-fx")) wakePanel(el);
        });
      }, { threshold: [0, .35, .6] });
      panels.forEach((f) => io.observe(f));
      if (!settings.fade) panels.forEach((f) => f.classList.add("seen"));
      document.fonts && document.fonts.ready.then(relayout);
      requestAnimationFrame(() => {
        if (paged()) { const i = startAt && startAt !== "start" ? pages.findIndex((el) => el.id === startAt) : 0; showPage(Math.max(i, 0)); return; }
        relayout(); if (startAt && startAt !== "start") goTo(startAt, false); else scrollTo(0, 0); onScroll();
      });
      addEventListener("scroll", onScroll, { passive: true });
      addEventListener("keydown", onKey);
    }
    function nextHTML(c) {
      if (!shelf) return "";
      const ready = shelf.comics.filter((e) => e.status !== "soon");
      const i = ready.findIndex((e) => e.slug === c.slug);
      const nxt = ready[(i + 1) % ready.length];
      if (!nxt || nxt.slug === c.slug) return "";
      const nc = comics[nxt.slug];
      return `<a class="btn primary" href="#/c/${esc(nxt.slug)}">Next: ${esc(nc ? nc.title : "the next comic")}</a>`;
    }
    function showPage(i, dir = 0) {
      if (!comic || !pages.length) return;
      i = clamp(i, 0, pages.length - 1);
      if (i === pageI && pages[i].classList.contains("on")) return;
      const el = pages[i];
      pages.forEach((p, k) => { p.classList.toggle("on", k === i); p.classList.toggle("live", k === i); p.classList.toggle("play", k === i); p.classList.remove("from-left", "from-right"); });
      if (el.classList.contains("panel")) wakePanel(el);
      if (dir) el.classList.add(dir > 0 ? "from-right" : "from-left");
      pageI = i;
      el.classList.add("seen");
      const st = $(".story"); if (st) st.scrollTop = 0;
      if (el.classList.contains("panel")) requestAnimationFrame(() => layout(el));
      const prev = $(".pg.prev"), next = $(".pg.next");
      if (prev) prev.disabled = i === 0;
      if (next) next.disabled = i === pages.length - 1;
      const p = pages.length > 1 ? i / (pages.length - 1) : 0;
      const prog = $(".progress"); if (prog) prog.style.setProperty("--p", p.toFixed(4));
      if (comic.theme && comic.theme.atmosphere === "embers") document.documentElement.style.setProperty("--depth", p.toFixed(3));
      const where = $(".where");
      const n = el.classList.contains("panel") ? +el.dataset.n : 0;
      if (where) { if (n) flashWhere(where, n); else where.classList.add("hide"); }
      if (n) { current = el.id; $$(".drawer a[data-panel]").forEach((a) => a.classList.toggle("here", a.dataset.panel === current)); }
      const finished = i === pages.length - 1;
      if (current) store.set("place:" + comic.slug, { panel: finished ? comic.panels[0].id : current, finished, at: Date.now() });
    }
    function onDragEnd(e) {
      if (!drag) return;
      const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
      drag = null;
      const st = $(".story"); if (st) st.classList.toggle("dragging", false);
      if (Math.abs(dx) > 8) dragged = true;
      if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.2) { const d = dx < 0 ? 1 : -1; showPage(pageI + d, d); }
      setTimeout(() => { dragged = false; }, 0);
    }
    function onKey(e) {
      if (body.dataset.view !== "read" || !comic || e.altKey || e.ctrlKey || e.metaKey) return;
      if ($(".sheet.open, .drawer.open")) return;
      if (e.target.closest && e.target.closest("input, textarea, select, button, summary")) { if (e.key === " " || e.key === "Enter") return; }
      const fwd = ["ArrowRight", "PageDown"], back = ["ArrowLeft", "PageUp"];
      if (paged()) { fwd.push("ArrowDown", " "); back.push("ArrowUp"); }
      if (paged() && (e.key === "Home" || e.key === "End")) { e.preventDefault(); showPage(e.key === "Home" ? 0 : pages.length - 1); return; }
      let d = fwd.includes(e.key) ? 1 : back.includes(e.key) ? -1 : 0;
      if (!d) return;
      if (e.key === " " && e.shiftKey) d = -1;
      e.preventDefault();
      if (paged()) { showPage(pageI + d, d); return; }
      // Scrolling: the left and right arrows still jump a whole panel
      const list = $$(".panel"), at = list.findIndex((f) => f.id === current);
      const target = list[clamp((at < 0 ? -1 : at) + d, 0, list.length - 1)];
      if (target) goTo(target.id, true);
    }
    function setMode() {
      if (!comic) return;
      const bar = $(".bar"); if (bar) bar.classList.remove("hide");
      if (paged()) { pageI = -1; const i = current ? pages.findIndex((el) => el.id === current) : 0; showPage(Math.max(i, 0)); }
      else { pages.forEach((p) => p.classList.remove("on", "from-left", "from-right")); requestAnimationFrame(() => { relayout(); if (current) goTo(current, false); onScroll(); }); }
    }
    function goTo(id, smooth) {
      const el = document.getElementById(id);
      if (!el) return;
      if (paged()) { showPage(pages.indexOf(el)); return; }
      const y = el.getBoundingClientRect().top + scrollY - (innerHeight > 700 ? 90 : 70);
      quietUntil = performance.now() + 1200;
      scrollTo({ top: y, behavior: smooth && !reduceMotion() ? "smooth" : "auto" });
    }
    let whereN = 0;
    function flashWhere(where, n) {
      whereN = n;
      where.innerHTML = `Panel <b>${n}</b> of ${comic.panels.length}`;
      where.classList.remove("hide");
    }
    function onScroll() {
      if (body.dataset.view !== "read" || !comic || paged()) return;
      const max = document.documentElement.scrollHeight - innerHeight;
      const p = max > 0 ? clamp(scrollY / max, 0, 1) : 0;
      const prog = $(".progress"); if (prog) prog.style.setProperty("--p", p.toFixed(4));
      if (comic.theme && comic.theme.atmosphere === "embers") document.documentElement.style.setProperty("--depth", p.toFixed(3));
      // which panel is in view
      const mid = innerHeight * .45;
      let best = null;
      for (const f of $$(".panel")) { const r = f.getBoundingClientRect(); if (r.top < mid && r.bottom > mid * .4) { best = f; } }
      const where = $(".where");
      const bar = $(".bar");
      const down = scrollY > lastY + 4, up = scrollY < lastY - 4;
      if (bar && performance.now() > quietUntil) { if (down && scrollY > 160) bar.classList.add("hide"); if (up || scrollY < 80) bar.classList.remove("hide"); }
      lastY = scrollY;
      if (best) {
        const n = +best.dataset.n;
        if (where) { if (scrollY < 120) where.classList.add("hide"); else if (n !== whereN) flashWhere(where, n); }
        if (best.id !== current) {
          current = best.id;
          $$(".drawer a[data-panel]").forEach((a) => a.classList.toggle("here", a.dataset.panel === current));
        }
      } else if (where && scrollY < 120) where.classList.add("hide");
      clearTimeout(saveT);
      saveT = setTimeout(() => {
        const finished = p > .985;
        if (current) store.set("place:" + comic.slug, { panel: finished ? comic.panels[0].id : current, finished, at: Date.now() });
      }, 400);
    }
    function teardown() {
      removeEventListener("scroll", onScroll);
      removeEventListener("keydown", onKey);
      removeEventListener("pointerup", onDragEnd);
      drag = null;
      pages = []; pageI = 0;
      if (io) io.disconnect(); if (ro) ro.disconnect(); io = ro = null; comic = null; current = null;
      document.documentElement.style.removeProperty("--depth");
    }
    return { render, teardown, goTo, relayout, setMode };
  })();

  async function viewRead(slug, startAt) {
    await loadShelf().catch(() => null);
    const c = await loadComic(slug);
    if (shelf) await Promise.all(shelf.comics.map((e) => loadComic(e.slug).catch(() => null)));
    applyTheme(c.theme);
    Reader.render(c, startAt);
  }

  /* ---------- About ---------- */
  async function viewAbout() {
    applyTheme(null);
    body.dataset.view = "about";
    document.title = `About · ${STUDIO}`;
    const list = await loadShelf();
    const items = (await Promise.all(list.comics.map((e) => loadComic(e.slug).catch(() => null)))).filter(Boolean);
    main.innerHTML = `
      <a class="icon-btn back-link" href="#/" aria-label="Back to the shelf">${ICON.back}</a>
      <div class="about fade-up">
        <h1>About these comics</h1>
        <p class="lead">${esc(STUDIO)} adapts great stories that are in the public domain, so they belong to everyone.</p>
        <h2>The stories</h2>
        <ul class="credits">${items.map((c) => `<li><b>${esc(c.title)}</b><span>${esc(c.series)}, by ${esc(c.author)}</span><span>${esc(c.source)}</span></li>`).join("")}</ul>
        <h2>The artwork</h2>
        <p>The artwork is AI-generated. Each panel is made from a written art brief, then chosen, checked and placed by hand. The words are not part of the pictures: they are set in type over the art, so they stay sharp at any size and can be read aloud by a screen reader.</p>
        <h2>The words</h2>
        <p>The adaptations keep the authors' and translators' own words wherever they are strongest. Their original spelling is left as it is. Some lines are trimmed to fit a caption, and a few linking lines are new.</p>
        <h2>Typefaces</h2>
        <p>IM Fell English, EB Garamond, Cinzel, Cormorant Garamond, Alegreya, Cardo, Marcellus, Old Standard TT and Playfair Display, all free under the SIL Open Font License.</p>
        <h2>Your privacy</h2>
        <p>There are no accounts, no analytics and no tracking. Your place in each story and your settings are kept only on this device.</p>
      </div>`;
    bindCommon();
  }

  /* ---------- Router ---------- */
  async function route() {
    Reader.teardown();
    main.removeEventListener("click", onMainClick);
    closePanels();
    const hash = location.hash.replace(/^#\/?/, "");
    const [path, query] = hash.split("?");
    const parts = path.split("/").filter(Boolean);
    const q = new URLSearchParams(query || "");
    try {
      const soon = parts[0] === "c" && parts[1] && ((await loadShelf()).comics.find((e) => e.slug === parts[1]) || {}).status === "soon";
      if (soon) { location.replace("#/"); return; }
      if (parts[0] === "about") await viewAbout();
      else if (parts[0] === "c" && parts[1] && parts[2] === "read") {
        const place = savedPlace(parts[1]);
        await viewRead(parts[1], q.get("p") || (place && !place.finished ? place.panel : "start"));
        return;
      }
      else if (parts[0] === "c" && parts[1]) await viewTitle(parts[1]);
      else if (parts[0] === "w" && parts[1]) await viewWork(decodeURIComponent(parts[1]));
      else await viewShelf();
      scrollTo(0, 0);
      main.focus({ preventScroll: true });
    } catch (err) {
      console.error(err);
      main.innerHTML = `<div class="oops"><h1 class="studio" style="font-size:34px">Something went astray</h1><p>${esc(err.message)}. If you opened this file directly, start the little local server first (see HOW-TO-OPEN.md).</p><p><a class="btn" href="#/">Back to the shelf</a></p></div>`;
    }
  }
  addEventListener("hashchange", route);
  applySettings();
  route();
})();

/* Offline and install support: the service worker keeps the reader and the comics you've opened on the device. */
if ("serviceWorker" in navigator && location.protocol !== "file:") {
  window.addEventListener("load", () => { navigator.serviceWorker.register("sw.js").catch(() => {}); });
}
