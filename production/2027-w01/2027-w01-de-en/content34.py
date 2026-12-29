# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("KULTUR", "Die Lucerna", "A2 → B1　Dreikönig, Sternsinger & Kino")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Kronen an der Tür, neue Filme im Kino", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: A2 → B1")
f.para("Am Mittwoch, dem 6. Januar, ist Heilige Drei Könige. In der Kirche heißt der Tag auch Epiphanias. In Bayern, Baden-Württemberg und Sachsen-Anhalt ist er ein Feiertag: Die Geschäfte sind zu, viele Menschen haben frei. In den anderen dreizehn Ländern ist ein normaler Arbeitstag.")
f.para("Die Sternsinger sind in dieser Woche überall unterwegs, auch dort, wo kein Feiertag ist. Kinder verkleiden sich als Caspar, Melchior und Balthasar, singen an den Türen und sammeln Geld für Kinder in Not. Die Aktion Dreikönigssingen läuft zum 69. Mal.")
f.para("Das Thema 2027 heißt: „Gutes Essen, starke Kinder — Sternsingen für gesunde Ernährung“. Das Beispielland ist Guatemala. An die Türen schreiben die Kinder mit geweihter Kreide: 20*C+M+B+27. Die Buchstaben stehen für einen lateinischen Segen: Christus segne dieses Haus.")
f.para("Die Eröffnung war am 29. Dezember in Münster, mit etwa 1.000 Kindern. Die genaue Zahl: [TO-FILL 3 · fällig 29. Dezember]. In vielen Orten kommen die Sternsinger bis zum 6. Januar an die Türen — wann genau, steht im Pfarrbrief der Gemeinde.")
f.para("Zum Fest gibt es in Süddeutschland und der Schweiz den Dreikönigskuchen: ein Hefekuchen mit einer versteckten Bohne oder kleinen Figur. Wer die Bohne findet, ist König oder Königin für einen Tag und trägt eine Papierkrone. Der 5. Januar ist der Vorabend, in Österreich ziehen dann auch Perchten und Glöckler durch die Orte.")
f.para("Am Donnerstag, dem 7. Januar, starten neue Filme im Kino: „Fjord“ vom rumänischen Regisseur Cristian Mungiu, ein Drama, das in Norwegen spielt — Koproduktion mehrerer Länder, Goldene Palme in Cannes (FSK 12, 146 Minuten). „Werwulf“ von Robert Eggers ist ein Horrorfilm im Mittelalter (FSK 16). Und „Die Venus von Paris“ ist eine französische Komödie (FSK 12, 123 Minuten).")
f.para("Für Familien läuft weiter „Das NEINhorn“ (72 Minuten, FSK 0). Die Zuschauerzahlen der ersten Tage: [TO-FILL 4 · fällig 3. Januar]. Und „Dinner for One“ an Silvester? Die Einschaltquoten: [TO-FILL 2 · fällig 31. Dezember]. Krone, Kuchen oder Kino — der Januar beginnt festlich.")
f.gloss("die Krone: a king wears it on his head · der Segen: good wishes from God · die Bohne: a small seed hidden in the cake · das Drama: a serious film · die Komödie: a funny film · der Vorabend: the evening before a festival.")
f.end_report()

ix2 = COLX[2]
iy3 = 560
image(p, "berlin-feuerwerk.jpg", ix2, iy3, CW, 500)
cy3 = caption(p, ix2, iy3 + 500, CW,
        "Feuerwerk am Brandenburger Tor: Wie viele Menschen an Silvester kamen, steht noch aus.",
        "Photo: Leonhard Lenz — CC0")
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
words = ["der Sternsinger — a child with a crown",
         "die Kreide — you write on the door with it",
         "der Dreikönigskuchen — cake with a bean",
         "die Bohne — find it and you are king",
         "das Drama — a serious film",
         "die Komödie — a funny film"]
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
etvous = "And you? Do you have 6 January off? Will you eat Dreikönigskuchen — or go to the cinema? Write two sentences in German!"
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
p.text(RIGHT, ey + 28, "Answers on page 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P3-ex")
e.head("A　RICHTIG ODER FALSCH?", 25)
e.bridge("Decide: true or false?")
e.ex("A2", "True or false", "Richtig", "three states",
     "Am 6. Januar haben drei Länder frei.", instr="Decide", size=22, gap=8)
e.ex("A2", "True or false", "Falsch", "also without a holiday",
     "Sternsinger gibt es nur in Ländern mit Feiertag.", instr="Decide", size=22, gap=8)
e.ex("A2", "True or false", "Richtig", "146 minutes",
     "„Fjord“ dauert 146 Minuten.", instr="Decide", size=22, gap=8)
e.ex("B1", "True or false", "Falsch", "Guatemala",
     "Das Beispielland der Sternsinger ist Mexiko.", instr="Decide", size=22, gap=8)
e.ex("A2", "True or false", "Richtig", "7. Januar",
     "„Werwulf“ startet am 7. Januar im Kino.", instr="Decide", size=22, gap=8)
