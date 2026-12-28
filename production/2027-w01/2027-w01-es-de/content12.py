# -*- coding: utf-8 -*-
# 2027-w01 ES core (VOL.11) — week 4-10 Jan 2027. P1 cabalgata / P2 roscón y vuelta.
# TO-FILL: cabalgata attendance/weather (5 Jan).
# W53 promises: cabalgata 1-5 (P1), Reyes/El Niño 1-6 (P1/P2/P6), rebajas 1-7 (P2/P6),
# reader letters (P7 example + disclosure).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PORTADA (A2) =================
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL. 11　UNDÉCIMA EDICIÓN", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "SPANISCH, WIE SPANIEN ES LIEST", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SEMANA DEL 4 AL 10 DE ENERO DE 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SPANISCHE WOCHENZEITUNG　VOL.11　LA CABALGATA　EL ROSCÓN　LAS REBAJAS", 36, "serif", True, OLIVE, anchor="middle", spacing=1.0)
p.text(975, 372, "EL PERIÓDICO SEMANAL PARA APRENDER — LA VIDA REAL, EN ESPAÑOL, DESDE ESPAÑA", 16, "sans", False, GREY, anchor="middle")
p.text(975, 614, "SPANISCHER TEXT　DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "¡EL MARTES 5, LA CABALGATA!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Melchor, Gaspar y Baltasar llegan a las 18:00, con carrozas y caramelos.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Dreikönigsumzug am Dienstag", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Mi. Dreikönigstag · Do. Schlussverkauf", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "LA NOTICIA　SCHLAGZEILE", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "El martes llegan los Reyes: carrozas y caramelos", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "De la redacción de La Lucerna　Nivel de lectura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("El martes 5 de enero, los Reyes Magos llegan a Madrid. La cabalgata central sale a las 18:00 de la plaza de San Juan de la Cruz, baja por el paseo de la Castellana y el paseo de Recoletos y llega a la plaza de Cibeles hacia las 21:00. Allí, Melchor, Gaspar y Baltasar saludan a los niños y dan su mensaje.")
f.para("La cabalgata es el desfile de la víspera de Reyes: carrozas, pajes, música y caramelos para los niños. El miércoles 6 es fiesta en toda España: por la mañana se abren los regalos y se come el roscón. Muchos barrios no esperan al martes: en Madrid hay cabalgatas de distrito el domingo 3 y el lunes 4, y el martes la de Latina sale a las 17:00 del paseo de Extremadura.")
f.para("El programa de este año anuncia apoyos para verla mejor: lengua de signos, audiodescripción, bucle magnético y mochilas vibratorias. Quien está cerca de la salida ve las primeras carrozas antes que quien espera en Cibeles: el desfile tarda unas tres horas en bajar. El metro ayuda: Nuevos Ministerios y Gregorio Marañón cerca de la salida; Banco de España y Colón cerca del final.")
f.para("El ambiente y la asistencia de la tarde del 5 se rellenan tras el desfile: [TO-FILL — CABALGATA, asistencia y tiempo, martes 5, fuente municipal].")
f.bridge("la cabalgata, der Dreikönigsumzug · la carroza, der Festwagen · el paje, der Begleiter der Könige · la víspera, der Vorabend · los caramelos, die Bonbons.")
f.box("EL RECORRIDO　Die Route", [
    ("18:00 — plaza de San Juan de la Cruz, la salida (Start)", "serif", False, INK, 20.5, 1.35),
    ("Castellana y Recoletos — el desfile baja al centro (südwärts ins Zentrum)", "serif", False, INK, 20.5, 1.35),
    ("21:00 — plaza de Cibeles, mensaje de los Reyes (Ansprache der Könige)", "serif", False, INK, 20.5, 1.35),
    ("6 ene — fiesta: regalos y roscón por la mañana (Geschenke, Königskuchen)", "serif", False, INK, 20.5, 1.35),
])
f.box("LA SEMANA EN CIFRAS　Zahlen", [
    ("5 — de enero, martes: la cabalgata, a las 18:00 (Umzug am Dienstag)", "serif", False, INK, 20.5, 1.35),
    ("6 — de enero, miércoles: Reyes y El Niño, a las 12:00 (Dreikönigstag, Ziehung)", "serif", False, INK, 20.5, 1.35),
    ("7 — de enero, jueves: las rebajas en tienda (Schlussverkauf im Laden)", "serif", False, INK, 20.5, 1.35),
])
f.head("AHORA TÚ　Übe gleich mit", 25)
f.ex("A2", "Sätze vervollständigen", "5", "cabalgata Di. 5. Januar",
     "La cabalgata es el martes ___ de enero.", size=20.5)
f.ex("A2", "Sätze vervollständigen", "18:00", "Hauptumzug Start 18:00",
     "La cabalgata central sale a las ___.", size=20.5)
f.ex("A2", "Sätze vervollständigen", "Cibeles", "Ziel Plaza de Cibeles",
     "El desfile llega a la plaza de ___.", size=20.5)
f.ex("A2", "Sätze vervollständigen", "6", "Dreikönigstag Mi. 6. Jan., Feiertag",
     "Reyes es el miércoles ___ de enero.", size=20.5)
f.ex("A2", "Sätze vervollständigen", "7", "rebajas Do. 7. Januar",
     "Las rebajas en tienda empiezan el jueves ___.", size=20.5)
f.ex("B1", "Sätze vervollständigen", "carroza", "carroza = Festwagen",
     "Cada Rey saluda desde su ___.", size=20.5)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 720, fill=BOX)
