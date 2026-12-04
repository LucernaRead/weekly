# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JUGEND", "Die Lucerna", "LEVEL B1　Spotify Wrapped, Dschungelcamp & Geschenke")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P5-main")
f.title("Warten auf Wrapped — und Gerüchte aus dem Dschungel", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: B1")
f.para("Spotify Wrapped 2026: Alle warten — aber Spotify hat bis jetzt kein Datum genannt. Alle fünf Ausgaben seit 2021 erschienen an einem Mittwoch zwischen dem 29. November und dem 4. Dezember. Deshalb tippen viele auf Mittwoch, den 2. Dezember — ausdrücklich eine Prognose, keine Bestätigung.")
f.para("Warum teilen alle ihre Top-Songs? Wrapped ist der Jahresrückblick: Welche Songs hast du am meisten gehört? Wer ist dein Top-Künstler? Gezählt wird vom 1. Januar bis etwa Mitte November.")
f.para("Und das Dschungelcamp? RTL kündigt die 20. Staffel von „Ich bin ein Star — Holt mich hier raus!“ für Januar 2027 an — mit erstmals 18 Folgen, der längsten Staffel der Geschichte. Aber: RTL hat bis jetzt keinen einzigen Kandidaten bestätigt.")
f.para("Die Bild-Zeitung nennt Namen — unter anderem Michelle, Serkan Yavuz und Thomas Helmer. Das sind unbestätigte Gerüchte. Auf Deutsch heißt das: „Michelle soll ins Camp ziehen.“ Das Wort „soll“ markiert ein Gerücht — mehr dazu auf Seite 7.")
f.para("Geschenke? Das Suchinteresse an Weihnachtsgeschenken steigt seit September stark. Rund 60 Prozent der deutschen Weihnachtseinkäufer nutzen KI-Tools für die Geschenkesuche. Oft gesucht: PlayStation 5, iPhone 18 Pro, Nintendo Switch 2.")
f.para("Und Darts? Die WM startet am Freitag, dem 11. Dezember, im Alexandra Palace in London — erstmals mit mindestens neun Deutschen dabei. Gespielt wird in der Great Hall, vor über 5.000 Fans pro Session. Dezember-Fest: laut, lustig, mit Pfeilen und Publikum.")
f.gloss("der Jahresrückblick: la mirada a todo el año · voraussichtlich: probablemente, pero no seguro · die Prognose: un pronóstico · das Gerücht: una noticia que nadie ha confirmado · die Session: una sesión (bloque de partidos).")
f.end_report()

# col 3: facts + vocab + Und Sie (hand-rolled; CORRECTED height formula — see W45 KIT §geometry)
ix = COLX[3]
facts = ["Spotify Wrapped kommt voraussichtlich am 2. Dezember — ohne Bestätigung.",
         "Gezählt wird vom 1. Januar bis etwa Mitte November.",
         "Das Camp im Januar 2027 — mit 18 Folgen."]
sy3 = 200
sh = 45 + 33 * len(facts) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "WRAPPED & DSCHUNGELCAMP", 23, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 facts ends", sy3 + sh)
words = ["das Wrapped — el resumen del año",
         "der Top-Künstler — el artista más escuchado",
         "das Gerücht — una noticia sin confirmar",
         "die Prognose — un pronóstico",
         "die Session — una sesión (bloque de partidos)",
         "der Pfeil — un dardo"]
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
etvous = "¿Y usted? ¿Quién es su artista más escuchado de 2026? ¿Qué hay en su lista de los 5 primeros? ¡Escriba dos frases en alemán!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P5 col3 undsie ends", ey3 + eh)

# ---- Advent calendar image (col 3, below the boxes) ----
iy5 = ey3 + eh + 26
image(p, "christkind.jpg", ix, iy5, CW, 240)  # 270 -> 240: the exercises must fit below the caption
cy5 = caption(p, ix, iy5 + 240, CW,
              "Adventskalender aus dem Jahr 1903: „Im Lande des Christkinds“ — über 120 Jahre alt, und die Idee lebt noch heute.",
              "Bild: Richard Ernst Kepler, 1903 — public domain")
print("P5 col3 image ends", cy5)

