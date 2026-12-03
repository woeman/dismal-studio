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

  const settings = Object.assign({ textSize: 1, fade: true, motion: true }, store.get("settings", {}));
  function applySettings() {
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
  function applyTheme(theme) {
    const t = theme || DEFAULT_THEME;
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
    const a = c.accent, ink = c.ink, bg = c.bg, bg2 = c.bg2;
    const hatch = (id, col, op) => `<pattern id="${id}" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="5" stroke="${col}" stroke-opacity="${op}" stroke-width="1"/></pattern>`;
    switch (motif) {
      case "gate": return `<svg class="motif" viewBox="0 0 200 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
        <defs>${hatch("h1", ink, .16)}<radialGradient id="g1" cx="50%" cy="62%" r="55%"><stop offset="0" stop-color="${a}" stop-opacity=".95"/><stop offset=".35" stop-color="${a}" stop-opacity=".35"/><stop offset="1" stop-color="${a}" stop-opacity="0"/></radialGradient>
        <linearGradient id="g2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${bg2}"/><stop offset="1" stop-color="#000"/></linearGradient></defs>
        <rect width="200" height="300" fill="url(#g2)"/><rect width="200" height="300" fill="url(#h1)"/>
        <path d="M30 300V118Q30 52 100 40Q170 52 170 118V300Z" fill="#0a0806" stroke="${ink}" stroke-opacity=".5" stroke-width="1.2"/>
        <path d="M58 300V132Q58 84 100 76Q142 84 142 132V300Z" fill="#000"/>
        <ellipse cx="100" cy="230" rx="70" ry="110" fill="url(#g1)"/>
        <rect x="44" y="96" width="112" height="14" fill="none" stroke="${ink}" stroke-opacity=".4"/>
        <g stroke="${ink}" stroke-opacity=".34" stroke-width="1">${[[52,70],[74,96],[99,112],[115,146],[60,82],[86,124],[128,140]].map(([x1,x2], i) => `<line x1="${x1}" y1="${i < 4 ? 101 : 105.5}" x2="${x2}" y2="${i < 4 ? 101 : 105.5}"/>`).join("")}</g>
        <g fill="#000"><path d="M93 268c0-6 3-10 4-10s4 4 4 10v14h-8z"/><circle cx="97" cy="254" r="3"/><path d="M104 270c0-5 2-8 3-8s3 3 3 8v12h-6z"/><circle cx="107" cy="258" r="2.4"/></g>
      </svg>`;
      case "moon": return `<svg class="motif" viewBox="0 0 200 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
        <defs><radialGradient id="m1" cx="62%" cy="26%" r="50%"><stop offset="0" stop-color="#cfe6e1" stop-opacity=".35"/><stop offset="1" stop-color="#cfe6e1" stop-opacity="0"/></radialGradient>
        <linearGradient id="m2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16303a"/><stop offset=".55" stop-color="${bg2}"/><stop offset="1" stop-color="#03080a"/></linearGradient>
        <mask id="mm"><rect width="200" height="300" fill="#fff"/><circle cx="132" cy="70" r="27" fill="#000"/></mask></defs>
        <rect width="200" height="300" fill="url(#m2)"/><rect width="200" height="300" fill="url(#m1)"/>
        <circle cx="122" cy="78" r="30" fill="#f3efe0" mask="url(#mm)"/>
        <circle cx="117" cy="104" r="1.8" fill="#fff"/><circle cx="117" cy="104" r="5" fill="#fff" opacity=".18"/>
        <path d="M40 150q22-18 44-6q8 4 16 2q8-2 16-10q20 2 42-6q-20 14-40 18q-10 2-18 10q-6-6-14-6q-22-4-46-2z" fill="#e9eee9" opacity=".92"/>
        ${[0,1,2,3,4,5,6].map(i => `<path d="M-10 ${214+i*13} q25 -${6-i*.6} 55 0 t55 0 t55 0 t55 0" fill="none" stroke="#cfe6e1" stroke-opacity="${.32 - i*.035}" stroke-width="1"/>`).join("")}
        <path d="M70 244l18-62l2 0l-4 62zM88 182l26 40h-24z" fill="#05090b" opacity=".85"/>
      </svg>`;
      case "ram": return `<svg class="motif" viewBox="0 0 200 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
        <defs><pattern id="mk" width="20" height="14" patternUnits="userSpaceOnUse"><rect width="20" height="14" fill="${a}"/><path d="M1 13V1h11v8H5V5h4" fill="none" stroke="#120c08" stroke-width="1.8"/><path d="M12 13h7V1" fill="none" stroke="#120c08" stroke-width="1.8"/></pattern>
        <radialGradient id="r1" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="${a}" stop-opacity=".18"/><stop offset="1" stop-color="${a}" stop-opacity="0"/></radialGradient></defs>
        <rect width="200" height="300" fill="#120c08"/><rect width="200" height="300" fill="url(#r1)"/>
        <rect y="40" width="200" height="14" fill="url(#mk)"/>
        <g transform="translate(0 16)"><path d="M24 128Q100 64 176 128Q100 192 24 128Z" fill="${a}"/>
        <circle cx="100" cy="128" r="34" fill="#120c08"/><circle cx="100" cy="128" r="22" fill="${a}" opacity=".9"/><circle cx="100" cy="128" r="11" fill="#120c08"/>
        <circle cx="94" cy="121" r="3.5" fill="#f3dfc3"/>
        <path d="M24 128Q100 64 176 128" fill="none" stroke="#120c08" stroke-width="3"/>
        ${[0,1,2,3,4,5,6,7,8].map(i => `<line x1="${40+i*15}" y1="${108 - Math.sin((i/8)*Math.PI)*22}" x2="${36+i*15.5}" y2="${96 - Math.sin((i/8)*Math.PI)*28}" stroke="${a}" stroke-width="2" stroke-linecap="round"/>`).join("")}</g>
      </svg>`;
      case "tripod": return `<svg class="motif" viewBox="0 0 200 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
        <defs><radialGradient id="t1" cx="50%" cy="100%" r="70%"><stop offset="0" stop-color="${a}" stop-opacity=".95"/><stop offset=".45" stop-color="${a}" stop-opacity=".35"/><stop offset="1" stop-color="${a}" stop-opacity="0"/></radialGradient>
        <linearGradient id="t2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d1c1b"/><stop offset="1" stop-color="#050505"/></linearGradient></defs>
        <rect width="200" height="300" fill="url(#t2)"/><rect y="90" width="200" height="160" fill="url(#t1)"/>
        <g stroke="#ecebe6" stroke-opacity=".14" stroke-width=".8">${Array.from({length: 26}, (_, i) => `<line x1="${i*9-20}" y1="0" x2="${i*9+20}" y2="300"/>`).join("")}</g>
        <path d="M162 34l-14 44l11 2l-20 42l5-34l-11-2l12-52z" fill="#f4f1ff" opacity=".88"/><path d="M162 34l-14 44l11 2l-20 42l5-34l-11-2l12-52z" fill="none" stroke="#b9a8ff" stroke-opacity=".5" stroke-width="3" filter="blur(2px)"/>
        <g fill="#050505"><path d="M72 104q28-26 58 0l-4 12h-50z"/>
        <path d="M80 116l-34 128h5l34-122zM100 116l2 128h5l-2-128zM120 116l38 124h5l-38-126z"/>
        <path d="M86 118q-4 30 -14 46q12-14 16-44zM112 118q8 26 20 38q-14-10 -18-38z" opacity=".9"/></g>
        <rect x="88" y="106" width="22" height="3" fill="${a}" opacity=".85"/>
        <path d="M0 250q30-8 50-2t46 0t56-4t48 6v50H0z" fill="#030303"/>
      </svg>`;
      default: return `<svg class="motif" viewBox="0 0 200 300" aria-hidden="true"><rect width="200" height="300" fill="${bg}"/></svg>`;
    }
  }
  function coverHTML(c, big = false) {
    const t = c.theme || DEFAULT_THEME;
    const art = c.cover ? `<img class="cover-art" src="comics/${esc(c.slug)}/${esc(c.cover)}" alt="">` : motifSVG(t.motif, t.colours || DEFAULT_THEME.colours);
    return `<div class="cover${big ? " big" : ""}" style="${coverVars(t)}">
      ${art}
      ${c.sampler ? '<span class="c-flag">Sampler</span>' : ""}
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
  async function viewShelf() {
    applyTheme(null);
    body.dataset.view = "shelf";
    document.title = STUDIO;
    const list = await loadShelf();
    const items = await Promise.all(list.comics.map((e) => loadComic(e.slug).catch(() => null)));
    const books = items.filter(Boolean);
    main.innerHTML = `
      <div class="wrap">
        <header class="shelf-head fade-up">
          <img class="studio-mark" src="assets/icons/icon.svg" alt="" width="84" height="84">
          <h1 class="studio"><span class="the">The</span>Dismal Studio</h1>
          <p class="shelf-sub">Comics adapted from great stories that belong to everyone.</p>
        </header>
        <section aria-labelledby="shelf-label" class="fade-up" style="animation-delay:.12s">
          <div class="rule shelf-label" id="shelf-label"><span>${esc(list.shelfTitle || "The shelf")}</span></div>
          <ul class="shelf">
            ${books.map((c) => `<li><a class="book" href="#/c/${esc(c.slug)}">${coverHTML(c)}<h2 class="book-title">${esc(c.title)}</h2><p class="book-by">${esc((c.theme && c.theme.tagline) || c.author)} · ${c.panels.length} panels</p></a></li>`).join("")}
          </ul>
        </section>
        <footer class="shelf-foot">
          <nav><a class="btn" href="#/about">About these comics</a><button class="btn" type="button" data-open="settings">Settings</button></nav>
          <p>${esc(STUDIO)} · Stories from the public domain · Artwork made with AI</p>
        </footer>
      </div>`;
    bindCommon();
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
      <a class="icon-btn back-link" href="#/" aria-label="Back to the shelf">${ICON.back}</a>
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
          <span class="label" id="ts-l">Text size</span>
          <div class="seg" role="group" aria-labelledby="ts-l">${sizes.map(([v, l], i) => `<button type="button" class="a${i + 1}" data-ts="${v}" aria-pressed="${Math.abs(settings.textSize - v) < .01}">${l}</button>`).join("")}</div>
          <div class="preview words"><div class="caption">The words in every caption and bubble change size.</div><div class="bubble">Like this!</div></div>
        </div>
        <div class="setting"><div class="switch-row"><span class="label" id="fade-l" style="margin:0">Words fade in as each panel arrives</span><button type="button" class="switch" role="switch" data-toggle="fade" aria-labelledby="fade-l" aria-checked="${settings.fade}"></button></div></div>
        <div class="setting"><div class="switch-row"><span class="label" id="mo-l" style="margin:0">Moving backgrounds</span><button type="button" class="switch" role="switch" data-toggle="motion" aria-labelledby="mo-l" aria-checked="${settings.motion}"></button></div>
          <span class="hint">Embers, fog and rain either side of the page. Your device's reduce-motion setting always switches these off.</span></div>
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

  /* ---------- The reader ---------- */
  const Reader = (() => {
    let comic = null, io = null, ro = null, saveT = 0, current = null, lastY = 0, quietUntil = 0;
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
    function speakerName(c, id) { return (c.speakers && c.speakers[id]) || id || ""; }
    function panelHTML(c, p, n) {
      const top = [], bottom = [], over = [], insc = [];
      let inscBox = null;
      let order = 0;
      p.words.forEach((w, wi) => {
        const b = w.box || {};
        const i = order++;
        const text = esc(w.text).replace(/ \/ /g, "\n");
        if (w.type === "caption") {
          const html = `<div class="caption w" data-band="${b.band || "top"}" data-voice="${esc(w.voice || "narrator")}" style="--x:${b.x ?? 3}%;--w:${b.w ?? 67}%;--i:${i}">${text}</div>`;
          (b.band === "bottom" ? bottom : top).push(html);
        } else if (w.type === "speech") {
          over.push(`<div class="bubble w" data-w="${wi}" style="--x:${b.x ?? 5}%;--y:${b.y ?? 5}%;--w:${b.w ?? 46}%;--i:${i}"><span class="sr">${esc(speakerName(c, w.speaker))}${w.offPanel ? ", off panel" : ""}: </span>${text}</div>`);
        } else if (w.type === "inscription") {
          const all = p.words.filter((x) => x.type === "inscription");
          const last = all.length > 1 && all[all.length - 1] === w;
          insc.push(`<div class="inscription w${last ? " final" : ""}" style="--i:${i}">${insc.length ? "" : '<span class="sr">Carved in the stone: </span>'}${text}</div>`);
          if (!inscBox) inscBox = b;
        } else if (w.type === "sfx") {
          over.push(`<div class="sfx w" style="--x:${b.x ?? 52}%;--y:${b.y ?? 44}%;--r:${b.rotate ?? -7}deg;--i:${i}"><span class="sr">Sound: </span>${text}</div>`);
        }
      });
      if (insc.length) over.push(`<div class="insc" style="--x:${inscBox.x ?? 6}%;--y:${inscBox.y ?? 30}%;--w:${inscBox.w ?? 88}%">${insc.join("")}</div>`);
      return `<figure class="panel" id="${esc(p.id)}" data-n="${n}">
        <div class="panel-inner words">
          ${top.length ? `<div class="cap-band top">${top.join("")}</div>` : ""}
          <div class="stage" style="--ar:${aspect(p)}">
            ${artHTML(c, p, n)}
            <div class="overlay"><svg class="tails under" aria-hidden="true"></svg>${over.join("")}<svg class="tails over" aria-hidden="true"></svg></div>
          </div>
          ${bottom.length ? `<div class="cap-band bottom">${bottom.join("")}</div>` : ""}
        </div>
      </figure>`;
    }

    /* Bubble tails: drawn as a curved wedge from the oval's edge to the speaker */
    function drawTails(fig) {
      const p = comic.panels.find((x) => x.id === fig.id);
      if (!p) return;
      const ov = fig.querySelector(".overlay");
      const W = ov.clientWidth, H = ov.clientHeight;
      if (!W || !H) return;
      const under = ov.querySelector(".tails.under"), over = ov.querySelector(".tails.over");
      under.setAttribute("viewBox", `0 0 ${W} ${H}`); over.setAttribute("viewBox", `0 0 ${W} ${H}`);
      let u = "", o = "";
      $$(".bubble", ov).forEach((el) => {
        const w = p.words[+el.dataset.w];
        if (!w || !w.tail) return;
        const bx = el.offsetLeft, by = el.offsetTop, bw = el.offsetWidth, bh = el.offsetHeight;
        const cx = bx + bw / 2, cy = by + bh / 2, rx = bw / 2, ry = bh / 2;
        const tx = w.tail.x / 100 * W, ty = w.tail.y / 100 * H;
        const ang = Math.atan2((ty - cy) / ry, (tx - cx) / rx);
        const dist = Math.hypot((tx - cx) / rx, (ty - cy) / ry);
        if (dist < 1.05) return;
        const spread = clamp(.32 * (Math.min(rx, ry) / Math.max(rx, ry)) + .12, .14, .34);
        const pt = (a, k) => [cx + Math.cos(a) * rx * k, cy + Math.sin(a) * ry * k];
        const [x1, y1] = pt(ang - spread, .985), [x2, y2] = pt(ang + spread, .985);
        const [i1x, i1y] = pt(ang - spread * .8, .86), [i2x, i2y] = pt(ang + spread * .8, .86);
        const bend = .22;
        const mx = (x1 + tx) / 2 + (ty - y1) * bend * .3, my = (y1 + ty) / 2 - (tx - x1) * bend * .3;
        const nx = (x2 + tx) / 2 + (ty - y2) * bend * .3, ny = (y2 + ty) / 2 - (tx - x2) * bend * .3;
        const i = el.style.getPropertyValue("--i");
        u += `<path style="--i:${i}" d="M${x1.toFixed(1)} ${y1.toFixed(1)} Q${mx.toFixed(1)} ${my.toFixed(1)} ${tx.toFixed(1)} ${ty.toFixed(1)} Q${nx.toFixed(1)} ${ny.toFixed(1)} ${x2.toFixed(1)} ${y2.toFixed(1)} Z"/>`;
        o += `<path style="--i:${i}" d="M${i1x.toFixed(1)} ${i1y.toFixed(1)} L${x1.toFixed(1)} ${y1.toFixed(1)} Q${mx.toFixed(1)} ${my.toFixed(1)} ${tx.toFixed(1)} ${ty.toFixed(1)} Q${nx.toFixed(1)} ${ny.toFixed(1)} ${x2.toFixed(1)} ${y2.toFixed(1)} L${i2x.toFixed(1)} ${i2y.toFixed(1)} Z" transform="translate(0 0)"/>`;
      });
      under.innerHTML = u; over.innerHTML = o;
    }
    /* Keep bubbles from sitting on top of each other when text is large */
    function separate(fig) {
      const bubbles = $$(".bubble", fig);
      bubbles.forEach((b) => (b.style.marginTop = "0px"));
      for (let i = 1; i < bubbles.length; i++) {
        const a = bubbles[i - 1], b = bubbles[i];
        const overlapX = !(a.offsetLeft + a.offsetWidth < b.offsetLeft || b.offsetLeft + b.offsetWidth < a.offsetLeft);
        const need = a.offsetTop + a.offsetHeight - b.offsetTop + 6;
        if (overlapX && need > 0) b.style.marginTop = need + "px";
      }
    }
    function layout(fig) { separate(fig); drawTails(fig); }
    function relayout() { $$(".panel").forEach(layout); }

    function render(c, startAt) {
      comic = c;
      body.dataset.view = "read";
      document.title = `${c.title} · ${STUDIO}`;
      main.innerHTML = `
        <div class="progress" aria-hidden="true"></div>
        <header class="bar" role="banner">
          <a class="icon-btn" href="#/c/${esc(c.slug)}" aria-label="Back to the title page">${ICON.back}</a>
          <div class="bar-title">${esc(c.title)}</div>
          <button class="icon-btn" type="button" data-open="settings" aria-label="Settings and text size">${ICON.type}</button>
          <button class="icon-btn" type="button" data-open="contents" aria-label="Contents">${ICON.list}</button>
        </header>
        <article class="story" aria-label="${esc(c.title)}">
          <header class="opening">
            <div class="o-series">${esc(c.series)}</div>
            <h1>${esc(c.title)}</h1>
            <p class="o-by">${esc(c.author)}</p>
            <p class="o-src">${esc(c.source)}</p>
            <div class="scroll-cue" aria-hidden="true">Scroll<i></i></div>
          </header>
          <div class="panels">${c.panels.map((p, i) => panelHTML(c, p, i + 1)).join("")}</div>
          <footer class="ending">
            <div class="rule" aria-hidden="true">✦</div>
            <p class="fin">Finis</p>
            <p>${c.sampler ? "That's the end of this sampler scene. The full comic comes later." : "The end."}</p>
            <div class="t-actions" style="margin-top:28px">${nextHTML(c)}<a class="btn" href="#/">Back to the shelf</a></div>
          </footer>
        </article>
        <div class="where" aria-live="polite"></div>
        ${contentsHTML(c, startAt)}`;
      bindCommon();
      // Tap the page to show or hide the top bar, as in most reading apps
      $(".story").addEventListener("click", (e) => { if (e.target.closest("a, button")) return; const bar = $(".bar"); if (bar) bar.classList.toggle("hide"); });
      const panels = $$(".panel");
      ro = new ResizeObserver((entries) => entries.forEach((e) => layout(e.target.closest(".panel"))));
      panels.forEach((f) => ro.observe(f.querySelector(".stage")));
      io = new IntersectionObserver((entries) => {
        entries.forEach((e) => { if (e.isIntersecting && e.intersectionRatio > .35) e.target.classList.add("seen"); });
      }, { threshold: [0, .35, .6] });
      panels.forEach((f) => io.observe(f));
      if (!settings.fade) panels.forEach((f) => f.classList.add("seen"));
      document.fonts && document.fonts.ready.then(relayout);
      requestAnimationFrame(() => { relayout(); if (startAt && startAt !== "start") goTo(startAt, false); else scrollTo(0, 0); onScroll(); });
      addEventListener("scroll", onScroll, { passive: true });
    }
    function nextHTML(c) {
      if (!shelf) return "";
      const i = shelf.comics.findIndex((e) => e.slug === c.slug);
      const nxt = shelf.comics[(i + 1) % shelf.comics.length];
      if (!nxt || nxt.slug === c.slug) return "";
      const nc = comics[nxt.slug];
      return `<a class="btn primary" href="#/c/${esc(nxt.slug)}">Next: ${esc(nc ? nc.title : "the next comic")}</a>`;
    }
    function goTo(id, smooth) {
      const el = document.getElementById(id);
      if (!el) return;
      const y = el.getBoundingClientRect().top + scrollY - (innerHeight > 700 ? 90 : 70);
      quietUntil = performance.now() + 1200;
      scrollTo({ top: y, behavior: smooth && !reduceMotion() ? "smooth" : "auto" });
    }
    function onScroll() {
      if (body.dataset.view !== "read" || !comic) return;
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
        if (where) { where.innerHTML = `Panel <b>${n}</b> of ${comic.panels.length}`; where.classList.toggle("hide", scrollY < 120); }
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
      if (io) io.disconnect(); if (ro) ro.disconnect(); io = ro = null; comic = null; current = null;
      document.documentElement.style.removeProperty("--depth");
    }
    return { render, teardown, goTo, relayout };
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
      if (parts[0] === "about") await viewAbout();
      else if (parts[0] === "c" && parts[1] && parts[2] === "read") {
        const place = savedPlace(parts[1]);
        await viewRead(parts[1], q.get("p") || (place && !place.finished ? place.panel : "start"));
        return;
      }
      else if (parts[0] === "c" && parts[1]) await viewTitle(parts[1]);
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
