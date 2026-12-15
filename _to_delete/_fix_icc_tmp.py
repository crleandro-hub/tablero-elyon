# -*- coding: utf-8 -*-
"""El portal de Cordoba cambio la FORMA del dataset del ICC.

Venia una fila por mes con una columna por concepto (formato ancho):

    Periodo | NG | Materiales | Mano de obra | Varios | 4 var | Valor m2

y ahora viene una fila por CADA dato (formato largo):

    periodo;concepto;apertura;valor
    2026-10;ICC- Cba numeros base ano 2012 =100;Nivel General;30993,09
    2026-10;ICC- Cba numeros base ano 2012 =100;Materiales;28766,30
    2026-10;Variaciones respecto mes anterior;Nivel General;0,0229
    2026-10;Valor del m2 Nueva Vivienda y Metodologia;...;1066368,79

El parser exigia 6 columnas o mas, asi que descartaba TODAS las filas y
devolvia 0. El cache viejo se conservaba (por eso el tablero seguia
mostrando octubre bien) pero el dato dejo de actualizarse.

Se agrega el armado del formato largo. El ancho se mantiene: el portal ya
cambio de maqueta tres veces y puede volver.
"""
import io, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
RUTA = os.path.join(BASE, "update_icc_cba_cache.py")

s = io.open(RUTA, encoding="utf-8", newline="").read()
if "_parsear_largo" in s:
    print("[=] ya estaba aplicado")
    sys.exit(0)

VIEJO = '''def parsear(csv_txt):
    """El portal ya cambio de maqueta otras veces, asi que no se da por sentado
    el separador: se prueban los tres habituales y gana el que devuelve mas
    meses. Con 0 filas en los tres, el CSV cambio de verdad y hay que mirarlo."""
    mejor, mejor_sep = [], ";"
    for sep in (";", ",", "\\t"):
        filas = _parsear_con(csv_txt, sep)
        if len(filas) > len(mejor):
            mejor, mejor_sep = filas, sep
    if mejor and mejor_sep != ";":
        print("   El CSV vino separado por %r (antes era ';')."
              % mejor_sep)
    return mejor'''

NUEVO = '''def _sin_tildes(txt):
    """Compara sin depender de las tildes.

    Hace falta de verdad: el portal sirve el CSV con doble codificacion y
    'numeros' llega escrito 'nAoAmeros'. Buscar 'numeros' o 'numeros' con
    tilde falla en los dos casos; buscar solo las partes sin acento, no."""
    return unicodedata.normalize("NFKD", (txt or "")).encode("ascii", "ignore").decode().lower()


def _parsear_largo(csv_txt, sep):
    """Formato LARGO: una fila por dato, no por mes.

        periodo;concepto;apertura;valor

    Se arma la fila del mes juntando las cuatro aperturas del indice mas el
    valor del m2. Las filas de 'Variaciones respecto mes anterior' se tiran:
    el tablero calcula las variaciones de la serie, y guardarlas duplicadas
    es una forma segura de que un dia no coincidan.

    El cotejo es por texto sin tildes y en minuscula, porque el concepto
    llega mal codificado y porque el portal le cambia la redaccion seguido
    ('Valor del m2 Nueva Vivienda' paso a 'Valor del m2 Nueva Vivienda y
    Metodologia' sin avisar)."""
    try:
        lineas = list(csv.reader(io.StringIO(csv_txt), delimiter=sep, quotechar='"'))
    except Exception:
        return []

    COLUMNA = {"nivel general": 1, "materiales": 2, "mano de obra": 3, "varios": 4}
    meses = {}
    for partes in lineas:
        if len(partes) < 4:
            continue
        f = _fecha(partes[0])
        if not f:
            continue
        concepto = _sin_tildes(partes[1])
        apertura = _sin_tildes(partes[2]).strip()
        valor = _num(partes[3])
        if valor is None:
            continue

        fila = meses.setdefault(f, [f, None, None, None, None, None])
        if "valor del m" in concepto:
            fila[5] = valor
        elif "variacion" in concepto:
            continue
        elif apertura in COLUMNA:
            fila[COLUMNA[apertura]] = valor

    # Un mes sin nivel general no sirve: es la columna que manda.
    filas = [f for f in meses.values() if f[1] is not None]
    filas.sort(key=lambda r: r[0])
    return filas


def parsear(csv_txt):
    """El portal ya cambio de maqueta varias veces, asi que no se da nada por
    sentado: ni el separador ni la FORMA del dataset. Se prueban las dos
    formas con los tres separadores habituales y gana la que devuelve mas
    meses. Con 0 filas en todas, el CSV cambio de verdad y hay que mirarlo.

    Diciembre de 2026: el portal paso del formato ancho (una fila por mes,
    una columna por concepto) al largo (una fila por dato). El ancho se
    conserva porque ya volvio atras otras veces."""
    mejor, mejor_sep, mejor_forma = [], ";", "ancho"
    for forma, fn in (("ancho", _parsear_con), ("largo", _parsear_largo)):
        for sep in (";", ",", "\\t"):
            filas = fn(csv_txt, sep)
            if len(filas) > len(mejor):
                mejor, mejor_sep, mejor_forma = filas, sep, forma
    if mejor and (mejor_sep != ";" or mejor_forma != "ancho"):
        print("   El CSV vino en formato %s separado por %r."
              % (mejor_forma, mejor_sep))
    return mejor'''

assert s.count(VIEJO) == 1, "no encontre parsear()"
s = s.replace(VIEJO, NUEVO)

# unicodedata
if "import unicodedata" not in s:
    assert s.count("import re\n") == 1
    s = s.replace("import re\n", "import re\nimport unicodedata\n")

io.open(RUTA, "w", encoding="utf-8", newline="").write(s)
print("[OK] update_icc_cba_cache.py")
