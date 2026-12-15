# -*- coding: utf-8 -*-
"""Convierte el tablero en app instalable (PWA): manifiesto, iconos,
service worker y el cartel de "sin conexion"."""
import io, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(BASE, n)


def leer(n):
    return io.open(P(n), encoding="utf-8", newline="").read()


def escribir(n, s):
    assert "\r\n" not in s, "%s no deberia tener CRLF" % n
    with io.open(P(n), "w", encoding="utf-8", newline="") as f:
        f.write(s)


def rep(s, viejo, nuevo, donde):
    assert s.count(viejo) == 1, "en %s no encontre (o hay mas de uno): %r" % (donde, viejo[:90])
    return s.replace(viejo, nuevo)


h = leer("tablero_elyon.html")
if "manifest.webmanifest" in h:
    print("[=] el tablero ya era instalable")
    sys.exit(0)

# ───────────── 1. head ─────────────
h = rep(h,
        '''<meta name="viewport" content="width=device-width, initial-scale=1.0">''',
        '''<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">

<!-- ─── APP INSTALABLE ───────────────────────────────────────────────
     Con esto Chrome y Edge ofrecen "Instalar" y el tablero queda como una
     app: icono propio, ventana sin barra del navegador y arranque sin
     internet. Los archivos (manifest, sw.js, iconos/) viven en docs/, que
     es lo que publica GitHub Pages: la app es la MISMA pagina que actualiza
     el .bat, no una copia, asi que se actualiza sola.

     En la version portable (file://) estos enlaces no resuelven y el
     service worker no se registra. Es correcto: el portable es un archivo
     suelto para mandar por mail, no una app. -->
<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#111111">
<link rel="icon" type="image/png" sizes="32x32" href="iconos/icono-32.png">
<link rel="apple-touch-icon" href="iconos/icono-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black">
<meta name="apple-mobile-web-app-title" content="Tablero Elyon">''',
        "head")

# ───────────── 2. CSS del cartel ─────────────
h = rep(h,
        '''body {
  font-family: 'Segoe UI', Arial, sans-serif;
  background: #111;''',
        '''/* ─── SIN CONEXIÓN ───────────────────────────────────────────
   Instalado como app, el tablero abre igual sin internet con lo último
   que se descargó. Eso es útil sólo si se dice: un tablero que muestra el
   dólar de anteayer como si fuera el de hoy es peor que uno que no abre. */
#sin-conexion {
  position: fixed; left: 50%; transform: translateX(-50%);
  bottom: calc(14px + env(safe-area-inset-bottom, 0px));
  z-index: 300; display: none;
  background: var(--gris-osc); border: 1px solid var(--ambar);
  border-left: 3px solid var(--ambar); border-radius: 8px;
  padding: 8px 14px; font-size: 11px; color: var(--ambar);
  box-shadow: 0 6px 20px -6px rgba(0,0,0,.8); max-width: 92vw;
}
#sin-conexion b { color: #fff; }

body {
  font-family: 'Segoe UI', Arial, sans-serif;
  background: #111;''',
        "css")

# ───────────── 3. markup + registro ─────────────
h = rep(h,
        '''</script>
</body>
</html>''',
        '''</script>

<div id="sin-conexion" role="status" aria-live="polite">
  <b>Sin conexión.</b> Estás viendo la última versión que se descargó.
</div>

<script>
/* ═══════════════════════════════════════════
   APP INSTALABLE

   El service worker guarda la última versión del tablero para que la app
   abra sin internet, pero sirve SIEMPRE la de la red cuando hay: primero
   la red, el cache como respaldo. Ver sw.js.

   Sólo se registra sobre https. Abierto como archivo suelto (file://), que
   es como funciona tablero_elyon_portable.html, los service workers no
   existen y registrarlo tiraría un error en consola sin ningún motivo.
   ═══════════════════════════════════════════ */
(function () {
  var cartel = document.getElementById('sin-conexion');
  function estado() {
    if (cartel) cartel.style.display = navigator.onLine ? 'none' : 'block';
  }
  window.addEventListener('online', estado);
  window.addEventListener('offline', estado);
  estado();

  if ('serviceWorker' in navigator && location.protocol === 'https:') {
    window.addEventListener('load', function () {
      navigator.serviceWorker.register('sw.js').catch(function () {
        /* Sin service worker el tablero anda igual: pierde el arranque sin
           internet, nada mas. No vale la pena molestar con un cartel. */
      });
    });
  }
})();
</script>
</body>
</html>''',
        "cartel y registro")

escribir("tablero_elyon.html", h)
print("[OK] tablero_elyon.html")

# ───────────── 4. verificar.py: que los archivos de la app no falten ─────────────
v = leer("verificar.py")
if "revisar_app" not in v:
    v = rep(v,
            '''def main():
    print("=" * 62)''',
            '''def revisar_app():
    """Los archivos que hacen instalable al tablero viven en docs/ y no los
    regenera nadie: si falta uno, la app deja de ofrecerse para instalar o
    deja de abrir sin internet, y no hay ningun error que lo delate."""
    print("\\n> app instalable (docs/)")
    faltan = [a for a in ("manifest.webmanifest", "sw.js",
                          "iconos/icono-192.png", "iconos/icono-512.png",
                          "iconos/icono-maskable-512.png")
              if not os.path.exists(os.path.join(BASE_DIR, "docs", a))]
    if faltan:
        avi("faltan en docs/: %s. El tablero sigue andando como pagina, "
            "pero no se puede instalar como app" % ", ".join(faltan))
        return

    gen = os.path.join(BASE_DIR, "docs", "index.html")
    if os.path.exists(gen):
        html = open(gen, encoding="utf-8", errors="replace").read()
        if "manifest.webmanifest" not in html:
            avi("docs/index.html no enlaza el manifiesto: no se va a ofrecer "
                "para instalar")
            return
    ok("manifiesto, service worker e iconos en su lugar")


def main():
    print("=" * 62)''',
            "verificar (funcion)")
    v = rep(v,
            """    revisar_escala_uocra()
    revisar_html()""",
            """    revisar_escala_uocra()
    revisar_html()
    revisar_app()""",
            "verificar (main)")
    escribir("verificar.py", v)
    print("[OK] verificar.py")

for marca in ["manifest.webmanifest", "sin-conexion", "serviceWorker"]:
    assert marca in h, "falta " + marca
print("    controles ok")
