#!/usr/bin/env python3
"""
update_cac_cache.py - Tablero Gestion Grupo Elyon
=====================================================
Lee el Excel local del Indice CAC (Camara Argentina de la Construccion /
INDEC, serie "Indicador de la variacion del costo de un edificio tipo en
Capital Federal") y regenera cac_cache.js con la serie completa correcta,
para que tablero_elyon.html la cargue automaticamente sin depender del
arrastrar-y-soltar manual ni de datos embebidos desactualizados.

DE DONDE SALE EL DATO
---------------------
De la pagina del indice CAC de CIFRAS ON LINE. La CAC no publica API.
Lo que hay en esa pagina, a septiembre de 2026, es:

  - el informe del mes, como revista de issuu y como PDF en Drive: sirve
    para leerlo, no para automatizar;
  - el boton "Años anteriores", que apunta a una planilla de Google con la
    serie historica. Google la entrega en xlsx por una URL de exportacion,
    sin login, mientras siga compartida por link.

El script intenta bajar esa planilla (--descargar, encendido en los .bat) y
SOLO reemplaza el Excel local si lo que bajo parsea bien y llega mas lejos
en el tiempo. Si trae lo mismo, o menos, lo descarta y sigue con el local.
El Excel viejo nunca se pierde: queda en _cac_backup.

Por eso el circuito manual sigue valiendo y es el plan B:

  1. Se baja el Excel de la serie historica y se deja en esta carpeta,
     pisando el anterior (o con otro nombre que tenga "CAC" o "Indicador":
     el script agarra el mas reciente).
  2. El script lo lee y regenera cac_cache.js.

Si el Excel no cambio, el script lo dice y no toca nada. Si quedo atrasado,
lo avisa al final con el mes y los dias de retraso.

Ojo con una cosa: que la planilla de Google este publicada no garantiza que
este al dia. Si mes a mes el log dice "[SIN NOVEDAD] cifrasonline sigue en
<mes viejo>", quiere decir que alla no la actualizan y hay que seguir
cargando el Excel a mano. El aviso de atraso al final del script avisa igual.

COMO EJECUTAR
-------------
  1. Corre:
        python update_cac_cache.py
     (o el paso 3 de 2-ACTUALIZAR-TABLERO.bat, que lo llama solo)
  2. Refresca tablero_elyon.html en el navegador (Ctrl+F5).

  Para probar solo la descarga, sin tocar el tablero:
        8-PROBAR-DESCARGA-CAC.bat
     (es  python update_cac_cache.py --descargar)

Que hace distinto de la carga manual anterior
----------------------------------------------
El array de datos embebidos que traia el tablero (CAC_EMBEDDED) tenia un
error sistematico: el valor de "CAC General" (Costo de Construccion)
estaba desplazado UN MES hacia adelante respecto de Materiales y Mano de
Obra (por ejemplo, marzo mostraba el General de abril). Este script arma
cada registro mensual leyendo, dentro del mismo bloque de 3 filas del
Excel del INDEC, la fila que esta INMEDIATAMENTE ANTES de la fecha
("Costo de Construccion") y la que esta INMEDIATAMENTE DESPUES
("Mano de Obra") -- que es la estructura real verificada sobre el
archivo fuente.

Tambien limpia valores mal cargados en el Excel original (por ejemplo,
celdas de texto tipo "f58,3" en lugar de 58.3) en vez de descartarlos
como N/D.

ESTRUCTURA DEL EXCEL CAC (INDEC/CAMARCO) -- verificada sobre el archivo real
----------------------------------------------------------------------------
Cada mes ocupa 3 filas consecutivas:
    fila i   : [D="Costo de Construccion"] [F=indice General del mes]
    fila i+1 : [B=fecha (1er dia del mes)] [D="Materiales"] [F=indice Materiales]
    fila i+2 : [D="Mano de Obra"]          [F=indice Mano de Obra]

Columnas (0-based, segun pandas/openpyxl con header=None):
    A=0  B=1(fecha)  C=2  D=3(denominacion)  E=4  F=5(indice)  G=6(var. %)
"""

