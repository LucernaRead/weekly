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
p.text(MX, 92, "VOL. 7　SIEBTE AUSGABE", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "WÖCHENTLICH AUF DEUTSCH　CHAQUE SEMAINE", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WOCHE VOM 7. BIS 13. DEZEMBER 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Die Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "HEBDO ALLEMAND　VOL.7　TROISIÈME DIMANCHE DE L'AVENT ET TROIS FÊTES DES LUMIÈRES", 27, "serif", True, OLIVE, anchor="middle", spacing=3)
p.text(975, 372, "TEXTES EN ALLEMAND　EXPLICATIONS EN FRANÇAIS — L'ÉDITION POUR LES LECTEURS FRANCOPHONES", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# lead band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "DREI KERZEN, DREI LICHTERFESTE!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Sonntag, 13. Dezember: dritter Advent, Luciafest — und Chanukka endet am Samstag", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "DREI FESTE, EINE WOCHE", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "La suite page 3", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "DIE SCHLAGZEILE", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Drei Kerzen, drei Lichterfeste", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Von der Lucerna-Redaktion　Leseniveau: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Am Sonntag, dem 13. Dezember, ist der dritte Advent. Drei Kerzen brennen auf dem Adventskranz — und in ganz Deutschland finden an diesem Sonntag hunderte Advents- und Weihnachtsmärkte statt. Es ist der hellste Sonntag der dunklen Jahreszeit: Überall leuchten Kerzen, Lichterketten und Sterne.")
f.para("Am selben Sonntag ist Luciafest: In Schweden und in schwedischen Gemeinden in Hamburg, Berlin und Frankfurt ziehen weiß gekleidete Chöre mit Kerzen durch die Dunkelheit. Sie singen, essen Safrangebäck — Lussekatter — und trinken Glögg, einen warmen Gewürzwein.")
f.para("Und am Tag davor endet Chanukka: Das jüdische Lichterfest begann am Freitag, dem 4. Dezember, und endet mit Einbruch der Dunkelheit am Samstag, dem 12. Dezember. Die achte Kerze wird schon am Freitag, dem 11. Dezember, angezündet — zwei Schabbatot in einem Fest.")
f.para("Auch die Politik hat eine helle Woche hinter sich: Am Freitag, dem 27. November, beschloss der Bundestag den Bundeshaushalt 2027 — Ausgaben von 555,94 Milliarden Euro, mit 316 Ja-Stimmen gegen 260 Nein-Stimmen. Die Stromsteuer sinkt 2027 für alle auf 0,1 Cent pro Kilowattstunde — zunächst nur für ein Jahr. (Seite 6)")
f.para("Und der Sport? Am Dienstag, dem 8. Dezember, spielt Deutschland bei der Handball-EM gegen die Slowakei — das Vorrunden-Finale in Bratislava. Am Freitag, dem 11. Dezember, beginnt die Bundesliga: Hamburg gegen Schalke (20.30 Uhr). Am Sonntag, dem 13. Dezember, heißt das Topspiel Hoffenheim gegen Bayern (17.30 Uhr).")
f.bridge("der Adventskranz : la couronne à quatre bougies · Kerze anmachen : allumer une bougie · das Lichterfest : une fête avec beaucoup de bougies · der Haushalt : le plan de ce que l'État dépense · die Stromsteuer : la taxe sur l'électricité.")
f.box("DIE WOCHE IN ZAHLEN", [
    ("13. Dezember: dritter Advent und Luciafest — ein Sonntag, zwei Feste", "serif", False, INK, 20.5, 1.35),
    ("555,94 Milliarden Euro: Haushalt 2027, beschlossen mit 316 zu 260 Stimmen", "serif", False, INK, 20.5, 1.35),
    ("0,1 Cent: Stromsteuer je Kilowattstunde ab 2027 — zunächst nur für ein Jahr", "serif", False, INK, 20.5, 1.35),
], tsize=21)
f.head("JETZT ÜBEN", 25)
f.ex("A2", "Texte à trous", "dritte", "13. Dezember",
     "Am Sonntag, dem 13. Dezember, ist der ___ Advent.", size=22, gap=6)
f.ex("A2", "Texte à trous", "12. Dezember", "12. Dezember",
     "Chanukka endet am Samstag, dem ___.", size=22, gap=6)
f.ex("A2", "Texte à trous", "13. Dezember", "13 décembre, chaque année",
     "Das Luciafest ist jedes Jahr am ___.", size=22, gap=6)
f.ex("A2", "Texte à trous", "555,94", "555,94 Mrd. Euro",
     "Der Bundestag beschloss Ausgaben von ___ Milliarden Euro.", size=22, gap=6)
f.ex("B1", "Texte à trous", "0,1", "0,1 Cent",
     "Die Stromsteuer sinkt 2027 auf ___ Cent pro Kilowattstunde.", size=22, gap=6)
f.ex("B1", "Texte à trous", "die Slowakei", "contre la Slovaquie",
     "Deutschland spielt bei der Handball-EM am Dienstag gegen ___.", size=22, gap=6)
f.end_report()

# ---- questions of the week (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "FRAGEN", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "DER WOCHE", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Die Fragen der Woche", 19, "sans", False, GREY)
gt = [
    ("„Drei Feste — eine Woche?“", 250),
    ("„Haushalt — 555,94 Milliarden?“", 226),
    ("„Stromsteuer — billiger?“", 196),
    ("„Wrapped schon da?“", 158),
    ("„Handball — Hauptrunde?“", 122),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 92
p.text(gx + 22, byy + 16, "Die fünf Fragen, über die Deutschland", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "in dieser Woche spricht.", 18.5, "sans", False, GREY)

# ---- sommaire (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN DIESER AUSGABE", 24, "sans", True, OLIVE)
som = [
    ("S.2", "Deutschlandticket & Märkte", "A2"),
    ("S.3", "Drei Lichterfeste", "A2→B1"),
    ("S.4", "Bundesliga & Handball", "B1"),
    ("S.5", "Wrapped & Dschungelcamp", "B1"),
    ("S.6", "Haushalt & Stromsteuer", "B2"),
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
p.text(gx, my + 76, "« das Licht »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "Das Licht : clair et chaud, contre l'obscurité. Trois fêtes le célèbrent cette semaine.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "La suite pages 3 et 7.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "christmarkt.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Der Nürnberger Christmarkt im 19. Jahrhundert — Lithografie. So sah ein Weihnachtsmarkt vor über 170 Jahren aus. Heute ist Nürnberg die am häufigsten gesuchte Weihnachtsmarkt-Stadt. (Seite 2)",
        "Lithografie: unbekannter Künstler, 19. Jahrhundert — public domain")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-nikolaus")
f2.head("EIN SONNTAG, DREI FESTE", 22)
f2.para("Sonntag hell, Freitag laut: Erst der Haushalt, dann die Lichterfeste — eine Woche, drei Feste.", 22.5)
f2.para("Und am Freitag? Da brennt die achte Kerze von Chanukka — und die Darts-WM beginnt. Der Dezember kann beides: feiern und rechnen.", 22.5)
f2.end_report()
# col 3 KURZ & GUT
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "KURZ & GUT", 24, "sans", True, OLIVE)
brefs = [
    ("HAUSHALT", "Beschlossen: 555,94 Milliarden Euro — 316 zu 260 Stimmen. (Seite 6)"),
    ("HANDBALL-EM", "Vorrunde endet Dienstag, 8. Dezember, gegen die Slowakei. (Seite 4)"),
    ("CHAMPIONS LEAGUE", "Dienstag und Mittwoch, 8./9. Dezember: Alle vier deutschen Teams spielen. (Seite 4)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "BLITZQUIZ", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lisez la première page et choisissez la bonne réponse　Réponses page 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Choix multiple", "B", "13. Dezember",
      "Der dritte Advent ist am... A. 6. Dezember · B. 13. Dezember · C. 20. Dezember", size=22, gap=6)
qf.ex("A2", "Choix multiple", "C", "12. Dezember",
      "Chanukka endet am... A. 4. Dezember · B. 11. Dezember · C. 12. Dezember", size=22, gap=6)
qf.ex("A2", "Choix multiple", "A", "555,94 Mrd. Euro",
      "Der Haushalt 2027 kostet... A. 555,94 Milliarden Euro · B. 560,92 Milliarden Euro · C. 316 Milliarden Euro", size=22, gap=6)
qf.ex("A2", "Choix multiple", "C", "contre la Slovaquie",
      "Deutschland spielt bei der Handball-EM am Dienstag gegen... A. Schweden · B. Serbien · C. die Slowakei", size=22, gap=6)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LIFE (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LEBEN", "Die Lucerna", "LEVEL A2　Deutschlandticket & Weihnachtsmärkte")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Das Deutschlandticket wird teurer — und die Fristen laufen", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: A2")
f.para("Ab 1. Januar 2027 kostet das Deutschlandticket 66,80 Euro im Monat — statt 63 Euro. Das sind 3,80 Euro mehr im Monat, 45,60 Euro mehr im Jahr. Erstmals greift ein Preisindex: Personal-, Energie- und allgemeine Kosten steigen, also steigt auch der Preis.")
f.para("Zwei Fristen gehören zu dieser Woche: Wer sein Bahn-Abo vor dem 15. Oktober abgeschlossen hat, musste bis Montag, dem 30. November, der Preisanpassung ausdrücklich zustimmen — sonst endet das Abo am 31. Dezember. Wer kündigen will, muss bis Donnerstag, dem 10. Dezember, kündigen.")
f.para("Und die Weihnachtsmärkte? Nach einer Analyse von Ferienwohnungen.de ist Nürnberg — gemessen an der Einwohnerzahl — die am häufigsten gesuchte Weihnachtsmarkt-Stadt: 1.345 Suchanfragen je 1.000 Einwohner, vor Aachen (1.257) und Erfurt (1.236). Achtung: Die Zahlen stammen aus November und Dezember 2025 — sie zeigen Suchinteresse, keine Besucherzahlen.")
f.para("Auch die Geschenkesuche läuft: Das Suchinteresse an Weihnachtsgeschenken steigt seit September stark. Rund 60 Prozent der deutschen Weihnachtseinkäufer nutzen KI-Tools für die Geschenkesuche. Oft gesucht: PlayStation 5, iPhone 18 Pro, Nintendo Switch 2.")
f.para("Und der Adventskalender? Am Sonntag, dem 13. Dezember, öffnet sich das 13. Türchen — am dritten Advent. Bis Heiligabend sind es dann noch elf Tage. Die Weihnachtsferien beginnen aber erst am Montag, dem 21. Dezember — in Hamburg, Mecklenburg-Vorpommern, dem Saarland, Sachsen-Anhalt und Schleswig-Holstein. In zehn Ländern beginnen sie am 23. Dezember, in Bayern am 24. Dezember.")
f.para("Was macht man in dieser Woche? Auf den Markt gehen, Glühwein trinken, Geschenke suchen — und aufpassen: Die Fristen für das Deutschlandticket laufen, und der dritte Advent ist schon am Sonntag.")
f.gloss("das Abo : le billet mensuel par abonnement · kündigen : mettre fin à un contrat · zustimmen : dire oui à quelque chose · die Suchanfrage : une question posée au moteur de recherche · der Preisindex : un chiffre qui montre comment les prix augmentent.")
f.end_report()

# col 3: four boxes (hand-rolled; CORRECTED height formula — see W45 KIT §geometry)
ix = COLX[3]
zapf = ["66,80 Euro ab 1. Januar 2027 — statt 63 Euro.",
        "3,80 Euro mehr im Monat, 45,60 Euro mehr im Jahr.",
        "Kündigen bis Donnerstag, 10. Dezember!"]
sy3 = 200
sh = 45 + 33 * len(zapf) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in zapf)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DAS DEUTSCHLANDTICKET", 24, "sans", True, OLIVE)
yy3 += 52
for t in zapf:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P2 col3 box1 ends", sy3 + sh)
sav = ["Nürnberg ist die am häufigsten gesuchte Weihnachtsmarkt-Stadt.",
       "Achtung: Die Zahlen zeigen Suchinteresse aus 2025, keine Besucherzahlen.",
       "Rund 60 Prozent nutzen KI-Tools für die Geschenkesuche."]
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
etvous = "Et vous ? Avez-vous un Deutschlandticket ? Allez-vous résilier — ou rester ? Que cherchez-vous comme cadeau ? Écrivez deux phrases en allemand !"
eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44))
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "UND SIE?", 24, "sans", True, OLIVE)
yy3 += 52
p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P2 col3 box3 ends", ey3 + eh)
zew = ["1. Advent — 29. November: 1 Kerze.",
       "2. Advent — 6. Dezember: 2 Kerzen.",
       "3. Advent — 13. Dezember: 3 Kerzen.",
       "4. Advent — 20. Dezember: 4 Kerzen."]  # one line each: box4 must end above the RECHNEN section