p.text(gx + 22, gy + 40, "CINCO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "CLAVES", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Fünf Punkte　Para entender la semana", 19, "sans", False, GREY)
gt = [
    ("La cabalgata, martes 5", 250),
    ("Reyes y roscón, miércoles 6", 226),
    ("El Niño, miércoles 6, 12:00", 196),
    ("Las rebajas, jueves 7", 158),
    ("La Copa y la Liga, 5–10", 122),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 92
p.text(gx + 22, byy + 16, "El martes, carrozas;", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "el miércoles, roscón;", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 68, "el jueves, rebajas.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 102, "Di. Wagen, Mi. Kuchen, Do. Rabatte.", 19, "sans", False, GREY)

sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "EN ESTA EDICIÓN　Inhalt", 24, "sans", True, OLIVE)
som = [
    ("Pág. 2", "Roscón y vuelta al cole", "A2"),
    ("Pág. 3", "Alcoy, la más antigua", "A2→B1"),
    ("Pág. 4", "Copa de Reyes y Liga", "B1"),
    ("Pág. 5", "Cartas y cambios", "B1"),
    ("Pág. 6", "El Niño y las rebajas", "B2"),
    ("Pág. 7", "Tres niveles", "A2→B2"),
    ("Pág. 8", "Ejercicios y respuestas", "todos"),
]
yy = sy + 84
for pg, t, lv in som:
    tsize = 17 if text_w(t, "serif", False, 20) > 243 else 20
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 88, yy, t, tsize, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = 1652
p.text(gx, my + 24, "LA PALABRA DE LA SEMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« carroza »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "el vehículo grande y decorado de un desfile: cada Rey va en su carroza.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "carroza = Festwagen.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
p.rect(ix, iy, iw, 320, fill=BOX)
image(p, "velazquez_magos.jpg", ix + 20, iy + 20, 380, 280)
p.para(ix + 420, iy + 44, "Velázquez pintó la Adoración de los Reyes Magos en 1619. Cuatro siglos después, los Reyes llegan en carroza, con caramelos.", 20.5, "serif", False, INK, iw - 440, 1.42)
p.para(ix + 420, iy + 200, "Diego Velázquez, 1619 — dominio público (Wikimedia Commons)", 15.5, "sans", False, GREY, iw - 440, 1.3)
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-citas")
f2.head("UNA SEMANA, CINCO CITAS", 23)
f2.para("El martes 5, la cabalgata; el miércoles 6, Reyes, roscón y El Niño; el jueves 7, las rebajas y la vuelta al cole en unas comunidades; y el fin de semana, la Liga.", 22.5)
f2.para("Nuestro consejo: llega pronto, lleva una bolsa para los caramelos y mira el desfile desde un tramo con balcones.", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "BREVES　Kurz notiert", 24, "sans", True, OLIVE)
brefs = [
    ("EL NIÑO", "El miércoles 6, a las 12:00, el sorteo del Niño: décimo a 20 euros. (Página 6)"),
    ("LAS REBAJAS", "El jueves 7 en tienda; en la web, la tarde del 6, por costumbre. (Página 6)"),
    ("LA COPA", "Del martes 5 al jueves 7, octavos de la Copa del Rey. (Página 4)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ RELÁMPAGO　Blitzquiz", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lies die Titelseite, wähle richtig　Antworten S. 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Multiple Choice", "B", "cabalgata Di. 5. Januar",
      "La cabalgata central es el... A. lunes 4 · B. martes 5 · C. jueves 7", size=21)
qf.ex("A2", "Multiple Choice", "C", "Start 18:00",
      "La cabalgata sale a las... A. 12:00 · B. 17:00 · C. 18:00", size=21)
qf.ex("A2", "Multiple Choice", "A", "Ziel Cibeles",
      "El desfile termina en... A. Cibeles · B. la Puerta del Sol · C. el Bernabéu", size=21)
qf.ex("A2", "Multiple Choice", "B", "Dreikönigstag Mi. 6.",
      "El Día de Reyes es el... A. martes 5 · B. miércoles 6 · C. domingo 10", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-portada.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VIDA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VIDA　Leben", "La Lucerna", "NIVEL A2　Roscón y vuelta al cole　Königskuchen und Schulstart")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("El miércoles, roscón; el jueves, a clase o a rebajas", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2")
f.para("El miércoles 6 de enero es el Día de Reyes, fiesta en toda España. Por la mañana, los niños abren los regalos que los Reyes dejan en la noche del 5. Después, en la mesa, el roscón: un bollo grande en forma de anillo, con agua de azahar, almendra y fruta confitada. Dentro hay dos sorpresas: una figurita, el rey, y un haba seca.")
f.para("Quien encuentra la figurita se pone la corona de papel y es el rey de la mesa. Quien encuentra el haba, según la tradición, paga el roscón del año que viene. Hay roscón sin relleno y con nata, crema, trufa o pistacho. Se encarga antes, porque el 5 y el 6 las pastelerías venden casi todo en dos días. Los precios cambian mucho de una tienda a otra: en diciembre, un roscón mediano de barrio rondaba los 11–16 euros y uno de autor en Barcelona pasaba de 40. Es una foto de precios, no un precio único.")
f.para("El jueves 7 empieza otra semana. En Aragón, Baleares, la Comunitat Valenciana y La Rioja los niños vuelven al cole el jueves; en Cataluña, Galicia y Extremadura, el viernes 8; en Madrid, Asturias, Canarias, Castilla y León, Castilla-La Mancha, Navarra y Cantabria, el lunes 11. Cada comunidad fija su calendario, y el País Vasco lo deja a cada centro.")
f.para("Y el jueves también es el día de costumbre de las rebajas en tienda, con la web abierta la tarde del miércoles 6. No hay fecha oficial única: desde 2012 cada tienda decide cuándo empieza y cuánto dura. Por eso unas tiendas empiezan antes y otras esperan al jueves. La etiqueta debe mostrar el precio anterior, el más bajo de los últimos 30 días.")
f.box("EL ROSCÓN　Der Königskuchen", [
    ("haba — quien la encuentra paga el año que viene (Bohne: zahlen)", "serif", False, INK, 21, 1.36),
    ("rey — la figurita: corona de papel (kleine Figur: Papierkrone)", "serif", False, INK, 21, 1.36),
    ("nata / crema / trufa — los rellenos de siempre (Sahne / Creme / Schoko)", "serif", False, INK, 21, 1.36),
    ("5 y 6 ene — los días fuertes de la pastelería (stärkste Tage)", "serif", False, INK, 21, 1.36),
])
f.head("HABLAR DE LA SEMANA", 25)
f.para("«Escribir la carta a los Reyes» es pedir los regalos por carta. «Dejar los zapatos» es ponerlos en el balcón o junto al árbol la noche del 5. Y «la vuelta al cole» es el primer día de clase después de las vacaciones.", 23)
f.para("Si un regalo no acierta, guarda el tique: cambiarlo es más fácil con el papel y dentro del plazo de cada tienda. En rebajas, mira primero el precio anterior y después el descuento.", 23)
f.box("EN CASA　Familienkalender", [
    ("5 ene — cabalgata, 18:00 en Madrid; zapatos fuera (Umzug; Schuhe raus)", "serif", False, INK, 21, 1.36),
    ("6 ene — Reyes: regalos, roscón y El Niño a las 12:00 (Dreikönigstag)", "serif", False, INK, 21, 1.36),
    ("7 ene — rebajas en tienda; cole en unas comunidades (Rabatte; teils Schule)", "serif", False, INK, 21, 1.36),
    ("11 ene — vuelta al cole en Madrid y otras (Schulstart Madrid u. a.)", "serif", False, INK, 21, 1.36),
])
f.head("LA SEGUNDA OPORTUNIDAD", 25)
f.para("El miércoles 6 a las 12:00 se sortea la Lotería del Niño, la segunda oportunidad tras Navidad. El décimo cuesta 20 euros, el primer premio son 200.000 euros por décimo y hay tres reintegros: tres terminaciones devuelven los 20 euros. Los números premiados se rellenan tras el sorteo en la página 6.")
f.para("La semana también pide orden en casa: el lunes se escribe la carta, el martes se dejan los zapatos, el miércoles se abren los regalos y el jueves se guarda el tique. Enero, en España, se aprende día a día.")
f.gloss("el roscón, Königskuchen · el haba, Saubohne · la figurita, Figur · la corona, Krone · el tique, Kassenbon.")
f.end_report()

ix = COLX[3]
facts = ["El 6 de enero es fiesta en toda España: regalos por la mañana y roscón en la mesa.",
         "La vuelta al cole no es un solo día: 7, 8 u 11 de enero, según la comunidad.",
         "En rebajas no hay fecha oficial: cada tienda decide desde 2012."]
sy3 = 200
sh = 48 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.53 + 33 for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "¿SABÍAS QUE…?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Escribías la carta a los Reyes? ¿Qué roscón prefieres, con nata o sin relleno? Escribe dos frases en español y envíalas a la redacción."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Hast du den Königen geschrieben? Magst du Roscón mit Sahne oder ohne Füllung? Schreib zwei Sätze.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　Und du?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Hast du den Königen geschrieben? Magst du Roscón mit Sahne oder ohne Füllung? Schreib zwei Sätze.", 20, "sans", False, GREY, CW - 44, 1.42)
ny = ey3 + eh + 26
p.rect(ix, ny, CW, 330, fill=BOX)
p.text(ix + 22, ny + 40, "LA VUELTA AL COLE", 23, "sans", True, OLIVE)
p.para(ix + 22, ny + 74, "Jueves 7 en Valencia y Aragón; viernes 8 en Cataluña y Galicia; lunes 11 en Madrid. Tres fechas para un mismo enero: mira el calendario de tu comunidad.", 21.5, "serif", False, INK, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "LOS DÍAS DE LA SEMANA　So sagt man das Datum", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "lunes 4 – domingo 10 de enero　4. bis 10. Januar", 20, "sans", False, GREY, anchor="end")
lx = MX
ly = dy + 58
for d, t in [
    ("lunes 4", "el lunes 4 — cabalgatas de barrio en Madrid"),
    ("martes 5", "el martes 5 — la cabalgata central, a las 18:00"),
    ("miércoles 6", "el miércoles 6 — Reyes, roscón y El Niño"),
    ("jueves 7", "el jueves 7 — rebajas en tienda"),
]:
    p.text(lx, ly + 24, d, 24, "serif", True, OLIVE)
    p.text(lx + 240, ly + 24, t, 21, "sans", False, GREY)
    ly += 36
ly = dy + 58
rx = MX + 910
for d, t in [
    ("viernes 8", "el viernes 8 — cole en Cataluña y Galicia; Liga"),
    ("sábado 9", "el sábado 9 — jornada 19 de la Liga"),
    ("domingo 10", "el domingo 10 — Osasuna–Barcelona en Pamplona"),
]:
    p.text(rx, ly + 24, d, 24, "serif", True, OLIVE)
    p.text(rx + 240, ly + 24, t, 21, "sans", False, GREY)
    ly += 36
p.para(lx, dy + 226, "Ojo: «el martes 5 de enero» y «el miércoles 6»; los días y los meses van en minúscula, y la fecha lleva artículo: «el 7 de enero», no «enero 7».", 20.5, "serif", False, INK, RIGHT - lx, 1.42)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Übungen zu Seite 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Aufgaben gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　LAS FECHAS", 25)
e.bridge("Vervollständige mit der richtigen Datumsform.")
e.ex("A2", "Sätze vervollständigen", "5", "cabalgata Di. 5. Januar",
     "La cabalgata es el martes ___ de enero.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "6", "Dreikönigstag Mi. 6. Januar",
     "Reyes es el miércoles ___ de enero.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "7", "rebajas Do. 7. Januar",
     "Las rebajas en tienda son el jueves ___ de enero.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "11", "Madrid Schulstart 11. Jan.",
     "En Madrid, la vuelta al cole es el lunes ___ de enero.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "8", "Katalonien Schulstart 8. Jan.",
     "En Cataluña se vuelve al cole el viernes ___ de enero.", instr="Ausfüllen", size=20, gap=8)
e.head("B　IR + A + INFINITIVO", 25)
e.bridge("Mit ir + a + Infinitiv (etwas vorhaben) vervollständigen.")
e.ex("A2", "Sätze vervollständigen", "voy", "voy a + Infinitiv (ich werde)",
     "Yo ___ a ver la cabalgata el martes. (ir)", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "vas", "vas a + Infinitiv (du wirst)",
     "¿Tú ___ a comer roscón el miércoles? (ir)", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "vamos", "vamos a + Infinitiv (wir werden)",
     "Nosotros ___ a dejar los zapatos fuera. (ir)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "van", "van a + Infinitiv (sie werden)",
     "Los niños ___ a abrir los regalos. (ir)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "va", "va a + Infinitiv (sie wird)",
     "Ella ___ a cambiar el regalo con el tique. (ir)", instr="Ausfüllen", size=20, gap=8)
e.head("C　COMPRENSIÓN", 25)
e.bridge("Lies Seite 2 und wähle die richtige Antwort.")
e.ex("A2", "Multiple Choice", "A", "Wer die Bohne findet, zahlt nächstes Jahr",
     "Quien encuentra el haba... A. paga el roscón del año que viene · B. es el rey · C. no come", size=20, gap=8)
e.ex("A2", "Multiple Choice", "B", "Figur = Papierkrone",
     "Quien encuentra la figurita se pone... A. los zapatos · B. la corona de papel · C. el tique", size=20, gap=8)
e.ex("A2", "Multiple Choice", "B", "Schulstart 7./8./11.",
     "La vuelta al cole es el... A. mismo día en toda España · B. 7, 8 u 11, según la comunidad · C. 5 de enero", size=20, gap=8)
e.ex("B1", "Multiple Choice", "B", "El Niño Hauptgewinn 200.000 €",
     "El primer premio del Niño son... A. 20 euros · B. 200.000 euros · C. 400.000 euros", size=20, gap=8)
e.head("D　LAS PALABRAS", 25)
e.match_set("A2", "Wörter zuordnen",
            ["el roscón", "el haba", "la carroza", "el tique"],
            ["el papel para cambiar un regalo",
             "el vehículo decorado del desfile",
             "la sorpresa seca del roscón",
             "el bollo en forma de anillo de Reyes"],
            ["d", "c", "b", "a"],
            ["roscón=Königskuchen d", "haba=Saubohne c", "carroza=Festwagen b", "tique=Kassenbon a"],
            instr="Zuordnen")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vida.svg")
print("P2 saved, exercises so far:", len(REG))
