# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("KULTUR", "Die Lucerna", "A2 → B1　Reyes Magos, Sternsinger y cine")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Kronen an der Tür, neue Filme im Kino", 32)
f.byline("Por la redacción de Lucerna　Nivel: A2 → B1")
f.para("Am Mittwoch, dem 6. Januar, ist Heilige Drei Könige. In der Kirche heißt der Tag auch Epiphanias. In Bayern, Baden-Württemberg und Sachsen-Anhalt ist er ein Feiertag: Die Geschäfte sind zu, viele Menschen haben frei. In den anderen dreizehn Ländern ist ein normaler Arbeitstag.")
f.para("Die Sternsinger sind in dieser Woche überall unterwegs, auch dort, wo kein Feiertag ist. Kinder verkleiden sich als Caspar, Melchior und Balthasar, singen an den Türen und sammeln Geld für Kinder in Not. Die Aktion Dreikönigssingen läuft zum 69. Mal.")
f.para("Das Thema 2027 heißt: „Gutes Essen, starke Kinder — Sternsingen für gesunde Ernährung“. Das Beispielland ist Guatemala. An die Türen schreiben die Kinder mit geweihter Kreide: 20*C+M+B+27. Die Buchstaben stehen für einen lateinischen Segen: Christus segne dieses Haus.")
f.para("Die Eröffnung war am 29. Dezember in Münster, mit etwa 1.000 Kindern. Die genaue Zahl: [TO-FILL 3 · fällig 29. Dezember]. In vielen Orten kommen die Sternsinger bis zum 6. Januar an die Türen — wann genau, steht im Pfarrbrief der Gemeinde.")
f.para("Zum Fest gibt es in Süddeutschland und der Schweiz den Dreikönigskuchen: ein Hefekuchen mit einer versteckten Bohne oder kleinen Figur. Wer die Bohne findet, ist König oder Königin für einen Tag und trägt eine Papierkrone. Der 5. Januar ist der Vorabend, in Österreich ziehen dann auch Perchten und Glöckler durch die Orte.")
f.para("Am Donnerstag, dem 7. Januar, starten neue Filme im Kino: „Fjord“ vom rumänischen Regisseur Cristian Mungiu, ein Drama, das in Norwegen spielt — Koproduktion mehrerer Länder, Goldene Palme in Cannes (FSK 12, 146 Minuten). „Werwulf“ von Robert Eggers ist ein Horrorfilm im Mittelalter (FSK 16). Und „Die Venus von Paris“ ist eine französische Komödie (FSK 12, 123 Minuten).")
f.para("Für Familien läuft weiter „Das NEINhorn“ (72 Minuten, FSK 0). Die Zuschauerzahlen der ersten Tage: [TO-FILL 4 · fällig 3. Januar]. Und „Dinner for One“ an Silvester? Die Einschaltquoten: [TO-FILL 2 · fällig 31. Dezember]. Krone, Kuchen oder Kino — der Januar beginnt festlich.")
f.gloss("die Krone: la corona que lleva un rey · der Segen: la bendición · die Bohne: el haba escondida en el pastel · das Drama: una película seria · die Komödie: una comedia · der Vorabend: la víspera de una fiesta.")
f.end_report()

ix2 = COLX[2]
iy3 = 560
image(p, "berlin-feuerwerk.jpg", ix2, iy3, CW, 500)
cy3 = caption(p, ix2, iy3 + 500, CW,
        "Fuegos artificiales en la Puerta de Brandeburgo: aún no se sabe cuánta gente fue en Nochevieja.",
        "Foto: Leonhard Lenz — CC0")
print("P3 image at", iy3, "ends", cy3)

ix = COLX[3]
facts = ["6. Januar: Feiertag in drei Ländern.",
         "7. Januar: „Fjord“ und „Werwulf“ starten im Kino.",
         "Sternsinger: Kreide 20*C+M+B+27 an der Tür."]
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
         "die Kreide — la tiza para escribir en la puerta",
         "der Dreikönigskuchen — el roscón con un haba",
         "die Bohne — quien la encuentra es rey",
         "das Drama — una película seria",
         "die Komödie — una comedia"]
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
etvous = "¿Y tú? ¿Tienes libre el 6 de enero? ¿Comes roscón de Reyes o vas al cine? ¡Escribe dos frases en alemán!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P3 col3 undsie ends", ey3 + eh)
tipp = "Tipp: „Fjord“ am 7. Januar — das Drama mit der Goldenen Palme aus Cannes. Für Familien läuft „Das NEINhorn“ weiter."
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
e.ex("A2", "Verdadero o falso", "Richtig", "tres Länder",
     "Am 6. Januar haben drei Länder frei.", instr="Decide", size=22, gap=8)
