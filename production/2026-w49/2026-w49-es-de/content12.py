# -*- coding: utf-8 -*-
# W49 ES core (VOL.6) — fresh text, week 30 Nov – 6 Dec 2026. Structure/counts mirror W48.
# Fill round (2026-12-23): 29-N result filled from official counts — seats from
# the escrutinio general (4-7 Dec, with CERA vote; JEC Acuerdo 567/2026),
# votes/participation from Interior provisional count 99.99% (30 Nov 03:12).
# See WEEKLY-KIT.md §6.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PORTADA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 6　SEXTA EDICIÓN", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "SPANISCH, WIE SPANIEN ES LIEST", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SEMANA DEL 30 DE NOVIEMBRE AL 6 DE DICIEMBRE DE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SPANISCHE WOCHENZEITUNG　VOL.6　EL 29-N　LA CONSTITUCIÓN　LA LIGA", 36, "serif", True, OLIVE, anchor="middle", spacing=1.0)
p.text(975, 372, "EL PERIÓDICO SEMANAL PARA APRENDER — LA VIDA REAL, EN ESPAÑOL, DESDE ESPAÑA", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "¡ESPAÑA YA VOTÓ!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "El 29-N: qué se votó, cómo se cuenta y quién ganó.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Wahlwoche　Sonntag 29. wurde gewählt", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Ergebnis　PP 132 Sitze　Seiten 1 und 6", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "LA NOTICIA　Die Schlagzeile", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "España votó el 29-N", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "De la redacción de La Lucerna　Nivel de lectura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("El domingo 29 de noviembre, España votó en elecciones generales anticipadas, de 9:00 a 20:00 en la Península — en Canarias, los colegios cerraron a las 19:00. Era la decimoséptima elección general de la democracia.")
f.para("Estaban llamados a votar 38.728.356 electores: 35.958.711 residen en España y 2.769.645 en el extranjero. Se elegían 350 diputados y los senadores. Las nuevas Cortes se constituyen el 23 de diciembre.")
f.para("¿Por qué se votó antes de tiempo? El Congreso rechazó dos decretos sobre vivienda y llegaron las protestas y una huelga general. Sánchez convocó las elecciones el 5 de octubre.")
f.para("Y ahora, la pregunta: ¿quién ganó? El PP, con 132 escaños. El resultado de la noche del 29 fue provisional; el escrutinio general — el recuento oficial, con el voto exterior — fue del 4 al 7 de diciembre (página 6).")
f.para("Esta semana también manda la Constitución: el domingo 6 es su día y en nueve comunidades y Melilla el lunes 7 también es festivo. Es el puente de diciembre (página 2).")
f.bridge("Erklärungen｜elecciones anticipadas = vorgezogene Wahl · escrutinio general = amtliche Auszählung · mayoría absoluta = absolute Mehrheit · puente = langes Wochenende.")
f.box("EL RESULTADO — PP, 132 escaños", [
    ("Resultado oficial: escaños del escrutinio general (4–7 dic., con voto CERA); votos y participación, provisional de Interior (99,99 %). Fuente: JEC / Interior.", "serif", False, INK, 20.5, 1.35),
    ("Ganador en votos: PP (9.203.551) · En escaños: PP, 132 · Participación: 79,52 %", "serif", False, INK, 20.5, 1.35),
    ("¿Mayoría absoluta (176)? Ningún partido solo · ¿Con quién suma? PP + Vox = 184 (con UPN-PP, 186)", "serif", False, INK, 20.5, 1.35),
])
f.box("LA SEMANA EN CIFRAS　Zahlen", [
    ("29 — domingo, elecciones de 9:00 a 20:00 (Sonntag: Wahl 9–20 Uhr)", "serif", False, INK, 20.5, 1.35),
    ("38.728.356 — electores llamados a votar en el 29-N (38,7 Mio. Berechtigte)", "serif", False, INK, 20.5, 1.35),
    ("350 — diputados; mayoría absoluta: 176 (350 Sitze, Mehrheit 176)", "serif", False, INK, 20.5, 1.35),
])
f.head("AHORA TÚ　Jetzt du", 25)
f.ex("A2", "Sätze vervollständigen", "29", "Wahl: Sonntag, 29. November",
     "España votó en elecciones generales el domingo ___ de noviembre.", size=20.5)
f.ex("A2", "Sätze vervollständigen", "20:00", "Wahllokale schließen 20 Uhr (Halbinsel)",
     "Los colegios electorales cerraron a las ___.", size=20.5)
f.ex("A2", "Sätze vervollständigen", "7", "Amtliche Auszählung 4.–7. Dezember",
     "El escrutinio general es del 4 al ___ de diciembre.", size=20.5)
f.ex("A2", "Sätze vervollständigen", "23", "Neues Parlament: 23. Dezember",
     "Las nuevas Cortes se constituyen el ___ de diciembre.", size=20.5)
f.ex("B1", "Sätze vervollständigen", "350", "Kongress: 350 Sitze",
     "El Congreso tiene ___ diputados.", size=20.5)
f.ex("B1", "Sätze vervollständigen", "176", "Absolute Mehrheit: 176 Sitze",
     "La mayoría absoluta son ___ escaños.", size=20.5)
f.end_report()

# ---- claves de la semana (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 720, fill=BOX)
p.text(gx + 22, gy + 40, "CINCO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "CLAVES", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Fünf Punkte　Para entender la semana", 19, "sans", False, GREY)
gt = [
    ("El voto del domingo 29", 250),
    ("El escrutinio, 4–7 de diciembre", 226),
    ("La Constitución, domingo 6", 196),
    ("El puente de diciembre", 158),
    ("La Liga, jornada 15", 122),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 92
p.text(gx + 22, byy + 16, "Cinco claves, con números", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "oficiales: el resultado está", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 68, "en esta edición.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 102, "Das Ergebnis steht in dieser Ausgabe.", 19, "sans", False, GREY)

# ---- sommaire (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "EN ESTA EDICIÓN　Inhalt", 24, "sans", True, OLIVE)
som = [
    ("Pág. 2", "La semana, día a día", "A2"),
    ("Pág. 3", "El Teatro Real, el mejor", "A2→B1"),
    ("Pág. 4", "La Liga, jornada 15", "B1"),
    ("Pág. 5", "TikTok: #gta6 y un hombro", "B1"),
    ("Pág. 6", "Leer el resultado", "B2"),
    ("Pág. 7", "Tres niveles, tres herramientas", "A2→B2"),
    ("Pág. 8", "Ejercicios y respuestas", "todos"),
]
yy = sy + 84
for pg, t, lv in som:
    # F-08 fix (2026-11-23): P7 title is the full band subtitle (282 px at
    # 20 pt), wider than the ~243 px before the level badge — render this row
    # at 17 pt (240 px) so it cannot touch the badge; other rows stay 20 pt.
    tsize = 17 if text_w(t, "serif", False, 20) > 243 else 20
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 88, yy, t, tsize, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- word of the week (col 3) ----
my = 1652
p.text(gx, my + 24, "LA PALABRA DE LA SEMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« el puente »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "los días de fiesta seguidos: del sábado 5 al martes 8 de diciembre.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "„Langes Wochenende“: Sa. 5. bis Di. 8. Dez. frei.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
p.rect(ix, iy, iw, 320, fill=BOX)
illus_voto(p, ix + 240, iy + 30, s=1.7)
caption(p, ix, iy + 320, iw,
        "La urna y el sobre: España ya votó el 29 de noviembre. El resultado provisional llegó esa misma noche y el escrutinio general fue del 4 al 7 de diciembre. En la página 6, cómo se cuentan los votos. (Ilustración de la redacción, no una fotografía)",
        "Ilustración: La Lucerna")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-otono")
f2.head("UNA SEMANA, TRES CITAS", 23)
f2.para("El lunes, el Cyber Monday en las tiendas; el domingo, la Constitución y el Athletic–Real Madrid en San Mamés; y entre medias, el escrutinio general, del 4 al 7 de diciembre.", 22.5)
f2.para("Nuestro consejo para esta semana: lee el resultado con su fecha. Un número sin fecha no dice casi nada. En la página 6 te enseñamos a leerlo.", 22.5)
f2.end_report()
# col 3 BREVES
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "BREVES　Kurz notiert", 24, "sans", True, OLIVE)
brefs = [
    ("LA COPA", "Sorteo el lunes 23: la segunda ronda es del 1 al 3 de diciembre. (Página 4)"),
    ("EL TEATRO REAL", "Otra vez el mejor teatro de ópera del mundo, en Viena. (Página 3)"),
    ("EL CYBER MONDAY", "El lunes 30, ofertas en internet para cerrar el Black Friday. (Página 2)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ RELÁMPAGO　Blitzquiz", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Titelseite lesen, Antwort wählen　Antworten Seite 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Multiple Choice", "C", "Wahl am 29. November",
      "Las elecciones generales fueron el... A. 23 de noviembre · B. 27 de noviembre · C. 29 de noviembre", size=21)
qf.ex("A2", "Multiple Choice", "B", "Amtliche Auszählung 4.–7. Dezember",
      "El escrutinio general es del... A. 29 al 30 · B. 4 al 7 de diciembre · C. 23 de diciembre", size=21)
qf.ex("A2", "Multiple Choice", "A", "Verfassungstag: Sonntag, 6. Dezember",
      "El Día de la Constitución es el... A. domingo 6 · B. lunes 7 · C. martes 8", size=21)
qf.ex("A2", "Multiple Choice", "B", "Neues Parlament: 23. Dezember",
      "Las nuevas Cortes se constituyen el... A. 7 de diciembre · B. 23 de diciembre · C. 29 de noviembre", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-portada.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VIDA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VIDA　Leben", "La Lucerna", "NIVEL A2　La semana, día a día　Die Woche, Tag für Tag")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("La semana, día a día: del lunes 30 al domingo 6", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2")
f.para("El lunes 30 de noviembre es el Cyber Monday: el lunes de las ofertas en internet, para cerrar la semana del Black Friday. Y el martes 1 de diciembre empieza la segunda ronda de la Copa del Rey.")
f.para("El miércoles 2, la Liga juega dos partidos aplazados: Real Sociedad–Real Madrid y Barcelona–Atlético. Y el viernes 4 empieza la jornada 15 de Liga — y también el escrutinio general, el recuento oficial de las elecciones (página 6).")
f.para("El domingo 6 es el Día de la Constitución: en 1978, los españoles votaron la Constitución que todavía nos rige. En nueve comunidades autónomas y Melilla, el lunes 7 también es festivo: del sábado 5 al martes 8, cuatro días de puente.")
f.para("Y las calles ya brillan: en Madrid, las luces de Navidad se encendieron el sábado 21 de noviembre, con 500 drones sobre Cibeles, y se apagan el 6 de enero, el día de Reyes. Los mercados de Navidad ya están abiertos.")
f.box("EL CALENDARIO　Der Kalender", [
    ("Lunes 30 — Cyber Monday: ofertas en internet; empieza la semana (Montag)", "serif", False, INK, 21, 1.36),
    ("Martes 1 — empieza la segunda ronda de la Copa del Rey (Dienstag)", "serif", False, INK, 21, 1.36),
    ("Miércoles 2 — dos partidos de Liga: Real Sociedad–Real Madrid y Barcelona–Atlético (Mittwoch)", "serif", False, INK, 21, 1.36),
    ("Jueves 3 — sigue la Copa del Rey, segunda ronda (Donnerstag)", "serif", False, INK, 21, 1.36),
    ("Viernes 4 — jornada 15 de Liga; empieza el escrutinio general (Freitag)", "serif", False, INK, 21, 1.36),
    ("Sábado 5 — jornada 15: Barça–Celta a las 21:00 (Samstag)", "serif", False, INK, 21, 1.36),
    ("Domingo 6 — Día de la Constitución; Athletic–Real Madrid, 16:15 (Sonntag)", "serif", False, INK, 21, 1.36),
])
f.head("HABLAR DEL PUENTE", 25)
f.para("«Hacer puente» es unir un festivo con el fin de semana: «Del sábado 5 al martes 8 hago puente». El lunes 7 es festivo en nueve comunidades y Melilla; en el resto, hay que pedir el día. Y el martes 8, la Inmaculada, es festivo en toda España.", 23)
f.gloss("el puente = langes Wochenende · el festivo = Feiertag · pedir el día = freinehmen · la Inmaculada = 8. Dezember.")
f.end_report()

# col 3: facts + ¿Y tú? (sequential, measured)
ix = COLX[3]
facts = ["Las luces de Madrid se encendieron el 21 de noviembre: más de 14 millones de bombillas LED.",
         "El Gordo se sortea el martes 22 de diciembre: 2.870 millones de euros en premios.",
         "El Cyber Monday es el lunes 30: compara precios antes de pagar."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "¿SABÍAS QUE…?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿En tu país hay un puente en diciembre? ¿Qué harías con cuatro días libres: viajar o quedarte en casa? Escribe dos frases en español y envíalas a la redacción: las mejores salen en la página 7, «Cartas de los lectores»."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Gibt es in deinem Land im Dezember ein langes Wochenende? Was machst du mit vier freien Tagen: reisen oder zu Hause bleiben? Schreib zwei Sätze auf Spanisch an die Redaktion.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　Und du?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Gibt es in deinem Land im Dezember ein langes Wochenende? Was machst du mit vier freien Tagen: reisen oder zu Hause bleiben? Schreib zwei Sätze auf Spanisch an die Redaktion.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- Decir la hora wide box ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "LOS DÍAS DE LA SEMANA　So sagt man das Datum", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "lunes 30 – domingo 6 de diciembre　Mo. 30. Nov. bis So. 6. Dez.", 20, "sans", False, GREY, anchor="end")
lx = MX
ly = dy + 58
for d, t in [
    ("lunes 30", "el lunes 30 — Cyber Monday"),
    ("martes 1", "el martes 1 — empieza la Copa del Rey"),
    ("miércoles 2", "el miércoles 2 — dos partidos de Liga"),
    ("jueves 3", "el jueves 3 — sigue la Copa"),
]:
    p.text(lx, ly + 24, d, 24, "serif", True, OLIVE)
    p.text(lx + 240, ly + 24, t, 21, "sans", False, GREY)
    ly += 36
ly = dy + 58
rx = MX + 910
for d, t in [
    ("viernes 4", "el viernes 4 — jornada 15 y escrutinio general"),
    ("sábado 5", "el sábado 5 — Barça–Celta, 21:00"),
    ("domingo 6", "el domingo 6 — Constitución y Athletic–Real Madrid"),
]:
    p.text(rx, ly + 24, d, 24, "serif", True, OLIVE)
    p.text(rx + 240, ly + 24, t, 21, "sans", False, GREY)
    ly += 36
p.para(lx, dy + 226, "Ojo: para el futuro, «voy a votar» es un plan y «votaré» es el futuro simple — y el partido se juega «a las 21:00», con la preposición a.", 20.5, "serif", False, INK, RIGHT - lx, 1.42)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Übungen Seite 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Aufgaben gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　LAS FECHAS", 25)
e.bridge("Ergänze die Sätze mit dem richtigen Datum.")
e.ex("A2", "Sätze vervollständigen", "30", "Cyber Monday: Montag, 30. November",
     "El Cyber Monday es el lunes ___ de noviembre.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "1", "Pokal, 2. Runde: Start 1. Dezember",
     "La segunda ronda de la Copa empieza el ___ de diciembre.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "6", "Verfassungstag: Sonntag, 6. Dezember",
     "El Día de la Constitución es el ___ de diciembre.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "4", "Amtliche Auszählung ab 4. Dezember",
     "El escrutinio general empieza el ___ de diciembre.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "diciembre", "Monatsnamen klein schreiben",
     "El lunes 30 de noviembre y el domingo 6 de ___: una semana, dos meses.", instr="Ausfüllen", size=20, gap=8)
e.head("B　EL FUTURO", 25)
e.bridge("Ergänze mit ir a + Infinitiv oder im Futur.")
e.ex("A2", "Sätze vervollständigen", "voy a hacer", "ir a + hacer (mein Plan)",
     "Del sábado 5 al martes 8, yo ___ puente.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "jugará", "Futur: jugar → jugará",
     "El Athletic ___ contra el Real Madrid el domingo 6. (jugar)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "empezará", "Futur: empezar → empezará",
     "La jornada 15 ___ el viernes 4. (empezar)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "encenderemos", "Futur: encender → encenderemos",
     "El domingo 6, nosotros ___ la segunda vela. (encender)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "comprarás", "Futur: comprar → comprarás",
     "El lunes 30, tú ___ por internet. (comprar)", instr="Ausfüllen", size=20, gap=8)
e.head("C　COMPRENSIÓN", 25)
e.bridge("Lies Seite 2 und wähle die richtige Antwort.")
e.ex("A2", "Multiple Choice", "B", "Cyber Monday: Montag, 30. November",
     "El Cyber Monday es... A. el viernes 27 · B. el lunes 30 · C. el domingo 6", size=20, gap=8)
e.ex("A2", "Multiple Choice", "A", "8. Dez.: Feiertag in ganz Spanien",
     "La Inmaculada es festivo en... A. toda España · B. solo Madrid · C. solo Andalucía", size=20, gap=8)
e.ex("A2", "Multiple Choice", "C", "Langes Wochenende: 5.–8. Dez., vier Tage",
     "El puente de diciembre dura... A. dos días · B. tres días · C. cuatro días", size=20, gap=8)
e.ex("B1", "Multiple Choice", "B", "Madrids Lichter: an am 21. November",
     "Las luces de Madrid se encendieron el... A. 6 de diciembre · B. 21 de noviembre · C. 30 de noviembre", size=20, gap=8)
e.head("D　LAS PALABRAS", 25)
e.match_set("A2", "Wörter zuordnen",
            ["el puente", "el festivo", "la Inmaculada", "el sorteo"],
            ["un día de fiesta en el calendario",
             "la fiesta del 8 de diciembre",
             "días libres seguidos, del sábado al martes",
             "el acto que decide los emparejamientos"],
            ["c", "a", "b", "d"],
            ["puente = langes Wochenende c", "festivo = Feiertag a", "Inmaculada = 8. Dez. b", "sorteo = Auslosung d"],
            instr="Zuordnen")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vida.svg")
print("P2 saved, exercises so far:", len(REG))
