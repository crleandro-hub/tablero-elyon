# -*- coding: utf-8 -*-
"""Pasa la actualizacion a cada hora, de 10 a 18, de lunes a viernes.

Antes eran cuatro corridas (11, 13, 15 y 17) porque la ventana negra del
.bat aparecia en primer plano y cada corrida era una interrupcion. Con el
lanzador silencioso eso dejo de pasar, asi que no hay motivo para espaciarlas:
una corrida tarda unos 4 minutos y el .bat solo publica si algun dato cambio.

El fin de semana queda igual: una sola corrida a las 11.
"""
import io, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(BASE, n)


def bin_leer(n):
    return open(P(n), "rb").read().decode("cp1252", "replace")


def bin_escribir(n, txt):
    assert txt.count("\n") == txt.count("\r\n"), "%s: quedo un LF suelto" % n
    open(P(n), "wb").write(txt.encode("cp1252", "replace"))


def rep(s, viejo, nuevo, donde):
    assert s.count(viejo) == 1, "en %s no encontre (o hay mas de uno): %r" % (donde, viejo[:90])
    return s.replace(viejo, nuevo)


# ───────────── _programar_tarea.ps1 ─────────────
t = bin_leer("_programar_tarea.ps1")
if "10..18" in t:
    print("[=] ya estaba en cada hora")
    sys.exit(0)

t = rep(t,
        "    # DIA DE SEMANA: una corrida cada 2 horas, de 11 a 17, que es cuando hay\r\n"
        "    # mercado. Un trigger no admite varias horas, asi que se arma uno por\r\n"
        "    # horario y se registran todos juntos: es una sola tarea con varios\r\n"
        "    # disparadores, no varias tareas separadas.\r\n"
        "    #\r\n"
        "    # Para cambiar la frecuencia alcanza con tocar este rango y el paso.\r\n"
        "    # 11..18 con paso 1 era la version anterior (una corrida por hora).\r\n"
        '    $horarios = 11, 13, 15, 17 | ForEach-Object { "{0:00}:00" -f $_ }\r\n',

        "    # DIA DE SEMANA: una corrida por hora, de 10 a 18, que es la franja con\r\n"
        "    # mercado abierto. Un trigger no admite varias horas, asi que se arma uno\r\n"
        "    # por horario y se registran todos juntos: es una sola tarea con varios\r\n"
        "    # disparadores, no varias tareas separadas.\r\n"
        "    #\r\n"
        "    # Eran cuatro corridas (11, 13, 15 y 17) mientras el .bat abria su ventana\r\n"
        "    # negra en primer plano: cada corrida era una interrupcion y espaciarlas\r\n"
        "    # tenia sentido. Con _silencioso.vbs eso dejo de pasar. Una corrida tarda\r\n"
        "    # unos 4 minutos, muy por debajo del limite de 30, y el .bat solo publica\r\n"
        "    # si algun dato cambio, asi que una por hora no genera ruido.\r\n"
        "    #\r\n"
        "    # Para cambiar la frecuencia alcanza con tocar este rango.\r\n"
        '    $horarios = 10..18 | ForEach-Object { "{0:00}:00" -f $_ }\r\n',
        "ps1 (horarios)")

t = rep(t,
        "Corre lunes a viernes cada 2 horas de 11 a 17, y sabados y domingos una vez a las 11.\"",
        "Corre lunes a viernes cada hora de 10 a 18, y sabados y domingos una vez a las 11.\"",
        "ps1 (descripcion)")

t = rep(t,
        '    Write-Host ("  Cuando  : lunes a viernes, cada 2 horas de {0} a {1}" -f $horarios[0], $horarios[-1]) -ForegroundColor Gray\r\n',
        '    Write-Host ("  Cuando  : lunes a viernes, cada hora de {0} a {1}" -f $horarios[0], $horarios[-1]) -ForegroundColor Gray\r\n',
        "ps1 (Write-Host cuando)")

bin_escribir("_programar_tarea.ps1", t)
print("[OK] _programar_tarea.ps1  ->  10..18, una por hora")

# ───────────── el .bat cambia de nombre ─────────────
VIEJO_BAT = "3-PROGRAMAR-TAREA-CADA-2-HORAS.bat"
NUEVO_BAT = "3-PROGRAMAR-ACTUALIZACION-AUTOMATICA.bat"
if os.path.exists(P(VIEJO_BAT)):
    b = bin_leer(VIEJO_BAT)
    b = rep(b,
            "title GRUPO ELYON - Programar actualizacion (lun-vie 11 a 17, sab-dom 11)",
            "title GRUPO ELYON - Programar actualizacion (lun-vie 10 a 18, sab-dom 11)",
            "bat (titulo)")
    bin_escribir(VIEJO_BAT, b)
    os.rename(P(VIEJO_BAT), P(NUEVO_BAT))
    print("[OK] %s  ->  %s" % (VIEJO_BAT, NUEVO_BAT))

# ───────────── textos que quedaron viejos ─────────────
f = io.open(P("FUENTES.md"), encoding="utf-8", newline="").read()
f = f.replace("pedirles el dato cada dos horas es tiempo perdido",
              "pedirles el dato cada hora es tiempo perdido")
f = f.replace("corre de lunes a viernes a las 11, 13, 15 y 17, y sábados y domingos una vez a las 11",
              "corre de lunes a viernes cada hora de 10 a 18, y sábados y domingos una vez a las 11")
f = f.replace(VIEJO_BAT, NUEVO_BAT)
io.open(P("FUENTES.md"), "w", encoding="utf-8", newline="").write(f)
print("[OK] FUENTES.md")

v = bin_leer("_silencioso.vbs")
v = v.replace("cmd.exe abria su ventana negra en primer plano cada dos horas, en medio",
              "cmd.exe abria su ventana negra en primer plano en cada corrida, en medio")
bin_escribir("_silencioso.vbs", v)
print("[OK] _silencioso.vbs (comentario)")

d = io.open(P("update_dolar_cache.py"), encoding="utf-8", newline="").read()
d = d.replace("    cada dos horas, el arrastre se hace SOLO cuando cambia la fecha del dato:",
              "    varias veces por dia, el arrastre se hace SOLO cuando cambia la fecha:")
io.open(P("update_dolar_cache.py"), "w", encoding="utf-8", newline="").write(d)
print("[OK] update_dolar_cache.py (comentario)")
print("listo")
