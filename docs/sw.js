/* ═══════════════════════════════════════════════════════════
   sw.js · Tablero Elyon
   ═══════════════════════════════════════════════════════════
   Service worker de la app instalable. Hace dos cosas y nada mas:

   1. GUARDA la ultima version del tablero, para que la app abra aunque no
      haya internet (en obra, en el auto, con el wifi caido).

   2. NO la sirve si hay red. La estrategia es "primero la red, el cache
      como respaldo", y en ese orden a proposito: un tablero de indicadores
      que muestra el dato de anteayer sin avisar es peor que uno que no
      abre. Con conexion, siempre se ve lo ultimo que publico el
      actualizador; sin conexion, se ve lo ultimo descargado y la pagina
      muestra el cartel de "sin conexion".

   Lo que NO toca: los pedidos a otros dominios (dolarapi, BCRA, INDEC,
   ArgentinaDatos, el CDN de Chart.js). Esos no se interceptan — se dejan
   pasar al navegador — porque son datos en vivo y guardarlos seria
   justamente mostrar precios viejos como si fueran de hoy.

   Para forzar que todos los navegadores tiren el cache viejo, subir el
   numero de CACHE.
═══════════════════════════════════════════════════════════ */

const CACHE = 'tablero-elyon-v1';

/* Lo minimo para que la app arranque sin red. El index pesa ~750 KB porque
   lleva todos los datos adentro: por eso alcanza con guardarlo a el. */
const ESENCIALES = [
  './',
  './index.html',
  './manifest.webmanifest',
  './iconos/icono-192.png',
  './iconos/icono-512.png',
  './iconos/icono-maskable-512.png',
];

self.addEventListener('install', ev => {
  ev.waitUntil(
    caches.open(CACHE)
      /* addAll falla entero si UN archivo falla; se agregan de a uno para
         que un icono que no este no deje la app sin su respaldo. */
      .then(c => Promise.allSettled(ESENCIALES.map(u => c.add(u))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', ev => {
  ev.waitUntil(
    caches.keys()
      .then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', ev => {
  const req = ev.request;
  if (req.method !== 'GET') return;

  /* Otro dominio = dato en vivo. Que lo maneje el navegador. */
  let url;
  try { url = new URL(req.url); } catch (_) { return; }
  if (url.origin !== self.location.origin) return;

  ev.respondWith((async () => {
    try {
      const red = await fetch(req);
      if (red && red.ok && red.type !== 'opaque') {
        const copia = red.clone();
        caches.open(CACHE).then(c => c.put(req, copia)).catch(() => {});
      }
      return red;
    } catch (err) {
      const guardado = await caches.match(req, { ignoreSearch: true });
      if (guardado) return guardado;
      if (req.mode === 'navigate') {
        const home = await caches.match('./index.html', { ignoreSearch: true });
        if (home) return home;
      }
      throw err;
    }
  })());
});

/* La pagina puede pedir que se active una version nueva sin esperar. */
self.addEventListener('message', ev => {
  if (ev.data === 'actualizar-ya') self.skipWaiting();
});
