# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JUGEND", "Die Lucerna", "LEVEL B1　Bitcoin, Wrapped & Darts")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P5-main")
f.title("Bitcoin stürzt ab — und Wrapped ist da", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: B1")
f.para("Bitcoin ist Anfang Dezember abgestürzt: von rund 58.900 Dollar am Mittwoch, dem 2. Dezember, auf ein Tief von etwa 40.800 Dollar am Samstag, dem 5. Dezember — ein Minus von rund 31 Prozent in drei Tagen. Am Montag erholte sich der Kurs auf rund 48.500 Dollar.")
f.para("Warum der Absturz? Eine Kette aus Warnungen: Die US-Behörde NSA forderte am 2. Dezember eine schnellere Umstellung auf quantensichere Verschlüsselung. Dazu kam ein Gerücht über einen angeblichen Durchbruch bei der Entschlüsselung — und Zwangsverkäufe für 3,5 bis 4,3 Milliarden Dollar in 24 Stunden.")
f.para("Und Spotify Wrapped? Die Prognose hat sich bestätigt: Wrapped 2026 erschien am Mittwoch, dem 2. Dezember — wie in jedem Jahr seit 2021 an einem Mittwoch. Weltweit ist Bad Bunny zum fünften Mal der meistgestreamte Künstler, der meistgestreamte Song ist „End of Beginning“ von Djo. In Deutschland liegen Linkin Park vorn.")
f.para("Neu bei Wrapped 2026: „Audio Twin“ — Spotify verbindet dich anonym mit einem Menschen, der ähnlich hört wie du. Dazu „Sound Status“, „Listening Receipts“ und der „Intro Track“ — der erste Song, den du 2026 gespielt hast. Gezählt wird vom 1. Januar bis zum 15. November.")
f.para("Und das Dschungelcamp? RTL kündigt die 20. Staffel von „Ich bin ein Star — Holt mich hier raus!“ für Januar 2027 an — mit erstmals 18 Folgen, der längsten Staffel der Geschichte. Aber: RTL hat bis jetzt keinen einzigen Kandidaten bestätigt. Die Bild-Zeitung nennt Namen — das sind unbestätigte Gerüchte.")
f.para("Und Darts? Die WM startet am Freitag, dem 11. Dezember, im Alexandra Palace in London — erstmals mit neun Deutschen dabei, ein Rekord. Martin Schindler, an Nummer 12 gesetzt, spielt am Freitag, dem 18. Dezember, gegen Mario Vandenbogaerde. Am Samstag gibt es ein deutsches Duell: Pietreczko gegen Klose. Titelverteidiger ist Luke Littler.")
f.gloss("abstürzen: caer rápido y con fuerza · die Verschlüsselung: la protección de los datos · das Gerücht: una noticia que nadie ha confirmado · die Zwangsliquidation: la venta forzada.")
f.end_report()

# col 3: facts + vocab + Und Sie (hand-rolled; CORRECTED height formula — see W45 KIT §geometry)
ix = COLX[3]
facts = ["Bitcoin: von 58.900 auf 40.800 Dollar — minus 31 Prozent in drei Tagen.",
         "Wrapped 2026 ist da — seit Mittwoch, 2. Dezember.",
         "Darts-WM: neun Deutsche — so viele wie nie zuvor."]
sy3 = 200
sh = 45 + 33 * len(facts) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "BITCOIN & WRAPPED", 23, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P5 col3 facts ends", sy3 + sh)
words = ["der Absturz — una caída rápida y fuerte",
         "das Wrapped — el resumen del año",
         "der Audio Twin — un oyente como tú",
         "das Gerücht — una noticia sin confirmar",
         "der Pfeil — el dardo",
         "der Titelverteidiger — el último ganador"]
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
etvous = "¿Y usted? ¿Quién es su artista más escuchado de 2026? ¿Tiene bitcóin — o solo un Wrapped? ¡Escriba dos frases en alemán!"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P5 col3 undsie ends", ey3 + eh)

# ---- Bitcoin chart (cols 0-2) ----
sx, swd = span_x(0, 3)
p.rect(sx, 1120, swd, 390, fill=BOX)
p.text(sx + 24, 1162, "DER BITCOIN-KURS IN DIESER WOCHE", 24, "sans", True, OLIVE)
bars = [("Mi 02.12.", 58.9, "58.900 $"),
        ("Sa 05.12.", 40.8, "40.800 $"),
        ("Mo 07.12.", 48.5, "48.500 $")]
byy = 1184
for lab, v, zh in bars:
    p.text(sx + 24, byy + 26, lab, 22, "serif", True, INK)
    p.text(sx + 190, byy + 26, zh, 20, "sans", False, GREY)
    p.rect(sx + 330, byy + 4, v * 12, 30, fill=OLIVE)
    p.text(sx + 330 + v * 12 + 16, byy + 26, f"{zh}", 22, "sans", True, OLIVE)
    byy += 46
p.text(sx + 24, byy + 22, "KURS IN US-DOLLAR — 2. DEZEMBER BIS 7. DEZEMBER 2026. MINUS 31 PROZENT IN DREI TAGEN.", 19.5, "sans", False, GREY)
p.para(sx + 24, byy + 56, "Die Balken zeigen den Kurs in Tausend Dollar: 58,9 → 40,8 → 48,5. Der Absturz kam nach Warnungen vor Quantencomputern — und nach Gerüchten, die sich nicht bestätigt haben.", 20.5, "serif", False, INK, swd - 48, 1.42)

# ---- P5 exercises ----
ey = 1560
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P5-ex")
e.head("A　LESEVERSTEHEN", 25, gap=6)
e.bridge("Lee el artículo de la página 5 y elige la respuesta correcta.", gap=6)
e.ex("B1", "Opción múltiple", "A", "2. Dezember",
     "Wrapped 2026 erschien am... A. 2.12. · B. 29.11. · C. 6.12.", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "40.800 Dollar",
     "Das Bitcoin-Tief am 5. Dezember: A. 58.900 Dollar · B. 40.800 Dollar · C. 48.500 Dollar", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "Bad Bunny",
     "Weltweit meistgestreamter Künstler: A. Drake · B. Bad Bunny · C. Linkin Park", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "neun Deutsche",
     "Deutsche bei der Darts-WM: A. acht · B. neun · C. fünf", size=22, gap=6)
e.ex("A2", "Opción múltiple", "B", "18. Dezember",
     "Martin Schindler spielt am... A. 11. Dezember · B. 18. Dezember · C. 19. Dezember", size=22, gap=6)
e.head("B　WÖRTER AUS DEM TEXT", 25, gap=6)
e.bridge("Completa con las palabras del recuadro.", gap=6)
e.para("Absturz · Wrapped · Audio Twin · Gerücht · Pfeil · Titelverteidiger", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Texto con huecos", "Absturz", "schneller Fall",
     "Bitcoin erlebte Anfang Dezember einen ___.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "Wrapped", "Jahresrückblick",
     "Am 2. Dezember erschien das Spotify ___.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "Audio Twin", "Zuhörer wie du",
     "Der ___ verbindet dich mit einem Zuhörer wie dir.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "Gerücht", "unbestätigte Nachricht",
     "„Michelle soll ins Camp ziehen“ ist nur ein ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto con huecos", "Pfeil", "der Wurfpfeil",
     "Bei Darts wirft man einen ___.", instr="Completa", size=22, gap=6)
e.ex("A2", "Texto con huecos", "Titelverteidiger", "letzter Sieger",
     "Luke Littler ist der ___ bei der Darts-WM.", instr="Completa", size=22, gap=6)
e.head("C　SÄTZE MIT «SOLLEN»", 25, gap=6)
e.bridge("Reescribe los rumores con „sollen“.", gap=6)
e.ex("B1", "Construcción de oraciones", "Michelle soll ins Camp ziehen.", "sollen = Gerücht",
     "Michelle zieht ins Camp. → ___", instr="Reescribe", size=22, gap=6)
e.ex("B1", "Construcción de oraciones", "Thomas Helmer soll ins Camp ziehen.", "sollen + Infinitiv",
     "Thomas Helmer zieht ins Camp. → ___", instr="Reescribe", size=22, gap=6)
e.ex("B1", "Construcción de oraciones", "Jochen Horst soll ins Camp ziehen.", "sollen + Infinitiv",
     "Jochen Horst zieht ins Camp. → ___", instr="Reescribe", size=22, gap=6)
e.ex("B1", "Construcción de oraciones", "Die Staffel soll 18 Folgen haben.", "sollen + haben",
     "Die Staffel hat 18 Folgen. → ___", instr="Reescribe", size=22, gap=6)
e.head("D　RICHTIG ODER FALSCH?", 25, gap=6)
e.bridge("Decide: ¿verdadero o falso?", gap=6)
e.ex("A2", "Verdadero o falso", "Richtig", "bis 15. November",
     "Für Wrapped wird bis zum 15. November gezählt.", instr="Decide", size=22, gap=6)
e.ex("B1", "Verdadero o falso", "Falsch", "Januar 2027",
     "Dschungelcamp startet im Dezember.", instr="Decide", size=22, gap=6)
e.ex("A2", "Verdadero o falso", "Richtig", "31 Prozent in drei Tagen",
     "Bitcoin fiel in drei Tagen um rund 31 Prozent.", instr="Decide", size=22, gap=6)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jugend.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · DEEP READ (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERTIEFUNG", "Die Lucerna", "LEVEL B2　Pflegereform, Sachsen-Anhalt & Rente")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P6-main")
f.title("Die Pflegereform: Was ändert sich für wen?", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: B2")
f.para("Am Freitag, dem 11. Dezember, stimmt der Bundestag über das Pflegeneuordnungsgesetz ab. Am Freitag, dem 18. Dezember, folgt der Bundesrat — mitten in dieser Ausgabe-Woche. Das Gesetz soll ab 1. Januar 2027 gelten.")
f.para("Was ändert sich konkret? Erstens: Der Entlastungsbetrag von 131 Euro soll doch bleiben — künftig bis zu 393 Euro je Quartal. Zweitens: Für Pflegegrad 1 ist Schutz bis zum 30. Juni 2028 geplant — niemand soll plötzlich weniger bekommen.")
f.para("Drittens: Der gemeinsame Jahresbetrag für Verhinderungs- und Kurzzeitpflege — bis zu 3.539 Euro — kann zum Jahresende verfallen. Familien müssen Restbeträge bis zum 31. Dezember abrufen.")
f.para("Und Sachsen-Anhalt? Am Dienstag, dem 8. Dezember, wählt der Landtag einen neuen Ministerpräsidenten. AfD-Kandidat Ulrich Siegmund (36) will der erste AfD-Regierungschef eines Bundeslandes werden. Die AfD hat 39 von 83 Sitzen — drei Stimmen fehlen zur Mehrheit von 42. Gegenkandidatinnen sind Grimm-Benne (SPD) und von Angern (Linke). Scheitert der erste Wahlgang, gibt es bis zum 15. Dezember einen zweiten.")
f.para("Und die Rente? Die Koalition hat sich auf einen Kompromiss verständigt: Die abschlagsfreie Rente nach 45 Beitragsjahren soll nicht mehr zwei Jahre, sondern nur noch ein Jahr vor dem regulären Rentenalter möglich sein — allerdings erst nach einer Übergangszeit bis 2047. Der Nachhaltigkeitsfaktor soll 2032 wieder scharf gestellt werden. Bis Weihnachten soll der Kabinettsbeschluss kommen. Auch ein Spritpreisdeckel ist geplant — ab 4. Januar 2027.")
f.para("Offene Frage: Was passiert nach 2027? Die Pflegereform gilt ab Januar — aber die Finanzierung der Pflege bleibt eine offene Frage. Wer zahlt, wenn mehr Menschen Pflege brauchen?")
f.gloss("der Entlastungsbetrag: dinero que ayuda a las familias con la ayuda cotidiana · verfallen: perderse si no se usa.")
f.end_report()

# col 3: numbers box + debate box (measured)
ix = COLX[3]
tl = [("131 → 393", "Euro Entlastungsbetrag je Quartal — bleibt, wird mehr."),
      ("3.539", "Euro Jahresbetrag für Verhinderungs- und Kurzzeitpflege."),
      ("31.12.", "Stichtag: Restbeträge bis 31. Dezember abrufen!"),
      ("39 von 83", "Sitze der AfD in Sachsen-Anhalt — drei fehlen zur Mehrheit."),
      ("2047", "Übergangszeit der Rente mit 63 — bis 2047.")]
NW = max(text_w(yr, "sans", True, 21) for yr, _t in tl)  # widest number; desc col starts after it
tlh = 45 + 30.5 * len(tl) + 29.11 * sum(len(wrap(t, "serif", False, 20.5, CW - NW - 34)) for yr, t in tl)
p.rect(ix, 200, CW, tlh, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DIE ZAHLEN", 24, "sans", True, OLIVE)
yy3 += 52
for yr, t in tl:
    p.text(ix + 22, yy3 + 21, yr, 21, "sans", True, OLIVE)
    yy3 = p.para(ix + 22 + NW + 12, yy3 + 20.5, t, 20.5, "serif", False, INK, CW - NW - 34, 1.42) + 10
print("P6 col3 numbers ends", 200 + tlh)
deb = "Pflege: Der Entlastungsbetrag bleibt und wird mehr — aber die Finanzierung nach 2027 ist offen. Sachsen-Anhalt: Drei Stimmen fehlen der AfD zur Mehrheit. Rente: Der Kompromiss steht — bis Weihnachten soll er im Kabinett beschlossen werden."
hy3 = 200 + tlh + 26
hh = 140 + 29.82 * len(wrap(deb, "serif", False, 21, CW - 44))
p.rect(ix, hy3, CW, hh, fill="#f0eee5")
yy3 = hy3 + 16
p.text(ix + 22, yy3 + 26, "DIE DEBATTE IN EINEM SATZ", 22.5, "sans", True, OLIVE)
yy3 += 50
p.para(ix + 22, yy3 + 21, deb, 21, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", hy3 + hh)

# ---- Der Entlastungsbetrag wide box (cols 0-2) ----
sx, swd = span_x(0, 3)
p.rect(sx, 1120, swd, 252, fill="#f0eee5")
p.text(sx + 24, 1162, "DER ENTLASTUNGSBETRAG IM VERGLEICH", 24, "sans", True, OLIVE)
p.text(sx + 24, 1210, "HEUTE — 131 EURO JE QUARTAL", 21, "sans", True, OLIVE)
p.text(sx + 24 + (swd - 48) // 2, 1210, "AB 2027 — BIS ZU 393 EURO JE QUARTAL", 21, "sans", True, OLIVE)
pro = ["131 Euro je Quartal für Alltagshilfen.",
       "Viele Familien nutzen den Betrag nicht voll aus."]
contra = ["Bis zu 393 Euro je Quartal — dreimal so viel.",
          "Restbeträge des Jahresbetrags bis 31. Dezember abrufen!"]
pyy = 1232
for t in pro:
    pyy2 = p.para(sx + 24, pyy + 20, "· " + t, 20.5, "serif", False, INK, (swd - 72) // 2, 1.4)
    pyy = max(pyy, pyy2) + 8
pyy = 1232
for t in contra:
    pyy2 = p.para(sx + 24 + (swd - 48) // 2, pyy + 20, "· " + t, 20.5, "serif", False, INK, (swd - 72) // 2, 1.4)
    pyy = max(pyy, pyy2) + 8

# ---- practice chart (full width): Entlastungsbetrag before/after ----
cy = 1420
p.hline(MX, RIGHT, cy - 12, OLIVE, 2)
p.text(MX, cy + 28, "DER ENTLASTUNGSBETRAG WIRD MEHR", 26, "sans", True, OLIVE)
bars = [("Heute", 131, "131 €"),
        ("Ab 2027", 393, "393 €")]
byy = cy + 54
for lab, v, zh in bars:
    p.text(MX, byy + 26, lab, 22, "serif", True, INK)
    p.text(MX + 360, byy + 26, zh, 20, "sans", False, GREY)
    p.rect(MX + 470, byy + 4, v * 2.2, 30, fill=OLIVE)
    p.text(MX + 470 + v * 2.2 + 16, byy + 26, f"{zh}", 22, "sans", True, OLIVE)
    byy += 46
p.text(MX, byy + 22, "ENTLASTUNGSBETRAG JE QUARTAL IN EURO — HEUTE 131 EURO, AB 2027 BIS ZU 393 EURO.", 19.5, "sans", False, GREY)

# ---- P6 exercises ----
ey = 1700
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P6-ex")
e.head("A　DAS DIAGRAMM LESEN", 25, gap=6)
e.bridge("Lee el gráfico de arriba y elige la respuesta correcta.", gap=6)
e.ex("B1", "Opción múltiple", "A", "131 Euro",
     "Der Entlastungsbetrag heute: A. 131 Euro · B. 393 Euro · C. 3.539 Euro", size=22, gap=6)
e.ex("B1", "Opción múltiple", "C", "393 Euro",
     "Der Entlastungsbetrag ab 2027: A. 131 Euro · B. 262 Euro · C. 393 Euro", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "262 Euro mehr",
     "393 − 131 = ... A. 131 Euro · B. 262 Euro · C. 524 Euro", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "dreimal so viel",
     "393 Euro sind... A. doppelt so viel · B. dreimal so viel · C. viermal so viel", size=22, gap=6)
e.ex("B1", "Opción múltiple", "B", "31. Dezember",
     "Restbeträge des Jahresbetrags muss man abrufen bis... A. 1. Januar · B. 31. Dezember · C. 30. Juni 2028", size=22, gap=6)
e.ex("B2", "Opción múltiple", "A", "3.539 Euro",
     "Der Jahresbetrag für Verhinderungs- und Kurzzeitpflege: A. 3.539 Euro · B. 393 Euro · C. 131 Euro", size=22, gap=6)
e.head("B　LESEVERSTEHEN (B2)", 25, gap=6)
e.bridge("Lee el artículo de la página 6 y elige la respuesta correcta.", gap=6)
e.ex("B2", "Opción múltiple", "A", "18. Dezember",
     "Der Bundesrat entscheidet über die Pflege am... A. 18. Dezember · B. 11. Dezember · C. 1. Januar", size=22, gap=6)
e.ex("B2", "Opción múltiple", "B", "39 von 83",
     "Die AfD hat in Sachsen-Anhalt... A. 42 Sitze · B. 39 von 83 Sitzen · C. 5 Sitze", size=22, gap=6)
e.ex("B2", "Opción múltiple", "A", "15. Dezember",
     "Der zweite Wahlgang muss spätestens sein am... A. 15. Dezember · B. 8. Dezember · C. 18. Dezember", size=22, gap=6)
e.ex("B1", "Opción múltiple", "C", "2047",
     "Die Übergangszeit der Rente mit 63 läuft bis... A. 2032 · B. 2027 · C. 2047", size=22, gap=6)
e.head("C　GRAMMATIK", 25, gap=6)
e.bridge("Completa con la forma correcta (la forma base está entre paréntesis).", gap=6)
e.ex("B2", "Texto con huecos", "wird", "Passiv",
     "Das Gesetz ___ (werden) am 18. Dezember im Bundesrat behandelt.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto con huecos", "ob", "indirekte Frage",
     "Niemand weiß, ___ die AfD die Mehrheit bekommt.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "bleibt", "bleiben → bleibt",
     "Der Entlastungsbetrag ___ (bleiben) — er wird sogar mehr.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto con huecos", "beginnt", "beginnen → beginnt",
     "Mit dem vierten Advent ___ (beginnen) die letzte Adventswoche.", instr="Completa", size=22, gap=6)
e.head("D　WÖRTER DER DEBATTE", 25, gap=6)
e.bridge("Completa con las palabras del recuadro.", gap=6)
e.para("Entlastungsbetrag · Kurzzeitpflege · Übergangszeit · Nachhaltigkeitsfaktor", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Texto con huecos", "Entlastungsbetrag", "Entlastungsbetrag",
     "Der ___ soll künftig bis zu 393 Euro je Quartal betragen.", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto con huecos", "Kurzzeitpflege", "Kurzzeitpflege",
     "Der Jahresbetrag gilt für Verhinderungs- und ___", instr="Completa", size=22, gap=6)
e.ex("B2", "Texto con huecos", "Übergangszeit", "Übergangszeit",
     "Die Rente mit 63 ändert sich erst nach einer ___ bis 2047.", instr="Completa", size=22, gap=6)
e.ex("B1", "Texto con huecos", "Nachhaltigkeitsfaktor", "Nachhaltigkeitsfaktor",
     "Der ___ soll 2032 wieder scharf gestellt werden.", instr="Completa", size=22, gap=6)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-vertiefung.svg")
print("P6 saved, exercises so far:", len(REG))
