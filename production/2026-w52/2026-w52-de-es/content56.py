# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JUGEND", "Die Lucerna", "LEVEL B1　Ragebait, Charts & Darts")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P5-main")
f.title("„Ragebait“ ist das Jugendwort des Jahres", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: B1")
f.para("Das Jugendwort 2026 heißt „Ragebait“. Etwa eine Million junge Menschen zwischen 11 und 20 Jahren haben abgestimmt: „Ragebait“ bekam 36,5 Prozent, „Peak“ 33,8 Prozent und „Crashout“ 29,7 Prozent. Bekannt gegeben wurde das Ergebnis am 10. Oktober auf der Frankfurter Buchmesse.")
f.para("Was heißt „Ragebait“? Das englische Wort bedeutet: ein Köder für Wut. Jemand schreibt etwas Provokantes im Internet — nur damit andere sich ärgern und antworten. Wer antwortet, füttert den Algorithmus. Die Botschaft der Jugend: Nicht jeden Köder schlucken!")
f.para("Und die Musik? Weihnachten regiert die Charts: In den deutschen Top 100 sind schon 54 Weihnachtssongs. Platz eins: „Last Christmas“ von Wham!, Platz zwei: Mariah Carey mit „All I Want for Christmas Is You“. Auf YouTube stiegen die Aufrufe von „Last Christmas“ um 71 Prozent. Die Chart-Spitze an Weihnachten: „Last Christmas“ blieb Nummer eins.")
f.para("Im Kino kämpften ab dem 16. und 17. Dezember „Avengers: Doomsday“ und „Dune: Part Three“ um die Zuschauer — „Dunesday“, sagen die Fans. Am 23. Dezember kommt „Jumanji: Open World“ dazu. Wer an Weihnachten gewinnt, zeigen die Zahlen nach dem Fest.")
f.para("Und Darts? Die WM in London ist ein Jugend-Fest: Kostüme, Gesänge, neun Deutsche. Martin Schindler, an Nummer 12 gesetzt, spielte in der zweiten Runde am 21. Dezember. Nach der Weihnachtspause geht es am 27. Dezember weiter — das Finale ist am 3. Januar.")
f.para("Was bleibt von 2026? Ein Wort für Wut im Netz, Weihnachtssongs überall — und ein Stadion voller Menschen, die zusammen singen. Vielleicht ist das die beste Antwort auf jeden Köder: zusammen singen statt sich allein zu ärgern.")
f.para("Im Januar ist der Zauber vorbei — dann regieren wieder die neuen Hits.")
f.gloss("der Köder: comida con la que se pescan peces — aquí: un truco · Provokantes: algo que debe enfadar a otros · der Algorithmus: el programa que elige los contenidos · die Aufrufe: cuántas veces se ve un vídeo.")
f.end_report()

ix = COLX[3]
facts = ["„Ragebait“: 36,5 Prozent — Jugendwort 2026.",
         "54 Weihnachtssongs in den Top 100.",
         "Darts-WM: neun Deutsche — so viele wie nie."]
sy3 = 200
sh = 45 + 33 * len(facts) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "RAGEBAIT & CHARTS", 23, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 facts ends", sy3 + sh)
words = ["das Ragebait — un cebo para la ira",
         "der Peak — el punto culminante, lo mejor",
         "der Crashout — el estallido total",
         "die Charts — la lista de éxitos de las canciones",
         "der Pfeil — el dardo que se lanza",
         "das Kostüm — ropa para disfrazarse"]
sy3 = sy3 + sh + 26
sh = 45 + 33 * len(words) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in words)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "JUGENDWÖRTER", 24, "sans", True, OLIVE)
yy3 += 52
for t in words:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 vocab ends", sy3 + sh)
ey3 = sy3 + sh + 26
etvous = "¿Y usted? ¿Cuál es su palabra juvenil? ¿Y qué canción navideña suena en su casa? ¡Escriba dos frases en alemán!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P5 col3 undsie ends", ey3 + eh)