import json
import os
import re
import shutil
import sys
import urllib.request
from datetime import datetime

import pandas as pd

# -- CONFIGURACION ------------------------------------------------------
# Carpeta del tablero (donde vive este script, tablero_elyon.html y el Excel)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Nombre exacto conocido del archivo. Si no existe, se busca automaticamente
# cualquier .xls/.xlsx que contenga "cac" o "indicador" en el nombre dentro
# de esta carpeta (por si el usuario lo re-descarga con otro nombre cada mes).
CAC_XLS_DEFAULT = os.path.join(BASE_DIR, "Indicador CAC_serie histórica.xls")

CACHE_JS_PATH = os.path.join(BASE_DIR, "cac_cache.js")

# -- DESCARGA AUTOMATICA (CIFRAS ON LINE) --------------------------------
CIFRAS_PAGINA = "https://www.cifrasonline.com.ar/indice-cac/"
# Ultimo link conocido, por si la pagina cambia de estructura y no se puede
# leer el href. Es el plan B, no el camino principal.
CIFRAS_FALLBACK = ("https://www.cifrasonline.com.ar/wp-content/uploads/2025/01/"
                   "Indicador-CAC_serie-historica-2024-actualizada.xls")
BACKUP_DIR = os.path.join(BASE_DIR, "_cac_backup")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
TIMEOUT = 45

COL_FECHA = 1   # B
COL_DEN = 3     # D
COL_IDX = 5     # F


# -- DESCARGA DESDE CIFRAS ON LINE ---------------------------------------
def _abrir(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "*/*",
        "Referer": "https://www.cifrasonline.com.ar/",
    })
    return urllib.request.urlopen(req, timeout=TIMEOUT)


def buscar_links_excel():
    """Todos los Excel candidatos de la pagina del indice CAC, del mas
    prometedor al menos.

    Se devuelven varios y no uno solo porque la pagina mezcla el archivo
    "Años anteriores" (que corta en 2024) con el de la serie al dia, y por el
    nombre no siempre se distinguen. En vez de adivinar, se bajan y se elige
    por el contenido: gana el que llega mas lejos en el tiempo."""
    try:
        with _abrir(CIFRAS_PAGINA) as r:
            html = r.read().decode("utf-8", errors="ignore")
    except Exception as e:
        print("     [AVISO] No se pudo abrir " + CIFRAS_PAGINA + " (" + str(e) + ").")
        return [CIFRAS_FALLBACK]

    urls = re.findall(r'href=["\']([^"\']+\.xlsx?)["\']', html, re.I)
    # normalizar links relativos
    urls = [u if u.startswith("http") else ("https://www.cifrasonline.com.ar" + u
            if u.startswith("/") else "https://www.cifrasonline.com.ar/" + u)
            for u in urls]

    def puntaje(u):
        n = u.lower()
        p = 0
        if "serie" in n and ("histor" in n or "hist%c3%b3r" in n): p += 10
        if "cac" in n or "indicador" in n: p += 5
        if "actualizada" in n: p += 2
        return p

    urls = [u for u in dict.fromkeys(urls) if puntaje(u) > 0]
    urls.sort(key=puntaje, reverse=True)

    # Desde 2026 la pagina dejo de publicar el .xls directo. La serie quedo en
    # una planilla de Google, en el boton "Años anteriores"; el informe del mes
    # es una revista de issuu y un PDF en Drive, que no sirven para esto.
    # Google entrega la planilla en xlsx por una URL de exportacion, sin login,
    # mientras el archivo siga compartido por link.
    hojas = re.findall(r"docs\.google\.com/spreadsheets/d/([A-Za-z0-9_-]{20,})", html)
    hojas = ["https://docs.google.com/spreadsheets/d/" + h + "/export?format=xlsx"
             for h in dict.fromkeys(hojas)]

    candidatos = hojas + urls
    if not candidatos:
        print("     [AVISO] La pagina no expuso ningun Excel reconocible; se usa el link conocido.")
        return [CIFRAS_FALLBACK]
    return candidatos[:4]


