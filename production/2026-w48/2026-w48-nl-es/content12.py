# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · VOORPAGINA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL.5", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "ELKE WEEK IN HET NEDERLANDS　CADA SEMANA EN NEERLANDÉS", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WEEK VAN 23 TOT EN MET 29 NOVEMBER 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "De Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SEMANARIO NEERLANDÉS　VOL.5　DE KLASSIEKER　PAKJESAVOND", 36, "serif", True, OLIVE, anchor="middle", spacing=8)
p.text(975, 372, "DE WEKELIJKSE KRANT OM NEDERLANDS TE LEREN — HET ECHTE NEDERLAND, IN HET NEDERLANDS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "DINSDAG EUROPEES VOETBAL!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "PSV speelt in Madrid tegen Real Madrid — Feyenoord thuis tegen FC Porto.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Martes, noche europea: el PSV visita al Real Madrid", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Esta semana: los tres partidos del Feyenoord en De Kuip　Derbi el domingo", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
# "Dinsdag: PSV in Madrid, Feyenoord thuis" = 34 non-whitespace chars ≤ 56 (LIMITS.headline).
# Measured 53pt serif bold: 1068.7px < 1323px column span, one line (the 49-char first
# draft measured 1525px and would wrap to 2 lines, shifting the numbers-box cliff).
hy = 590
p.text(MX, hy + 26, "HET NIEUWS　NOTICIA PRINCIPAL", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Dinsdag: PSV in Madrid, Feyenoord thuis", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Van de redactie van De Lucerna　Leesniveau: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Op dinsdag 24 november is het Europees voetbal: PSV speelt in Madrid tegen Real Madrid en Feyenoord speelt thuis tegen FC Porto. Beide wedstrijden beginnen om 21:00 uur en zijn live te zien op Ziggo Sport. Het is de vijfde wedstrijd in de groepsfase van de Champions League.")
f.para("Voor Feyenoord is het een drukke week in De Kuip: zaterdag 21 november thuis tegen Excelsior, dinsdag tegen FC Porto en zondag 29 november thuis tegen Ajax. Drie wedstrijden in negen dagen — allemaal in Rotterdam.")
f.para("Zondag 29 november om 14:30 uur is het Feyenoord – Ajax: de Klassieker, de grootste wedstrijd van Nederland. Na twaalf wedstrijden staat PSV bovenaan met 26 punten; Feyenoord en Ajax hebben allebei 25 punten. De winnaar van de Klassieker doet bovenaan mee.")
f.para("Maandagavond 16 november viel in Berlijn de beslissing in groep 2 van de Nations League: Oranje speelde tegen Duitsland. De nummers één en twee van de groep gaan naar de kwartfinales in maart 2027.")
f.para("En de schoen staat klaar: na de intocht is het nu de tijd van de schoen. Pakjesavond, de avond met de grote cadeaus, is op zaterdag 5 december — over twaalf dagen, vanaf maandag 23 november.")
f.bridge("Nota — de groepsfase la fase de grupos · de klassieker el derbi neerlandés · thuis en casa · uit fuera de casa.")
f.box("DE WEEK IN CIJFERS　EN CIFRAS", [
    ("24 — noviembre: Real Madrid – PSV; Feyenoord – FC Porto (24 de noviembre: Real Madrid–PSV; Feyenoord–Oporto)", "serif", False, INK, 20, 1.35),
    ("21:00 — el saque inicial en Madrid y Róterdam (21:00: las dos ciudades a la vez)", "serif", False, INK, 20, 1.35),
    ("29 — noviembre: Feyenoord – Ajax, el Klassieker (29 de noviembre: Feyenoord–Ajax, el derbi neerlandés)", "serif", False, INK, 20, 1.35),
    ("5 — diciembre: Pakjesavond, dentro de 12 días (5 de diciembre: Pakjesavond, faltan 12 días)", "serif", False, INK, 20, 1.35),
], tsize=22)
f.head("NU JIJ　AHORA TÚ", 25)
f.ex("A2", "Completar las frases", "21:00", "Real Madrid–PSV: saque inicial el martes a las 21:00",
     "Real Madrid – PSV begint dinsdag om ___ uur.", size=19.5, gap=6)
f.ex("A2", "Completar las frases", "Madrid", "El PSV juega el martes fuera de casa en Madrid contra el Real Madrid",
     "PSV speelt dinsdag in ___ tegen Real Madrid.", size=19.5, gap=6)
f.ex("A2", "Completar las frases", "29", "El Feyenoord–Ajax es el domingo 29 de noviembre",
     "Feyenoord – Ajax is op zondag ___ november.", size=19.5, gap=6)
f.ex("A2", "Completar las frases", "5", "Pakjesavond cae el 5 de diciembre",
     "Pakjesavond is op zaterdag ___ december.", size=19.5, gap=6)
f.ex("A2", "Completar las frases", "26", "El PSV lidera la Eredivisie con 26 puntos tras 12 jornadas",
     "PSV heeft na 12 wedstrijden ___ punten.", size=19.5, gap=6)
f.ex("B1", "Completar las frases", "speelt", "El Feyenoord juega tres partidos en nueve días en De Kuip",
     "Feyenoord ___ (spelen) drie wedstrijden in negen dagen.", size=19.5, gap=6)
f.end_report()

# ---- deze week agenda (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "DEZE WEEK", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "　ESTA SEMANA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Agenda van de week　CITAS SEMANALES", 19, "sans", False, GREY)
gt = [
    ("DI 24", "Real Madrid – PSV, 21:00"),
    ("DI 24", "Feyenoord – FC Porto"),
    ("VR 27", "Black Friday"),
    ("ZA 28", "Excelsior – Telstar"),
    ("ZO 29", "Feyenoord – Ajax, 14:30"),
]
byy = gy + 150
for i, (lab, vol) in enumerate(gt):
    p.text(gx + 22, byy + 22, lab, 20, "serif", True, OLIVE)
    p.text(gx + 110, byy + 22, vol, 20, "serif", False, INK)
    byy += 62
p.text(gx + 22, byy + 16, "Alle data en tijden staan ook", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "in de artikelen op pagina 2–6.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, "Fechas y horas: artículos, págs. 2 a 6.", 19, "sans", False, GREY)

# ---- inhoud (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN DEZE EDITIE　ESTE NÚMERO", 22, "sans", True, OLIVE)
som = [
    ("Pag. 2", "De schoen en de koopjes", "A2"),
    ("Pag. 3", "Een week na de intocht", "A2→B1"),
    ("Pag. 4", "De Klassieker", "B1"),
    ("Pag. 5", "Robinson en surprises", "B1"),
    ("Pag. 6", "Kopen of zelf maken?", "B2"),
    ("Pag. 7", "Drie gereedschappen", "A2→B2"),
    ("Pag. 8", "Oefeningen en antwoorden", "alle"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 88, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- woord van de week (col 3) ----
my = 1652
p.text(gx, my + 24, "HET WOORD VAN DE WEEK", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "«de klassieker»", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "de wedstrijd tussen Feyenoord en Ajax: de grootste wedstrijd van Nederland.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 26, "«El derbi neerlandés»: el partido entre el Feyenoord y el Ajax.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1853, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "elftal1912.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Het Nederlands elftal in 1912. Oranje speelt al meer dan honderd jaar in het oranje — deze week is het Europees voetbal: PSV in Madrid en Feyenoord thuis. (Pagina 4)",
        "Foto: Spaarnestad Photo / Wikimedia Commons — publiek domein")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-extra")
f2.head("DRIE KEER DE KUIP", 25)
f2.para("Feyenoord speelt drie keer in negen dagen in De Kuip: zaterdag tegen Excelsior, dinsdag tegen FC Porto en zondag tegen Ajax. Drie wedstrijden, één stadion.", 22.5)
f2.para("PSV speelt dinsdag in Madrid: in het stadion van Real Madrid, het Bernabéu. De wedstrijd begint om 21:00 uur, net als Feyenoord – FC Porto.", 22.5)
f2.end_report()
# col 3 IN HET KORT
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN HET KORT　EN BREVE", 24, "sans", True, OLIVE)
brefs = [
    ("EUROPA · P.4", "Dinsdag 24 november: Real Madrid – PSV en Feyenoord – FC Porto, 21:00 uur."),
    ("KLASSIEKER · P.4", "Zondag 29 november: Feyenoord – Ajax in De Kuip, 14:30 uur."),
    ("PAKJESAVOND · P.2", "Zaterdag 5 december: nog twaalf dagen. De schoen staat klaar."),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- quiz bliksem ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "BLIKSEMQUIZ　CUESTIONARIO RELÁMPAGO", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lee la primera página y elige la respuesta correcta　Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Una opción", "B", "Real Madrid–PSV: saque inicial el martes a las 21:00",
      "Real Madrid – PSV begint om... A. 18:00 uur · B. 21:00 uur · C. 12:00 uur", size=21)
qf.ex("A2", "Una opción", "C", "El Feyenoord recibe al Porto en casa el martes",
      "Feyenoord speelt dinsdag thuis tegen... A. Ajax · B. Real Madrid · C. FC Porto", size=21)
qf.ex("A2", "Una opción", "C", "El Feyenoord–Ajax es el 29 de noviembre",
      "Feyenoord – Ajax is op... A. 24 november · B. 27 november · C. 29 november", size=21)
qf.ex("A2", "Una opción", "A", "Pakjesavond cae sábado 5 de diciembre",
      "Pakjesavond is op... A. 5 december · B. 27 november · C. 23 november", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-voorpagina.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LEVEN (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LEVEN　VIDA", "De Lucerna", "NIVEAU A2　De schoen en Black Friday　El zapato y el Black Friday")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("De schoen staat klaar: Black Friday en pakjesavond", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2")
f.para("Sinterklaas is er al een week: zaterdag 14 november was de intocht in Grave en zondag 15 november in Amsterdam. Nu is het de tijd van de schoen: kinderen zetten 's avonds hun schoen bij de deur, met een wortel voor het paard en een tekening of een verlanglijstje erin. 's Nachts komt Sinterklaas met een klein cadeautje.")
f.para("Op zaterdag 5 december is het pakjesavond: de avond met de grote cadeaus. Nog twaalf dagen vanaf maandag 23 november. Veel families maken een surprise: een cadeau in een gekke verpakking, met een gedicht erbij. Een gedicht is een klein versje — grappig, lief of een beetje plagend.")
f.para("Vrijdag 27 november is het Black Friday: winkels geven korting op speelgoed, boeken en elektronica. Veel mensen kopen dan alvast een cadeau voor pakjesavond. De acties beginnen vaak al op maandag 23 november — de hele week is het Black Week. Vergelijk de prijs met vorige week: dan zie je of de korting echt is.")
f.para("En het Sinterklaasjournaal? Dat is er elke dag om 18:00 uur op NPO Zapp. Kinderen volgen hoe Sinterklaas en zijn Pieten zich voorbereiden op pakjesavond.")
f.head("DRIE DINGEN VOOR 5 DECEMBER", 23)  # W47 D5: 25pt -> 23pt — Newsreader SemiBold advance 451.8px > col 422.5 (HEAD TOO WIDE); 23pt = 415.6px. Text unchanged.
f.para("Eén: zet je schoen, met een wortel en een verlanglijstje. Twee: schrijf een gedicht — kort is ook goed. Drie: maak een surprise of koop op tijd een cadeau — maar kijk eerst naar de prijs.")
f.box("ZO ONTHOUD JE HET　RECUERDA", [
    ("«De schoen staat klaar: een wortel voor het paard, een lijstje voor de Sint.» En pakjesavond is op 5 december.", "serif", False, INK, 21.5, 1.4),
], tsize=21)
f.gloss("de schoen zapato · de wortel zanahoria · het verlanglijstje lista de deseos · de surprise regalo disfrazado · de korting descuento.")
f.end_report()

# col 3: image + facts + en jij (sequential, measured)
ix = COLX[3]
image(p, "sint-oud.jpg", ix, 200, CW, 272)
cy3 = caption(p, ix, 472, CW, "Sinterklaas te paard in Amsterdam (oude foto uit het archief). Een week geleden reed hij na de intocht te paard door de stad naar het Leidseplein.",
              "Foto: Anefo, Nationaal Archief — CC0")
facts = ["Pakjesavond: zaterdag 5 december, over twaalf dagen.",
         "Black Friday: vrijdag 27 november; de acties beginnen al op maandag 23 november.",
         "Een surprise is een cadeau in een gekke verpakking, met een gedicht erbij."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 40
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "WIST JE DAT?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Koop jij je cadeau op Black Friday, of maak je liever zelf een surprise met een gedicht? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie: de mooiste komen in VOL.6 (pagina 7, «Brieven van lezers»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("¿Comprarás tu regalo el Black Friday o prefieres hacer tú mismo una sorpresa con un poema? Escribe dos frases en neerlandés y envíalas a la redacción.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　¿Y TÚ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Comprarás tu regalo el Black Friday o prefieres hacer tú mismo una sorpresa con un poema? Escribe dos frases en neerlandés y envíalas a la redacción.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- pakjesavond row: 4 boxes ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "PAKJESAVOND IN VIER WOORDEN　PAKJESAVOND EN CUATRO PALABRAS", 27, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Wat hoort bij pakjesavond?　¿Qué palabras pertenecen a Pakjesavond?", 20, "sans", False, GREY, anchor="end")
codes = [
    ("SCHOEN", "de schoen", "Se pone por la noche junto a la puerta, esperando a Sinterklaas"),
    ("WORTEL", "voor het paard", "La zanahoria es para el caballo de Sinterklaas"),
    ("LIJSTJE", "het verlanglijstje", "Lista de deseos: escribe lo que más deseas"),
    ("GEDICHT", "het versje", "Poemita: divertido, tierno o un poco burlón"),
]
for i, (t, lab, cn) in enumerate(codes):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 110, t, 32, "serif", True, OLIVE)
    lx = bx + 22 + text_w(t, "serif", True, 32) + 14
    lw = bx + CW - 22 - lx
    yy = p.para(lx, dy + 92, lab, 21.5, "serif", False, INK, lw, 1.36)
    p.para(lx, yy + 20, cn, 19, "sans", False, GREY, lw, 1.3)
p.para(MX, dy + 234, "Let op: schrijf je gedicht in het Nederlands — Sinterklaas leest Nederlands. Meer over de Klassieker lees je op pagina 4.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　EJERCICIOS DE LA PÁGINA 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　Los niveles están mezclados; busca tu número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lee el artículo de la página 2 y elige la respuesta correcta.")
e.ex("A2", "Una opción", "B", "Sinterklaas llegó a Grave y Ámsterdam el fin de semana pasado",
     "Sinterklaas kwam aan in... A. Utrecht · B. Grave en Amsterdam · C. Spanje", size=20, gap=8)
e.ex("A2", "Una opción", "B", "La zanahoria en el zapato es para el caballo",
     "De wortel in de schoen is voor... A. Sinterklaas · B. het paard · C. de Piet", size=20, gap=8)
e.ex("A2", "Una opción", "C", "Pakjesavond cae el 5 de diciembre",
     "Pakjesavond is op... A. 11 november · B. 15 november · C. 5 december", size=20, gap=8)
e.ex("A2", "Una opción", "B", "El Black Friday es el viernes 27 de noviembre",
     "Black Friday is op... A. maandag 23 november · B. vrijdag 27 november · C. zaterdag 5 december", size=20, gap=8)
e.ex("A2", "Una opción", "B", "El noticiario de Sinterklaas es todos los días a las 18:00",
     "Het Sinterklaasjournaal is elke dag om... A. 12:00 uur · B. 18:00 uur · C. 20:00 uur", size=20, gap=8)
e.head("B　WOORDEN", 25)
e.bridge("Completa con palabras de la página 2.")
e.ex("A2", "Completar las frases", "schoen", "schoen = zapato",
     "Kinderen zetten hun ___ bij de deur.", instr="Completar", size=20, gap=8)
e.ex("A2", "Completar las frases", "wortel", "wortel = zanahoria",
     "In de schoen zit een ___ voor het paard.", instr="Completar", size=20, gap=8)
e.ex("A2", "Completar las frases", "verlanglijstje", "verlanglijstje = lista de deseos",
     "Op het ___ staan drie wensen.", instr="Completar", size=20, gap=8)
e.ex("A2", "Completar las frases", "gedicht", "gedicht = poema",
     "Bij de surprise hoort een ___.", instr="Completar", size=20, gap=8)
e.ex("A2", "Completar las frases", "korting", "korting = descuento",
     "Op Black Friday is er ___ in de winkels.", instr="Completar", size=20, gap=8)
e.head("C　SCHOEN EN GEDICHT", 25)
e.bridge("Completa con los números y nombres de la página 2.")
e.ex("A2", "Completar las frases", "Black Week", "Toda la semana se llama Black Week",
     "De hele week heet ___.", instr="Completar", size=20, gap=8)
e.ex("A2", "Completar las frases", "12", "Del 23 de noviembre al 5 de diciembre hay 12 días",
     "Van 23 november tot 5 december: ___ dagen.", instr="Completar", size=20, gap=8)
e.ex("A2", "Completar las frases", "18:00", "El noticiario de Sinterklaas a las 18:00",
     "Het Sinterklaasjournaal is om ___ uur.", instr="Completar", size=20, gap=8)
e.ex("A2", "Completar las frases", "27", "El Black Friday es el 27 de noviembre",
     "Black Friday is op ___ november.", instr="Completar", size=20, gap=8)
e.head("D　WOORDEN", 25)
e.match_set("A2", "Emparejar palabras",
            ["de schoen", "de wortel", "het verlanglijstje", "het gedicht"],
            ["een lijst met wensen voor Sinterklaas",
             "een klein versje bij een cadeau",
             "eten voor Sinterklaas' paard",
             "die staat 's avonds bij de deur"],
            ["d", "c", "a", "b"],
            ["schoen = zapato d", "wortel = zanahoria c", "verlanglijstje = lista de deseos a", "gedicht = poema b"],
            instr="Relacionar")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-leven.svg")
print("P2 saved, exercises so far:", len(REG))