e.head("B　WÖRTER AUS DEM TEXT", 25)
e.bridge("Fill in from the box.")
e.para("Sternsinger · Kreide · Bohne · Drama · Komödie · Krone", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Cloze", "Sternsinger", "child with a crown",
     "Ein ___ trägt eine Krone und sammelt Geld.", instr="Fill in", size=22, gap=8)
e.ex("A2", "Cloze", "Kreide", "write on the door",
     "Die Kinder schreiben mit ___ an die Tür.", instr="Fill in", size=22, gap=8)
e.ex("A2", "Cloze", "Bohne", "hidden in the cake",
     "Im Dreikönigskuchen ist eine ___ versteckt.", instr="Fill in", size=22, gap=8)
e.ex("A2", "Cloze", "Drama", "serious film",
     "„Fjord“ ist ein ___, das in Norwegen spielt.", instr="Fill in", size=22, gap=8)
e.ex("A2", "Cloze", "Komödie", "funny film",
     "„Die Venus von Paris“ ist eine ___.", instr="Fill in", size=22, gap=8)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("Choose the right answer.")
e.ex("A2", "Multiple choice", "B", "69th time",
     "Die Aktion Dreikönigssingen läuft zum... A. 9. Mal · B. 69. Mal · C. 96. Mal", size=22, gap=8)
e.ex("A2", "Multiple choice", "A", "Palme d'Or",
     "„Fjord“ gewann in Cannes... A. die Goldene Palme · B. einen Bären · C. einen Löwen", size=22, gap=8)
e.ex("B1", "Multiple choice", "C", "good food",
     "Das Sternsinger-Thema 2027: A. Sport · B. Musik · C. gutes Essen, starke Kinder", size=22, gap=8)
e.ex("A2", "Multiple choice", "A", "FSK 16",
     "„Werwulf“ ist frei ab... A. 16 Jahren · B. 0 Jahren · C. 6 Jahren", size=22, gap=8)
e.head("D　SÄTZE BAUEN", 25)
e.bridge("Put the words in order!")
e.ex("A2", "Sentence building", "Am 6. Januar haben drei Länder frei.", "verb in 2nd place",
     "am 6. Januar / haben / drei Länder / frei → ___", instr="Order", size=22, gap=8)
e.ex("B1", "Sentence building", "Die Kinder sammeln Geld für Kinder in Not.", "subject-verb-object",
     "die Kinder / sammeln / Geld für Kinder in Not → ___", instr="Order", size=22, gap=8)
e.ex("A2", "Sentence building", "Am 7. Januar startet der Film im Kino.", "verb in 2nd place",
     "am 7. Januar / startet / der Film im Kino → ___", instr="Order", size=22, gap=8)
e.ex("B1", "Sentence building", "Wer die Bohne findet, ist König für einen Tag.", "subordinate clause first",
     "wer die Bohne findet / ist / König für einen Tag → ___", instr="Order", size=22, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-kultur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT", "Die Lucerna", "LEVEL B1　Finale-Woche: Schanze, Ski, Biathlon, Fußball")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Finale-Woche: vier Schanzen, ein Neun-Darter", 32)
f.byline("Von der Lucerna-Sportredaktion　Leseniveau: B1")
f.para("Die 75. Vierschanzentournee endet in Bischofshofen: Dienstag, 5. Januar, 14.15 Uhr Frauen-Finale — erstmals mit eigener Gesamtwertung. Mittwoch, 6. Januar, 16.30 Uhr Dreikönigsspringen der Männer. Ergebnisse: [TO-FILL 5 · fällig 5. und 6. Januar].")
f.para("Die Tour de Ski ist Dienstag und Mittwoch in Oberstdorf: 15 Kilometer klassisch, 5 Kilometer frei. Finale Freitag bis Sonntag im Val di Fiemme, Schlussanstieg am 10. Januar. Ergebnisse: [TO-FILL 6 · fällig 5. bis 10. Januar].")
f.para("Ab Mittwoch ist Biathlon-Weltcup in Ruhpolding: Staffeln Mittwoch und Donnerstag, Sprints Freitag und Samstag, Verfolgungen Sonntag. Oberhof erst im März. Ergebnisse: [TO-FILL 7 · fällig 6. bis 10. Januar].")
f.para("Freitag, 8. Januar, Bundesliga-Neustart, 15. Spieltag: Dortmund–Mainz, 20.30 Uhr. Samstag Gladbach–Bayern, Sonntag Bremen–Union und HSV–Leverkusen. Weihnachtstabelle: Leverkusen 31, Freiburg 30, Dortmund 30, Bayern 29. Ergebnisse: [TO-FILL 8 · fällig 8. bis 10. Januar].")
f.para("Und Darts? Am 27. Dezember warf Martin Schindler in London den ersten deutschen WM-Neun-Darter: 501 Punkte, neun Pfeile. Er schlug Ratajski 4:2, erstmals Achtelfinale. Beau Greaves zog als erste Frau ins Achtelfinale ein. Finale am 3. Januar — Ergebnis: [TO-FILL 9 · fällig 3. Januar].")
f.para("Noch offen aus der letzten Ausgabe: Silvesterläufe, Ergebnisse: [TO-FILL 10 · fällig 31. Dezember]. Feuerwerk und Feinstaub-Werte: [TO-FILL 11 · fällig 1. Januar]. Eine Woche, fünf Sportarten — der Winter hat keine Pause.")
f.gloss("die Gesamtwertung: all the points together · der Schlussanstieg: the last, steep climb · die Staffel: a team races one after another · die Verfolgung: you start based on the sprint result · das Achtelfinale: the round of the last sixteen.")
f.end_report()