def _extension_real(path):
    """.xls / .xlsx segun los primeros bytes, no segun la URL.

    Hace falta porque la URL de exportacion de Google no termina en .xlsx, y
    porque un link roto suele devolver un HTML de error con cara de Excel."""
    with open(path, "rb") as f:
        firma = f.read(8)
    if firma[:4] == b"PK\x03\x04":
        return ".xlsx"
    if firma == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
        return ".xls"
    return None


def _serie(path):
    """{'AAAA-MM': (general, materiales, mano de obra)} de un Excel del CAC."""
    try:
        registros, _, _ = parse_cac(read_raw(path))
    except Exception:
        return None
    return {r["fecha"].strftime("%Y-%m"): (r["gen"], r["mat"], r["mo"])
            for r in registros}


def _control_cruzado(path_local, path_bajado, bajado_viejo=False):
    """Compara los meses que estan en los dos archivos.

    Sirve para el caso habitual: cifrasonline va un mes atras, asi que lo que
    se bajo no reemplaza nada. Pero ese archivo es la fuente oficial, y el
    local lo cargamos a mano: si un mes no coincide, el error esta de nuestro
    lado y conviene enterarse ahora y no dentro de seis meses.

    bajado_viejo marca que lo descargado llega a un mes anterior al nuestro:
    entonces es una foto vieja de la serie y una diferencia puede ser,
    simplemente, una revision que la camara hizo despues."""
    a, b = _serie(path_local), _serie(path_bajado)
    if not a or not b:
        return
    comunes = sorted(set(a) & set(b))
    if not comunes:
        return

    etiquetas = ("general", "materiales", "mano de obra")
    difs = []
    for m in comunes:
        for i, (x, y) in enumerate(zip(a[m], b[m])):
            if x is None or y is None:
                continue
            # Tolerancia de un decimal: el Excel publica con un decimal y el
            # redondeo puede diferir en la ultima cifra.
            if abs(x - y) > 0.05:
                difs.append("       %s %-12s vos %s / cifrasonline %s"
                            % (m, etiquetas[i], x, y))

    if difs:
        print("     [OJO] %d valor(es) no coinciden entre tu Excel y el de cifrasonline:"
              % len(difs))
        for d in difs[:12]:
            print(d)
        if len(difs) > 12:
            print("       ...y %d mas." % (len(difs) - 12))
        if bajado_viejo:
            print("       OJO: lo que se bajo llega hasta %s y tu Excel hasta %s,"
                  % (max(b), max(a)))
            print("       asi que es una foto mas vieja de la serie. El CAC revisa")
            print("       meses ya publicados (paso con junio y julio de 2026), y una")
            print("       planilla que no se actualizo desde entonces va a diferir sin")
            print("       que nadie se haya equivocado.")
        print("       %s uno de los dos esta mal, y no siempre es el tuyo:"
              % ("Si no es eso," if bajado_viejo else "Entonces"))
        print("       el 20/10/2026 la planilla de cifrasonline traia 7423,2 de mano")
        print("       de obra en mayo cuando la serie encadenada da 17423,2, un 1 que")
        print("       se les perdio. Mira la variacion del mes contra los meses")
        print("       vecinos: el valor bueno es el que no rompe la serie.")
    else:
        print("     [OK] Los %d meses en comun coinciden con el archivo de la camara."
              % len(comunes))


def _nombre_visible(url):
    """Un nombre corto para el log. La URL de Google no termina en el archivo."""
    if "docs.google.com/spreadsheets" in url:
        return "planilla de Google (Años anteriores)"
    return url.rsplit("/", 1)[-1]


def _resumen(path):
    """(cantidad de meses, ultimo mes) de un Excel del CAC. None si no parsea."""
    try:
        registros, _, _ = parse_cac(read_raw(path))
    except SystemExit:
        return None
    except Exception:
        return None
    if not registros:
        return None
    return len(registros), registros[-1]["fecha"]


