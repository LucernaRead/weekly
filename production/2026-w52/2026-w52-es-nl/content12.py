# -*- coding: utf-8 -*-
# W52 ES core (VOL.9) — week 21-27 Dec 2026. P1 El Gordo / P2 Navidad en casa.
# FILLED 2026-12-24: El Gordo result; OCU third price check.
# FILLED 2026-12-25: king speech theme (Thu 24, 21:00, Casa Real official text). See WEEKLY-KIT.md.
# W51 promises: El Gordo result slot (P1), Navidad en casa (P2), Cortes (P1/P6),
# year-end series (P5), reader letters (P7 example + disclosure).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PORTADA (A2) =================
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL. 9　NOVENA EDICIÓN", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "Elke week　Wat Spanjaarden lezen, in het Spaans", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SEMANA DEL 21 AL 27 DE DICIEMBRE DE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SPAANS WEEKBLAD　VOL.9　EL GORDO　LAS CORTES　LA NAVIDAD", 36, "serif", True, OLIVE, anchor="middle", spacing=11.5)
p.text(975, 372, "TEKSTEN IN HET SPAANS　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "¡EL MARTES 22, EL GORDO!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "A las 9:00 en el Teatro Real: «Compartir nos da la vida».", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Delen geeft ons leven", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Woensdag: het nieuwe parlement", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "LA NOTICIA　Hoofdverhaal", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "«Compartir nos da la vida»: el martes de El Gordo", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "De la redacción de La Lucerna　Nivel de lectura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("El martes 22 de diciembre, España escucha a los niños de San Ildefonso. Compartir nos da la vida: es el lema del anuncio de este año. A las 9:00, en el Teatro Real de Madrid, empieza el Sorteo Extraordinario de Navidad, y durante unas cuatro horas los niños cantan los números y los premios, uno a uno, en directo por televisión y por radio.")
f.para("El Gordo deja 400.000 euros por décimo. El décimo cuesta 20 euros y se comparte: con la familia, con los compañeros del trabajo, con los amigos del bar. Este año se reparten 2.870 millones de euros en premios, 98 millones más que en 2025, con 205 series. El segundo premio son 125.000 euros por décimo y el tercero, 50.000.")
f.para("Hay novedades: todas las bolas son nuevas, las 100.000 de los números y las 1.807 de los premios. Los niños cantan el sorteo desde 1771 y desde 2012 la cita es en el Teatro Real.")
f.para("El anuncio se llama «Corazonada» y cuenta, como ficción, la historia de Edu, que compra un décimo y lo comparte. Un décimo compartido vale más que uno solo, toque o no toque.")
f.para("Y el resultado: El Gordo del martes 22 fue el 11076, vendido sobre todo en Aranda de Duero (Burgos) y también en Cádiz, Málaga y Plasencia, según Loterías. El martes, a las 9:00, todo el país escuchó.")
f.bridge("Uitleg — compartir delen, samen kopen · el décimo tiende lot · la corazonada voorgevoel · tocar winnen (nos toca = wij winnen).")
f.box("LOS PREMIOS　De prijzen", [
    ("400.000 — euros, El Gordo (hoofdprijs per tiende lot)", "serif", False, INK, 20.5, 1.35),
    ("125.000 — euros, el segundo premio (tweede prijs)", "serif", False, INK, 20.5, 1.35),
    ("50.000 — euros, el tercer premio (derde prijs)", "serif", False, INK, 20.5, 1.35),
    ("20.000 — dos cuartos; 6.000 — ocho quintos; 100 — la pedrea (vierde 20.000, vijfde 6.000, kleine 100)", "serif", False, INK, 20.5, 1.35),
])
f.box("EL SORTEO EN CIFRAS　Cijfers", [
    ("2.870 — millones de euros en premios (2.870 miljoen euro in totaal)", "serif", False, INK, 20.5, 1.35),
    ("205 — series; 100.000 números y 1.807 bolas de premios (205 series; 100.000 nummers, 1.807 prijsballen)", "serif", False, INK, 20.5, 1.35),
    ("20 — euros cuesta un décimo (een tiende lot kost 20 euro)", "serif", False, INK, 20.5, 1.35),
])
f.head("AHORA TÚ　Nu jij", 25)
f.ex("A2", "Zinnen aanvullen", "22", "El Gordo wordt op dinsdag 22 december getrokken",
     "El sorteo es el martes ___ de diciembre.", size=20.5)
f.ex("A2", "Zinnen aanvullen", "9:00", "De trekking begint om 9.00 uur",
     "El sorteo empieza a las ___ de la mañana.", size=20.5)
f.ex("A2", "Zinnen aanvullen", "400.000", "Hoofdprijs per tiende lot: 400.000 euro",
     "El Gordo deja ___ euros por décimo.", size=20.5)
f.ex("A2", "Zinnen aanvullen", "20", "Een tiende lot kost 20 euro",
     "Un décimo cuesta ___ euros.", size=20.5)
f.ex("A2", "Zinnen aanvullen", "compartir", "compartir = delen, samen kopen",
     "«___ nos da la vida» es el lema del anuncio.", size=20.5)
f.ex("B1", "Zinnen aanvullen", "cantan", "De kinderen zingen de nummers",
     "Los niños de San Ildefonso ___ los números.", size=20.5)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 720, fill=BOX)