e.ex("A2", "Verdadero o falso", "Falsch", "también sin festivo",
     "Sternsinger gibt es nur in Ländern mit Feiertag.", instr="Decide", size=22, gap=8)
e.ex("A2", "Verdadero o falso", "Richtig", "146 minutos",
     "„Fjord“ dauert 146 Minuten.", instr="Decide", size=22, gap=8)
e.ex("B1", "Verdadero o falso", "Falsch", "Guatemala",
     "Das Beispielland der Sternsinger ist Mexiko.", instr="Decide", size=22, gap=8)
e.ex("A2", "Verdadero o falso", "Richtig", "7 de enero",
     "„Werwulf“ startet am 7. Januar im Kino.", instr="Decide", size=22, gap=8)
e.head("B　WÖRTER AUS DEM TEXT", 25)
e.bridge("Completa con las palabras del recuadro.")
e.para("Sternsinger · Kreide · Bohne · Drama · Komödie · Krone", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Texto con huecos", "Sternsinger", "niño con corona",
     "Ein ___ trägt eine Krone und sammelt Geld.", instr="Completa", size=22, gap=8)
e.ex("A2", "Texto con huecos", "Kreide", "escribir en la puerta",
     "Die Kinder schreiben mit ___ an die Tür.", instr="Completa", size=22, gap=8)
e.ex("A2", "Texto con huecos", "Bohne", "escondida en el pastel",
     "Im Dreikönigskuchen ist eine ___ versteckt.", instr="Completa", size=22, gap=8)
e.ex("A2", "Texto con huecos", "Drama", "película seria",
     "„Fjord“ ist ein ___, das in Norwegen spielt.", instr="Completa", size=22, gap=8)
e.ex("A2", "Texto con huecos", "Komödie", "película divertida",
     "„Die Venus von Paris“ ist eine ___.", instr="Completa", size=22, gap=8)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("Elige la respuesta correcta.")
e.ex("A2", "Opción múltiple", "B", "69.ª vez",
     "Die Aktion Dreikönigssingen läuft zum... A. 9. Mal · B. 69. Mal · C. 96. Mal", size=22, gap=8)
e.ex("A2", "Opción múltiple", "A", "Palma de Oro",
     "„Fjord“ gewann in Cannes... A. die Goldene Palme · B. einen Bären · C. einen Löwen", size=22, gap=8)
e.ex("B1", "Opción múltiple", "C", "buena comida",
     "Das Sternsinger-Thema 2027: A. Sport · B. Musik · C. gutes Essen, starke Kinder", size=22, gap=8)
e.ex("A2", "Opción múltiple", "A", "FSK 16",
     "„Werwulf“ ist frei ab... A. 16 Jahren · B. 0 Jahren · C. 6 Jahren", size=22, gap=8)
e.head("D　SÄTZE BAUEN", 25)
e.bridge("¡Ordena las palabras!")
e.ex("A2", "Construcción de oraciones", "Am 6. Januar haben drei Länder frei.", "verbo en 2.ª posición",
     "am 6. Januar / haben / drei Länder / frei → ___", instr="Ordena", size=22, gap=8)
e.ex("B1", "Construcción de oraciones", "Die Kinder sammeln Geld für Kinder in Not.", "Subjekt-Verb-Objekt",
     "die Kinder / sammeln / Geld für Kinder in Not → ___", instr="Ordena", size=22, gap=8)
e.ex("A2", "Construcción de oraciones", "Am 7. Januar startet der Film im Kino.", "verbo en 2.ª posición",
     "am 7. Januar / startet / der Film im Kino → ___", instr="Ordena", size=22, gap=8)
e.ex("B1", "Construcción de oraciones", "Wer die Bohne findet, ist König für einen Tag.", "subordinada primero",
     "wer die Bohne findet / ist / König für einen Tag → ___", instr="Ordena", size=22, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-kultur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT", "Die Lucerna", "NIVEL B1　Semana de finales: saltos, esquí, biatlón y fútbol")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Finale-Woche: vier Schanzen, ein Neun-Darter", 32)