def intentar_descarga():
    """Baja el Excel de cifrasonline y reemplaza el local SOLO si el nuevo
    parsea bien y no es peor que el que ya esta. Cualquier problema termina
    en un aviso y se sigue con el Excel de siempre."""
    print("Buscando la serie historica del CAC en cifrasonline...")

    mejor_tmp, mejor_ext, nuevo = None, None, None
    # Un temporal por candidato. Compartir el nombre hacia que descartar uno
    # borrara el archivo del que iba ganando.
    for i, url in enumerate(buscar_links_excel()):
        print("     Probando: " + _nombre_visible(url))
        crudo = os.path.join(BASE_DIR, "_cac_descarga_%d.tmp" % i)
        try:
            with _abrir(url) as r, open(crudo, "wb") as f:
                shutil.copyfileobj(r, f)
        except Exception as e:
            print("       no se pudo bajar: " + str(e))
            if os.path.exists(crudo):
                os.remove(crudo)
            continue

        tam = os.path.getsize(crudo)
        if tam < 10000:
            print("       pesa %d bytes: no parece el Excel." % tam)
            os.remove(crudo)
            continue

        ext = _extension_real(crudo)
        if not ext:
            print("       no es un Excel (puede ser un PDF o una pagina de error).")
            os.remove(crudo)
            continue

        tmp = os.path.join(BASE_DIR, "_cac_descarga_%d%s" % (i, ext))
        if os.path.exists(tmp):
            os.remove(tmp)
        os.rename(crudo, tmp)

        r = _resumen(tmp)
        if not r:
            print("       no tiene la estructura del CAC.")
            os.remove(tmp)
            continue

        print("       %d meses, hasta %s" % (r[0], r[1].strftime("%Y-%m")))
        if nuevo is None or r[1] > nuevo[1]:
            if mejor_tmp and mejor_tmp != tmp and os.path.exists(mejor_tmp):
                os.remove(mejor_tmp)
            mejor_tmp, mejor_ext, nuevo = tmp, ext, r
        elif tmp != mejor_tmp and os.path.exists(tmp):
            os.remove(tmp)

    if not nuevo:
        print("     [AVISO] Ningun Excel de la pagina sirvio. Se sigue con el local.")
        return
    tmp, ext = mejor_tmp, mejor_ext

    actual = find_cac_excel()
    viejo = _resumen(actual) if actual else None

    if viejo:
        if nuevo[1] < viejo[1] or nuevo[0] < viejo[0]:
            print("     [AVISO] Lo bajado es PEOR que lo que ya tenes ("
                  + nuevo[1].strftime("%Y-%m") + " / " + str(nuevo[0]) + " meses, contra "
                  + viejo[1].strftime("%Y-%m") + " / " + str(viejo[0]) + "). Se descarta.")
            _control_cruzado(actual, tmp, bajado_viejo=True)
            os.remove(tmp)
            return
        if nuevo[1] == viejo[1]:
            print("     [SIN NOVEDAD] cifrasonline sigue en " + nuevo[1].strftime("%Y-%m")
                  + ", igual que tu Excel. No se reemplaza nada.")
            _control_cruzado(actual, tmp)
            os.remove(tmp)
            return

    # A partir de aca el archivo nuevo es mejor: se guarda el viejo y se pisa.
    if actual and os.path.exists(actual):
        os.makedirs(BACKUP_DIR, exist_ok=True)
        destino_bkp = os.path.join(
            BACKUP_DIR,
            datetime.now().strftime("%Y%m%d_%H%M%S_") + os.path.basename(actual))
        shutil.move(actual, destino_bkp)
        print("     Excel anterior guardado en _cac_backup/" + os.path.basename(destino_bkp))

    destino = os.path.join(BASE_DIR, "Indicador CAC_serie histórica" + ext)
    if os.path.exists(destino):
        os.remove(destino)
    shutil.move(tmp, destino)
    print("     [ACTUALIZADO] Excel nuevo: hasta " + nuevo[1].strftime("%Y-%m")
          + " (" + str(nuevo[0]) + " meses)"
          + (" · antes " + viejo[1].strftime("%Y-%m") if viejo else ""))