# ---- Wochenplan wide box (cols 0-2) ----
sx, swd = span_x(0, 3)
p.rect(sx, 1120, swd, 390, fill=BOX)
p.text(sx + 24, 1162, "DER WOCHENPLAN DER REDAKTION", 24, "sans", True, OLIVE)
planrows = [
    ("Mo 07.12.", "Wochenstart: Dritter Advent steht vor der Tür — drei Kerzen bereit legen."),
    ("Di 08.12.", "Handball-EM: Deutschland – Slowakei (18 Uhr). Champions League: Bayern – Slavia."),
    ("Mi 09.12.", "Spotify Wrapped (Prognose: 2. Dezember — schon da?). Champions League: Dortmund – Inter."),
    ("Do 10.12.", "Kino: „Der Kater mit Hut“. Biathlon in Le Grand-Bornand."),
    ("Fr 11.12.", "Darts-WM startet. Bundesliga: HSV – Schalke (20.30 Uhr). Chanukka: achte Kerze."),
    ("Sa 12.12.", "Chanukka endet am Abend. Biathlon: Verfolgung in Le Grand-Bornand."),
    ("So 13.12.", "Dritter Advent und Luciafest. Topspiel: Hoffenheim – Bayern (17.30 Uhr)."),
]
pyy = 1184
for t, txt in planrows:
    p.text(sx + 24, pyy + 24, t, 21, "sans", True, OLIVE)
    p.text(sx + 190, pyy + 24, txt, 21.5, "serif", False, INK)
    pyy += 45

# ---- P5 exercises ----
ey = cy5 + 26  # below the christkind image+caption (was hardcoded 1756)
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P5-ex")
e.head("A　LESEVERSTEHEN", 25, gap=6)
e.bridge("Lee el artículo de la página 5 y elige la respuesta correcta.", gap=6)
e.ex("B1", "Opción múltiple", "A", "2. Dezember",
     "Wrapped kommt voraussichtlich am... A. 2.12. · B. 29.11. · C. 6.12.", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "hasta mediados de noviembre",
     "Für Wrapped wird gezählt bis... A. 31.12. · B. Mitte November · C. 1.12.", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "18 episodios",
     "Wie viele Folgen hat das Dschungelcamp 2027? A. 17 · B. 18 · C. 20", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "ningún candidato",
     "Wie viele Kandidaten hat RTL bestätigt? A. sechs · B. keinen einzigen · C. zwei", size=22, gap=6)
e.ex("A2", "Opción múltiple", "B", "nueve alemanes",
     "Deutsche bei der Darts-WM: A. acht · B. mindestens neun · C. fünf", size=22, gap=6)
e.head("B　WÖRTER AUS DEM TEXT", 25, gap=6)
e.bridge("Completa con las palabras del recuadro.", gap=6)
e.para("Wrapped · Top-Künstler · Gerücht · Prognose · Session · Pfeil", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Texto con huecos", "Wrapped", "resumen del año",
     "Am 2. Dezember kommt voraussichtlich das Spotify ___.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "Top-Künstler", "artista más escuchado",
     "Wrapped zeigt deinen ___ des Jahres.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "Prognose", "solo un pronóstico",
     "Der 2. Dezember ist nur eine ___.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "Gerücht", "noticia sin confirmar",
     "„Michelle soll ins Camp ziehen“ ist nur ein ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto con huecos", "Session", "sesión (bloque de partidos)",
     "Die Darts-WM spielt vor über 5.000 Fans pro ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto con huecos", "Pfeil", "un dardo",
     "Bei Darts wirft man einen ___.", instr="Completa", size=22, gap=6)
e.head("C　SÄTZE MIT «SOLLEN»", 25, gap=6)
e.bridge("Reescribe los rumores con „sollen“.", gap=6)
e.ex("B1", "Construcción de oraciones", "Michelle soll ins Camp ziehen.", "sollen = rumor",
     "Michelle zieht ins Camp. → ___", instr="Reescribe", size=22, gap=6)
e.ex("B1", "Construcción de oraciones", "Serkan Yavuz soll ins Camp ziehen.", "sollen + infinitivo",
     "Serkan Yavuz zieht ins Camp. → ___", instr="Reescribe", size=22, gap=6)
