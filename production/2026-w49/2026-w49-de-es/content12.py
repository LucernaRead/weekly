# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · FRONT PAGE (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 6　SECHSTE AUSGABE", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "WÖCHENTLICH AUF DEUTSCH　CADA SEMANA", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WOCHE VOM 30. NOVEMBER BIS 6. DEZEMBER 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Die Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SEMANARIO ALEMÁN　VOL.6　DÍA DE SAN NICOLÁS Y SEGUNDO DOMINGO DE ADVIENTO", 36, "serif", True, OLIVE, anchor="middle", spacing=0.0)
p.text(975, 372, "TEXTO EN ALEMÁN · EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LECTORES HISPANOHABLANTES", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# nikolaus band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "NIKOLAUS KOMMT — ZWEI FESTE, EIN SONNTAG!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Montag bis Sonntag: Haushalt, Pokal, Handball, Revierderby — alles in einer Woche", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "DÍA DE SAN NICOLÁS · DERBI", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Ver página 4", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "DIE TOPMELDUNG　En portada", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Nikolaus und zweiter Advent — ein Sonntag, zwei Feste", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Von der Lucerna-Redaktion　Leseniveau: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Am Sonntag, dem 6. Dezember, ist Nikolaustag — und zugleich der zweite Advent. Die zweite Kerze brennt auf dem Adventskranz, und die Kinder finden am Morgen Schokolade in ihren Stiefeln. Die Stiefel stehen schon seit Samstagabend vor der Tür.")
f.para("Am Montag, dem 16. November, gewann Deutschland in Berlin mit 5:0 gegen die Niederlande: Scherhant (41.), Wirtz (60./71.), Schlotterbeck (65.) und Gruda (77.). Deutschland ist Gruppensieger der Nations League und spielt im März im Viertelfinale gegen Belgien.")
f.para("Am Freitag, dem 4. Dezember, kehrt die Bundesliga zurück: Bayern spielt in München gegen Paderborn (20.30 Uhr). Am Sonntag, dem 6. Dezember, heißt das Topspiel Schalke gegen Dortmund (15.30 Uhr) — das Revierderby am Nikolaustag. Dortmund führt die Tabelle mit 24 Punkten an.")
f.para("Auch im Pokal wird gespielt: Am Dienstag, dem 1. Dezember, spielen Bayern gegen Hertha und Gladbach gegen Darmstadt; am Mittwoch, dem 2. Dezember, Frankfurt gegen Dortmund. Die Ergebnisse stehen bei Redaktionsschluss noch aus.")
f.para("Und der Haushalt? Der Bundestag stimmt am Freitag, dem 27. November, über den Bundeshaushalt 2027 ab: 560,92 Milliarden Euro. Das Ergebnis der Abstimmung steht bei Redaktionsschluss noch aus.")
f.bridge("Notas — der Nikolaustag = día de San Nicolás · der Adventssonntag = segundo domingo de Adviento · das Revierderby = derbi del Ruhr · der Bundeshaushalt = presupuesto federal · die Stromsteuer = impuesto sobre la electricidad.")
f.box("DIE WOCHE IN ZAHLEN　En cifras", [
    ("6. Dezember: Nikolaus und 2. Advent (San Nicolás + 2.º Adviento, un día)", "serif", False, INK, 20.5, 1.35),
    ("24 Punkte (10. Spieltag): Dortmund führt an (el Dortmund lidera, 24 puntos)", "serif", False, INK, 20.5, 1.35),
    ("560,92 Milliarden Euro: Haushalt 2027 (presupuesto 2027: 560,92 mil millones)", "serif", False, INK, 20.5, 1.35),
], tsize=21)
f.head("JETZT ÜBEN　Practica ahora", 25)
f.ex("A2", "completar", "Nikolaustag", "San Nicolás: 6 de diciembre",
     "Am Sonntag, dem 6. Dezember, ist ___.", size=22, gap=3)
f.ex("A2", "completar", "zweite", "el segundo domingo de Adviento es el 6 de diciembre",
     "Am 6. Dezember ist auch der ___ Advent.", size=22, gap=3)
f.ex("A2", "completar", "die Niederlande", "5-0 ante Países Bajos, 16 de noviembre",
     "Am 16. November gewann Deutschland gegen ___.", size=22, gap=3)
f.ex("A2", "completar", "24", "El Dortmund tiene 24 puntos",
     "Dortmund führt die Tabelle mit ___ Punkten an.", size=22, gap=3)
f.ex("B1", "completar", "Bundeshaushalt", "Votación del presupuesto: 27 nov.",
     "Der Bundestag stimmt über den ___ ab.", size=22, gap=3)
f.ex("B1", "completar", "Samstagabend", "poner las botas fuera el sábado por la noche",
     "Die Stiefel stehen schon seit ___ vor der Tür.", size=22, gap=3)
f.end_report()

# ---- questions of the week (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "FRAGEN", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "DER WOCHE", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Grandes preguntas　Die Fragen der Woche", 19, "sans", False, GREY)
gt = [
    ("„Nikolaus und Advent — ein Tag?“", 250),
    ("„Haushalt — Stromsteuer?“", 226),
    ("„Revierderby am Nikolaustag?“", 196),
    ("„Wrapped schon da?“", 158),
    ("„Handball-EM — Deutschland?“", 122),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 92
p.text(gx + 22, byy + 16, "Die fünf Fragen, über die Deutschland", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "in dieser Woche spricht.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, "Las cinco preguntas de la semana.", 19, "sans", False, GREY)

# ---- sommaire (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN DIESER AUSGABE　Sumario", 24, "sans", True, OLIVE)
som = [
    ("S.2", "Adventskalender & Alltag", "A2"),
    ("S.3", "Nikolaus & Chanukka", "A2→B1"),
    ("S.4", "Revierderby & Pokal", "B1"),
    ("S.5", "Wrapped & Wichteln", "B1"),
    ("S.6", "Haushalt & Lichterfeste", "B2"),
    ("S.7", "Sätze der Woche", "A2→B2"),
    ("S.8", "Übungen & Lösungen", "alle"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 72, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- word of the week (col 3) ----
my = 1652
p.text(gx, my + 24, "DAS WORT DER WOCHE", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« der Nikolaus »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "Der Geschenkebringer am 6. Dezember.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "San Nicolás (el que trae los regalos el 6 de diciembre). Véase la página 3.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "nikolaus.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Der heilige Nikolaus rettet drei Unschuldige — Gemälde von Ilja Repin aus dem Jahr 1888. So stellten sich die Menschen den Nikolaus vor über 130 Jahren vor. Am Sonntag, dem 6. Dezember, ist Nikolaustag. (Seite 3)",
        "Gemälde: Ilja Repin (1844–1930), 1888 — public domain")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-nikolaus")
f2.head("EIN SONNTAG, ZWEI FESTE", 22)
f2.para("Sonntag still, Freitag laut: Erst der Haushalt, dann der Nikolaus — eine Woche, zwei Feste.", 22.5)
f2.para("Und am Freitag? Da beginnt auch Chanukka — das Lichterfest. Der Dezember kann beides: feiern und rechnen.", 22.5)
f2.end_report()
# col 3 KURZ & GUT
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "KURZ & GUT　En breve", 24, "sans", True, OLIVE)
brefs = [
    ("NATIONS LEAGUE", "Deutschland 5:0 gegen die Niederlande — Gruppensieger! (Seite 4)"),
    ("HAUSHALT", "Abstimmung am Freitag, 27. November, ab 12.40 Uhr. (Seite 6)"),
    ("HANDBALL-EM", "Die Frauen-EM beginnt am Donnerstag, 3. Dezember. (Seite 4)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "BLITZQUIZ　Quiz relámpago", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lee la portada y elige la respuesta　Respuestas en la p. 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "opción múltiple", "C", "San Nicolás: 6 de diciembre",
      "Der Nikolaustag ist am... A. 1. Dezember · B. 29. November · C. 6. Dezember", size=22, gap=6)
qf.ex("A2", "opción múltiple", "B", "el segundo domingo de Adviento también es el 6 de diciembre",
      "Der zweite Advent ist am... A. 29. November · B. 6. Dezember · C. 13. Dezember", size=22, gap=6)
qf.ex("A2", "opción múltiple", "A", "El Dortmund lidera con 24 puntos",
      "Wer führt die Tabelle an? A. Dortmund · B. Bayern · C. Freiburg", size=22, gap=6)
qf.ex("A2", "opción múltiple", "A", "Votación del presupuesto: 27 nov.",
      "Der Bundestag stimmt über den Haushalt 2027 ab am... A. 27. November · B. 23. November · C. 6. Dezember", size=22, gap=6)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LIFE (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LEBEN　Vida", "Die Lucerna", "LEVEL A2　Adventskalender & der Alltag　Calendarios de Adviento y vida cotidiana")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Das erste Türchen: Adventskalender, Barbaratag und kalte Tage", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: A2")
f.para("Am Dienstag, dem 1. Dezember, öffnet sich das erste Türchen des Adventskalenders. Viele Familien haben ihren Kalender schon fertig — selbst gebastelt oder gekauft. Hinter jedem Türchen wartet eine kleine Überraschung. Das kann Schokolade, ein Bild oder ein Spruch sein.")
f.para("Der Striezelmarkt in Dresden ist der älteste Weihnachtsmarkt Deutschlands. Er ist schon seit dem 25. November geöffnet. Die Märkte sind in dieser Woche in vollem Gang. In Köln sind die Märkte schon seit dem 16. November geöffnet, in Nürnberg seit dem 27. November, in München seit dem 20. November. Der Eintritt ist frei.")
f.para("Am Freitag, dem 4. Dezember, ist Barbaratag. Traditionell schneidet man an diesem Tag Zweige — zum Beispiel Kirschzweige — und stellt sie ins Wasser. Mit Glück blühen sie bis Weihnachten. Der Barbaratag gehört zur Adventszeit wie der Adventskranz und der Nikolaus.")
f.para("Und das Wetter? Es wird kalt: Tagsüber null bis vier Grad, nachts Frost bis minus fünf Grad. Viele Menschen suchen im Internet nach „Kälte“ und „Heizöl“ — die Heizung läuft, die dicke Jacke ist wieder da. Warme Kleidung ist in dieser Woche keine Frage des Stils, sondern der Vernunft.")
f.para("Was macht man an einem kalten Adventsabend? Viele Menschen gehen auf den Weihnachtsmarkt und trinken einen Glühwein. Andere bleiben zu Hause, backen Plätzchen und lesen. Der Advent ist eine ruhige Zeit — nach der lauten Woche mit Haushalt und Fußball.")
f.para("So sieht die Woche aus: Dienstag das erste Türchen, Mittwoch vielleicht schon Spotify Wrapped, Donnerstag die Handball-EM, Freitag Barbaratag und Bundesliga — und Sonntag der Nikolaustag mit dem zweiten Advent. Laut und leise, nah beieinander.")
f.gloss("der Adventskalender = calendario de Adviento · das Türchen = ventanita · der Barbaratag = día de Santa Bárbara · der Zweig = ramita · der Frost = helada · die Heizung = calefacción.")
f.end_report()

# col 3: four boxes (hand-rolled; CORRECTED height formula — see W45 KIT §geometry)
ix = COLX[3]
zapf = ["1. Dezember — das erste Türchen öffnet sich.",
        "24 Türchen hat ein Adventskalender — bis Weihnachten.",
        "Der Nikolaus kommt in der Nacht zum 6. Dezember."]
sy3 = 200
sh = 45 + 33 * len(zapf) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in zapf)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DER ADVENTSKALENDER", 24, "sans", True, OLIVE)
yy3 += 52
for t in zapf:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P2 col3 box1 ends", sy3 + sh)
sav = ["Barbaratag ist am 4. Dezember — Zweige schneiden, ins Wasser stellen.",
       "Die Märkte sind überall geöffnet: Köln, Dresden, Nürnberg, München.",
       "Der Eintritt auf den Weihnachtsmarkt ist frei."]
sy3 = sy3 + sh + 26
sh = 45 + 33 * len(sav) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in sav)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "WUSSTEN SIE DAS?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P2 col3 box2 ends", sy3 + sh)
ey3 = sy3 + sh + 26
etvous = "Und Sie? Haben Sie einen Adventskalender? Was ist hinter Ihrem ersten Türchen? Schreiben Sie zwei Sätze auf Deutsch!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44)) + 29 * (len(wrap("¿Tienes calendario? ¿Qué había tras la ventanita 1? Escribe dos frases.", "sans", False, 20, CW - 44)) - 1)
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?　¿Y tú?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Tienes calendario? ¿Qué había tras la ventanita 1? Escribe dos frases.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 box3 ends", ey3 + eh)
zew = ["Erster Advent — 29. November: die erste Kerze brennt.",
       "Zweiter Advent — 6. Dezember: die zweite Kerze brennt.",
       "Dritter Advent — 13. Dezember: drei Kerzen brennen."]
sy3 = ey3 + eh + 26
sh = 45 + 33 * len(zew) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in zew)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DIE ADVENTSZEIT　Adviento", 24, "sans", True, OLIVE)
yy3 += 52
for t in zew:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P2 col3 box4 ends", sy3 + sh)

# ---- Rechnen wide box ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "RECHNEN WIR MAL　Calculemos", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Die Daten der Woche　Las fechas de la semana", 20, "sans", False, GREY, anchor="end")
lx = MX
ly = dy + 58
for line in [
    ("1. Dezember + 5 Tage", "= 6. Dezember: Nikolaustag"),
    ("4. Dezember + 2 Tage", "= 6. Dezember: zweiter Advent"),
    ("6. Dezember + 7 Tage", "= 13. Dezember: dritter Advent"),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + 360, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 36
p.para(1090, ly - 108 + 22, "Achtung: Am Nikolaustag, dem 6. Dezember, sind die Geschäfte geschlossen — der Tag fällt auf einen Sonntag. Schoko-Nikolaus und Geschenke muss man bis Samstag, dem 5. Dezember, kaufen. Die Stiefel stellt man am Samstagabend vor die Tür.", 20.5, "serif", False, INK, RIGHT - 1090, 1.42)
p.para(1090, ly - 108 + 22 + 4 * 29.1 + 10, "Atención: el día de San Nicolás (6 de diciembre) es domingo y las tiendas cierran. Los San Nicolás de chocolate y los regalos hay que comprarlos antes del sábado (5 de diciembre), y las botas se ponen delante de la puerta el sábado por la noche.", 20, "sans", False, GREY, RIGHT - 1090, 1.42)

# ---- P2 exercises ---- (ey = dy + 290: Rechnen notes end ~1829, the
# divider must clear them — W48 occlusion fix, was dy + 240)
ey = dy + 290
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　Ejercicios de la p. 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la p. 8　Los niveles se mezclan: busca por número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　WELCHES DATUM?", 25)
e.bridge("Lee el artículo de la p. 2 y completa las fechas.")
e.ex("A2", "completar", "1. Dezember", "Primera puertecita: 1 de diciembre",
     "Das erste Türchen öffnet sich am ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "completar", "6. Dezember", "San Nicolás: 6 de diciembre",
     "Der Nikolaustag ist am ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "completar", "4. Dezember", "El día de Santa Bárbara es el 4 de diciembre",
     "Der Barbaratag ist am ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "completar", "13. Dezember", "tercer domingo de Adviento: 13 de diciembre",
     "Der dritte Advent ist am ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "completar", "Sonntag", "El 6 de diciembre es domingo",
     "Der 6. Dezember 2026 ist ein ___.", instr="Completa", size=22, gap=6)
e.head("B　DAS PERFEKT", 25)
e.bridge("Reescribe en Perfekt (pretérito perfecto).")
e.ex("A2", "transformación", "Das erste Türchen hat sich geöffnet.", "öffnen → geöffnet",
     "Das erste Türchen (öffnen) sich. → ___", instr="Reescribe", size=22, gap=6)
e.ex("A2", "transformación", "Die Kinder haben ihre Stiefel vor die Tür gestellt.", "stellen → gestellt",
     "Die Kinder (stellen) ihre Stiefel vor die Tür. → ___", instr="Reescribe", size=22, gap=6)
e.ex("A2", "transformación", "Die Familie hat Zweige geschnitten.", "schneiden → geschnitten",
     "Die Familie (schneiden) Zweige. → ___", instr="Reescribe", size=22, gap=6)
e.ex("B1", "transformación", "Viele Familien haben Plätzchen gebacken.", "backen → gebacken",
     "Viele Familien (backen) Plätzchen. → ___", instr="Reescribe", size=22, gap=6)
e.ex("B1", "transformación", "Die Märkte haben überall geöffnet.", "öffnen → geöffnet",
     "Die Märkte (öffnen) überall. → ___", instr="Reescribe", size=22, gap=6)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("Lee la p. 2 y elige la respuesta correcta.")
e.ex("A2", "opción múltiple", "B", "el calendario tiene 24 ventanitas",
     "Wie viele Türchen hat ein Adventskalender? A. 6 · B. 24 · C. 12", size=22, gap=6)
e.ex("A2", "opción múltiple", "A", "cortar ramitas el día de Santa Bárbara",
     "Was macht man am Barbaratag? A. Man schneidet Zweige. · B. Man zündet Kerzen an. · C. Man backt Brot.", size=22, gap=6)
e.ex("A2", "opción múltiple", "B", "Entrada gratuita a los mercados navideños",
     "Was kostet der Eintritt auf den Weihnachtsmarkt? A. 5 Euro · B. Der Eintritt ist frei. · C. 10 Euro", size=22, gap=6)
e.ex("A2", "opción múltiple", "C", "de 0 a 4 grados durante el día",
     "Wie kalt wird es tagsüber? A. minus 5 Grad · B. 10 Grad · C. null bis vier Grad", size=22, gap=6)
e.head("D　DIE WÖRTER", 25)
e.match_set("A2", "emparejar palabras",
            ["der Adventskalender", "das Türchen", "der Barbaratag", "der Zweig"],
            ["das kleine Fenster im Kalender, hinter dem eine Überraschung wartet",
             "der Tag am 4. Dezember — man schneidet Zweige",
             "der Kalender mit 24 Türchen bis Weihnachten",
             "man schneidet ihn am Barbaratag und stellt ihn ins Wasser"],
            ["c", "a", "b", "d"],
            ["Adventskalender=calendario de Adviento c", "Türchen=ventanita a", "Barbaratag=día de Santa Bárbara b", "Zweig=ramita d"],
            instr="Empareja las palabras")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-leben.svg")
print("P2 saved, exercises so far:", len(REG))
