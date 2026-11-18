# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JUGEND　Gioventù", "Die Lucerna", "LEVEL B1　Adventskalender, Nikolaus & Schule　Calendario dell'Avvento, san Nicola e scuola")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P5-main")
f.title("Adventskalender fertig — der Nikolaus kommt bald", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: B1")
f.para("Am Dienstag, dem 1. Dezember, öffnet sich das erste Türchen des Adventskalenders. Viele Kinder haben ihren Kalender schon fertig — selbst gebastelt oder gekauft. Hinter jedem Türchen wartet eine kleine Überraschung. Das kann Schokolade, ein Bild oder ein Spruch sein.")
f.para("So alt ist die Idee: Schon im Jahr 1903 gab es einen Adventskalender mit dem Titel „Im Lande des Christkinds“. Die Kinder konnten die Bilder ausschneiden und auf den Kalender kleben. Das Bild auf dieser Seite zeigt ihn — über 120 Jahre alt, und die Idee lebt noch heute.")
f.para("Und der Nikolaus? Am 6. Dezember ist Nikolaustag. Am Abend vorher stellen die Kinder ihre Stiefel vor die Tür. Am Morgen finden sie Schokolade, Nüsse und kleine Geschenke darin. Der Nikolaus kommt in der Nacht vom 5. auf den 6. Dezember — leise, ohne Lärm.")
f.para("Und der Wunschzettel? Im November schreiben viele Kinder ihren Wunschzettel für Weihnachten. Was steht darauf? Ein Buch, ein Spiel, ein Fahrrad — oder ein Besuch auf dem Weihnachtsmarkt. Der Wunschzettel kommt ans Fenster oder geht per Post an das Christkind oder den Weihnachtsmann.")
f.para("Was macht man nach der Schule im dunklen November? Lesen, was man im Herbst begonnen hat, oder Plätzchen backen: Viele Familien backen in der Adventszeit Plätzchen — mit Mehl, Butter und Zimt. In vielen Familien brennt im Advent eine Kerze auf dem Tisch, und auf dem Kalender leuchtet ein Stern.")
f.para("Auch der Fußball gehört zur Woche: Am Dienstag und Mittwoch spielen die deutschen Klubs in der Champions League, am Donnerstag in der Europa League und der Conference League. Am Freitag stimmt der Bundestag über den Haushalt ab — und in Nürnberg öffnet der Christkindlesmarkt. Mehr dazu auf Seite 3 und Seite 4.")
f.gloss("der Nikolaus = san Nicola · der Stiefel = stivale · das Plätzchen = biscottino · backen = preparare dolci · der Wunschzettel = lista dei desideri.")
f.end_report()

# col 3: facts + vocab + Und Sie (hand-rolled; CORRECTED height formula — see W45 KIT §geometry)
ix = COLX[3]
facts = ["Ein Adventskalender hat 24 Türchen — bis Weihnachten.",
         "Das erste Türchen öffnet sich am 1. Dezember.",
         "Der Nikolaus kommt in der Nacht vom 5. auf den 6. Dezember."]
sy3 = 200
sh = 45 + 33 * len(facts) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "ADVENTSKALENDER", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 facts ends", sy3 + sh)
words = ["der Nikolaus — san Nicola", "der Stiefel — stivale", "das Plätzchen — biscottino",
         "die Schokolade — cioccolato", "die Kerze — candela", "der Stern — stella"]
sy3 = sy3 + sh + 26
sh = 45 + 33 * len(words) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in words)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "ADVENTSWÖRTER　Avvento", 24, "sans", True, OLIVE)
yy3 += 52
for t in words:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 vocab ends", sy3 + sh)
ey3 = sy3 + sh + 26
etvous = "Und Sie? Was steht auf Ihrem Wunschzettel? Backen Sie Plätzchen? Schreiben Sie zwei Sätze auf Deutsch!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44)) + 29 * (len(wrap("Che cosa c'è sulla tua lista dei desideri? Prepari biscottini? Scrivi due frasi in tedesco!", "sans", False, 20, CW - 44)) - 1)
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Che cosa c'è sulla tua lista dei desideri? Prepari biscottini? Scrivi due frasi in tedesco!", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 undsie ends", ey3 + eh)

