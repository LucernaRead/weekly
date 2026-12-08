# -*- coding: utf-8 -*-
# W51 ES core (VOL.8) — week 14–20 Dec 2026. Structure/counts mirror W50 (150 ex).
# TO-FILL: RAE director result (2nd vote Thu 10 Dec); J16 results (11–14 Dec);
# Champions MD6 results (8–9 Dec). All after build time (7 Dec). See WEEKLY-KIT.md §6.
# W50 promises honoured: El Gordo (lead, preview), street Christmas (P2),
# reader letters (P7, example + disclosure, no real letters arrived),
# Champions continues (P4, results commentary), year-end cinema (P3).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PORTADA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 8　OCTAVA EDICIÓN", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "CADA SEMANA EN ESPAÑOL　JEDE WOCHE　SPANISCH, WIE SPANIEN ES LIEST", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SEMANA DEL 14 AL 20 DE DICIEMBRE DE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SPANISCHE WOCHENZEITUNG　VOL.8　EL GORDO　LA INVESTIDURA　EL CINE", 36, "serif", True, OLIVE, anchor="middle", spacing=1.0)
p.text(975, 372, "EL PERIÓDICO SEMANAL PARA APRENDER — LA VIDA REAL, EN ESPAÑOL, DESDE ESPAÑA", 16, "sans", False, GREY, anchor="middle")
p.text(975, 614, "SPANISCHER TEXT　DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "¡EL GORDO LLEGA EL MARTES 22!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "El sorteo, a las 9:00 en el Teatro Real: 2.870 millones en premios.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "NOCH 8 TAGE　DIESE WOCHE KAUFEN", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Das Ergebnis in VOL.9", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "LA NOTICIA　SCHLAGZEILE", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "El Gordo llega el martes 22: la semana del décimo", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "De la redacción de La Lucerna　Nivel de lectura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("El martes 22 de diciembre, a las 9:00, empieza en el Teatro Real de Madrid el Sorteo Extraordinario de Navidad. Los niños de San Ildefonso cantan los números y los premios, uno a uno, en directo por televisión y por radio.")
f.para("Este año, Loterías y Apuestas del Estado reparte 2.870 millones de euros, 98 millones más que en 2025. El Gordo deja 400.000 euros por décimo. El décimo cuesta 20 euros. El segundo premio son 125.000 euros y el tercero, 50.000. Hay 205 series y se estrenan todas las bolas: las 100.000 de los números y las 1.807 de los premios.")
f.para("La campaña de este año se llama «Corazonada» y rinde homenaje a los donantes de órganos y a la sanidad pública. Una corazonada es eso que sientes sin saber por qué: «Tengo la corazonada de que este año nos toca».")
f.para("El décimo se comparte: con la familia, con los compañeros del trabajo, con los amigos del bar. Comprarlo es casi un ritual: la cola en la administración, el número de la suerte, el décimo guardado en el bolsillo. Esta es la última semana para comprar el de última hora.")
f.para("El resultado no está en este número: el sorteo es el martes 22, después de nuestra semana. El número premiado y la lista de premios, en el próximo número.")
f.bridge("el décimo, ein Lotterielos (ein Zehntel) · el bombo, die Lostrommel · la corazonada, eine Vorahnung · compartir un décimo, ein Los teilen.")
f.box("LOS PREMIOS　Preise", [
    ("400.000 — euros por décimo, El Gordo (Hauptpreis pro Los: 400.000 Euro)", "serif", False, INK, 20.5, 1.35),
    ("125.000 — euros, el segundo premio (zweiter Preis: 125.000 Euro)", "serif", False, INK, 20.5, 1.35),
    ("50.000 — euros, el tercer premio (dritter Preis: 50.000 Euro)", "serif", False, INK, 20.5, 1.35),
    ("20 — euros cuesta un décimo (ein Los kostet 20 Euro)", "serif", False, INK, 20.5, 1.35),
])
f.box("EL SORTEO EN CIFRAS　Zahlen", [
    ("2.870 — millones de euros en premios, 98 más que en 2025 (Gesamtpreise: 2,87 Mrd. Euro, 98 Mio. mehr als 2025)", "serif", False, INK, 20.5, 1.35),
    ("205 — series en el sorteo (205 Serien)", "serif", False, INK, 20.5, 1.35),
    ("100.000 — números en el bombo; 1.807 premios (100.000 Nummern, 1.807 Preise)", "serif", False, INK, 20.5, 1.35),
])
f.head("AHORA TÚ　DU BIST DRAN", 25)
f.ex("A2", "Sätze vervollständigen", "22", "El Gordo gezogen am Dienstag, 22. Dezember",
     "El sorteo es el martes ___ de diciembre.", size=20.5)
f.ex("A2", "Sätze vervollständigen", "9:00", "Ziehung um 9:00 Uhr",
     "El sorteo empieza a las ___ de la mañana.", size=20.5)
f.ex("A2", "Sätze vervollständigen", "400.000", "Hauptpreis: 400.000 Euro pro Los",
     "El Gordo deja ___ euros por décimo.", size=20.5)
f.ex("A2", "Sätze vervollständigen", "20", "Ein Los kostet 20 Euro",
     "Un décimo cuesta ___ euros.", size=20.5)
f.ex("A2", "Sätze vervollständigen", "2.870", "Gesamtpreise: 2,87 Mrd. Euro",
     "Este año se reparten ___ millones de euros.", size=20.5)
f.ex("B1", "Sätze vervollständigen", "cantan", "Die Kinder singen die Zahlen",
     "Los niños de San Ildefonso ___ los números.", size=20.5)
f.end_report()

# ---- claves de la semana (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 720, fill=BOX)
p.text(gx + 22, gy + 40, "CINCO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "CLAVES", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Fünf Themen　Para entender la semana", 19, "sans", False, GREY)
gt = [
    ("El Gordo, martes 22", 250),
    ("La investidura se negocia", 226),
    ("Los Goya, martes 15", 196),
    ("La Copa, del 15 al 17", 158),
    ("La Liga cierra el año", 122),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 92
p.text(gx + 22, byy + 16, "Cinco claves, sin números", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "inventados: el resultado", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 68, "llega en el VOL.9.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 102, "Fünf Themen, keine erfundenen Zahlen.", 19, "sans", False, GREY)

# ---- sommaire (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "EN ESTA EDICIÓN　INHALT", 24, "sans", True, OLIVE)
som = [
    ("Pág. 2", "La Navidad toma las calles", "A2"),
    ("Pág. 3", "El cine cierra el año", "A2→B1"),
    ("Pág. 4", "La Liga cierra el año", "B1"),
    ("Pág. 5", "Benidorm Fest: las canciones", "B1"),
    ("Pág. 6", "Cómo se elige un presidente", "B2"),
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

# ---- word of the week (col 3) ----
my = 1652
p.text(gx, my + 24, "LA PALABRA DE LA SEMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« el décimo »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "la décima parte de un billete: cuesta 20 euros y puede valer 400.000 euros.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "„décimo“ = Lotterielos (ein Zehntel), 20 Euro", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
p.rect(ix, iy, iw, 320, fill=BOX)
image(p, "teatro_real1890.jpg", ix + 20, iy + 20, 380, 280)
p.para(ix + 420, iy + 44, "Un baile en el Teatro Real, en 1890. El martes 22, a las 9:00, los niños de San Ildefonso cantan allí los números de El Gordo.", 20.5, "serif", False, INK, iw - 440, 1.42)
p.para(ix + 420, iy + 200, "Grabado, 1890 — dominio público (Wikimedia Commons)", 15.5, "sans", False, GREY, iw - 440, 1.3)
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-citas")
f2.head("UNA SEMANA, CINCO CITAS", 23)
f2.para("El martes 15, las nominaciones a los Goya; el jueves 17, las canciones del Benidorm Fest; el sábado 19, los Forqué; el domingo 20, el Deportivo–Real Madrid; y el martes 22, El Gordo.", 22.5)
f2.para("Nuestro consejo: marca las fechas en el calendario y lee cada resultado con su fecha y su fuente.", 22.5)
f2.end_report()
# col 3 BREVES
bx = COLX[3]
p.rect(bx, 1874, CW, 432, fill=BOX)
p.text(bx + 22, 1914, "BREVES　KURZNACHRICHTEN", 24, "sans", True, OLIVE)
brefs = [
    ("LA RAE", "El jueves 10, segunda votación para elegir director. Resultado: [TO-FILL — DIRECTOR DE LA RAE]."),
    ("GRANADA", "Capital Europea de la Cultura 2031: el anuncio llegó el jueves 3. (Página 3)"),
    ("VALENCIA", "La DANA del domingo 6 deja más de 100 litros por metro cuadrado; el Maratón, bajo la lluvia."),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ RELÁMPAGO　BLITZQUIZ", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lies die Titelseite und wähle richtig　Antworten auf Seite 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Multiple Choice", "B", "El Gordo gezogen am Dienstag, 22. Dezember",
      "El Gordo se sortea el... A. lunes 14 · B. martes 22 · C. domingo 20", size=21)
qf.ex("A2", "Multiple Choice", "C", "Zweiter Preis: 125.000 Euro",
      "El segundo premio son... A. 50.000 · B. 400.000 · C. 125.000 euros", size=21)
qf.ex("A2", "Multiple Choice", "A", "Kampagne dieses Jahr: „Corazonada“",
      "La campaña de este año se llama... A. Corazonada · B. Navidad · C. Suerte", size=21)
qf.ex("A2", "Multiple Choice", "B", "Ziehung im Teatro Real",
      "El sorteo se celebra en... A. el Congreso · B. el Teatro Real · C. la Plaza Mayor", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-portada.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VIDA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VIDA　Leben", "La Lucerna", "NIVEL A2　La Navidad en las calles　Weihnachten auf den Straßen")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("La Navidad toma las calles: mercados, luces y belenes", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2")
f.para("La Navidad ya está en la calle. El mercado de la Plaza Mayor abre del 27 de noviembre al 31 de diciembre. Tiene 104 casetas con belenes, adornos y artículos de broma. Es el mercado más famoso de la Navidad española.")
f.para("En Barcelona, la Fira de Santa Llúcia abre del 27 de noviembre al 23 de diciembre. La Fira de Santa Llúcia se celebra desde 1786. Es la feria navideña más antigua de Cataluña. Allí se compra el tió, el tronco que «caga» regalos, y el caganer, la figurita más famosa del belén catalán.")
f.para("En Sevilla, la Feria del Belén abre hasta el 22 de diciembre. Y las luces ya brillan en toda España: en Madrid, del 21 de noviembre al 6 de enero; en Vigo, desde el 14 de noviembre; y en Málaga, la calle Larios se llena de luz cada noche.")
f.para("Y para patinar, La Navideña de la Plaza de España, en Madrid, abre hasta el 7 de enero, con pista de hielo. La Feria de Santo Tomás de Bilbao es de un solo día: el lunes 21 de diciembre, fuera de nuestra semana, pero apúntalo.")
f.box("LA NAVIDAD EN LAS CALLES　Märkte", [
    ("Plaza Mayor, Madrid — 27 nov – 31 dic: 104 casetas (Plaza Mayor: 27. November–31. Dezember, 104 Stände)", "serif", False, INK, 21, 1.36),
    ("Santa Llúcia, Barcelona — 27 nov – 23 dic: desde 1786 (Santa Llúcia: 27. November–23. Dezember, seit 1786)", "serif", False, INK, 21, 1.36),
    ("Feria del Belén, Sevilla — hasta el 22 dic (Belén-Markt Sevilla: bis 22. Dezember)", "serif", False, INK, 21, 1.36),
    ("Luces de Madrid — 21 nov – 6 ene; Vigo, desde el 14 nov (Madrid: 21. November–6. Januar; Vigo: ab 14. November)", "serif", False, INK, 21, 1.36),
])
f.head("HABLAR DE LA NAVIDAD", 25)
f.para("«Poner el belén» es montar la escena del Nacimiento en casa. «El mercado abre hasta el 31» y «la pista de hielo abre el 21 de noviembre». Y «hacer las compras de Navidad» es comprar los regalos y la comida de las fiestas.", 23)
f.gloss("el belén, die Krippe · la caseta, ein Marktstand · el tió, der Weihnachtsklotz · el caganer, eine katalanische Krippenfigur · el alumbrado, die Beleuchtung.")
f.end_report()

# col 3: facts + ¿Y tú? (sequential, measured)
ix = COLX[3]
facts = ["España roza los 90 millones de turistas internacionales en los diez primeros meses del año: un récord, con un gasto de 127.524 millones de euros.",
         "La Fira de Santa Llúcia se celebra desde 1786: es la feria navideña más antigua de Cataluña.",
         "El Gordo se sortea el martes 22, a las 9:00, en el Teatro Real: 2.870 millones en premios."]
sy3 = 200
sh = 48 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.53 + 33 for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "¿SABÍAS QUE…?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Vas al mercado de Navidad de tu ciudad? ¿Pones el belén en casa o prefieres el árbol? Escribe dos frases en español y envíalas a la redacción: las mejores salen en la página 7, «Cartas de los lectores»."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Gehst du auf den Weihnachtsmarkt in deiner Stadt? Stellst du zu Hause einen Belén auf oder lieber einen Baum? Schreib zwei Sätze auf Spanisch und schick sie an die Redaktion.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　UND DU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Gehst du auf den Weihnachtsmarkt in deiner Stadt? Stellst du zu Hause einen Belén auf oder lieber einen Baum? Schreib zwei Sätze auf Spanisch und schick sie an die Redaktion.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- Decir la fecha wide box ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "LOS DÍAS DE LA SEMANA　SO SAGT MAN DAS DATUM", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "lunes 14 – domingo 20 de diciembre　Montag, 14. bis Sonntag, 20. Dezember", 20, "sans", False, GREY, anchor="end")
lx = MX
ly = dy + 58
for d, t in [
    ("lunes 14", "el lunes 14 — la jornada 16 se cierra con el Espanyol–Celta"),
    ("martes 15", "el martes 15 — las nominaciones a los Goya, a las 11:00"),
    ("miércoles 16", "el miércoles 16 — Copa: el Atlético visita al Arosa"),
    ("jueves 17", "el jueves 17 — Benidorm Fest: suenan las canciones"),
]:
    p.text(lx, ly + 24, d, 24, "serif", True, OLIVE)
    p.text(lx + 240, ly + 24, t, 21, "sans", False, GREY)
    ly += 36
ly = dy + 58
rx = MX + 910
for d, t in [
    ("viernes 18", "el viernes 18 — «Dune: Parte tres» llega a los cines"),
    ("sábado 19", "el sábado 19 — los Forqué y el Barça–Real Sociedad"),
    ("domingo 20", "el domingo 20 — Deportivo–Real Madrid, a las 21:00"),
]:
    p.text(rx, ly + 24, d, 24, "serif", True, OLIVE)
    p.text(rx + 240, ly + 24, t, 21, "sans", False, GREY)
    ly += 36
p.para(lx, dy + 226, "Ojo: los días de la semana y los meses van en minúscula — «el lunes 14», «el martes 15 de diciembre» — y la fecha lleva artículo: «el 14 de diciembre», no «diciembre 14».", 20.5, "serif", False, INK, RIGHT - lx, 1.42)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Übungen zu Seite 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Aufgaben gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　LAS FECHAS", 25)
e.bridge("Ergänze die Sätze mit der richtigen Datumsform.")
e.ex("A2", "Sätze vervollständigen", "31", "Weihnachtsmarkt bis 31. Dezember",
     "El mercado de la Plaza Mayor abre hasta el ___ de diciembre.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "1786", "Santa Llúcia seit 1786",
     "La Fira de Santa Llúcia se celebra desde ___.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "22", "Belén-Markt Sevilla bis 22. Dezember",
     "La Feria del Belén de Sevilla abre hasta el ___ de diciembre.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "7", "La Navideña bis 7. Januar",
     "La Navideña de la Plaza de España abre hasta el ___ de enero.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "21", "Santo Tomás in Bilbao: Montag, 21. Dezember",
     "La Feria de Santo Tomás es el lunes ___ de diciembre.", instr="Ausfüllen", size=20, gap=8)
e.head("B　IR + A + INFINITIVO", 25)
e.bridge("Ergänze mit ir + a + Infinitiv (etwas vorhaben).")
e.ex("A2", "Sätze vervollständigen", "voy", "voy a + infinitivo (ich werde)",
     "Yo ___ a comprar un décimo. (ir)", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "vas", "vas a + infinitivo (du wirst)",
     "¿Tú ___ a poner el belén? (ir)", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "vamos", "vamos a + infinitivo (wir werden)",
     "Nosotros ___ a patinar en la pista de hielo. (ir)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "van", "van a + infinitivo (sie werden)",
     "Los mercados ___ a abrir hasta el 31 de diciembre. (ir)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "va", "va a + infinitivo (sie wird)",
     "Ella ___ a comprar un caganer. (ir)", instr="Ausfüllen", size=20, gap=8)
e.head("C　COMPRENSIÓN", 25)
e.bridge("Lies den Artikel auf Seite 2 und wähle die richtige Antwort.")
e.ex("A2", "Multiple Choice", "A", "Plaza Mayor: 104 Stände",
     "La Plaza Mayor tiene... A. 104 casetas · B. 14 casetas · C. 40 casetas", size=20, gap=8)
e.ex("A2", "Multiple Choice", "B", "Die Fira de Santa Llúcia endet am 23. Dezember",
     "La Fira de Santa Llúcia cierra el... A. 31 de diciembre · B. 23 de diciembre · C. 7 de enero", size=20, gap=8)
e.ex("A2", "Multiple Choice", "B", "der tió ist ein Klotz, der Geschenke „macht“",
     "El tió es... A. una luz · B. un tronco que «caga» regalos · C. una canción", size=20, gap=8)
e.ex("B1", "Multiple Choice", "B", "Die Eisbahn ist an der Plaza de España",
     "La pista de hielo está en... A. la Plaza Mayor · B. la Plaza de España · C. Sevilla", size=20, gap=8)
e.head("D　LAS PALABRAS", 25)
e.match_set("A2", "Wörter zuordnen",
            ["el belén", "la caseta", "el tió", "el alumbrado"],
            ["un puesto del mercado de Navidad",
             "las luces de Navidad de la calle",
             "la escena del Nacimiento",
             "un tronco que «caga» regalos en Cataluña"],
            ["c", "a", "d", "b"],
            ["belén = Krippe c", "caseta = Marktstand a", "tió = Weihnachtsklotz d", "alumbrado = Beleuchtung b"],
            instr="Zuordnen")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vida.svg")
print("P2 saved, exercises so far:", len(REG))
