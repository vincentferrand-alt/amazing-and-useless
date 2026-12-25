// Futilissime sans connexion : le réseau d'abord, la copie gardée sur l'appareil sinon.
const CACHE = 'futilissime-1';
const BASE = ['./', 'trouvailles.json', 'manifest.webmanifest', 'images/icone-ronde.svg', 'images/icone-180.png', 'images/icone-192.png'];

async function garderPolices(cache) {
  const page = await (await cache.match('./')).text();
  const lien = page.match(/https:\/\/fonts\.googleapis\.com\/css2[^"]+/);
  if (!lien) return;
  const url = lien[0].replace(/&amp;/g, '&');
  const css = await fetch(url);
  await cache.put(url, css.clone());
  const fichiers = (await css.text()).match(/https:\/\/fonts\.gstatic\.com\/[^)]+/g) || [];
  await Promise.all([...new Set(fichiers)].map(f => cache.add(f).catch(() => {})));
}

self.addEventListener('install', e => e.waitUntil((async () => {
  const cache = await caches.open(CACHE);
  await cache.addAll(BASE.map(u => new Request(u, { cache: 'reload' })));
  await garderPolices(cache).catch(() => {});
  await self.skipWaiting();
})()));

self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const nom of await caches.keys()) if (nom.startsWith('futilissime-') && nom !== CACHE) await caches.delete(nom);
  await self.clients.claim();
})()));

self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET') return;
  if (/^fonts\.(googleapis|gstatic)\.com$/.test(url.hostname)) {
    e.respondWith(caches.match(e.request.url).then(r => r || fetch(e.request)));
    return;
  }
  if (url.origin !== location.origin || !url.pathname.startsWith(new URL(registration.scope).pathname)) return;
  e.respondWith((async () => {
    const cache = await caches.open(CACHE);
    const page = e.request.mode === 'navigate' && /\/(index\.html)?$/.test(url.pathname);
    const cle = page ? './' : url.origin + url.pathname;
    const copie = await cache.match(cle);
    const reseau = fetch(e.request).then(async r => { if (r.ok) await cache.put(cle, r.clone()); return r; });
    if (!copie) return reseau;
    // Réseau absent ou trop lent, comme dans un avion : on sert la copie après 4 secondes.
    reseau.catch(() => {});
    return Promise.race([reseau.catch(() => copie), new Promise(ok => setTimeout(() => ok(copie), 4000))]);
  })());
});
