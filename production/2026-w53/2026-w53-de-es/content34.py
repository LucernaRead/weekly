# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("KULTUR", "Die Lucerna", "A2 → B1　Sternsinger, Dinner for One & NEINhorn")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Kronen in Münster, Klassiker im Fernsehen", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: A2 → B1")
f.para("Am Dienstag, dem 29. Dezember, beginnt in Münster die Aktion Dreikönigssingen: Um 11 Uhr ist ein Gottesdienst im St.-Paulus-Dom, dann ziehen die Sternsinger mit Kronen und Sternen durch die Stadt bis zum Rathaus. Etwa 1.000 Kinder werden erwartet. Die genaue Zahl: [TO-FILL 2 · fällig 29. Dezember].")
f.para("Die Sternsinger sammeln Geld für Kinder in Not. Das Thema 2027 heißt: „Gutes Essen, starke Kinder“. An die Türen schreiben sie mit Kreide: 20*C+M+B+27. Die Zahlen 20 und 27 stehen für das Jahr 2027, die Buchstaben für einen lateinischen Segen: Christus segne dieses Haus.")
f.para("An Silvester läuft im Fernsehen der große Klassiker: „Dinner for One“ — der Sketch mit Miss Sophie und ihrem Butler. Er läuft an diesem Tag etwa zwölfmal, zum Beispiel um 18.10 Uhr im Ersten. Es gibt sogar Versionen in Dialekten wie Platt und Kölsch. Die Einschaltquoten: [TO-FILL 7 · fällig 31. Dezember].")
f.para("Wer jünger feiert, schaut um 20.15 Uhr auf ProSieben: Joko und Klaas spielen „Silvester für Eins“ — eine lustige neue Version des Klassikers. Und in Berlin tanzen die Menschen bei „Yeah 27!“ am Brandenburger Tor, in der Philharmonie spielen die Berliner Philharmoniker um 17.30 Uhr ein Silvesterkonzert mit lustiger Musik.")
f.para("Am Neujahrstag, dem 1. Januar, startet im Kino „Das NEINhorn – Der Film!“. Das kleine Einhorn sagt zu allem: „Nein!“ Seine Freunde heißen WASbär und NAhHUND. Der Film dauert 72 Minuten und ist für alle Altersgruppen frei (FSK 0). Die Zuschauerzahlen: [TO-FILL 5 · fällig 3. Januar].")
f.para("Zu Hause gehört zu Silvester das Wachsgießen: Man schmilzt Wachs und gießt es in kaltes Wasser. Die Form soll zeigen, was im neuen Jahr kommt — ein Herz für Liebe, ein Schiff für eine Reise. Früher nahm man Blei, aber Blei ist giftig und seit 2018 für solche Sets verboten.")
f.para("Und um Mitternacht sagt man: „Guten Rutsch!“ und „Frohes neues Jahr!“ Glücksbringer wie ein kleines Schwein, ein Kleeblatt oder ein Marienkäfer sollen Glück bringen. Tanzen, Konzert oder Sofa — Hauptsache, man rutscht gut ins neue Jahr.")
f.gloss("der Gottesdienst: una celebración en la iglesia · der Segen: buenos deseos de Dios · der Sketch: una obra de teatro corta y divertida · der Dialekt: la lengua de una región · das Wachs: el material de una vela · der Glücksbringer: un objeto que debe traer suerte.")
f.end_report()

ix2 = COLX[2]
iy3 = 560
image(p, "sternsinger.jpg", ix2, iy3, CW, 500)
cy3 = caption(p, ix2, iy3 + 500, CW,
        "Sternsinger mit Kronen: Kinder sammeln Geld für Kinder in Not.",
        "Foto: KF, 2008 — public domain")
print("P3 image at", iy3, "ends", cy3)

ix = COLX[3]
facts = ["29. Dezember: Sternsinger-Eröffnung in Münster.",
         "31. Dezember: „Dinner for One“ etwa zwölfmal im TV.",
         "1. Januar: „Das NEINhorn“ startet im Kino."]
sy3 = 200
sh = 45 + 33 * len(facts) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DIESE WOCHE", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 facts ends", sy3 + sh)
words = ["der Sternsinger — un niño con corona",
         "die Kreide — se escribe con ella en la puerta",
         "der Butler — un sirviente en la casa",
         "das Einhorn — un animal con un cuerno",
         "das Wachs — material de una vela",
         "der Glücksbringer — trae suerte"]
