# -*- coding: utf-8 -*-
"""CAC: poder cargar el mes que CAMARCO ya publico pero el Excel no trae.

El Excel de la serie historica es lo unico que tiene la serie completa, pero
sale con atraso. Al 28/12/2026:

    planilla de cifrasonline ....... julio 2026
    Excel local .................... octubre 2026
    CAMARCO en su propia web ....... NOVIEMBRE 2026 (publicado el 18/12)

El script hacia bien su trabajo -bajaba la planilla, veia que llegaba menos
lejos que el Excel local y la descartaba- pero el tablero quedaba en octubre
con el dato de noviembre publicado hacia diez dias.

Se agrega cac_manual.json: los meses que se cargan a mano se suman encima de
lo que trae el Excel. Con una regla clara: el Excel MANDA. Cuando por fin
trae el mes, se usa el del Excel y, si no coincide con lo cargado a mano, se
avisa. Asi el archivo manual no puede quedar pisando al oficial en silencio.
"""
import io, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
RUTA = os.path.join(BASE, "update_cac_cache.py")

s = io.open(RUTA, encoding="utf-8", newline="").read()
if "cac_manual.json" in s:
    print("[=] ya estaba aplicado")
    sys.exit(0)


def rep(viejo, nuevo, donde):
    global s
    assert s.count(viejo) == 1, "no encontre (o hay mas de uno): %s" % donde
    s = s.replace(viejo, nuevo)


rep('''def main():
    print("Actualizando cac_cache.js...")''',
    '''MANUAL_PATH = os.path.join(BASE_DIR, "cac_manual.json")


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
    print("Actualizando cac_cache.js...")''',
    "sumar_manual")

rep('''    registros, warnings, faltantes = parse_cac(raw_rows)

    avisar_revisiones(registros)''',
    '''    registros, warnings, faltantes = parse_cac(raw_rows)
    registros, avisos_manual = sumar_manual(registros)
    warnings = list(warnings) + avisos_manual

    avisar_revisiones(registros)''',
    "main: llamada")

# imports que hacen falta
if "\nimport json" not in s:
    assert s.count("\nimport os") == 1
    s = s.replace("\nimport os", "\nimport json\nimport os", 1)
assert "from datetime import datetime" in s or "import datetime" in s, \
    "falta datetime: revisar a mano"

io.open(RUTA, "w", encoding="utf-8", newline="").write(s)
print("[OK] update_cac_cache.py")