f.byline("Redacción deportiva de Lucerna　Nivel: B1")
f.para("Die 75. Vierschanzentournee endet in Bischofshofen: Dienstag, 5. Januar, 14.15 Uhr Frauen-Finale — erstmals mit eigener Gesamtwertung. Mittwoch, 6. Januar, 16.30 Uhr Dreikönigsspringen der Männer. Ergebnisse: [TO-FILL 5 · fällig 5. und 6. Januar].")
f.para("Die Tour de Ski ist Dienstag und Mittwoch in Oberstdorf: 15 Kilometer klassisch, 5 Kilometer frei. Finale Freitag bis Sonntag im Val di Fiemme, Schlussanstieg am 10. Januar. Ergebnisse: [TO-FILL 6 · fällig 5. bis 10. Januar].")
f.para("Ab Mittwoch ist Biathlon-Weltcup in Ruhpolding: Staffeln Mittwoch und Donnerstag, Sprints Freitag und Samstag, Verfolgungen Sonntag. Oberhof erst im März. Ergebnisse: [TO-FILL 7 · fällig 6. bis 10. Januar].")
f.para("Freitag, 8. Januar, Bundesliga-Neustart, 15. Spieltag: Dortmund–Mainz, 20.30 Uhr. Samstag Gladbach–Bayern, Sonntag Bremen–Union und HSV–Leverkusen. Weihnachtstabelle: Leverkusen 31, Freiburg 30, Dortmund 30, Bayern 29. Ergebnisse: [TO-FILL 8 · fällig 8. bis 10. Januar].")
f.para("Und Darts? Am 27. Dezember warf Martin Schindler in London den ersten deutschen WM-Neun-Darter: 501 Punkte, neun Pfeile. Er schlug Ratajski 4:2, erstmals Achtelfinale. Beau Greaves zog als erste Frau ins Achtelfinale ein. Finale am 3. Januar — Ergebnis: [TO-FILL 9 · fällig 3. Januar].")
f.para("Noch offen aus der letzten Ausgabe: Silvesterläufe, Ergebnisse: [TO-FILL 10 · fällig 31. Dezember]. Feuerwerk und Feinstaub-Werte: [TO-FILL 11 · fällig 1. Januar]. Eine Woche, fünf Sportarten — der Winter hat keine Pause.")
f.gloss("die Gesamtwertung: la clasificación general, todos los puntos juntos · der Schlussanstieg: la subida final, muy empinada · die Staffel: el relevo, un equipo corre por turnos · die Verfolgung: la persecución, se sale según el sprint · das Achtelfinale: los octavos de final.")
f.end_report()

bx = COLX[3]
image(p, "schanze1907.jpg", bx, 200, CW, 470)
cy3 = caption(p, bx, 670, CW, "Un trampolín de saltos en Trondheim en 1907: esta semana el torneo termina en Bischofshofen.",
              "Foto: Anders Beer Wilse, 1907 — public domain")
ey3 = cy3 + 26
etvous = "¿Y tú? ¿Verás los saltos de Reyes, el biatlón o la Bundesliga? ¿Viste el nueve perfecto? ¡Escribe dos frases en alemán!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

ty = 1140
p.text(MX, ty, "DER SPORTKALENDER　(4. bis 10. Januar)", 26, "sans", True, OLIVE)
rows = [
    ("Di 05.01.", "13.15", "Tour de Ski Oberstdorf: 15 km klassisch, Männer"),
    ("Di 05.01.", "14.15", "Vierschanze Bischofshofen: Frauen-Finale und Gesamtwertung"),
    ("Di 05.01.", "15.40", "Tour de Ski Oberstdorf: 15 km klassisch, Frauen"),
    ("Mi 06.01.", "14.15", "Biathlon Ruhpolding: Staffel der Frauen, 4 × 6 km"),
    ("Mi 06.01.", "16.30", "Vierschanze Bischofshofen: Dreikönigsspringen der Männer"),
    ("Do 07.01.", "14.15", "Biathlon Ruhpolding: Staffel der Männer, 4 × 7,5 km"),
    ("Fr 08.01.", "14.15", "Biathlon Ruhpolding: Sprint der Frauen, 7,5 km"),
    ("Fr 08.01.", "20.30", "Bundesliga: Dortmund gegen Mainz, Neustart nach der Pause"),
    ("Sa 09.01.", "18.30", "Bundesliga: Gladbach gegen Bayern, das Topspiel am Abend"),
    ("So 10.01.", "12.00", "Biathlon Ruhpolding: Verfolgung der Frauen, 10 km"),
    ("So 10.01.", "14.45", "Biathlon Ruhpolding: Verfolgung der Männer, 12,5 km"),
    ("So 10.01.", "17.30", "Bundesliga: HSV gegen Leverkusen, der Tabellenführer kommt"),
    ("So 10.01.", "ganztags", "Tour de Ski: Schlussanstieg im Val di Fiemme, das Finale"),
]
yy = ty + 16
for i, (d, t, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 38, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 26, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 200, yy + 26, t, 20, "sans", False, GREY)
    p.text(MX + 430, yy + 26, m, 21, "serif", False, INK)
    yy += 38