# ---- Advent calendar image (col 3, below the boxes) ----
iy5 = ey3 + eh + 26
image(p, "christkind.jpg", ix, iy5, CW, 313)
cy5 = caption(p, ix, iy5 + 313, CW,
              "Adventskalender aus dem Jahr 1903: „Im Lande des Christkinds“.",
              "Bild: Richard Ernst Kepler, 1903 — public domain")
print("P5 col3 image ends", cy5)

# ---- Wochenplan wide box (cols 0-2) ----
sx, swd = span_x(0, 3)
p.rect(sx, 1120, swd, 300, fill=BOX)
p.text(sx + 24, 1162, "DER WOCHENPLAN DER REDAKTION　La settimana della redazione", 24, "sans", True, OLIVE)
planrows = [
    ("Mo 23.11.", "Ruhiger Montag: Adventskranz fertig machen, erste Kerze bereit legen."),
    ("Di 24.11.", "Champions League: Arsenal – Dortmund, Leipzig – Lens (21 Uhr)."),
    ("Mi 25.11.", "Striezelmarkt in Dresden öffnet. Champions League: Inter – Stuttgart, Lille – Bayern."),
    ("Do 26.11.", "Europapokale: Dinamo Zagreb – Leverkusen (18.45 Uhr), Hoffenheim – Sturm Graz, Freiburg – Twente."),
    ("Fr 27.11.", "Haushalt im Bundestag. Christkindlesmarkt in Nürnberg öffnet um 17.30 Uhr."),
]
pyy = 1184
for t, txt in planrows:
    p.text(sx + 24, pyy + 24, t, 21, "sans", True, OLIVE)
    p.text(sx + 190, pyy + 24, txt, 21.5, "serif", False, INK)
    pyy += 45

# ---- P5 exercises ----
ey = 1756
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　Esercizi di p. 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a p. 8　I livelli si mescolano: cerca per numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P5-ex")
e.head("A　LESEVERSTEHEN", 25)
e.bridge("Leggi p. 5 e scegli la risposta giusta.")
e.ex("B1", "scelta multipla", "A", "Prima finestrella: 1º dicembre",
     "Wann öffnet sich das erste Türchen? A. am 1. Dezember · B. am 29. November · C. am 6. Dezember", size=22, gap=6)
e.ex("B1", "scelta multipla", "B", "«Im Lande des Christkinds» (1903)",
     "Wie heißt der Kalender aus dem Jahr 1903? A. „Im Lande des Weihnachtsmanns“ · B. „Im Lande des Christkinds“ · C. „Im Lande der Engel“", size=22, gap=6)
e.ex("B1", "scelta multipla", "B", "San Nicola viene nella notte tra il 5 e il 6 dicembre",
     "Wann kommt der Nikolaus? A. am 25. Dezember · B. in der Nacht zum 6. Dezember · C. am 1. Dezember", size=22, gap=6)
e.ex("B1", "scelta multipla", "B", "Negli stivali ci sono cioccolato, noci e piccoli regali",
     "Was finden die Kinder am Morgen im Stiefel? A. nur einen Brief · B. Schokolade und Geschenke · C. einen Adventskalender", size=22, gap=6)
e.ex("A2", "scelta multipla", "B", "Ogni famiglia prepara biscottini durante l'Avvento",
     "Was backen viele Familien in der Adventszeit? A. Brot · B. Plätzchen · C. Kuchen zum Geburtstag", size=22, gap=6)
e.head("B　WÖRTER AUS DEM TEXT", 25)
e.bridge("Completa con le parole del riquadro.")
e.para("Nikolaus · Stiefel · Plätzchen · Schokolade · Kerze · Stern", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "completamento", "Nikolaus", "san Nicola",
     "Am 6. Dezember ist ___tag.", instr="Completa", size=22, gap=6)