sy3 = sy3 + sh + 26
sh = 45 + 33 * len(words) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in words)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "FESTWÖRTER", 22, "sans", True, OLIVE)
yy3 += 52
for t in words:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 vocab ends", sy3 + sh)
ey3 = sy3 + sh + 26
etvous = "¿Y usted? ¿Baila en Nochevieja, escucha un concierto o ve „Dinner for One“? ¡Escriba dos frases en alemán!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 undsie ends", ey3 + eh)
tipp = "Tipp: „Dinner for One“ an Silvester — 18.10 Uhr im Ersten, die neue Version mit Joko und Klaas um 20.15 Uhr auf ProSieben."
sy3 = ey3 + eh + 26
sh = 45 + 33 + 30.53 * len(wrap(tipp, "serif", False, 21.5, CW - 44))
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DER TIPP", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, tipp, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 ends", sy3 + sh)

ey = 1720
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　RICHTIG ODER FALSCH?", 25)
e.bridge("Decide: ¿verdadero o falso?")
e.ex("A2", "Verdadero o falso", "Richtig", "29. Dezember, Münster",
     "Die Sternsinger-Eröffnung ist am 29. Dezember in Münster.", instr="Decide", size=22, gap=8)
e.ex("A2", "Verdadero o falso", "Falsch", "etwa zwölfmal",
     "„Dinner for One“ läuft an Silvester nur einmal.", instr="Decide", size=22, gap=8)
e.ex("A2", "Verdadero o falso", "Richtig", "72 Minuten",
     "„Das NEINhorn“ dauert 72 Minuten.", instr="Decide", size=22, gap=8)
e.ex("B1", "Verdadero o falso", "Falsch", "Wachs, nicht Blei",
     "Beim Wachsgießen schmilzt man Blei.", instr="Decide", size=22, gap=8)
e.ex("A2", "Verdadero o falso", "Richtig", "1. Januar",
     "„Das NEINhorn“ startet am 1. Januar im Kino.", instr="Decide", size=22, gap=8)
e.head("B　WÖRTER AUS DEM TEXT", 25)
e.bridge("Completa con las palabras del recuadro.")
e.para("Sternsinger · Kreide · Butler · Einhorn · Wachs · Glücksbringer", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Texto con huecos", "Sternsinger", "Kind mit Krone",
     "Ein ___ trägt eine Krone und sammelt Geld.", instr="Completa", size=22, gap=8)
e.ex("A2", "Texto con huecos", "Kreide", "an die Tür schreiben",
     "Die Sternsinger schreiben mit ___ an die Tür.", instr="Completa", size=22, gap=8)
e.ex("A2", "Texto con huecos", "Butler", "Diener",
     "Miss Sophies ___ serviert das Dinner.", instr="Completa", size=22, gap=8)
e.ex("A2", "Texto con huecos", "Einhorn", "Tier mit Horn",
     "Das NEINhorn ist ein kleines ___.", instr="Completa", size=22, gap=8)
e.ex("A2", "Texto con huecos", "Wachs", "Material der Kerze",
     "Man schmilzt ___ und gießt es in kaltes Wasser.", instr="Completa", size=22, gap=8)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("Elige la respuesta correcta.")
e.ex("A2", "Opción múltiple", "B", "etwa 1.000",
     "Wie viele Sternsinger kommen nach Münster? A. 100 · B. etwa 1.000 · C. 10.000", size=22, gap=8)
e.ex("A2", "Opción múltiple", "A", "18.10 Uhr",
     "„Dinner for One“ im Ersten um... A. 18.10 Uhr · B. 20.15 Uhr · C. 11 Uhr", size=22, gap=8)
e.ex("B1", "Opción múltiple", "C", "gutes Essen",
     "Das Sternsinger-Thema 2027: A. Sport · B. Musik · C. gutes Essen, starke Kinder", size=22, gap=8)
e.ex("A2", "Opción múltiple", "A", "17.30 Uhr",
     "Das Silvesterkonzert in Berlin beginnt um... A. 17.30 Uhr · B. 20 Uhr · C. 21 Uhr", size=22, gap=8)
e.head("D　SÄTZE BAUEN", 25)
e.bridge("¡Ordena las palabras!")
e.ex("A2", "Construcción de oraciones", "Am 29. Dezember ist die Eröffnung in Münster.", "Verb an 2. Stelle",
     "am 29. Dezember / ist / die Eröffnung in Münster → ___", instr="Ordena", size=22, gap=8)
e.ex("B1", "Construcción de oraciones", "Die Kinder sammeln Geld für Kinder in Not.", "Subjekt-Verb-Objekt",
     "die Kinder / sammeln / Geld für Kinder in Not → ___", instr="Ordena", size=22, gap=8)
e.ex("A2", "Construcción de oraciones", "Am 1. Januar startet der Film im Kino.", "Verb an 2. Stelle",
     "am 1. Januar / startet / der Film im Kino → ___", instr="Ordena", size=22, gap=8)