sx, swd = span_x(0, 3)
p.rect(sx, 1120, swd, 390, fill=BOX)
p.text(sx + 24, 1162, "DIE WAHL ZUM JUGENDWORT 2026", 24, "sans", True, OLIVE)
bars = [("Ragebait", 36.5, "36,5 %"),
        ("Peak", 33.8, "33,8 %"),
        ("Crashout", 29.7, "29,7 %")]
byy = 1184
for lab, v, zh in bars:
    p.text(sx + 24, byy + 26, lab, 22, "serif", True, INK)
    p.text(sx + 190, byy + 26, zh, 20, "sans", False, GREY)
    p.rect(sx + 330, byy + 4, v * 12, 30, fill=OLIVE)
    p.text(sx + 330 + v * 12 + 16, byy + 26, f"{zh}", 22, "sans", True, OLIVE)
    byy += 46
p.text(sx + 24, byy + 22, "ANTEILE DER STIMMEN IN PROZENT — ETWA EINE MILLION JUNGE WÄHLERINNEN UND WÄHLER.", 19.5, "sans", False, GREY)
p.para(sx + 24, byy + 56, "Die Balken zeigen die Anteile: 36,5 → 33,8 → 29,7 Prozent. Zusammen sind das 100 Prozent — „Ragebait“ liegt knapp vor „Peak“.", 20.5, "serif", False, INK, swd - 48, 1.42)

ey = 1560
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P5-ex")
e.head("A　LESEVERSTEHEN", 25, gap=6)
e.bridge("Lee el artículo de la página 5 y elige la respuesta correcta.", gap=6)
e.ex("B1", "Opción múltiple", "A", "Ragebait",
     "Das Jugendwort 2026 heißt... A. Ragebait · B. Peak · C. Crashout", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "36,5 Prozent",
     "„Ragebait“ bekam... A. 29,7 Prozent · B. 36,5 Prozent · C. 54 Prozent", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "Last Christmas",
     "Platz eins der Charts: A. Mariah Carey · B. „Last Christmas“ · C. „Jumanji“", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "54",
     "Weihnachtssongs in den Top 100: A. 24 · B. 54 · C. 100", size=22, gap=6)
e.ex("A2", "Opción múltiple", "B", "23. Dezember",
     "„Jumanji: Open World“ startet am... A. 16. Dezember · B. 23. Dezember · C. 3. Januar", size=22, gap=6)
e.head("B　WÖRTER AUS DEM TEXT", 25, gap=6)
e.bridge("Completa con las palabras del recuadro.", gap=6)
e.para("Ragebait · Peak · Crashout · Charts · Pfeil · Kostüm", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Texto con huecos", "Ragebait", "Köder für Wut",
     "Ein ___ soll andere im Netz ärgern.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "Peak", "Höhepunkt",
     "„___“ heißt: der Höhepunkt, das Beste.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "Crashout", "Ausraster",
     "Ein ___ ist ein totaler Ausraster.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "Charts", "Hitliste",
     "„Last Christmas“ steht oben in den ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto con huecos", "Pfeil", "der Wurfpfeil",
     "Bei Darts wirft man einen ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto con huecos", "Kostüm", "Verkleidung",
     "Die Darts-Fans tragen oft ein ___.", instr="Completa", size=22, gap=6)
e.head("C　SÄTZE MIT «NICHT»", 25, gap=6)
e.bridge("Reescribe las frases con „nicht“.", gap=6)
e.ex("B1", "Construcción de oraciones", "Schlucke nicht jeden Köder.", "nicht + Akkusativ",
     "Schlucke jeden Köder. → ___", instr="Reescribe", size=22, gap=6)
e.ex("B1", "Construcción de oraciones", "Antworte nicht auf jeden Kommentar.", "nicht auf",
     "Antworte auf jeden Kommentar. → ___", instr="Reescribe", size=22, gap=6)
e.ex("B1", "Construcción de oraciones", "Ärgere dich nicht allein.", "sich ärgern",
     "Ärgere dich allein. → ___", instr="Reescribe", size=22, gap=6)