# -- LOCALIZAR EL ARCHIVO EXCEL ------------------------------------------
def find_cac_excel():
    if os.path.exists(CAC_XLS_DEFAULT):
        return CAC_XLS_DEFAULT

    candidates = []
    try:
        for name in os.listdir(BASE_DIR):
            low = name.lower()
            if not (low.endswith(".xls") or low.endswith(".xlsx")):
                continue
            if "cac" in low or "indicador" in low:
                candidates.append(os.path.join(BASE_DIR, name))
    except FileNotFoundError:
        pass

    candidates = sorted(set(candidates), key=os.path.getmtime, reverse=True)
    return candidates[0] if candidates else None


# -- LECTURA DEL EXCEL (.xls o .xlsx) ------------------------------------
def read_raw(path):
    ext = os.path.splitext(path)[1].lower()
    engine = "xlrd" if ext == ".xls" else "openpyxl"
    try:
        df = pd.read_excel(path, header=None, engine=engine)
    except ImportError as e:
        sys.exit(
            "[ERROR] Falta el paquete '" + engine + "' para leer archivos " + ext + ".\n"
            "        Instalalo con:  pip install " + engine + "\n"
            "        Detalle: " + str(e)
        )
    return df.values.tolist()


# -- LIMPIEZA / PARSEO NUMERICO ROBUSTO -----------------------------------
NUM_RE = re.compile(r"-?\d+(?:[.,]\d+)?")


def to_num(v):
    """Convierte celdas numericas o con errores de tipeo (ej: 'f58,3') a float."""
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return None if pd.isna(v) else float(v)
    s = str(v).strip().strip("'").strip('"')
    if not s:
        return None
    m = NUM_RE.search(s)
    if not m:
        return None
    raw = m.group(0).replace(",", ".")
    try:
        return float(raw)
    except ValueError:
        return None


def norm(v):
    return str(v if v is not None else "").strip().lower()


def to_month_start(v):
    """Convierte fecha (datetime, string o serial Excel) al 1er dia del mes."""
    if v is None or (isinstance(v, float) and pd.isna(v)):
        return None
    if isinstance(v, (pd.Timestamp, datetime)):
        return datetime(v.year, v.month, 1)
    if isinstance(v, (int, float)):
        try:
            d = pd.Timestamp("1899-12-30") + pd.Timedelta(days=float(v))
            return datetime(d.year, d.month, 1)
        except Exception:
            return None
    try:
        d = pd.to_datetime(v, dayfirst=True)
        return datetime(d.year, d.month, 1)
    except Exception:
        return None