e.ex("B1", "Construcción de oraciones", "Nach Mitternacht tanzen die Menschen weiter.", "Verb an 2. Stelle",
     "nach Mitternacht / tanzen / die Menschen / weiter → ___", instr="Ordena", size=22, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-kultur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT", "Die Lucerna", "LEVEL B1　Vierschanze, Ergebnisse & Darts-Finale")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Vier Schanzen für die Frauen — und alle Ergebnisse", 32)
f.byline("Von der Lucerna-Sportredaktion　Leseniveau: B1")
f.para("Die 75. Vierschanzentournee ist die erste mit Frauen an allen vier Orten: Oberstdorf (28. Dezember), Garmisch (31. Dezember), Innsbruck (2. Januar), Finale in Bischofshofen (5. Januar). Die Männer springen am 29. Dezember, am 1. und 3. Januar, Finale am 6. Januar. Ergebnisse und Gesamtwertung: [TO-FILL 1 · fällig 28. Dezember bis 3. Januar].")
f.para("Bundesliga, 14. Spieltag — alle Ergebnisse: Bayern – Bremen 2:0, Leverkusen – Frankfurt 4:1, Augsburg – Paderborn 3:2, Mainz – Köln 2:2, Elversberg – Hamburg 1:1, Leipzig – Dortmund 2:0, Freiburg – Stuttgart 2:1, Union Berlin – Hoffenheim 1:5, Schalke – Mönchengladbach 2:1.")
f.para("Die Weihnachtstabelle: Leverkusen führt mit 31 Punkten, Freiburg und Dortmund haben 30, Bayern 29 — nur zwei Punkte zwischen Platz eins und vier. Weiter geht es am Freitag, dem 8. Januar 2027, mit Dortmund gegen Mainz.")
f.para("Handball-EM der Frauen: Deutschland schlug Ungarn im Halbfinale 29:25, verlor das Finale am 20. Dezember gegen Frankreich 18:28 — Silber, erste EM-Medaille seit 1994. Bronze: Ungarn gegen Norwegen (41:38 nach Verlängerung).")
f.para("Darts-WM in London: Sechs der neun Deutschen erreichten Runde zwei; Gabriel Clemens verlor dort 2:3 gegen Beau Greaves. Runde drei: Sonntag, 27. Dezember — deutsche Ergebnisse: [TO-FILL 4 · fällig 27. Dezember]. Gesetzt: Martin Schindler (12), Niko Springer (30). Finale: Sonntag, 3. Januar, 21 Uhr. Ergebnis: [TO-FILL 4 · fällig 3. Januar].")
f.para("Sportler des Jahres: Alexander Zverev (Tennis); Sportlerin des Jahres: Emma Aicher (Ski alpin); die Hockey-Männer als Mannschaft. Über 100 Silvesterläufe am 31. Dezember — Ergebnisse: [TO-FILL 6 · fällig 31. Dezember]. Die Tour de Ski beginnt am 1. Januar in Frankreich und kommt am 5. und 6. Januar nach Oberstdorf.")
f.gloss("die Gesamtwertung: todos los puntos juntos · gesetzt: cabeza de serie, con número fijo · die Verlängerung: tiempo extra de juego en caso de empate · die Weihnachtstabelle: la clasificación durante la Navidad · der Silvesterlauf: una carrera el 31 de diciembre.")
f.end_report()

bx = COLX[3]
image(p, "schanze1907.jpg", bx, 200, CW, 470)
cy3 = caption(p, bx, 670, CW, "Eine Schanze im Jahr 1907 in Trondheim: Heute springen die Frauen erstmals an allen vier Orten der Tournee.",
              "Foto: Anders Beer Wilse, 1907 — public domain")
ey3 = cy3 + 26
etvous = "¿Y usted? ¿Verá el salto de Año Nuevo o la final de dardos? ¿Participará en una carrera de Nochevieja? ¡Escriba dos frases en alemán!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