e.ex("B1", "Construcción de oraciones", "Singe nicht allein, singe zusammen.", "nicht allein",
     "Singe allein, singe zusammen. → ___", instr="Reescribe", size=22, gap=6)
e.head("D　RICHTIG ODER FALSCH?", 25, gap=6)
e.bridge("Decide: ¿verdadero o falso?", gap=6)
e.ex("A2", "Verdadero o falso", "Richtig", "eine Million",
     "Etwa eine Million junge Menschen haben abgestimmt.", instr="Decide", size=22, gap=6)
e.ex("B1", "Verdadero o falso", "Falsch", "3. Januar",
     "Das Darts-Finale ist am 27. Dezember.", instr="Decide", size=22, gap=6)
e.ex("A2", "Verdadero o falso", "Richtig", "71 Prozent",
     "Die Aufrufe von „Last Christmas“ stiegen um 71 Prozent.", instr="Decide", size=22, gap=6)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jugend.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · DEEP READ (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERTIEFUNG", "Die Lucerna", "LEVEL B2　Anpassungskrise, Haushalt & Sachsen-Anhalt")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P6-main")
f.title("„Anpassungskrise“ — das Wort des Jahres 2026", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: B2")
f.para("Am Freitag, dem 11. Dezember, gab die Gesellschaft für deutsche Sprache in Wiesbaden das Wort des Jahres 2026 bekannt: „Anpassungskrise“. Auf Platz zwei folgt „digitale Gewalt“, auf Platz drei „Brandmauer“. Das Wort beschreibt ein Land, das sich an viele Veränderungen zugleich anpassen muss — und dabei in eine Krise gerät — die Anpassung ist schwer.")
f.para("Auch die Politik entschied in diesen Tagen: Der Bundestag beschloss am 27. November den Haushalt 2027 mit Ausgaben von etwa 556 Milliarden Euro — 316 Stimmen dafür, 260 dagegen. Am Freitag, dem 18. Dezember, billigte der Bundesrat Haushalt und Pflegereform — ohne Vermittlungsausschuss. Beides gilt ab 1. Januar 2027.")
f.para("In Sachsen-Anhalt ist die Entscheidung gefallen: Ulrich Siegmund wurde am Dienstag, dem 8. Dezember, im zweiten Wahlgang mit 44 von 83 Stimmen zum Ministerpräsidenten gewählt. Nötig waren 42. Seine Fraktion hat nur 39 Sitze — mindestens fünf Stimmen kamen also aus anderen Fraktionen. Die Wahl war geheim.")
f.para("Und das neue Jahr? Ab 1. Januar 2027 steigt der Mindestlohn von 13,90 auf 14,60 Euro je Stunde. Die Grenze für Minijobs steigt von 603 auf 633 Euro. Das Deutschlandticket wird teurer: von 63 auf 66,80 Euro im Monat.")
f.para("Auch die Pflege ändert sich ab Januar: Der Entlastungsbetrag von 131 Euro bleibt — künftig bis zu 393 Euro je Quartal. Familien müssen Restbeträge des Jahresbetrags von bis zu 3.539 Euro bis zum 31. Dezember abrufen, sonst verfallen sie.")
f.para("Offene Frage zum Jahresende: Passt sich das Land an — oder bleibt es in der Krise? Das Wort des Jahres stellt die Frage. Die Antwort gibt nicht die Sprache, sondern das nächste Jahr.")
f.para("Und das Weihnachtsgeschäft? Erwartet werden 129,2 Milliarden Euro Umsatz — aber 59 Prozent der Händler sind unzufrieden.")
f.gloss("die Anpassung: acostumbrarse a algo nuevo · der Haushalt: el plan de ingresos y gastos del Estado · geheim: nadie debe saberlo · verfallen: perderse si no se usa.")
f.end_report()

ix = COLX[3]
tl = [("44 von 83", "Stimmen für Siegmund in Sachsen-Anhalt — 42 waren nötig."),
      ("556 Mrd.", "Euro Ausgaben im Haushalt 2027 des Bundes."),
      ("14,60 €", "Mindestlohn ab 1. Januar 2027 — vorher 13,90 Euro."),
      ("66,80 €", "Deutschlandticket ab Januar — vorher 63 Euro."),
      ("31.12.", "Stichtag: Pflege-Restbeträge abrufen, sonst verfallen sie.")]
NW = max(text_w(yr, "sans", True, 21) for yr, _t in tl)
tlh = 45 + 30.5 * len(tl) + 29.11 * sum(len(wrap(t, "serif", False, 20.5, CW - NW - 34)) for yr, t in tl)
p.rect(ix, 200, CW, tlh, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DIE ZAHLEN", 24, "sans", True, OLIVE)
yy3 += 52
for yr, t in tl:
    p.text(ix + 22, yy3 + 21, yr, 21, "sans", True, OLIVE)
    yy3 = p.para(ix + 22 + NW + 12, yy3 + 20.5, t, 20.5, "serif", False, INK, CW - NW - 34, 1.42) + 10
print("P6 col3 numbers ends", 200 + tlh)
deb = "Anpassungskrise: ein Wort für viele Veränderungen zugleich. Sachsen-Anhalt: 44 Stimmen, aber nur 39 eigene Sitze. Neues Jahr: mehr Mindestlohn, teureres Ticket — Anpassung hat ihren Preis."
hy3 = 200 + tlh + 26
hh = 140 + 29.82 * len(wrap(deb, "serif", False, 21, CW - 44))
p.rect(ix, hy3, CW, hh, fill="#f0eee5")
yy3 = hy3 + 16
p.text(ix + 22, yy3 + 26, "DIE DEBATTE IN EINEM SATZ", 22.5, "sans", True, OLIVE)
yy3 += 50
p.para(ix + 22, yy3 + 21, deb, 21, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", hy3 + hh)

sx, swd = span_x(0, 3)
p.rect(sx, 1120, swd, 252, fill="#f0eee5")
p.text(sx + 24, 1162, "DAS NEUE JAHR IM VERGLEICH", 24, "sans", True, OLIVE)
p.text(sx + 24, 1210, "HEUTE — BIS 31. DEZEMBER 2026", 21, "sans", True, OLIVE)
p.text(sx + 24 + (swd - 48) // 2, 1210, "AB 2027 — AB 1. JANUAR", 21, "sans", True, OLIVE)
pro = ["Mindestlohn 13,90 Euro je Stunde.",
       "Deutschlandticket 63 Euro im Monat."]
contra = ["Mindestlohn 14,60 Euro — 70 Cent mehr.",
          "Deutschlandticket 66,80 Euro — 3,80 Euro mehr."]
pyy = 1232
for t in pro:
    pyy2 = p.para(sx + 24, pyy + 20, "· " + t, 20.5, "serif", False, INK, (swd - 72) // 2, 1.4)
    pyy = max(pyy, pyy2) + 8
pyy = 1232
for t in contra:
    pyy2 = p.para(sx + 24 + (swd - 48) // 2, pyy + 20, "· " + t, 20.5, "serif", False, INK, (swd - 72) // 2, 1.4)
    pyy = max(pyy, pyy2) + 8

cy = 1420
p.hline(MX, RIGHT, cy - 12, OLIVE, 2)
p.text(MX, cy + 28, "DER MINDESTLOHN STEIGT", 26, "sans", True, OLIVE)
bars = [("Heute", 13.9, "13,90 €"),
        ("Ab 2027", 14.6, "14,60 €")]
byy = cy + 54
for lab, v, zh in bars:
    p.text(MX, byy + 26, lab, 22, "serif", True, INK)
    p.text(MX + 360, byy + 26, zh, 20, "sans", False, GREY)
    p.rect(MX + 470, byy + 4, v * 40, 30, fill=OLIVE)
    p.text(MX + 470 + v * 40 + 16, byy + 26, f"{zh}", 22, "sans", True, OLIVE)
    byy += 46
p.text(MX, byy + 22, "MINDESTLOHN JE STUNDE IN EURO — HEUTE 13,90 EURO, AB 2027 14,60 EURO.", 19.5, "sans", False, GREY)

ey = 1700
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P6-ex")
e.head("A　DAS DIAGRAMM LESEN", 25, gap=6)
e.bridge("Lee el gráfico de arriba y elige la respuesta correcta.", gap=6)
e.ex("B1", "Opción múltiple", "A", "13,90 Euro",
     "Der Mindestlohn heute: A. 13,90 Euro · B. 14,60 Euro · C. 63 Euro", size=22, gap=6)
e.ex("B1", "Opción múltiple", "C", "14,60 Euro",
     "Der Mindestlohn ab 2027: A. 13,90 Euro · B. 14 Euro · C. 14,60 Euro", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "70 Cent mehr",
     "14,60 − 13,90 = ... A. 7 Cent · B. 70 Cent · C. 1,70 Euro", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "66,80 Euro",
     "Das Deutschlandticket kostet ab 2027... A. 63 Euro · B. 66,80 Euro · C. 60 Euro", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "31. Dezember",
     "Pflege-Restbeträge muss man abrufen bis... A. 1. Januar · B. 31. Dezember · C. 29. Dezember", size=22, gap=6)
e.ex("B2", "Opción múltiple", "A", "3.539 Euro",
     "Der Jahresbetrag für die Pflege: A. 3.539 Euro · B. 393 Euro · C. 131 Euro", size=22, gap=6)
e.head("B　LESEVERSTEHEN (B2)", 25, gap=6)
e.bridge("Lee el artículo de la página 6 y elige la respuesta correcta.", gap=6)
e.ex("B2", "Opción múltiple", "A", "Anpassungskrise",
     "Das Wort des Jahres 2026 heißt... A. Anpassungskrise · B. Ragebait · C. Brandmauer", size=22, gap=6)
e.ex("B2", "Opción múltiple", "B", "44 von 83",
     "Siegmund bekam... A. 39 Stimmen · B. 44 von 83 Stimmen · C. 42 Stimmen", size=22, gap=6)
e.ex("B2", "Opción múltiple", "A", "556 Milliarden",
     "Der Haushalt 2027 hat Ausgaben von... A. 556 Milliarden Euro · B. 316 Milliarden Euro · C. 260 Milliarden Euro", size=22, gap=6)
e.ex("B1", "Opción múltiple", "C", "11. Dezember",
     "Das Wort des Jahres wurde bekannt am... A. 8. Dezember · B. 18. Dezember · C. 11. Dezember", size=22, gap=6)
e.head("C　GRAMMATIK", 25, gap=6)
e.bridge("Completa con la forma correcta (la forma base está entre paréntesis).", gap=6)
e.ex("B2", "Texto con huecos", "wird", "Passiv",
     "Der Haushalt ___ (werden) im Bundesrat beraten.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto con huecos", "ob", "indirekte Frage",
     "Niemand weiß, ___ sich das Land anpasst oder in der Krise bleibt.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "steigt", "steigen → steigt",
     "Der Mindestlohn ___ (steigen) auf 14,60 Euro.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto con huecos", "beginnen", "Plural: die neuen Regeln",
     "Mit dem neuen Jahr ___ (beginnen) die neuen Regeln.", instr="Completa", size=22, gap=6)
e.head("D　WÖRTER DER DEBATTE", 25, gap=6)
e.bridge("Completa con las palabras del recuadro.", gap=6)
e.para("Anpassungskrise · Haushalt · Mindestlohn · Entlastungsbetrag", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Texto con huecos", "Anpassungskrise", "Anpassungskrise",
     "Die ___ ist das Wort des Jahres 2026.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto con huecos", "Haushalt", "Haushalt",
     "Der ___ 2027 hat 556 Milliarden Euro Ausgaben.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto con huecos", "Mindestlohn", "Mindestlohn",
     "Der ___ steigt auf 14,60 Euro je Stunde.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "Entlastungsbetrag", "Entlastungsbetrag",
     "Der ___ bleibt und wird bis zu 393 Euro je Quartal.", instr="Completa", size=22, gap=6)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-vertiefung.svg")
print("P6 saved, exercises so far:", len(REG))