e.ex("B1", "Construcción de oraciones", "Thomas Helmer soll ins Camp ziehen.", "sollen + infinitivo",
     "Thomas Helmer zieht ins Camp. → ___", instr="Reescribe", size=22, gap=6)
e.ex("B1", "Construcción de oraciones", "Die Staffel soll 18 Folgen haben.", "sollen + haben",
     "Die Staffel hat 18 Folgen. → ___", instr="Reescribe", size=22, gap=6)
e.head("D　RICHTIG ODER FALSCH?", 25, gap=6)
e.bridge("Decide: ¿verdadero o falso?", gap=6)
e.ex("A2", "Verdadero o falso", "Richtig", "hasta mediados de noviembre",
     "Gezählt wird bis Mitte November.", instr="Decide", size=22, gap=6)
e.ex("B1", "Verdadero o falso", "Falsch", "Januar 2027",
     "Dschungelcamp startet im Dezember.", instr="Decide", size=22, gap=6)
e.ex("A2", "Verdadero o falso", "Richtig", "fiesta de diciembre",
     "Darts im Dezember ist laut und lustig.", instr="Decide", size=22, gap=6)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jugend.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · DEEP READ (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERTIEFUNG", "Die Lucerna", "LEVEL B2　Haushalt 2027 & Stromsteuer")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P6-main")