# -- PARSEO DEL BLOQUE DE 3 FILAS POR MES ---------------------------------
def parse_cac(raw_rows):
    """
    Detecta filas de 'Materiales' con fecha en col B, y arma cada registro
    mensual usando la fila INMEDIATA ANTERIOR ('Costo de Construccion') y
    la fila INMEDIATA POSTERIOR ('Mano de Obra') dentro del mismo bloque.
    """
    n = len(raw_rows)
    mat_rows = []
    for i, row in enumerate(raw_rows):
        if len(row) <= COL_DEN:
            continue
        den = norm(row[COL_DEN])
        fecha_cell = row[COL_FECHA] if len(row) > COL_FECHA else None
        fecha = to_month_start(fecha_cell)
        if "material" in den and fecha is not None:
            mat_rows.append((i, fecha))

    if len(mat_rows) < 3:
        sys.exit(
            "[ERROR] Estructura no reconocida en el Excel. "
            "Filas de 'Materiales' con fecha detectadas: " + str(len(mat_rows)) + ". "
            "Verifica que sea el archivo del CAC del INDEC/CAMARCO sin modificar."
        )

    registros = []
    warnings = []
    for i, fecha in mat_rows:
        mat_row = raw_rows[i]
        gen_row = raw_rows[i - 1] if i - 1 >= 0 else []
        mo_row = raw_rows[i + 1] if i + 1 < n else []

        gen_ok = "costo" in norm(gen_row[COL_DEN]) if len(gen_row) > COL_DEN else False
        mo_ok = "mano" in norm(mo_row[COL_DEN]) if len(mo_row) > COL_DEN else False

        mat = to_num(mat_row[COL_IDX]) if len(mat_row) > COL_IDX else None
        gen = to_num(gen_row[COL_IDX]) if gen_ok and len(gen_row) > COL_IDX else None
        mo = to_num(mo_row[COL_IDX]) if mo_ok and len(mo_row) > COL_IDX else None

        if not gen_ok:
            warnings.append("  - " + fecha.strftime("%Y-%m") + ": no se encontro 'Costo de Construccion' inmediatamente antes de la fila de fecha.")
        if not mo_ok:
            warnings.append("  - " + fecha.strftime("%Y-%m") + ": no se encontro 'Mano de Obra' inmediatamente despues de la fila de fecha.")

        checks = (
            ("General", gen_row[COL_IDX] if len(gen_row) > COL_IDX else None),
            ("Materiales", mat_row[COL_IDX] if len(mat_row) > COL_IDX else None),
            ("Mano de Obra", mo_row[COL_IDX] if len(mo_row) > COL_IDX else None),
        )
        for label, cell in checks:
            is_num = isinstance(cell, (int, float)) and not (isinstance(cell, float) and pd.isna(cell))
            if cell is not None and not is_num:
                warnings.append("  - " + fecha.strftime("%Y-%m") + ": valor '" + str(cell) + "' en " + label + " no es numerico puro, se limpio automaticamente.")

        registros.append({"fecha": fecha, "gen": gen, "mat": mat, "mo": mo})

    registros.sort(key=lambda r: r["fecha"])

    faltantes = []
    for a, b in zip(registros, registros[1:]):
        meses_dif = (b["fecha"].year - a["fecha"].year) * 12 + (b["fecha"].month - a["fecha"].month)
        if meses_dif > 1:
            faltantes.append(
                "  - Salto entre " + a["fecha"].strftime("%Y-%m") + " y " + b["fecha"].strftime("%Y-%m")
                + " (" + str(meses_dif - 1) + " mes/es sin datos)."
            )

    return registros, warnings, faltantes