sy3 = ey3 + eh + 26
sh = 45 + 33 * len(zew) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in zew)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DIE ADVENTSZEIT", 24, "sans", True, OLIVE)
yy3 += 52
for t in zew:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P2 col3 box4 ends", sy3 + sh)

# ---- Rechnen wide box ----
dy = sy3 + sh + 26  # below col-3 box4 (was hardcoded 1566, overlapped box4)
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "RECHNEN WIR MAL", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Les données de la semaine", 20, "sans", False, GREY, anchor="end")
lx = MX
ly = dy + 58
for line in [
    ("63,00 Euro + 3,80 Euro", "= 66,80 Euro: das neue Deutschlandticket"),
    ("3,80 Euro × 12 Monate", "= 45,60 Euro mehr im Jahr"),
    ("13. Dezember + 7 Tage", "= 20. Dezember: vierter Advent"),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + 360, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 36
p.para(1090, ly - 108 + 22, "Achtung: Die Kündigung des Deutschlandtickets muss bis Donnerstag, dem 10. Dezember, bei der Bahn sein. Wer sein Abo vor dem 15. Oktober abgeschlossen und bis 30. November nicht zugestimmt hat, verliert sein Abo zum 31. Dezember.", 20.5, "serif", False, INK, RIGHT - 1090, 1.42)

# ---- P2 exercises ----
ey = dy + 250  # section content ends ~dy+230
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　WELCHES DATUM?", 25)
e.bridge("Complétez avec les dates de l'article.")
e.ex("A2", "Texte à trous", "66,80 Euro", "66,80 Euro",
     "Ab 2027 kostet das Deutschlandticket ___ im Monat.", instr="Complétez", size=22, gap=6)
e.ex("A2", "Texte à trous", "10. Dezember", "10. Dezember",
     "Wer kündigen will, muss bis ___ kündigen.", instr="Complétez", size=22, gap=6)
e.ex("A2", "Texte à trous", "30. November", "30. November",
     "Bahn-Abonnenten mussten bis ___ zustimmen.", instr="Complétez", size=22, gap=6)
e.ex("A2", "Texte à trous", "21. Dezember", "21. Dezember",
     "Die Weihnachtsferien beginnen zuerst am ___.", instr="Complétez", size=22, gap=6)
e.ex("A2", "Texte à trous", "13. Dezember", "13. Dezember",
     "Am ___ öffnet sich das 13. Türchen.", instr="Complétez", size=22, gap=6)
e.head("B　RECHNEN", 25)
e.bridge("Calculez avec les chiffres de l'article.")
e.ex("A2", "Texte à trous", "66,80", "63 + 3,80 = 66,80",
     "63 + 3,80 = ___ Euro.", instr="Calculez", size=22, gap=6)
e.ex("A2", "Texte à trous", "45,60", "3,80 × 12 = 45,60",
     "3,80 × 12 = ___ Euro mehr im Jahr.", instr="Calculez", size=22, gap=6)
e.ex("B1", "Texte à trous", "11. Dezember", "11. Dezember",
     "13. Dezember − 2 Tage = ___.", instr="Calculez", size=22, gap=6)
e.ex("B1", "Texte à trous", "7", "7 jours",
     "20. Dezember − 13. Dezember = ___ Tage.", instr="Calculez", size=22, gap=6)
e.ex("B1", "Texte à trous", "1.257", "1.257",
     "Aachen hat ___ Suchanfragen je 1.000 Einwohner.", instr="Calculez", size=22, gap=6)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("Choisissez la bonne réponse.")
e.ex("A2", "Choix multiple", "B", "66,80 Euro",
     "Das Deutschlandticket kostet ab 2027... A. 63 Euro · B. 66,80 Euro · C. 45,60 Euro", size=22, gap=6)
e.ex("A2", "Choix multiple", "A", "Nürnberg",
     "Die am häufigsten gesuchte Markt-Stadt ist... A. Nürnberg · B. Aachen · C. Erfurt", size=22, gap=6)
e.ex("A2", "Choix multiple", "B", "de 2025",
     "Die Suchzahlen stammen aus... A. 2026 · B. 2025 · C. 2024", size=22, gap=6)
e.ex("A2", "Choix multiple", "A", "PlayStation 5",
     "Welches Geschenk wird oft gesucht? A. PlayStation 5 · B. Ein Fahrrad · C. Ein Buch", size=22, gap=6)
e.head("D　DIE WÖRTER", 25)
e.match_set("A2", "Associations",
            ["das Abo", "kündigen", "zustimmen", "die Suchanfrage"],
            ["Ja sagen zu einer Preisanpassung",
             "die monatliche Fahrkarte im Abonnement",
             "eine Frage an die Suchmaschine",
             "einen Vertrag beenden"],
            ["b", "d", "a", "c"],
            ["Billet : b", "terminer : d", "dire oui : a", "Question : c"],
            instr="Associez")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-leben.svg")
print("P2 saved, exercises so far:", len(REG))