e.ex("B1", "completamento", "Stiefel", "stivale",
     "Die Kinder stellen ihre ___ vor die Tür.", instr="Completa", size=22, gap=6)
e.ex("B1", "completamento", "Plätzchen", "biscottini",
     "Viele Familien backen in der Adventszeit ___.", instr="Completa", size=22, gap=6)
e.ex("B1", "completamento", "Schokolade", "cioccolato",
     "Hinter einem Türchen wartet oft ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "completamento", "Kerze", "candela",
     "Im Advent brennt eine ___ auf dem Tisch.", instr="Completa", size=22, gap=6)
e.ex("A2", "completamento", "Stern", "stella",
     "Auf dem Adventskalender leuchtet ein ___.", instr="Completa", size=22, gap=6)
e.head("C　SÄTZE MIT «WEIL»", 25)
e.bridge("Unisci due frasi con weil.")
e.ex("B1", "trasformazione", "Die Kinder freuen sich, weil der Nikolaus kommt.", "weil: verbo alla fine",
     "Die Kinder freuen sich. Der Nikolaus kommt. (weil) → ___", instr="Riscrivi", size=22, gap=6)
e.ex("B1", "trasformazione", "Sie bleibt zu Hause, weil sie Plätzchen backt.", "backt in fondo",
     "Sie bleibt zu Hause. Sie backt Plätzchen. (weil) → ___", instr="Riscrivi", size=22, gap=6)
e.ex("B1", "trasformazione", "Sie geht auf den Markt, weil sie einen Glühwein trinken will.", "will alla fine",
     "Sie geht auf den Markt. Sie will einen Glühwein trinken. (weil) → ___", instr="Riscrivi", size=22, gap=6)
e.ex("B1", "trasformazione", "Nürnberg feiert, weil der Christkindlesmarkt öffnet.", "öffnet in fondo",
     "Nürnberg feiert. Der Christkindlesmarkt öffnet. (weil) → ___", instr="Riscrivi", size=22, gap=6)
e.head("D　RICHTIG ODER FALSCH?", 25)
e.bridge("Vero o falso?")
e.ex("A2", "vero o falso", "Richtig", "Prima finestrella: 1º dicembre",
     "Das erste Türchen öffnet sich am 1. Dezember. Richtig oder falsch?", instr="Vero o falso?", size=22, gap=6)
e.ex("B1", "vero o falso", "Falsch", "San Nicola viene il 6 dicembre",
     "Der Nikolaus kommt am 25. Dezember. Richtig oder falsch?", instr="Vero o falso?", size=22, gap=6)
