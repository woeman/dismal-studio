/* The Dismal Studio service worker.
   The reader itself is saved when you first visit, so it opens without a connection.
   Comic details are fetched fresh when online and fall back to the saved copy offline.
   Panels and fonts are saved the first time they're shown. Bump VERSION when the reader changes. */
const VERSION = "v10";
const SHELL = `dismal-shell-${VERSION}`;
const MEDIA = "dismal-media-2";
const SHELL_FILES = [
  "./", "index.html", "manifest.webmanifest",
  "assets/app.css", "assets/app.js", "assets/fonts.css", "assets/ai-line.js", "assets/ai-lines.json",
  "assets/icons/mark.webp", "assets/icons/favicon-32.png", "assets/icons/icon-192.png", "assets/icons/apple-touch-icon.png",
  "assets/textures/slab.webp",
  "comics/index.json",
];

self.addEventListener("install", (e) => {
  e.waitUntil((async () => {
    const c = await caches.open(SHELL);
    await c.addAll(SHELL_FILES);
    // Save every comic's details too, so the shelf and each title page open offline.
    try {
      const shelf = await (await c.match("comics/index.json")).json();
      await c.addAll(shelf.comics.map((x) => `comics/${encodeURIComponent(x.slug)}/comic.json`));
    } catch { /* not fatal: they're saved as they're opened */ }
    await self.skipWaiting();
  })());
});

self.addEventListener("activate", (e) => {
  e.waitUntil((async () => {
    for (const k of await caches.keys()) if ((k.startsWith("dismal-shell-") && k !== SHELL) || (k.startsWith("dismal-media") && k !== MEDIA)) await caches.delete(k);
    await self.clients.claim();
  })());
});

async function networkFirst(req, cacheName) {
  const cache = await caches.open(cacheName);
  try {
    const res = await fetch(req, { cache: "no-cache" });
    if (res.ok) cache.put(req, res.clone());
    return res;
  } catch (err) {
    const hit = await cache.match(req, { ignoreSearch: true });
    if (hit) return hit;
    throw err;
  }
}

async function cacheFirst(req, cacheName) {
  const cache = await caches.open(cacheName);
  const hit = await cache.match(req);
  if (hit) return hit;
  const res = await fetch(req);
  if (res.ok) cache.put(req, res.clone());
  return res;
}

self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;
  // Originals are whole pages of their own: fetch them fresh, keep a copy for reading offline.
  if (req.mode === "navigate" && url.pathname.includes("/originals/")) {
    e.respondWith(networkFirst(req, SHELL));
    return;
  }
  if (req.mode === "navigate") {
    e.respondWith(networkFirst(new Request(new URL("index.html", self.registration.scope)), SHELL)
      .catch(() => caches.match("index.html")));
    return;
  }
  const path = url.pathname;
  if (/\.(webp|png|jpe?g|woff2)$/.test(path) && !path.includes("/assets/icons/")) {
    e.respondWith(cacheFirst(req, MEDIA));
  } else {
    e.respondWith(networkFirst(req, SHELL));
  }
});