ty = 1140
p.text(MX, ty, "DER SPORTKALENDER　(28. Dezember bis 3. Januar)", 26, "sans", True, OLIVE)
rows = [
    ("Mo 28.12.", "15.15", "Vierschanze Oberstdorf: Frauen, erstes Springen der Tournee"),
    ("Di 29.12.", "16.30", "Vierschanze Oberstdorf: Männer, Auftaktspringen"),
    ("Do 31.12.", "14.00", "Vierschanze Garmisch-Partenkirchen: Frauen"),
    ("Do 31.12.", "ab 12.00", "Silvesterläufe: über 100 Läufe, Berlin ab 12 Uhr"),
    ("Fr 01.01.", "16.30", "Neujahrsspringen Garmisch-Partenkirchen: Männer"),
    ("Fr 01.01.", "ganztags", "Darts-WM: Viertelfinale in London"),
    ("Fr 01.01.", "ganztags", "Tour de Ski: Start in Les Rousses (Frankreich)"),
    ("Sa 02.01.", "15.30", "Vierschanze Innsbruck: Frauen"),
    ("Sa 02.01.", "ganztags", "Darts-WM: Halbfinale in London"),
    ("So 03.01.", "16.30", "Vierschanze Innsbruck: Männer"),
    ("So 03.01.", "21.00", "Darts-WM: Finale — erstmals an einem Sonntag"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 200, yy + 29, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Alle Zeiten in MEZ. Weihnachtstabelle: Leverkusen 31, Freiburg 30, Dortmund 30, Bayern 29. Bundesliga-Neustart: 8. Januar 2027."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1740
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　LESEVERSTEHEN", 25)
e.bridge("Lee el artículo de la página 4 y elige la respuesta correcta.")
e.ex("B1", "Opción múltiple", "A", "31 Punkte",
     "Wie viele Punkte hat Leverkusen? A. 31 · B. 29 · C. 30", size=22, gap=8)
e.ex("B1", "Opción múltiple", "B", "8. Januar 2027",
     "Die Bundesliga startet wieder am... A. 3. Januar · B. 8. Januar 2027 · C. 1. Januar 2027", size=22, gap=8)
e.ex("B1", "Opción múltiple", "C", "Silber",
     "Deutschland holte bei der Handball-EM... A. Gold · B. Bronze · C. Silber", size=22, gap=8)
e.ex("B1", "Opción múltiple", "A", "sechs",
     "Wie viele Deutsche kamen in die 2. Darts-Runde? A. sechs · B. neun · C. drei", size=22, gap=8)
e.ex("B1", "Opción múltiple", "C", "Frauen überall",
     "Neu bei der Tournee: A. ein fünfter Ort · B. kein Schnee · C. Frauen an allen vier Orten", size=22, gap=8)
e.head("B　DIE WÖRTER", 25)
e.match_set("B1", "Emparejamiento",
            ["die Gesamtwertung", "die Verlängerung", "die Weihnachtstabelle", "der Silvesterlauf"],
            ["ein Lauf am 31. Dezember",
             "alle Punkte zusammen",
             "extra Spielzeit bei Gleichstand",
             "die Tabelle über Weihnachten"],
            ["b", "c", "d", "a"],
            ["Punkte: b", "extra Zeit: c", "Tabelle: d", "Lauf: a"],
            instr="Relaciona")
e.head("C　KOMPARATIV", 25)
e.bridge("Completa con el comparativo (la forma básica está entre paréntesis).")
e.ex("B1", "Texto con huecos", "mehr", "31 > 29",
     "Leverkusen hat ___ (viel) Punkte als Bayern.", instr="Completa", size=22, gap=8)
e.ex("B1", "Texto con huecos", "später", "3.1. > 28.12.",
     "Das Darts-Finale ist ___ (spät) als der Tournee-Start.", instr="Completa", size=22, gap=8)
e.ex("B1", "Texto con huecos", "früher", "28.12. vor 1.1.",
     "Die Frauen springen in Oberstdorf ___ (früh) als die Männer in Garmisch.", instr="Completa", size=22, gap=8)
e.ex("B1", "Texto con huecos", "weniger", "29 < 31",
     "Bayern hat ___ (wenig) Punkte als Leverkusen.", instr="Completa", size=22, gap=8)
e.head("D　DER KALENDER", 25)
e.bridge("Lee el calendario de arriba y elige la respuesta correcta.")
e.ex("B1", "Opción múltiple", "A", "1. Januar, 16.30 Uhr",
     "Das Neujahrsspringen ist am... A. 1.1., 16.30 Uhr · B. 31.12., 14 Uhr · C. 3.1., 21 Uhr", size=22, gap=8)
e.ex("B1", "Opción múltiple", "B", "3. Januar, 21 Uhr",
     "Das Darts-Finale ist am... A. 2.1. · B. 3.1., 21 Uhr · C. 31.12.", size=22, gap=8)
e.ex("B1", "Opción múltiple", "C", "Oberstdorf",
     "Die Tournee beginnt in... A. Innsbruck · B. Garmisch · C. Oberstdorf", size=22, gap=8)
e.ex("B1", "Opción múltiple", "A", "Zverev",
     "Sportler des Jahres (Männer) ist... A. Alexander Zverev · B. Martin Schindler · C. Emma Aicher", size=22, gap=8)
e.ex("B1", "Opción múltiple", "C", "zwei Punkte",
     "Zwischen Platz eins und vier liegen... A. vier Punkte · B. zehn Punkte · C. zwei Punkte", size=22, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