bx = COLX[3]
image(p, "schanze1907.jpg", bx, 200, CW, 470)
cy3 = caption(p, bx, 670, CW, "Eine Schanze im Jahr 1907 in Trondheim: Diese Woche endet die Tournee in Bischofshofen.",
              "Photo: Anders Beer Wilse, 1907 — public domain")
ey3 = cy3 + 26
etvous = "And you? Will you watch the Epiphany ski jump, biathlon or the Bundesliga? Did you see the nine-darter? Write two sentences in German!"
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
p.text(RIGHT, ey + 28, "Answers on page 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P4-ex")
e.head("A　LESEVERSTEHEN", 25)
e.bridge("Read the article on page 4 and choose the right answer.")
e.ex("B1", "Multiple choice", "A", "31 points",
     "Wie viele Punkte hat Leverkusen? A. 31 · B. 29 · C. 30", size=22, gap=8)
e.ex("B1", "Multiple choice", "B", "8. Januar",
     "Die Bundesliga beginnt wieder am... A. 6. Januar · B. 8. Januar · C. 10. Januar", size=22, gap=8)
e.ex("B1", "Multiple choice", "C", "Bischofshofen",
     "Das Vierschanzen-Finale ist in... A. Oberstdorf · B. Innsbruck · C. Bischofshofen", size=22, gap=8)
e.ex("B1", "Multiple choice", "A", "Neun-Darter",
     "Schindler warf den ersten deutschen... A. Neun-Darter · B. Siebener · C. Pfeil", size=22, gap=8)
e.ex("B1", "Multiple choice", "C", "Ruhpolding",
     "Biathlon ist in dieser Woche in... A. Oberhof · B. Oberstdorf · C. Ruhpolding", size=22, gap=8)
e.head("B　DIE WÖRTER", 25)
e.match_set("B1", "Matching",
            ["die Gesamtwertung", "die Staffel", "die Verfolgung", "das Achtelfinale"],
            ["die Runde der letzten sechzehn",
             "alle Punkte zusammen",
             "ein Team läuft nacheinander",
             "Start nach dem Sprint-Ergebnis"],
            ["b", "c", "d", "a"],
            ["points: b", "Team: c", "Sprint: d", "sixteen: a"],
            instr="Match them up")
e.head("C　KOMPARATIV", 25)
e.bridge("Fill in the comparative (the basic form is in brackets).")
e.ex("B1", "Cloze", "mehr", "31 > 29",
     "Leverkusen hat ___ (viel) Punkte als Bayern.", instr="Fill in", size=22, gap=8)
e.ex("B1", "Cloze", "später", "8.1. > 5.1.",
     "Der Bundesliga-Neustart ist ___ (spät) als das Frauen-Finale.", instr="Fill in", size=22, gap=8)
e.ex("B1", "Cloze", "früher", "5 Jan before 6 Jan",
     "Die Frauen springen in Bischofshofen ___ (früh) als die Männer.", instr="Fill in", size=22, gap=8)
e.ex("B1", "Cloze", "weniger", "29 < 31",
     "Bayern hat ___ (wenig) Punkte als Leverkusen.", instr="Fill in", size=22, gap=8)
e.head("D　DER KALENDER", 25)
e.bridge("Read the calendar above and choose the right answer.")
e.ex("B1", "Multiple choice", "A", "6 January, 16:30",
     "Das Dreikönigsspringen ist am... A. 6.1., 16.30 Uhr · B. 5.1., 14.15 Uhr · C. 10.1.", size=22, gap=8)
e.ex("B1", "Multiple choice", "B", "8 January, 20:30",
     "Dortmund gegen Mainz ist am... A. 9.1. · B. 8.1., 20.30 Uhr · C. 6.1.", size=22, gap=8)
e.ex("B1", "Multiple choice", "C", "Oberstdorf",
     "Die Tour de Ski ist am 5. und 6. Januar in... A. Ruhpolding · B. Bischofshofen · C. Oberstdorf", size=22, gap=8)
e.ex("B1", "Multiple choice", "A", "4:2 against Ratajski",
     "Schindler schlug Ratajski... A. 4:2 · B. 2:4 · C. 3:0", size=22, gap=8)
e.ex("B1", "Multiple choice", "C", "two points",
     "Zwischen Platz eins und vier liegen... A. vier Punkte · B. zehn Punkte · C. zwei Punkte", size=22, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
