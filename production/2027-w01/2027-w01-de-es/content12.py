# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · FRONT PAGE (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL. 11　UNDÉCIMA EDICIÓN", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "WÖCHENTLICH AUF DEUTSCH　CADA SEMANA", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SEMANA DEL 4 AL 10 DE ENERO DE 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Die Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SEMANARIO ALEMÁN　VOL.11　EN TRES LÄNDER ES FESTIVO", 27, "serif", True, OLIVE, anchor="middle", spacing=5)
p.text(975, 372, "TEXTOS EN ALEMÁN　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "MITTWOCH: DREI LÄNDER HABEN FREI!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "6. Januar, Heilige Drei Könige: Feiertag in Bayern, Baden-Württemberg und Sachsen-Anhalt", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "20*C+M+B+27", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Más en la página 3", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "DIE SCHLAGZEILE", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Drei Länder haben frei, dreizehn arbeiten", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Por la redacción de Lucerna　Nivel de lectura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Am Mittwoch ist in drei Ländern Feiertag. In dreizehn Ländern ist ein normaler Arbeitstag. Der 6. Januar heißt Heilige Drei Könige — in Bayern, Baden-Württemberg und Sachsen-Anhalt haben die Menschen frei, die Geschäfte sind zu.")
f.para("Überall im Land ziehen die Sternsinger von Tür zu Tür: Kinder mit Kronen singen, sammeln Geld für Kinder in Not und schreiben mit Kreide 20*C+M+B+27 an die Tür. Das Thema 2027: „Gutes Essen, starke Kinder“. (Seite 3)")
f.para("Auch die Schule beginnt wieder — aber nicht überall am gleichen Tag: Am Montag, dem 4. Januar, startet sie in acht Ländern, am Donnerstag in zwei, am Montag danach in fünf. In Hessen sind noch Ferien bis zum 12. Januar. (Seite 2)")
f.para("Im Sport ist Finale-Woche: Am Dienstag springen die Frauen in Bischofshofen um den Tournee-Sieg, am Mittwoch die Männer. Am Dienstag und Mittwoch ist die Tour de Ski in Oberstdorf, ab Mittwoch Biathlon in Ruhpolding. (Seite 4)")
f.para("Am Freitag, dem 8. Januar, beginnt die Bundesliga wieder: Dortmund spielt gegen Mainz. Am Samstag spielt Gladbach gegen Bayern. Und im Kino starten am Donnerstag neue Filme, zum Beispiel „Fjord“ und „Werwulf“. (Seiten 3 und 4)")
f.para("Und die Ergebnisse aus der letzten Ausgabe? Martin Schindler warf bei der Darts-WM den ersten deutschen Neun-Darter. Alles andere — Silvester in Berlin, „Dinner for One“, das NEINhorn — steht noch aus und kommt, sobald es feststeht. (Seite 4)")
f.bridge("der Feiertag: un día en que casi todos tienen libre · die Kreide: la tiza, se escribe con ella en la puerta · die Ferien: las vacaciones escolares · das Finale: la final, el partido más importante · der Neun-Darter: 501 puntos con solo nueve dardos.")
f.box("DIE WOCHE IN ZAHLEN", [
    ("3 Länder: Feiertag am 6. Januar — 13 arbeiten", "serif", False, INK, 20.5, 1.35),
    ("8 Länder: Schulstart am Montag, 4. Januar", "serif", False, INK, 20.5, 1.35),
    ("20.30 Uhr: Bundesliga-Neustart am Freitag", "serif", False, INK, 20.5, 1.35),
], tsize=21)
f.head("JETZT ÜBEN", 25)
f.ex("A2", "Texto con huecos", "6. Januar", "6 de enero",
     "Heilige Drei Könige ist am Mittwoch, dem ___.", size=22, gap=6)
f.ex("A2", "Texto con huecos", "drei", "tres Länder",
     "Nur ___ Länder haben am 6. Januar frei.", size=22, gap=6)
f.ex("A2", "Texto con huecos", "4. Januar", "4 de enero",
     "Die Schule beginnt in acht Ländern am Montag, dem ___.", size=22, gap=6)
f.ex("A2", "Texto con huecos", "8. Januar", "8 de enero",
     "Die Bundesliga beginnt wieder am Freitag, dem ___.", size=22, gap=6)
f.ex("B1", "Texto con huecos", "Bischofshofen", "Bischofshofen",
     "Das Vierschanzen-Finale ist in ___.", size=22, gap=6)
f.ex("B1", "Texto con huecos", "Neun-Darter", "primer nueve perfecto alemán",
     "Martin Schindler warf den ersten deutschen ___.", size=22, gap=6)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "FRAGEN", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "DER WOCHE", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Die Fragen der Woche", 19, "sans", False, GREY)
gt = [
    ("„Frei — aber nur in Bayern?“", 250),
    ("„Schule schon am Montag?“", 226),
    ("„Wer gewinnt die Tournee?“", 196),
    ("„Kein Alkohol im Januar?“", 158),
    ("„Neun Pfeile, 501 Punkte?“", 122),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 92
p.text(gx + 22, byy + 16, "Die fünf Fragen, über die Deutschland", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "in dieser Woche spricht.", 18.5, "sans", False, GREY)

sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN DIESER AUSGABE", 24, "sans", True, OLIVE)
som = [
    ("S.2", "Zurück in die Schule", "A2"),
    ("S.3", "Kronen & Kino", "A2→B1"),
    ("S.4", "Finale-Woche im Sport", "B1"),
    ("S.5", "Vorsätze: Woche eins", "B1"),
    ("S.6", "Warum Länder frei haben", "B2"),
    ("S.7", "Sätze der Woche", "A2→B2"),
    ("S.8", "Übungen & Lösungen", "alle"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 72, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = 1652
p.text(gx, my + 24, "DAS WORT DER WOCHE", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "« der Feiertag »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "Der Feiertag: un día en que no se trabaja, pero no es igual en los dieciséis Länder.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "Más en la página 6.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "sternsinger.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Los Sternsinger con sus coronas: esta semana van de puerta en puerta recogiendo dinero para niños necesitados.",
        "Foto: KF, 2008 — public domain")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-results")
f2.head("ERGEBNISSE STEHEN AUS", 22)
f2.para("Berlin „Yeah 27!“, Besucherzahl: [TO-FILL 1 · fällig 31. Dezember]. „Dinner for One“, Einschaltquoten: [TO-FILL 2 · fällig 31. Dezember].", 22.5)
f2.para("Sternsinger-Eröffnung Münster, genaue Zahl: [TO-FILL 3 · fällig 29. Dezember]. NEINhorn-Zuschauer: [TO-FILL 4 · fällig 3. Januar].", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "KURZ & GUT", 24, "sans", True, OLIVE)
brefs = [
    ("BIATHLON", "Ab Mittwoch, 6. Januar: Weltcup in Ruhpolding. (Seite 4)"),
    ("KINO", "Donnerstag, 7. Januar: „Fjord“ und „Werwulf“ starten. (Seite 3)"),
    ("NEUE PREISE", "Mindestlohn 14,60 Euro, Ticket 66,80 Euro — jetzt gilt es. (Seite 2)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "BLITZQUIZ", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lee la portada y elige la respuesta correcta　Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Opción múltiple", "B", "6 de enero",
      "Heilige Drei Könige ist am... A. 4. Januar · B. 6. Januar · C. 8. Januar", size=22, gap=6)
qf.ex("A2", "Opción múltiple", "A", "tres Länder",
      "Wie viele Länder haben frei? A. drei · B. acht · C. sechzehn", size=22, gap=6)
qf.ex("A2", "Opción múltiple", "C", "Dortmund–Mainz",
      "Die Bundesliga beginnt mit... A. Gladbach–Bayern · B. HSV–Leverkusen · C. Dortmund–Mainz", size=22, gap=6)
qf.ex("A2", "Opción múltiple", "A", "Schindler",
      "Den ersten deutschen Neun-Darter warf... A. Martin Schindler · B. Max Hopp · C. Niko Springer", size=22, gap=6)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LIFE (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LEBEN", "Die Lucerna", "NIVEL A2　Vuelta al cole, acciones de enero y precios nuevos")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1490, tag="P2-feature")
f.title("Zurück in die Schule — aber nicht überall gleich", 32)
f.byline("Por la redacción de Lucerna　Nivel de lectura: A2")
f.para("Die Weihnachtsferien sind vorbei — fast überall. Am Montag, dem 4. Januar, beginnt die Schule in acht Ländern: in Berlin, Brandenburg, Hamburg, Mecklenburg-Vorpommern, im Saarland, in Sachsen, Sachsen-Anhalt und Thüringen. Der Wecker klingelt wieder früh.")
f.para("In Nordrhein-Westfalen und Schleswig-Holstein sind die Ferien erst am Mittwoch, dem 6. Januar, zu Ende; die Schule beginnt am Donnerstag, dem 7. Januar. In Baden-Württemberg, Bayern, Bremen, Niedersachsen und Rheinland-Pfalz beginnt sie erst am Montag, dem 11. Januar.")
f.para("Am längsten frei hat Hessen: Dort sind die Ferien bis Dienstag, dem 12. Januar, die Schule beginnt am Mittwoch, dem 13. Januar. Warum? Jedes Bundesland macht seinen eigenen Ferienkalender. Nur die Sommerferien plant man zusammen.")
f.para("Auch viele Erwachsene kommen in dieser Woche zurück ins Büro. Wer zwischen den Jahren frei hatte, hat jetzt viele E-Mails. Am Mittwoch ist in drei Ländern Feiertag — wer dort arbeitet, hat eine kurze Woche. Wichtig: Es zählt der Arbeitsort, nicht der Wohnort.")
f.para("Im Januar machen viele Menschen bei zwei Aktionen mit: Beim „Dry January“ trinkt man einen Monat keinen Alkohol. Beim „Veganuary“ isst man einen Monat vegan, also ohne Fleisch, Milch und Eier. Beides läuft vom 1. bis zum 31. Januar — Probieren ist erlaubt, perfekt muss es nicht sein.")
f.para("Seit dem 1. Januar gelten die neuen Preise: Der Mindestlohn ist 14,60 Euro je Stunde, das Deutschlandticket kostet 66,80 Euro im Monat, die Minijob-Grenze ist 633 Euro. Das Kindergeld bleibt bei 259 Euro. In dieser Woche sehen viele die neuen Zahlen zum ersten Mal auf dem Konto oder am Automaten.")
f.para("Und die Geschenke? Umtausch geht in vielen Geschäften noch im Januar, oft nur mit Kassenzettel und Gutschein. Online hat man 14 Tage Widerrufsrecht ab der Lieferung. Ist ein Geschenk kaputt, gilt die Gewährleistung: zwei Jahre, erst Reparatur oder Ersatz.")
f.para("In den Geschäften hängen die Januar-Angebote: Winterjacken und Sportkleidung sind billiger. Aber Vorsicht: Ein Angebot ist kein Vorsatz. Klein und klar ist besser.")
f.para("Am Wochenende ist dann Zeit für den Sport im Fernsehen: Bundesliga ab Freitag, Biathlon in Ruhpolding, Tour de Ski-Finale am Sonntag. Und am Montag, dem 11. Januar, beginnt die Schule auch im Süden — dann ist das neue Jahr wirklich überall angekommen.")
f.para("Also: Wecker stellen, Tasche packen, Kreide an der Tür lassen. Das neue Jahr beginnt nicht an einem Tag für alle — es beginnt Land für Land, Schule für Schule.")
f.para("Ein Tipp für den Start: Tasche am Abend vorher packen, Kleidung bereit legen, Wecker nicht zu spät stellen. So beginnt die erste Woche ruhig — auch ohne Feiertag am Mittwoch.")
f.gloss("die Ferien: las vacaciones escolares · der Wecker: el despertador, suena por la mañana · der Arbeitsort: el lugar de trabajo · vegan: vegano, sin carne, leche ni huevos · der Kassenzettel: el recibo de la tienda · das Angebot: una oferta, un precio más bajo por poco tiempo.")
f.end_report()

ix = COLX[3]
zapf = ["Mo 4. Januar: Schulstart in acht Ländern.",
        "Do 7. Januar: Schulstart in NRW und Schleswig-Holstein.",
        "Mo 11. Januar: Schulstart in fünf Ländern, Hessen am 13."]
sy3 = 200
sh = 45 + 33 * len(zapf) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in zapf)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DER SCHULSTART", 24, "sans", True, OLIVE)
yy3 += 52
for t in zapf:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P2 col3 box1 ends", sy3 + sh)
sav = ["Dry January: ein Monat ohne Alkohol.",
       "Veganuary: ein Monat vegan essen.",
       "Beides läuft vom 1. bis 31. Januar."]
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
etvous = "¿Y tú? ¿Tu escuela o tu trabajo empieza esta semana? ¿Participas en el Dry January o en el Veganuary? ¡Escribe dos frases en alemán!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P2 col3 box3 ends", ey3 + eh)
zew = ["4. Januar — Schulstart in acht Ländern.",
       "6. Januar — Feiertag in drei Ländern.",
       "7. Januar — Schulstart in NRW und Schleswig-Holstein.",
       "8. Januar — Bundesliga beginnt wieder."]
sy3 = ey3 + eh + 26
sh = 45 + 33 * len(zew) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in zew)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DIE TAGE", 24, "sans", True, OLIVE)
yy3 += 52
for t in zew:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P2 col3 box4 ends", sy3 + sh)

dy = sy3 + sh + 26
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "RECHNEN WIR MAL", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Los datos de la semana", 20, "sans", False, GREY, anchor="end")
lx = MX
ly = dy + 58
for line in [
    ("16 Länder − 3 mit Feiertag", "= 13 Länder arbeiten am 6. Januar"),
    ("8 + 2 + 5 + 1 Länder Schulstart", "= 16 Länder insgesamt"),
    ("Deutschlandticket: 66,80 − 63 Euro", "= 3,80 Euro mehr im Monat"),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + text_w(line[0], "serif", True, 24) + 14, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 36
p.para(1090, ly - 108 + 22, "Achtung: Am 6. Januar zählt der Arbeitsort, nicht der Wohnort. Wer in Bayern arbeitet und in Hessen wohnt, hat frei.", 20.5, "serif", False, INK, RIGHT - 1090, 1.42)

ey = dy + 250
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　WELCHES DATUM?", 25)
e.bridge("Completa las fechas del artículo.")
e.ex("A2", "Texto con huecos", "4. Januar", "4 de enero",
     "Schulstart in acht Ländern ist am Montag, dem ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto con huecos", "6. Januar", "6 de enero",
     "Heilige Drei Könige ist am Mittwoch, dem ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto con huecos", "7. Januar", "7 de enero",
     "In NRW beginnt die Schule am Donnerstag, dem ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto con huecos", "11. Januar", "11 de enero",
     "In Bayern beginnt die Schule am Montag, dem ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto con huecos", "13. Januar", "13 de enero",
     "In Hessen beginnt die Schule am Mittwoch, dem ___.", instr="Completa", size=22, gap=6)
e.head("B　RECHNEN", 25)
e.bridge("Calcula con las cifras del artículo.")
e.ex("A2", "Texto con huecos", "13", "16 − 3 = 13",
     "Am 6. Januar arbeiten ___ Länder.", instr="Calcula", size=22, gap=6)
e.ex("A2", "Texto con huecos", "16", "8 + 2 + 5 + 1 = 16",
     "Deutschland hat ___ Bundesländer.", instr="Calcula", size=22, gap=6)
e.ex("A2", "Texto con huecos", "3,80", "66,80 − 63 = 3,80",
     "Das Ticket kostet ___ Euro mehr im Monat.", instr="Calcula", size=22, gap=6)
e.ex("B1", "Texto con huecos", "31", "1 al 31 de enero",
     "Dry January und Veganuary laufen ___ Tage.", instr="Calcula", size=22, gap=6)
e.ex("B1", "Texto con huecos", "14", "14 días",
     "Online hat man ___ Tage Widerrufsrecht.", instr="Calcula", size=22, gap=6)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("Elige la respuesta correcta.")
e.ex("A2", "Opción múltiple", "B", "Hessen",
     "Wo sind die Ferien am längsten? A. in Bayern · B. in Hessen · C. in Berlin", size=22, gap=6)
e.ex("A2", "Opción múltiple", "A", "lugar de trabajo",
     "Am 6. Januar zählt... A. der Arbeitsort · B. der Wohnort · C. das Wetter", size=22, gap=6)
e.ex("A2", "Opción múltiple", "B", "sin alcohol",
     "Dry January heißt: A. kein Fleisch · B. kein Alkohol · C. keine Schule", size=22, gap=6)
e.ex("A2", "Opción múltiple", "C", "259 Euro",
     "Das Kindergeld bleibt bei... A. 267 Euro · B. 633 Euro · C. 259 Euro", size=22, gap=6)
e.head("D　DIE WÖRTER", 25)
e.match_set("A2", "Emparejamiento",
            ["der Feiertag", "die Ferien", "der Wecker", "das Angebot"],
            ["er klingelt am Morgen",
             "freie Zeit von der Schule",
             "ein billigerer Preis für kurze Zeit",
             "ein Tag, an dem man nicht arbeitet"],
            ["d", "b", "a", "c"],
            ["no trabajar: d", "vacaciones: b", "suena: a", "más barato: c"],
            instr="Relaciona")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-leben.svg")
print("P2 saved, exercises so far:", len(REG))