e.ex("A2", "vero o falso", "Richtig", "I bambini scrivono la loro lista al Gesù Bambino o a Babbo Natale",
     "Der Wunschzettel geht an das Christkind oder den Weihnachtsmann. Richtig oder falsch?", instr="Vero o falso?", size=22, gap=6)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jugend.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · DEEP READ (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERTIEFUNG　Approfondimento", "Die Lucerna", "LEVEL B2　Haushalt 2027 & Stromsteuer　Bilancio 2027 e tassa sull'elettricità")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P6-main")
f.title("Der Haushalt 2027: 560,9 Milliarden — und die Stromsteuer?", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: B2")
f.para("Am Freitag, dem 27. November, stimmt der Bundestag über den Bundeshaushalt 2027 ab. Der Haushaltsausschuss hat den Etat schon am 13. November vorbereitet — nach einer Sitzung von mehr als 15 Stunden. Geplant sind Ausgaben von rund 560,9 Milliarden Euro — so viel wie noch nie in einem Jahr.")
f.para("Zweites Thema: die Stromsteuer. Kanzler Friedrich Merz will sie für alle senken — auf das europäische Mindestmaß von 0,1 Cent pro Kilowattstunde. Heute zahlen Haushalte 2,05 Cent. Doch die Senkung kostet rund 5,4 Milliarden Euro im Jahr — und dieses Geld ist im Haushalt nicht eingeplant.")
f.para("Wer profitiert heute schon? Das produzierende Gewerbe und die Land- und Forstwirtschaft zahlen schon eine niedrigere Stromsteuer. Die privaten Haushalte warten noch: Am Dienstag, dem 17. November, berät der Koalitionsausschuss von Union und SPD über die Finanzierung. Gelingt ein Kompromiss, kann er noch in der Haushaltswoche eingebracht werden.")
f.para("Was heißt das für eine Familie? Ein Drei-Personen-Haushalt mit 4.000 Kilowattstunden im Jahr würde etwa 7,75 Euro im Monat sparen — so rechnet das Vergleichsportal Verivox. Nicht viel, sagen die einen. Ein wichtiges Signal, sagen die anderen.")
f.para("Zwei Themen, ein Muster: Der Haushalt und die Stromsteuer betreffen fast jeden. Am Freitag wird abgestimmt — und am Sonntag ist der erste Advent. Die Politik rechnet, die Märkte leuchten: Der November kann beides.")
f.para("Und die Woche? Am Dienstag, dem 17. November, berät der Koalitionsausschuss, am Dienstag, dem 24. November, am Mittwoch und am Donnerstag spielen die deutschen Klubs in Europa, am Freitag stimmt der Bundestag ab. Am Sonntag beginnt die Adventszeit — mit Kerzen, Liedern und dem ersten Türchen.")
f.gloss("der Bundeshaushalt = bilancio federale · der Haushaltsausschuss = commissione bilancio · die Stromsteuer = tassa sull'elettricità · das Mindestmaß = aliquota minima · die Kilowattstunde = chilowattora.")
f.end_report()

# col 3: numbers box + debate box (measured)
ix = COLX[3]
tl = [("560,9", "Milliarden Euro: Ausgaben im Haushalt 2027 — so viel wie noch nie."),
      ("2,05", "Cent pro Kilowattstunde: Stromsteuer für Haushalte heute."),
      ("0,1", "Cent: das europäische Mindestmaß, auf das die Stromsteuer sinken soll."),
      ("5,4", "Milliarden Euro im Jahr würde die Senkung für alle kosten."),
      ("7,75", "Euro im Monat würde ein Drei-Personen-Haushalt sparen (Verivox)."),
      ("27.11.", "Schlussabstimmung über den Haushalt 2027 im Bundestag.")]
tlh = 45 + 30.5 * len(tl) + 29.11 * sum(len(wrap(t, "serif", False, 20.5, CW - 152)) for yr, t in tl)
p.rect(ix, 200, CW, tlh, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DIE ZAHLEN　In cifre", 24, "sans", True, OLIVE)
yy3 += 52
for yr, t in tl:
    p.text(ix + 22, yy3 + 21, yr, 21, "sans", True, OLIVE)
    yy3 = p.para(ix + 130, yy3 + 20.5, t, 20.5, "serif", False, INK, CW - 152, 1.42) + 10
print("P6 col3 numbers ends", 200 + tlh)
deb = "Haushalt: Rekordeausgaben — darüber streiten Union, SPD und Opposition. Stromsteuer: Alle sind für die Senkung — nur die Finanzierung fehlt. Beides betrifft fast jeden Haushalt."
hy3 = 200 + tlh + 26
hh = 140 + 29.82 * len(wrap(deb, "serif", False, 21, CW - 44)) + 27.69 * (len(wrap("Bilancio: spesa record — l'Unione, la SPD e l'opposizione ne discutono. Tassa sull'elettricità: tutti vogliono abbassarla, mancano solo i soldi. Entrambe le cose riguardano quasi ogni famiglia.", "sans", False, 19.5, CW - 44)) - 1)
p.rect(ix, hy3, CW, hh, fill="#f0eee5")
yy3 = hy3 + 16
p.text(ix + 22, yy3 + 26, "DIE DEBATTE IN EINEM SATZ", 22.5, "sans", True, OLIVE)
yy3 += 50
yy3 = p.para(ix + 22, yy3 + 21, deb, 21, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Bilancio: spesa record — l'Unione, la SPD e l'opposizione ne discutono. Tassa sull'elettricità: tutti vogliono abbassarla, mancano solo i soldi. Entrambe le cose riguardano quasi ogni famiglia.", 19.5, "sans", False, GREY, CW - 44, 1.42)
print("P6 col3 ends", hy3 + hh)

# ---- Der Haushalt in der Woche wide box (cols 0-2) ----
sx, swd = span_x(0, 3)
p.rect(sx, 1120, swd, 252, fill="#f0eee5")
p.text(sx + 24, 1162, "DER HAUSHALT IN DER WOCHE　Il bilancio questa settimana", 24, "sans", True, OLIVE)
p.text(sx + 24, 1210, "HAUSHALTSWOCHE — 24. BIS 27. NOVEMBER", 21, "sans", True, OLIVE)
p.text(sx + 24 + (swd - 48) // 2, 1210, "ADVENT — 29. NOVEMBER", 21, "sans", True, OLIVE)
pro = ["Montag bis Donnerstag: Schlussberatung zum Haushalt 2027.",
       "Freitag: Schlussabstimmung über den Haushalt 2027."]
contra = ["Erster Advent: die erste Kerze brennt.",
          "Die Märkte sind überall geöffnet; die Adventszeit beginnt."]
pyy = 1232
for t in pro:
    pyy2 = p.para(sx + 24, pyy + 20, "· " + t, 20.5, "serif", False, INK, (swd - 72) // 2, 1.4)
    pyy = max(pyy, pyy2) + 8
pyy = 1232
for t in contra:
    pyy2 = p.para(sx + 24 + (swd - 48) // 2, pyy + 20, "· " + t, 20.5, "serif", False, INK, (swd - 72) // 2, 1.4)
    pyy = max(pyy, pyy2) + 8

# ---- practice chart (full width) ----
cy = 1420
p.hline(MX, RIGHT, cy - 12, OLIVE, 2)
p.text(MX, cy + 28, "WIE VIEL SPAREN HAUSHALTE IM MONAT?　Quanto risparmiano le famiglie al mese?", 26, "sans", True, OLIVE)
bars = [("Ein-Personen-Haushalt", 4, "4 €"),
        ("Zwei Personen", 6, "6 €"),
        ("Drei Personen", 8, "8 €")]
byy = cy + 58
for lab, v, zh in bars:
    p.text(MX, byy + 26, lab, 22, "serif", True, INK)
    p.text(MX + 360, byy + 26, zh, 20, "sans", False, GREY)
    p.rect(MX + 470, byy + 4, v * 60, 30, fill=OLIVE)
    p.text(MX + 470 + v * 60 + 16, byy + 26, f"{v} €", 22, "sans", True, OLIVE)
    byy += 52
p.text(MX, byy + 22, "ÜBUNGSDATEN　Dati di esercitazione — Gerundete Beispielwerte der Redaktion zum Lesen von Diagrammen, keine echten Daten von Verivox. (Dati di esempio, non un vero sondaggio.)", 19.5, "sans", False, GREY)

# ---- P6 exercises ----
ey = 1752
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　Esercizi di p. 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a p. 8　I livelli si mescolano: cerca per numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P6-ex")
e.head("A　DAS DIAGRAMM LESEN", 25, gap=6)
e.bridge("Guarda il grafico qui sopra e scegli la risposta giusta.", gap=6)
e.ex("B1", "scelta multipla", "A", "Una persona sola risparmia 4 euro",
     "Wie viel spart ein Ein-Personen-Haushalt (Übungsdaten)? A. 4 € · B. 6 € · C. 8 €", size=22, gap=6)
e.ex("B1", "scelta multipla", "C", "Una famiglia di tre persone risparmia 8 euro",
     "Wie viel spart ein Drei-Personen-Haushalt (Übungsdaten)? A. 4 € · B. 6 € · C. 8 €", size=22, gap=6)
e.ex("B1", "scelta multipla", "B", "4+8=12",
     "Ein- und Drei-Personen-Haushalt zusammen sparen... A. 10 € · B. 12 € · C. 14 €", size=22, gap=6)
e.ex("B2", "scelta multipla", "A", "Una persona sola risparmia meno di tutti",
     "Welcher Haushalt spart am wenigsten? A. Ein-Personen-Haushalt · B. Zwei Personen · C. Drei Personen", size=22, gap=6)
e.ex("B1", "scelta multipla", "B", "Una famiglia di due persone risparmia 6 euro",
     "Wie viel spart ein Zwei-Personen-Haushalt? A. 4 € · B. 6 € · C. 8 €", size=22, gap=6)
e.ex("B2", "scelta multipla", "B", "4+6+8=18",
     "Die drei Werte zusammen ergeben... A. 16 € · B. 18 € · C. 20 €", size=22, gap=6)
e.head("B　LESEVERSTEHEN (B2)", 25, gap=6)
e.bridge("Leggi p. 6 e scegli la risposta giusta.", gap=6)
e.ex("B2", "scelta multipla", "A", "Bilancio 2027: 560,9 miliardi di euro",
     "Wie hoch sind die Ausgaben im Haushalt 2027? A. 560,9 Milliarden Euro · B. 5,4 Milliarden Euro · C. 7,75 Milliarden Euro", size=22, gap=6)
e.ex("B2", "scelta multipla", "B", "Tassa elettrica: 2,05 centesimi",
     "Wie hoch ist die Stromsteuer für Haushalte heute? A. 0,1 Cent · B. 2,05 Cent · C. 5,4 Cent", size=22, gap=6)
e.ex("B2", "scelta multipla", "B", "Il comitato di coalizione si riunisce il 17 novembre",
     "Wer berät am 17. November über die Finanzierung? A. der Haushaltsausschuss · B. der Koalitionsausschuss · C. der Bundestag", size=22, gap=6)
e.ex("B1", "scelta multipla", "C", "Voto finale sul bilancio: 27 novembre",
     "Wann ist die Schlussabstimmung über den Haushalt? A. am 17. November · B. am 25. November · C. am 27. November", size=22, gap=6)
e.head("C　GRAMMATIK", 25, gap=6)
e.bridge("Completa con la forma tra parentesi.", gap=6)
e.ex("B2", "completamento", "wird", "passivo: wird + Part. II",
     "Der Bundeshaushalt ___ (werden) am 27. November verabschiedet.", instr="Completa", size=22, gap=6)
e.ex("B2", "completamento", "ob", "ob: interrogativa indiretta",
     "Niemand weiß, ___ die Senkung kommt.", instr="Completa", size=22, gap=6)
e.ex("B1", "completamento", "sucht", "suchen → sucht",
     "Die Koalition ___ (suchen) noch eine Finanzierung.", instr="Completa", size=22, gap=6)
e.ex("B2", "completamento", "beginnt", "beginnen → beginnt",
     "Mit dem ersten Advent ___ (beginnen) die Adventszeit.", instr="Completa", size=22, gap=6)
e.head("D　WÖRTER DER DEBATTE", 25, gap=6)
e.bridge("Completa con le parole del riquadro.", gap=6)
e.para("Haushalt · Stromsteuer · Mindestmaß · Kilowattstunde", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "completamento", "Haushalt", "bilancio federale",
     "Der Bundestag stimmt über den ___ 2027 ab.", instr="Completa", size=22, gap=6)
e.ex("B2", "completamento", "Stromsteuer", "tassa sull'elettricità",
     "Die ___ für Haushalte beträgt 2,05 Cent.", instr="Completa", size=22, gap=6)
e.ex("B2", "completamento", "Mindestmaß", "aliquota minima",
     "Das europäische ___ liegt bei 0,1 Cent.", instr="Completa", size=22, gap=6)
e.ex("B1", "completamento", "Kilowattstunden", "chilowattora",
     "Ein Drei-Personen-Haushalt verbraucht 4.000 ___ im Jahr.", instr="Completa", size=22, gap=6)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-vertiefung.svg")
print("P6 saved, exercises so far:", len(REG))
