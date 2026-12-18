# -*- coding: utf-8 -*-
"""CEDUC: poder cargar el informe aunque llegue solo el PDF.

Dos problemas que aparecieron con el informe de octubre de 2026:

1. ultimo_informe() elegia el .xlsx SIEMPRE, aunque fuera de un mes anterior
   al del .txt. La regla "el Excel manda" era para el MISMO mes, no para
   comparar meses: con el Excel de septiembre en la carpeta, el informe de
   octubre nunca se iba a leer.

2. main() rehacia el cache entero con lo que trajera el archivo. El Excel que
   manda la camara trae la serie completa, pero el PDF de difusion -que es lo
   unico que llega algunos meses- trae la ventana reciente. Cargarlo asi
   borraba quince años de historia.

Se agrega la fusion: el informe nuevo manda donde tiene dato y el resto queda
como estaba. Con un control: la serie ORIGINAL no se revisa nunca, asi que si
un mes que ya estaba vuelve con otro numero no es una correccion de la camara,
es un error de lectura, y conviene frenar antes de pisar el cache.
"""
import io, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
RUTA = os.path.join(BASE, "update_ceduc_cache.py")

s = io.open(RUTA, encoding="utf-8", newline="").read()
if "_fusionar" in s:
    print("[=] ya estaba aplicado")
    sys.exit(0)


def rep(viejo, nuevo, donde):
    global s
    assert s.count(viejo) == 1, "no encontre (o hay mas de uno) en %s" % donde
    s = s.replace(viejo, nuevo)


# ───────── 1. elegir el informe por PERIODO, no por extension ─────────
rep('''def ultimo_informe():
    """El archivo mas reciente de la carpeta. El Excel manda sobre el .txt."""
    xlsx = _utiles("*.xlsx")
    if xlsx:
        return xlsx[-1], "xlsx"
    txt = _utiles("*.txt")
    if txt:
        return txt[-1], "txt"''',
    '''RE_PERIODO = re.compile(r"(20\\d{2})[ _.\\-]?(0[1-9]|1[0-2])(?!\\d)")


def _periodo(ruta):
    """'...2026 10 version CEDUC.xlsx' -> (2026, 10). Sin periodo -> (0, 0)."""
    m = RE_PERIODO.search(os.path.basename(ruta))
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)


def ultimo_informe():
    """El informe del mes MAS NUEVO de la carpeta.

    Antes se devolvia el .xlsx si habia alguno, sin mirar de que mes era. La
    regla "el Excel manda sobre el .txt" vale para el MISMO mes -el Excel es
    mas confiable que una transcripcion del PDF- pero no para comparar meses:
    con el Excel de septiembre al lado del informe de octubre, octubre no se
    leia nunca. Ahora el periodo del nombre decide, y la extension solo
    desempata."""
    candidatos = [(r, "xlsx") for r in _utiles("*.xlsx")] + \\
                 [(r, "txt") for r in _utiles("*.txt")]
    if candidatos:
        # periodo, y a igual periodo gana el xlsx (orden: txt < xlsx)
        candidatos.sort(key=lambda c: (_periodo(c[0]), c[1]))
        return candidatos[-1]''',
    "ultimo_informe")

# ───────── 2. fusion con lo que ya estaba ─────────
rep('''def main():
    print("Actualizando el indice de ventas CEDUC...")''',
    '''def _series_del_cache():
    """{clave: {fecha: [valores]}} de lo que ya esta en ceduc_cache.js."""
    try:
        txt = open(CACHE_PATH, encoding="utf-8").read()
    except Exception:
        return {"original": {}, "desest": {}}
    out = {}
    for clave in ("original", "desest"):
        i = txt.find(clave + ": [")
        if i < 0:
            out[clave] = {}
            continue
        fin = txt.find("\\n  ]", i)
        bloque = txt[i:fin if fin > 0 else len(txt)]
        d = {}
        for f, resto in re.findall(r'\\["(\\d{4}-\\d{2}-\\d{2})",([^\\]]*)\\]', bloque):
            d[f] = [None if t.strip() == "null" else float(t)
                    for t in resto.split(",")]
        out[clave] = d
    return out


def _fusionar(nuevas, previas, clave):
    """El informe nuevo manda donde tiene dato; el resto queda como estaba.

    El Excel de la camara trae la serie entera y la fusion no cambia nada. El
    PDF de difusion, en cambio, se transcribe por la ventana reciente: sin
    fusionar, cargarlo borraria quince años de historia.

    La serie ORIGINAL no se revisa nunca -se comprobo mes a mes contra el
    Excel-, asi que un mes que ya estaba y vuelve distinto no es una
    correccion: es un digito mal leido. Se avisa, y si son varios se frena
    antes de pisar el cache."""
    if not previas:
        return nuevas, []

    nuevos_por_fecha = {r[0]: r for r in nuevas}
    difs = []
    if clave == "original":
        for f, fila in nuevos_por_fecha.items():
            viejo = previas.get(f)
            if not viejo:
                continue
            for i, (a, b) in enumerate(zip(fila[1:], viejo)):
                if a is not None and b is not None and abs(a - b) > 0.011:
                    difs.append((f[:7], i, b, a))

    fusion = dict(previas)
    for f, fila in nuevos_por_fecha.items():
        fusion[f] = fila[1:]
    salida = [[f] + v for f, v in sorted(fusion.items())]
    return salida, difs


def main():
    print("Actualizando el indice de ventas CEDUC...")''',
    "helpers de fusion")

rep('''    tablas = leer_excel(ruta) if tipo == "xlsx" else leer_txt(ruta)
    orig, des = tablas["original"], tablas["desest"]

    if len(orig) < 24:''',
    '''    tablas = leer_excel(ruta) if tipo == "xlsx" else leer_txt(ruta)
    orig, des = tablas["original"], tablas["desest"]
    print("   Leido del informe: %d mes(es) original, %d desestacionalizado"
          % (len(orig), len(des)))

    previas = _series_del_cache()
    orig, difs = _fusionar(orig, previas.get("original", {}), "original")
    des, _ = _fusionar(des, previas.get("desest", {}), "desest")

    if difs:
        print("\\n   [OJO] %d valor(es) de la serie original no coinciden con "
              "lo que ya estaba:" % len(difs))
        for mes, col, viejo, nuevo in difs[:8]:
            print("         %s columna %d: estaba %s, vino %s" % (mes, col, viejo, nuevo))
        if len(difs) > 2:
            raise SystemExit(
                "[ERROR] La serie original no se revisa, asi que esto es un "
                "problema de lectura del informe y no una correccion.\\n"
                "        Se conserva el ceduc_cache.js anterior.")

    if len(orig) < 24:''',
    "main: fusion")

# re hace falta para RE_PERIODO; ya esta importado, se verifica
assert "\nimport re" in s or "import re\n" in s, "falta import re"

io.open(RUTA, "w", encoding="utf-8", newline="").write(s)
print("[OK] update_ceduc_cache.py")