p.text(gx + 22, gy + 40, "CINCO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "CLAVES", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Hoogtepunten　Para entender la semana", 19, "sans", False, GREY)
gt = [
    ("El Gordo, martes 22", 250),
    ("Las Cortes, miércoles 23", 226),
    ("Nochebuena, jueves 24", 196),
    ("Navidad, viernes 25", 158),
    ("San Silvestre, domingo 27", 122),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 92
p.text(gx + 22, byy + 16, "El martes, los números;", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "el miércoles, los diputados.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 68, "Una semana muy española.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 102, "Dinsdag nummers, woensdag parlement.", 19, "sans", False, GREY)

sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "EN ESTA EDICIÓN　Inhoud", 24, "sans", True, OLIVE)
som = [
    ("Pág. 2", "Navidad en casa", "A2"),
    ("Pág. 3", "«Corazonada» y los mercados", "A2→B1"),
    ("Pág. 4", "La Liga descansa", "B1"),
    ("Pág. 5", "Regalos de segunda mano", "B1"),
    ("Pág. 6", "Las nuevas Cortes", "B2"),
    ("Pág. 7", "Tres niveles, tres herramientas", "A2→B2"),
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
p.text(gx, my + 76, "« compartir »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "repartir algo con otros: un décimo, una mesa, una alegría.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "compartir = delen, samen kopen.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
p.rect(ix, iy, iw, 320, fill=BOX)
image(p, "teatro_real1890.jpg", ix + 20, iy + 20, 380, 280)
p.para(ix + 420, iy + 44, "Un baile en el Teatro Real, en 1890. El martes 22, a las 9:00, los niños de San Ildefonso cantan allí los números de El Gordo.", 20.5, "serif", False, INK, iw - 440, 1.42)
p.para(ix + 420, iy + 200, "Grabado, 1890 — dominio público (Wikimedia Commons)", 15.5, "sans", False, GREY, iw - 440, 1.3)
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-citas")
f2.head("UNA SEMANA, CINCO CITAS", 23)
f2.para("El lunes 21, el último partido del año y la feria de Santo Tomás en Bilbao; el martes 22, El Gordo; el miércoles 23, las nuevas Cortes; el jueves 24, Nochebuena; y el domingo 27, la San Silvestre de Salamanca.", 22.5)
f2.para("Nuestro consejo: marca las fechas en el calendario y lee cada resultado con su fecha y su fuente.", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "BREVES　Kort nieuws", 24, "sans", True, OLIVE)
brefs = [
    ("LAS CORTES", "El miércoles 23, a las 10:00, se constituyen las Cortes. (Página 6)"),
    ("NAVIDAD", "El viernes 25, fiesta en toda España; el 26, solo en Cataluña y Baleares."),
    ("EN CASA", "El viernes 25: «Stranger Things» en casa y «Jumanji» en cines."),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ RELÁMPAGO　Bliksemquiz", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lees de voorpagina en kies het juiste antwoord　Antwoorden op pagina 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Meerkeuze", "B", "El Gordo wordt op dinsdag 22 december getrokken",
      "El Gordo se sortea el... A. lunes 21 · B. martes 22 · C. viernes 25", size=21)
qf.ex("A2", "Meerkeuze", "C", "Tweede prijs: 125.000 euro",
      "El segundo premio son... A. 50.000 · B. 400.000 · C. 125.000 euros", size=21)
qf.ex("A2", "Meerkeuze", "A", "De reclamespot van dit jaar heet Corazonada",
      "El anuncio de este año se llama... A. Corazonada · B. Navidad · C. Suerte", size=21)
qf.ex("A2", "Meerkeuze", "B", "Nieuw parlement: woensdag 23 december",
      "Las nuevas Cortes se constituyen el... A. martes 22 · B. miércoles 23 · C. jueves 24", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-portada.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VIDA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VIDA　Leven", "La Lucerna", "NIVEL A2　Navidad en casa　Kerst thuis")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1620, tag="P2-feature")
f.title("Navidad en casa: la mesa, el colegio y los Reyes", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2")
f.para("El jueves 24 es Nochebuena: no es fiesta oficial, pero es la noche de la cena en familia. A las 21:00, muchas casas encienden la tele para escuchar el mensaje de Navidad del rey Felipe VI. Este año el tema fue «el abrazo» de la convivencia: el Rey pidió superar las divisiones con respeto, escucha y diálogo, y dijo a los jóvenes que no merecen heredar «un país enfadado y dividido». También habló de la crisis de la vivienda y de la inmigración.")
f.para("El viernes 25, Navidad, es fiesta en toda España. El sábado 26, San Esteban, es fiesta solo en Cataluña y en las Illes Balears. Y el colegio cierra: en la mayoría de las comunidades, el último día de clase es el martes 22; en Cataluña, Galicia y la Comunitat Valenciana, el lunes 21. La vuelta, entre el 7, el 8 y el 11 de enero, según la comunidad.")
f.para("La mesa de Navidad cuesta más. La OCU midió a finales de noviembre 17 alimentos frescos en siete ciudades: suben un 8,6 % en un año, la subida mayor desde 2018. Quince de los diecisiete suben. La pularda sube un 72 % y las almejas, un 27 %. Solo bajan el besugo y las ostras. La tercera medición de la OCU, publicada el 23 de diciembre, deja la cesta un 8,9 % más cara que a finales de noviembre y casi un 7 % más que en 2025. Su consejo: comprar antes, congelar lo que se pueda y comparar precios.")
f.para("Y ya se escribe a los Reyes. Los niños preparan su carta y se la dan a un paje o al cartero real. La cabalgata es el martes 5 de enero por la tarde, y el miércoles 6, fiesta en toda España, se abren los regalos y se come roscón. En el roscón hay una figurita y una haba: quien encuentra la haba, paga el roscón.")
f.box("LA MESA　De kersttafel in cijfers", [
    ("+8,6 % — subida media de 17 alimentos frescos (17 verse producten gemiddeld 8,6% duurder)", "serif", False, INK, 21, 1.36),
    ("+72 % — la pularda; +27 %, las almejas (gemeste hen +72%; venusschelpen +27%)", "serif", False, INK, 21, 1.36),
    ("−27 % — el besugo; −20 %, las ostras (zeebrasem −27%; oesters −20%)", "serif", False, INK, 21, 1.36),
    ("7 — ciudades de la muestra, a finales de noviembre (steekproef in zeven steden, eind november; geen landelijke prijs)", "serif", False, INK, 21, 1.36),
])
f.head("HABLAR DE LA NAVIDAD", 25)
f.para("«Poner la mesa» es prepararla para cenar. «Escribir la carta a los Reyes» es pedir los regalos por carta. Y «volver al colegio» es regresar a clase en enero: «Volvemos el 11 de enero».", 23)
f.para("¿Cuánto se gasta en regalos? Una encuesta de la OCU de diciembre de 2025 —ojo, del año pasado— calculó 370 euros de media en regalos: 192 para Reyes y 178 para Navidad. En España, los Reyes todavía ganan a Papá Noel, aunque muchas casas celebran las dos fechas.")
f.box("EN CASA　De gezinskalender", [
    ("24 dic — Nochebuena: cena y mensaje del rey, 21:00 (kerstavond: diner en toespraak van de koning)", "serif", False, INK, 21, 1.36),
    ("25 dic — Navidad, fiesta en toda España (Kerstmis, feestdag in heel Spanje)", "serif", False, INK, 21, 1.36),
    ("5 ene — cabalgata de Reyes por la tarde (optocht van de Drie Koningen)", "serif", False, INK, 21, 1.36),
    ("6 ene — Reyes: regalos y roscón (Driekoningen: cadeaus en roscón)", "serif", False, INK, 21, 1.36),
])
f.head("LA CARTA A LOS REYES", 25)
f.para("La carta se escribe en casa y se entrega en mano: al paje del centro comercial, al cartero real de la plaza o en el buzón del ayuntamiento. La fórmula es casi siempre la misma: «Queridos Reyes Magos: este año he sido bueno. Me gustaría…». Después, la lista corta y un gracias. En la página 8 tienes un modelo para escribir la tuya.")
f.gloss("la Nochebuena kerstavond · la pularda gemeste hen · las almejas venusschelpen · el roscón driekoningentaart · la cabalgata optocht.")
f.end_report()

ix = COLX[3]
facts = ["El viernes 25 de diciembre es fiesta en toda España; el sábado 26, San Esteban, solo en Cataluña y Baleares.",
         "La mayoría de los colegios cierran el martes 22; Cataluña, Galicia y Valencia, el lunes 21.",
         "La cabalgata de Reyes es el martes 5 de enero y el roscón se come el miércoles 6."]
sy3 = 200
sh = 48 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.53 + 33 for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "¿SABÍAS QUE…?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Qué cenas en Nochebuena? ¿Escribes a los Reyes o a Papá Noel? Escribe dos frases en español y envíalas a la redacción: las mejores salen en la página 7, «Cartas de los lectores»."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Wat eet jij op kerstavond? Schrijf je aan de Drie Koningen of aan de Kerstman? Stuur twee zinnen in het Spaans naar de redactie: de mooiste komen op pagina 7, «Brieven van lezers».", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　En jij?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Wat eet jij op kerstavond? Schrijf je aan de Drie Koningen of aan de Kerstman? Stuur twee zinnen in het Spaans naar de redactie: de mooiste komen op pagina 7, «Brieven van lezers».", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

dy = 1650
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "LOS DÍAS DE LA SEMANA　Zo zeg je de datum", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "lunes 21 – domingo 27 de diciembre　maandag 21 tot en met zondag 27 december", 20, "sans", False, GREY, anchor="end")
lx = MX
ly = dy + 58
for d, t in [
    ("lunes 21", "el lunes 21 — Santo Tomás en Bilbao y el Athletic–Betis"),
    ("martes 22", "el martes 22 — El Gordo, a las 9:00, en el Teatro Real"),
    ("miércoles 23", "el miércoles 23 — se constituyen las nuevas Cortes"),
    ("jueves 24", "el jueves 24 — Nochebuena: cena en familia y mensaje del rey"),
]:
    p.text(lx, ly + 24, d, 24, "serif", True, OLIVE)
    p.text(lx + 240, ly + 24, t, 21, "sans", False, GREY)
    ly += 31
ly = dy + 58
rx = MX + 910
for d, t in [
    ("viernes 25", "el viernes 25 — Navidad, fiesta en toda España"),
    ("sábado 26", "el sábado 26 — San Esteban, fiesta en Cataluña y Baleares"),
    ("domingo 27", "el domingo 27 — San Silvestre en Salamanca, a las 12:00"),
]:
    p.text(rx, ly + 24, d, 24, "serif", True, OLIVE)
    p.text(rx + 240, ly + 24, t, 21, "sans", False, GREY)
    ly += 31
p.para(lx, dy + 196, "Ojo: los días de la semana y los meses van en minúscula — «el lunes 21», «el martes 22 de diciembre» — y la fecha lleva artículo: «el 22 de diciembre», no «diciembre 22».", 20.5, "serif", False, INK, RIGHT - lx, 1.42)

ey = dy + 228
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Oefeningen pagina 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antwoorden op pagina 8　Niveaus staan door elkaar; zoek op nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　LAS FECHAS", 25)
e.bridge("Vul de zinnen aan met de juiste datumvorm.")
e.ex("A2", "Zinnen aanvullen", "24", "Kerstavond is op donderdag 24 december",
     "Nochebuena es el jueves ___ de diciembre.", instr="Vul in", size=20, gap=8)
e.ex("A2", "Zinnen aanvullen", "25", "Kerstmis is op vrijdag 25 december, feestdag in heel Spanje",
     "Navidad es el viernes ___ de diciembre.", instr="Vul in", size=20, gap=8)
e.ex("A2", "Zinnen aanvullen", "22", "De meeste scholen sluiten op dinsdag 22 december",
     "La mayoría de los colegios cierran el martes ___.", instr="Vul in", size=20, gap=8)
e.ex("A2", "Zinnen aanvullen", "5", "Optocht Drie Koningen: di-avond 5 januari",
     "La cabalgata de Reyes es el martes ___ de enero.", instr="Vul in", size=20, gap=8)
e.ex("A2", "Zinnen aanvullen", "6", "Op 6 januari eet men roscón",
     "El roscón se come el miércoles ___ de enero.", instr="Vul in", size=20, gap=8)
e.head("B　IR + A + INFINITIVO", 25)
e.bridge("Vul aan met ir + a + infinitief (iets gaan doen).")
e.ex("A2", "Zinnen aanvullen", "voy", "voy a + infinitivo (ik ga)",
     "Yo ___ a cenar en casa el jueves. (ir)", instr="Vul in", size=20, gap=8)
e.ex("A2", "Zinnen aanvullen", "vas", "vas a + infinitivo (jij gaat)",
     "¿Tú ___ a escribir a los Reyes? (ir)", instr="Vul in", size=20, gap=8)
e.ex("A2", "Zinnen aanvullen", "vamos", "vamos a + infinitivo (wij gaan)",
     "Nosotros ___ a poner la mesa. (ir)", instr="Vul in", size=20, gap=8)
e.ex("B1", "Zinnen aanvullen", "van", "van a + infinitivo (zij gaan)",
     "Los colegios ___ a cerrar el martes 22. (ir)", instr="Vul in", size=20, gap=8)
e.ex("B1", "Zinnen aanvullen", "va", "va a + infinitivo (zij gaat)",
     "Ella ___ a comprar el roscón. (ir)", instr="Vul in", size=20, gap=8)
e.head("C　COMPRENSIÓN", 25)
e.bridge("Lees de tekst op pagina 2 en kies het juiste antwoord.")
e.ex("A2", "Meerkeuze", "A", "Toespraak van de koning op kerstavond om 21.00 uur",
     "El mensaje del rey es el jueves a las... A. 21:00 · B. 9:00 · C. 12:00", size=20, gap=8)
e.ex("A2", "Meerkeuze", "B", "San Esteban: alleen Catalonië en Balearen",
     "San Esteban es fiesta en... A. toda España · B. Cataluña y Baleares · C. Madrid", size=20, gap=8)
e.ex("A2", "Meerkeuze", "B", "Kerstproducten zijn gemiddeld 8,6% duurder",
     "La mesa de Navidad sube un... A. 72 % · B. 8,6 % · C. 27 %", size=20, gap=8)
e.ex("B1", "Meerkeuze", "B", "Wie de haba vindt, betaalt de roscón",
     "Quien encuentra la haba en el roscón... A. gana un premio · B. paga el roscón · C. escribe la carta", size=20, gap=8)
e.head("D　LAS PALABRAS", 25)
e.match_set("A2", "Woorden combineren",
            ["la Nochebuena", "el roscón", "la cabalgata", "las almejas"],
            ["un marisco de la mesa de Navidad",
             "la noche del 24 de diciembre, cena en familia",
             "el desfile de los Reyes, el 5 de enero",
             "el dulce redondo del 6 de enero, con figurita y haba"],
            ["b", "d", "c", "a"],
            ["Nochebuena = kerstavond b", "roscón = driekoningentaart d", "cabalgata = optocht c", "almejas = venusschelpen a"],
            instr="Koppel woord en uitleg")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vida.svg")
print("P2 saved, exercises so far:", len(REG))