tnote = "Alle Zeiten in MEZ. Weihnachtstabelle: Leverkusen 31, Freiburg 30, Dortmund 30, Bayern 29. Ergebnisse dieser Woche: TO-FILL 5 bis 8."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1740
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　LESEVERSTEHEN", 25)
e.bridge("Lee el artículo de la página 4 y elige la respuesta correcta.")
e.ex("B1", "Opción múltiple", "A", "31 puntos",
     "Wie viele Punkte hat Leverkusen? A. 31 · B. 29 · C. 30", size=22, gap=8)
e.ex("B1", "Opción múltiple", "B", "8 de enero",
     "Die Bundesliga beginnt wieder am... A. 6. Januar · B. 8. Januar · C. 10. Januar", size=22, gap=8)
e.ex("B1", "Opción múltiple", "C", "Bischofshofen",
     "Das Vierschanzen-Finale ist in... A. Oberstdorf · B. Innsbruck · C. Bischofshofen", size=22, gap=8)
e.ex("B1", "Opción múltiple", "A", "nueve dardos perfectos",
     "Schindler warf den ersten deutschen... A. Neun-Darter · B. Siebener · C. Pfeil", size=22, gap=8)
e.ex("B1", "Opción múltiple", "C", "Ruhpolding",
     "Biathlon ist in dieser Woche in... A. Oberhof · B. Oberstdorf · C. Ruhpolding", size=22, gap=8)
e.head("B　DIE WÖRTER", 25)
e.match_set("B1", "Emparejamiento",
            ["die Gesamtwertung", "die Staffel", "die Verfolgung", "das Achtelfinale"],
            ["die Runde der letzten sechzehn",
             "alle Punkte zusammen",
             "ein Team läuft nacheinander",
             "Start nach dem Sprint-Ergebnis"],
            ["b", "c", "d", "a"],
            ["puntos: b", "equipo: c", "sprint: d", "dieciséis: a"],
            instr="Relaciona")
e.head("C　KOMPARATIV", 25)
e.bridge("Completa con el comparativo (la forma base va entre paréntesis).")
e.ex("B1", "Texto con huecos", "mehr", "31 > 29",
     "Leverkusen hat ___ (viel) Punkte als Bayern.", instr="Completa", size=22, gap=8)
e.ex("B1", "Texto con huecos", "später", "8.1. > 5.1.",
     "Der Bundesliga-Neustart ist ___ (spät) als das Frauen-Finale.", instr="Completa", size=22, gap=8)
e.ex("B1", "Texto con huecos", "früher", "5.1. antes que 6.1.",
     "Die Frauen springen in Bischofshofen ___ (früh) als die Männer.", instr="Completa", size=22, gap=8)
e.ex("B1", "Texto con huecos", "weniger", "29 < 31",
     "Bayern hat ___ (wenig) Punkte als Leverkusen.", instr="Completa", size=22, gap=8)
e.head("D　DER KALENDER", 25)
e.bridge("Lee el calendario de arriba y elige la respuesta correcta.")
e.ex("B1", "Opción múltiple", "A", "6 de enero, 16.30",
     "Das Dreikönigsspringen ist am... A. 6.1., 16.30 Uhr · B. 5.1., 14.15 Uhr · C. 10.1.", size=22, gap=8)
e.ex("B1", "Opción múltiple", "B", "8 de enero, 20.30",
     "Dortmund gegen Mainz ist am... A. 9.1. · B. 8.1., 20.30 Uhr · C. 6.1.", size=22, gap=8)
e.ex("B1", "Opción múltiple", "C", "Oberstdorf",
     "Die Tour de Ski ist am 5. und 6. Januar in... A. Ruhpolding · B. Bischofshofen · C. Oberstdorf", size=22, gap=8)
e.ex("B1", "Opción múltiple", "A", "4:2 a Ratajski",
     "Schindler schlug Ratajski... A. 4:2 · B. 2:4 · C. 3:0", size=22, gap=8)
e.ex("B1", "Opción múltiple", "C", "dos puntos",
     "Zwischen Platz eins und vier liegen... A. vier Punkte · B. zehn Punkte · C. zwei Punkte", size=22, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