f.title("Der Haushalt 2027: 555,94 Milliarden — und die Stromsteuer?", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: B2")
f.para("Am Freitag, dem 27. November, beschloss der Bundestag nach 90-minütiger Schlussdebatte den Bundeshaushalt 2027: Ausgaben von 555,94 Milliarden Euro — 316 Ja-Stimmen, 260 Nein-Stimmen, keine Enthaltungen. Das sind 31,40 Milliarden Euro mehr als 2026.")
f.para("Wichtig: Die Zahl 560,92 Milliarden Euro ist nicht der Regierungsentwurf — sie stand in der Beschlussempfehlung des Haushaltsausschusses (Drucksache 21/9062). Beschlossen wurden 555,94 Milliarden Euro. Wer 560,92 zitiert, zitiert einen alten Stand.")
f.para("Mit dem Haushaltsbegleitgesetz sinkt die Stromsteuer für 2027 von 20,50 Euro auf 1 Euro je Megawattstunde — für Haushalte von 2,05 auf 0,1 Cent je Kilowattstunde. Mit Umsatzsteuer sind das rund 2,3 Cent Entlastung. Die Senkung ist befristet: Sie gilt zunächst nur bis zum 31. Dezember 2027; die Finanzierung (4,98 Milliarden Euro Mindereinnahmen) ist nur für 2027 geregelt.")
f.para("Was heißt das für eine Familie? Rechenbeispiel der Redaktion: Ein Haushalt mit 3.500 Kilowattstunden im Jahr spart etwa 81 Euro im Jahr — eine Beispielrechnung, keine amtliche Zahl. Das Begleitgesetz bringt auch eine Zuckergetränkesteuer, höhere Spirituosensteuern (+20 Prozent) und weniger Bundeszuschuss zur Rente.")
f.para("Offene Frage: Was passiert nach 2027? Der Bundesrat befasst sich am Freitag, dem 18. Dezember, mit dem Begleitgesetz — seine Zustimmung ist nicht nötig, er kann nur Einspruch einlegen. Wer zahlt 2028, wenn die Stromsteuer wieder steigt?")
f.para("Drei Lichterfeste in einer Woche: Der dritte Advent ist am Sonntag, dem 13. Dezember. Chanukka endet am Samstag, dem 12. Dezember. Lucia ist am Sonntag, dem 13. Dezember. Die Politik rechnet, die Märkte leuchten: Der Dezember kann beides.")
f.gloss("der Beschluss: la decisión tras una votación · das Begleitgesetz: la ley que acompaña al presupuesto · befristet: válido solo por un tiempo determinado · die Steuermindereinnahmen: el dinero que el Estado deja de ingresar por una bajada de impuestos · der Bundeszuschuss: el dinero que aporta la Federación.")
f.end_report()

# col 3: numbers box + debate box (measured)
ix = COLX[3]
tl = [("555,94", "Milliarden Euro Ausgaben 2027 — beschlossen."),
      ("316 : 260", "Stimmen im Bundestag — keine Enthaltungen."),
      ("0,1", "Cent Stromsteuer je Kilowattstunde ab 2027."),
      ("4,98", "Milliarden Euro Steuermindereinnahmen 2027."),
      ("66,80", "Euro Deutschlandticket ab Januar 2027.")]
tlh = 45 + 30.5 * len(tl) + 29.11 * sum(len(wrap(t, "serif", False, 20.5, CW - 152)) for yr, t in tl)
p.rect(ix, 200, CW, tlh, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DIE ZAHLEN", 24, "sans", True, OLIVE)
yy3 += 52
for yr, t in tl:
    p.text(ix + 22, yy3 + 21, yr, 21, "sans", True, OLIVE)
    yy3 = p.para(ix + 130, yy3 + 20.5, t, 20.5, "serif", False, INK, CW - 152, 1.42) + 10
print("P6 col3 numbers ends", 200 + tlh)
deb = "Haushalt: 555,94 Milliarden Euro — beschlossen, aber die Finanzierung nach 2027 fehlt. Stromsteuer: Die Senkung für 2027 steht — danach ist alles offen."
hy3 = 200 + tlh + 26
hh = 140 + 29.82 * len(wrap(deb, "serif", False, 21, CW - 44))
p.rect(ix, hy3, CW, hh, fill="#f0eee5")
yy3 = hy3 + 16
p.text(ix + 22, yy3 + 26, "DIE DEBATTE IN EINEM SATZ", 22.5, "sans", True, OLIVE)
yy3 += 50
p.para(ix + 22, yy3 + 21, deb, 21, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", hy3 + hh)

# ---- Der Haushalt in der Woche wide box (cols 0-2) ----
sx, swd = span_x(0, 3)
p.rect(sx, 1120, swd, 252, fill="#f0eee5")
p.text(sx + 24, 1162, "DER HAUSHALT IN DER WOCHE", 24, "sans", True, OLIVE)
p.text(sx + 24, 1210, "HAUSHALTSWOCHE — 24. BIS 27. NOVEMBER", 21, "sans", True, OLIVE)
p.text(sx + 24 + (swd - 48) // 2, 1210, "ADVENT — 13. DEZEMBER", 21, "sans", True, OLIVE)
pro = ["Freitag, 27. November: Schlussabstimmung über den Haushalt 2027.",
       "Danach: Bundesrat und Bundespräsident."]
contra = ["Dritter Advent: drei Kerzen brennen.",
          "Luciafest: Chöre mit Kerzen in der Dunkelheit."]
pyy = 1232
for t in pro:
    pyy2 = p.para(sx + 24, pyy + 20, "· " + t, 20.5, "serif", False, INK, (swd - 72) // 2, 1.4)
    pyy = max(pyy, pyy2) + 8
pyy = 1232
for t in contra:
    pyy2 = p.para(sx + 24 + (swd - 48) // 2, pyy + 20, "· " + t, 20.5, "serif", False, INK, (swd - 72) // 2, 1.4)
    pyy = max(pyy, pyy2) + 8

# ---- practice chart (full width): Deutschlandticket price history ----
cy = 1420
p.hline(MX, RIGHT, cy - 12, OLIVE, 2)
p.text(MX, cy + 28, "DAS DEUTSCHLANDTICKET WIRD TEURER", 26, "sans", True, OLIVE)
bars = [("Mai 2023", 49, "49 €"),
        ("Januar 2025", 58, "58 €"),
        ("Januar 2026", 63, "63 €"),
        ("Januar 2027", 66.8, "66,80 €")]
byy = cy + 54
for lab, v, zh in bars:
    p.text(MX, byy + 26, lab, 22, "serif", True, INK)
    p.text(MX + 360, byy + 26, zh, 20, "sans", False, GREY)
    p.rect(MX + 470, byy + 4, v * 6, 30, fill=OLIVE)
    p.text(MX + 470 + v * 6 + 16, byy + 26, f"{zh}", 22, "sans", True, OLIVE)
    byy += 46
p.text(MX, byy + 22, "PREIS-ENTWICKLUNG NACH ANGABEN DES DEUTSCHLANDTICKETS — Monatspreis in Euro.", 19.5, "sans", False, GREY)

# ---- P6 exercises ----
ey = 1752
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P6-ex")
e.head("A　DAS DIAGRAMM LESEN", 25, gap=6)
e.bridge("Lee el gráfico de arriba y elige la respuesta correcta.", gap=6)
e.ex("B1", "Opción múltiple", "A", "49 Euro (2023)",
     "Das Deutschlandticket im Mai 2023: A. 49 Euro · B. 58 Euro · C. 63 Euro", size=22, gap=6)
e.ex("B1", "Opción múltiple", "C", "63 Euro (2026)",
     "Das Deutschlandticket im Januar 2026: A. 49 Euro · B. 58 Euro · C. 63 Euro", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "66,80 Euro (2027)",
     "Das Deutschlandticket im Januar 2027: A. 63 Euro · B. 66,80 Euro · C. 58 Euro", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "63 → 66,80: +3,80 Euro",
     "63 → 66,80 Euro: Wie viel mehr? A. 3,00 Euro · B. 3,80 Euro · C. 4,80 Euro", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "58 → 63: +5 Euro",
     "58 → 63 Euro: Wie viel mehr? A. 3,80 Euro · B. 5 Euro · C. 9 Euro", size=22, gap=6)
e.ex("B2", "Opción múltiple", "A", "49 → 58: +9 Euro",
     "49 → 58 Euro: Wie viel mehr? A. 9 Euro · B. 5 Euro · C. 3,80 Euro", size=22, gap=6)
e.head("B　LESEVERSTEHEN (B2)", 25, gap=6)
e.bridge("Lee el artículo de la página 6 y elige la respuesta correcta.", gap=6)
e.ex("B2", "Opción múltiple", "A", "555,94 Mrd. Euro",
     "Die Ausgaben im Haushalt 2027 sind... A. 555,94 Mrd. Euro · B. 560,92 Mrd. Euro · C. 31,40 Mrd. Euro", size=22, gap=6)
e.ex("B2", "Opción múltiple", "B", "2,05 Cent hoy",
     "Die Stromsteuer für Haushalte heute: A. 0,1 Cent · B. 2,05 Cent · C. 20,50 Cent", size=22, gap=6)
e.ex("B2", "Opción múltiple", "A", "la fecha está fijada",
     "Was gilt für den Bundesrat? A. Der Termin steht fest. · B. Ein Termin steht noch nicht fest. · C. Er hat schon zugestimmt.", size=22, gap=6)
e.ex("B1", "Opción múltiple", "C", "27. November",
     "Der Haushalt 2027 wurde beschlossen am... A. 13. November · B. 23. November · C. 27. November", size=22, gap=6)
e.head("C　GRAMMATIK", 25, gap=6)
e.bridge("Completa con la forma correcta (la forma base está entre paréntesis).", gap=6)
e.ex("B2", "Texto con huecos", "wurde", "Pasiva",
     "Der Bundeshaushalt ___ (werden) am 27. November beschlossen.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto con huecos", "ob", "pregunta indirecta",
     "Niemand weiß, ___ die Stromsteuer nach 2027 niedrig bleibt.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "sucht", "suchen → sucht",
     "Die Regierung ___ (suchen) noch eine Finanzierung für die Zeit nach 2027.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto con huecos", "beginnt", "beginnen → beginnt",
     "Mit dem dritten Advent ___ (beginnen) die dritte Adventswoche.", instr="Completa", size=22, gap=6)
e.head("D　WÖRTER DER DEBATTE", 25, gap=6)
e.bridge("Completa con las palabras del recuadro.", gap=6)
e.para("Haushalt · Stromsteuer · Mindestmaß · Kilowattstunde", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Texto con huecos", "Haushalt", "Bundeshaushalt",
     "Der Bundestag beschloss den ___ 2027.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto con huecos", "Stromsteuer", "Stromsteuer",
     "Die ___ für Haushalte beträgt 2,05 Cent.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto con huecos", "Mindestmaß", "mínimo",
     "Das europäische ___ liegt bei 0,1 Cent.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "Kilowattstunden", "Plural",
     "Ein Haushalt mit 3.500 ___ im Jahr spart etwa 81 Euro.", instr="Completa", size=22, gap=6)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-vertiefung.svg")
print("P6 saved, exercises so far:", len(REG))