# -- ESCRITURA DEL CACHE JS ------------------------------------------------
def write_cache(registros, source_path):
    ts = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    serie = [
        [
            r["fecha"].strftime("%Y-%m-%d"),
            r["gen"] if r["gen"] is not None else None,
            r["mat"] if r["mat"] is not None else None,
            r["mo"] if r["mo"] is not None else None,
        ]
        for r in registros
    ]

    lines = [
        "/* -----------------------------------------------------------------",
        "   cac_cache.js  -  Grupo Elyon  |  Generado automaticamente",
        "   Generado: " + ts,
        "   Fuente: " + os.path.basename(source_path),
        "   Registros: " + str(len(serie)) + "  (" + serie[0][0] + " a " + serie[-1][0] + ")",
        "   Formato por registro: [fecha, CAC General, Materiales, Mano de Obra]",
        "----------------------------------------------------------------- */",
        "window.CAC_CACHE = {",
        "  updated: \"" + ts + "\",",
        "  source: " + json.dumps(os.path.basename(source_path), ensure_ascii=False) + ",",
        "  serie: " + json.dumps(serie, ensure_ascii=False),
        "};",
    ]
    content = "\n".join(lines) + "\n"
    with open(CACHE_JS_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def leer_ultimo_mes_cache():
    """Ultimo mes ya registrado en cac_cache.js (para detectar si hubo cambios)."""
    try:
        with open(CACHE_JS_PATH, "r", encoding="utf-8") as f:
            txt = f.read()
    except Exception:
        return None
    fechas = re.findall(r'\["(\d{4}-\d{2}-\d{2})"', txt)
    return fechas[-1] if fechas else None


def _serie_del_cache():
    """{'AAAA-MM': (general, materiales, mano de obra)} del cac_cache.js actual."""
    try:
        with open(CACHE_JS_PATH, "r", encoding="utf-8") as f:
            txt = f.read()
    except Exception:
        return {}
    filas = re.findall(
        r'\["(\d{4}-\d{2})-\d{2}",\s*([\d.]+),\s*([\d.]+),\s*([\d.]+)\]', txt)
    return {m[0]: (float(m[1]), float(m[2]), float(m[3])) for m in filas}


def avisar_revisiones(registros):
    """Avisa cuando el Excel nuevo cambia meses que ya estaban cargados.

    La CAC revisa meses publicados. El 20/10/2026, al cargar la serie con
    septiembre, junio y julio vinieron distintos: el general de julio paso de
    21960,7 a 22053,0 y la mano de obra de 18752,8 a 18980,4. Eso no es un
    detalle: la variacion de agosto, que es con la que se ajusta un saldo,
    paso de +4,48% a +4,05% sin que nadie tocara agosto.

    Antes esto entraba sin hacer ruido. Si un contrato se ajusto con el valor
    viejo, hay que saber que el indice cambio."""
    antes = _serie_del_cache()
    if not antes:
        return
    ahora = {r["fecha"].strftime("%Y-%m"): (r["gen"], r["mat"], r["mo"])
             for r in registros}

    etiquetas = ("general", "materiales", "mano de obra")
    cambios = []
    for mes in sorted(set(antes) & set(ahora)):
        for i, (x, y) in enumerate(zip(antes[mes], ahora[mes])):
            if x is None or y is None:
                continue
            if abs(x - y) > 0.05:
                cambios.append("       %s %-12s %s -> %s (%+.2f%%)"
                               % (mes, etiquetas[i], x, y, (y / x - 1) * 100))
    if not cambios:
        return

    print("\n[REVISION] La CAC cambio %d valor(es) de meses ya publicados:"
          % len(cambios))
    for c in cambios[:12]:
        print(c)
    if len(cambios) > 12:
        print("       ...y %d mas." % (len(cambios) - 12))
    print("       Ojo con los ajustes que ya se hicieron con los valores viejos.")


MANUAL_PATH = os.path.join(BASE_DIR, "cac_manual.json")


def sumar_manual(registros):
    """Suma los meses de cac_manual.json que el Excel todavia no trae.

    CAMARCO publica el indicador del mes en su web alrededor del 17 o 18 del
    mes siguiente, pero el Excel de la serie historica -que es de donde sale
    todo lo demas- aparece bastante despues. En diciembre de 2026 la planilla
    de cifrasonline seguia en julio y el Excel local en octubre, con noviembre
    publicado hacia diez dias. Sin esto el tablero se queda atras por una
    cuestion de formato, no de dato.

    EL EXCEL MANDA. Si el mes ya vino en el Excel, se usa ese valor; si ademas
    no coincide con lo cargado a mano, se avisa con la diferencia. Un archivo
    manual que pisa al oficial sin que nadie se entere es exactamente el tipo
    de error que no se descubre hasta que alguien ajusta un contrato."""
    if not os.path.exists(MANUAL_PATH):
        return registros, []

    try:
        with open(MANUAL_PATH, encoding="utf-8") as f:
            manual = json.load(f)
    except Exception as e:
        return registros, ["[AVISO] no se pudo leer cac_manual.json: %s" % e]

    meses = manual.get("meses") or {}
    if not meses:
        return registros, []

    por_fecha = {r["fecha"].strftime("%Y-%m"): r for r in registros}
    avisos, agregados = [], []

    for ym in sorted(meses):
        d = meses[ym] or {}
        try:
            gen = float(d["general"]); mat = float(d["materiales"]); mo = float(d["manoDeObra"])
        except (KeyError, TypeError, ValueError):
            avisos.append("[AVISO] cac_manual.json: %s no tiene los tres valores" % ym)
            continue

        ya = por_fecha.get(ym)
        if ya:
            difs = [n for n, a, b in (("general", ya["gen"], gen),
                                      ("materiales", ya["mat"], mat),
                                      ("mano de obra", ya["mo"], mo))
                    if abs(a - b) > 0.05]
            if difs:
                avisos.append(
                    "[AVISO] %s ya viene en el Excel y NO coincide con cac_manual.json "
                    "(%s). Se usa el del Excel; conviene sacar ese mes del archivo manual."
                    % (ym, ", ".join(difs)))
            else:
                avisos.append("[OK] %s ya vino en el Excel y coincide con lo cargado a "
                              "mano: se puede sacar de cac_manual.json" % ym)
            continue

        try:
            fecha = datetime.strptime(ym + "-01", "%Y-%m-%d")
        except ValueError:
            avisos.append("[AVISO] cac_manual.json: '%s' no es un mes valido" % ym)
            continue
        registros.append({"fecha": fecha, "gen": gen, "mat": mat, "mo": mo})
        agregados.append(ym)

    if agregados:
        registros.sort(key=lambda r: r["fecha"])
        print("   Cargado a mano (cac_manual.json): " + ", ".join(agregados)
              + "  [fuente: " + str(manual.get("fuente") or "sin indicar") + "]")
    return registros, avisos


def main():
    print("Actualizando cac_cache.js...")
    mes_previo = leer_ultimo_mes_cache()

    # Por defecto NO se baja nada: el Excel lo deja Leandro en la carpeta.
    # Ver la nota de arriba sobre por que la descarga esta apagada.
    hubo_descarga = "--descargar" in sys.argv
    if hubo_descarga:
        intentar_descarga()

    path = find_cac_excel()
    if not path:
        sys.exit(
            "[ERROR] No se encontro ningun archivo .xls/.xlsx del CAC en la carpeta.\n"
            "        Buscado en: " + BASE_DIR + "\n"
            "        Coloca ahi el Excel descargado de CAMARCO/INDEC (nombre con "
            "'CAC' o 'Indicador')."
        )

    print("[OK] Archivo detectado: " + os.path.basename(path))
    raw_rows = read_raw(path)
    registros, warnings, faltantes = parse_cac(raw_rows)
    registros, avisos_manual = sumar_manual(registros)
    warnings = list(warnings) + avisos_manual

    avisar_revisiones(registros)
    write_cache(registros, path)

    print(
        "[OK] cac_cache.js actualizado -- " + str(len(registros)) + " meses ("
        + registros[0]["fecha"].strftime("%Y-%m") + " a " + registros[-1]["fecha"].strftime("%Y-%m") + ")"
    )
    ultimo = registros[-1]
    print(
        "     Ultimo mes: " + ultimo["fecha"].strftime("%Y-%m")
        + "  General=" + str(ultimo["gen"])
        + "  Materiales=" + str(ultimo["mat"])
        + "  Mano de Obra=" + str(ultimo["mo"])
    )

    if warnings:
        print("\n[AVISO] " + str(len(warnings)) + " observacion(es) durante el parseo:")
        for w in warnings:
            print(w)
    if faltantes:
        print("\n[AVISO] Huecos detectados en la serie:")
        for w in faltantes:
            print(w)
    if not warnings and not faltantes:
        print("[OK] Sin observaciones: estructura y datos consistentes.")

    # -- Estado: hubo cambios? el Excel esta atrasado? -------------------
    mes_nuevo = ultimo["fecha"].strftime("%Y-%m-%d")
    if mes_previo is None:
        print("\n[CAMBIO] Cache generado por primera vez. Ultimo mes: " + mes_nuevo)
    elif mes_previo != mes_nuevo:
        print("\n[CAMBIO] Se incorporaron datos nuevos: " + mes_previo + " -> " + mes_nuevo)
    else:
        print("\n[SIN CAMBIOS] El Excel no trae meses nuevos (ultimo: " + mes_nuevo + ").")

    dias = (datetime.now() - ultimo["fecha"]).days
    mes_legible = ultimo["fecha"].strftime("%m/%Y")
    if dias > 70:
        print("[FALTA BAJAR EL EXCEL] El ultimo dato del CAC es de " + mes_legible
              + " (" + str(dias) + " dias). Ya deberia haber salido al menos un mes mas.")
        print("     Baja la serie historica actualizada y dejala en esta carpeta:")
        print("       " + BASE_DIR)
        print("     Despues corre de nuevo la actualizacion del tablero. Mientras tanto se")
        print("     conserva el ultimo dato bueno y el tablero lo marca en el cartel de fuentes.")
    else:
        print("[EXCEL AL DIA] Ultimo dato: " + mes_legible + " (" + str(dias) + " dias).")


if __name__ == "__main__":
    main()
