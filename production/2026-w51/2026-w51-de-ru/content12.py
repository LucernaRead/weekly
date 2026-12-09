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
p.text(MX, 92, "VOL. 8　ACHTE AUSGABE", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "WÖCHENTLICH AUF DEUTSCH　РАЗ В НЕДЕЛЮ", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WOCHE VOM 14. BIS 20. DEZEMBER 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Die Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "НЕМЕЦКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.8　ЧЕТВЁРТЫЙ АДВЕНТ И ФИНАЛ ПО ГАНДБОЛУ", 27, "serif", True, OLIVE, anchor="middle", spacing=5)
p.text(975, 372, "ТЕКСТ НА НЕМЕЦКОМ　ПОЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# lead band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "VIER KERZEN, EIN FINALE!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Sonntag, 20. Dezember: vierter Advent und Handball-Finale — und am Freitag die Pflege-Entscheidung", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "VIER KERZEN, EIN SONNTAG", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Подробнее на странице 3", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "DIE SCHLAGZEILE", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Vier Kerzen, ein Finale", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Von der Lucerna-Redaktion　Leseniveau: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Am Sonntag, dem 20. Dezember, ist der vierte Advent. Alle vier Kerzen brennen auf dem Adventskranz — und in ganz Deutschland finden an diesem Sonntag die letzten großen Weihnachtsmärkte statt. Es ist der hellste Sonntag der dunklen Jahreszeit: Überall leuchten Kerzen, Lichterketten und Sterne.")
f.para("Am selben Sonntag ist das Finale der Handball-EM der Frauen in Kattowitz. Deutschland ist nach zwei Siegen in der Hauptrunde — das Halbfinale ist am Freitag, dem 18. Dezember, das Finale am Sonntag, dem 20. Dezember. Ob Deutschland im Finale steht, steht bei Redaktionsschluss noch nicht fest.")
f.para("Auch die Politik hat eine wichtige Woche vor sich: Am Freitag, dem 18. Dezember, entscheidet der Bundesrat über die Pflegereform. Das Pflegeneuordnungsgesetz soll ab 1. Januar 2027 gelten — es betrifft Millionen Pflegebedürftige und ihre Familien. (Seite 6)")
f.para("Und in Sachsen-Anhalt? Am Dienstag, dem 8. Dezember, wählt der Landtag einen neuen Ministerpräsidenten. Die AfD hat 39 von 83 Sitzen — drei Stimmen fehlen zur Mehrheit von 42. Scheitert der erste Wahlgang, gibt es bis Dienstag, dem 15. Dezember, einen zweiten Wahlgang. (Seite 6)")
f.para("Und der Sport? Am Freitag, dem 18. Dezember, beginnt der 14. Spieltag — der letzte vor der Winterpause: Bayern gegen Bremen (20.30 Uhr). Am Samstag heißt das Topspiel Leipzig gegen Dortmund (18.30 Uhr).")
f.bridge("der Adventskranz: венок с четырьмя свечами · die Hauptrunde: второй раунд турнира · der Bundesrat: палата федеральных земель · die Mehrheit: больше половины голосов · die Winterpause: зимний перерыв.")
f.box("DIE WOCHE IN ZAHLEN", [
    ("20. Dezember: vierter Advent und Handball-Finale", "serif", False, INK, 20.5, 1.35),
    ("3.539 Euro: Jahresbetrag für Verhinderungs- und Kurzzeitpflege — bis 31. Dezember abrufen!", "serif", False, INK, 20.5, 1.35),
    ("27 Tore: so viele fielen am 12. Spieltag — Elversberg gewann 5:2", "serif", False, INK, 20.5, 1.35),
], tsize=21)
f.head("JETZT ÜBEN", 25)
f.ex("A2", "Заполнение пропусков", "vierte", "20. Dezember",
     "Am Sonntag, dem 20. Dezember, ist der ___ Advent.", size=22, gap=6)
f.ex("A2", "Заполнение пропусков", "18. Dezember", "18. Dezember",
     "Das Halbfinale der Handball-EM ist am ___.", size=22, gap=6)
f.ex("A2", "Заполнение пропусков", "1. Januar 2027", "1. Januar 2027",
     "Die Pflegereform soll ab ___ gelten.", size=22, gap=6)
f.ex("A2", "Заполнение пропусков", "42", "42 голоса",
     "In Sachsen-Anhalt fehlen der AfD drei Stimmen zur Mehrheit von ___.", size=22, gap=6)
f.ex("B1", "Заполнение пропусков", "Leipzig", "Leipzig – Dortmund",
     "Das Topspiel am Samstag heißt ___ gegen Dortmund.", size=22, gap=6)
f.ex("B1", "Заполнение пропусков", "5:2", "Elversberg – Stuttgart 5:2",
     "Elversberg gewann gegen Stuttgart ___", size=22, gap=6)
f.end_report()

# ---- questions of the week (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "FRAGEN", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "DER WOCHE", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Die Fragen der Woche", 19, "sans", False, GREY)
gt = [
    ("„Pflege — was ändert sich?“", 250),
    ("„Sachsen-Anhalt — wer regiert?“", 226),
    ("„Handball — ins Finale?“", 196),
    ("„Bitcoin — Absturz?“", 158),
    ("„Glühwein — fünf Euro?“", 122),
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
    ("S.2", "Fahrplanwechsel & Baum", "A2"),
    ("S.3", "Vierter Advent & Glühwein", "A2→B1"),
    ("S.4", "Bundesliga & Handball", "B1"),
    ("S.5", "Bitcoin & Wrapped", "B1"),
    ("S.6", "Pflegereform & Rente", "B2"),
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
p.text(gx, my + 76, "« der Adventskranz »", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "Der Adventskranz: венок с четырьмя свечами. В четвёртое воскресенье Адвента горят все четыре.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "Подробнее на страницах 3 и 7.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1844, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "adventskranz4.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Der Adventskranz mit vier Kerzen: Am vierten Advent, dem 20. Dezember, brennen alle vier — das Licht ist dann am hellsten. (Seite 3)",
        "Foto: PHILIP János, 2015 — CC0")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-advent")
f2.head("EIN SONNTAG, ZWEI HÖHEPUNKTE", 22)
f2.para("Sonntag hell, Freitag wichtig: Erst entscheidet der Bundesrat über die Pflege, dann brennen vier Kerzen — und in Kattowitz fällt das Handball-Finale.", 22.5)
f2.para("Und am Freitag? Da beginnt auch der letzte Spieltag vor der Winterpause: Bayern gegen Bremen. Der Dezember kann beides: feiern und entscheiden.", 22.5)
f2.end_report()
# col 3 KURZ & GUT
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "KURZ & GUT", 24, "sans", True, OLIVE)
brefs = [
    ("PFLEGE", "Bundesrat am Freitag, 18. Dezember: Pflegereform und Haushaltsbegleitgesetz. (Seite 6)"),
    ("HANDBALL-EM", "Deutschland nach zwei Siegen in der Hauptrunde. Halbfinale Freitag, Finale Sonntag. (Seite 4)"),
    ("WRAPPED", "Spotify Wrapped 2026 ist da — seit Mittwoch, 2. Dezember. (Seite 5)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "BLITZQUIZ", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Прочитайте первую страницу и выберите правильный ответ　Ответы на странице 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Выбор ответа", "C", "20. Dezember",
      "Der vierte Advent ist am... A. 6. Dezember · B. 13. Dezember · C. 20. Dezember", size=22, gap=6)
qf.ex("A2", "Выбор ответа", "B", "18. Dezember",
      "Der Bundesrat entscheidet über die Pflege am... A. 11. Dezember · B. 18. Dezember · C. 20. Dezember", size=22, gap=6)
qf.ex("A2", "Выбор ответа", "B", "Leipzig – Dortmund",
      "Das Topspiel am Samstag heißt... A. Bayern – Bremen · B. Leipzig – Dortmund · C. Freiburg – Stuttgart", size=22, gap=6)
qf.ex("A2", "Выбор ответа", "A", "5:2",
      "Elversberg gewann gegen Stuttgart... A. 5:2 · B. 2:1 · C. 1:0", size=22, gap=6)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LIFE (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LEBEN", "Die Lucerna", "LEVEL A2　Fahrplanwechsel & Weihnachtsbaum")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Der Fahrplan wechselt — und der Baum wird teurer", 32)
f.byline("Von der Lucerna-Redaktion　Leseniveau: A2")
f.para("Am Sonntag, dem 13. Dezember, wechselt die Deutsche Bahn den Fahrplan. Auf ausgewählten Strecken gibt es schnellere Verbindungen: Hamburg–München dauert dann nur noch 5 Stunden und 20 Minuten — mit nur zwei Zwischenhalten. Auch mehr Züge ins Ausland fahren. Seit dem 7. Dezember sind außerdem Flixtrain-Verbindungen über DB-Kanäle buchbar.")
f.para("Und der Weihnachtsbaum? Rund 16 Millionen natürliche Weihnachtsbäume werden jedes Jahr in Deutschland verkauft. Für 2026 erwarten die Erzeugerverbände leicht höhere Preise: Die Nordmanntanne kostet 25 bis 33 Euro je laufendem Meter, die Blaufichte 17 bis 22 Euro. Auch Kerzen könnten in diesem Winter 30 bis 50 Prozent teurer werden.")
f.para("Gute Nachricht für die Geldbörse: Die Lebensmittelpreise stiegen im November nur moderat — vorläufig plus 0,8 Prozent zum Vorjahresmonat. Trotzdem bleibt Weihnachten teuer: Baum, Kerzen, Geschenke — alles zusammen kostet mehr als im letzten Jahr.")
f.para("Neu ab Mitte Dezember: der digitale Führerschein. Er soll in der kostenlosen i-Kfz-App des Kraftfahrt-Bundesamts verfügbar werden. Den Führerschein auf dem Handy dabei haben — das geht dann auch in Deutschland.")
f.para("Und die Weihnachtsferien? Sie beginnen am Montag, dem 21. Dezember — zuerst in Hamburg, Mecklenburg-Vorpommern, dem Saarland, Sachsen-Anhalt und Schleswig-Holstein. In zehn Ländern beginnen sie am 23. Dezember, in Bayern erst am 24. Dezember. Heiligabend ist am Donnerstag, dem 24. Dezember.")
f.para("Was macht man in dieser Woche? Auf den Markt gehen, den Baum kaufen, Geschenke suchen — und aufpassen: Der neue Fahrplan gilt ab Sonntag, und der vierte Advent ist schon am Sonntag, dem 20. Dezember.")
f.gloss("der Fahrplanwechsel: день, когда железная дорога вводит новое расписание · der Zwischenhalt: остановка по пути · je laufendem Meter: за метр длины · vorläufig: пока не окончательно · die Geldbörse: кошелёк.")
f.end_report()

# col 3: four boxes (hand-rolled; CORRECTED height formula — see W45 KIT §geometry)
ix = COLX[3]
zapf = ["Hamburg–München ab 13. Dezember: 5 Stunden 20 Minuten.",
        "Nur zwei Zwischenhalte — schneller als bisher.",
        "Flixtrain ab 7. Dezember über DB-Kanäle buchbar."]
sy3 = 200
sh = 45 + 33 * len(zapf) + 30.53 * sum(len(wrap(t, "serif", False, 21.5, CW - 44)) for t in zapf)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DER FAHRPLANWECHSEL", 24, "sans", True, OLIVE)
yy3 += 52
for t in zapf:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P2 col3 box1 ends", sy3 + sh)
sav = ["Rund 16 Millionen Weihnachtsbäume werden jedes Jahr verkauft.",
       "Nordmanntanne: 25 bis 33 Euro je Meter. Blaufichte: 17 bis 22 Euro.",
       "Kerzen könnten 30 bis 50 Prozent teurer werden."]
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
etvous = "А вы? Вы едете на поезде на рождественские каникулы? Вы покупаете настоящую ёлку — или искусственную? Напишите два предложения по-немецки!"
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
       "4. Advent — 20. Dezember: 4 Kerzen."]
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
dy = max(sy3 + sh + 26, 1545)  # below col-3 box4 AND below the P2 feature flow
# (bottom 1540): the flow's col-0 last line ("Jahr.", ink to y~1518.3) must be
# cleared by the full-width RECHNEN rule at dy-12. In the core the col-3 boxes
# were tall enough (dy 1550, rule 1538) to clear by luck; the shorter English
# UND SIE box pulled dy to 1519.6, rule 1507.6, cutting through "Jahr." (LINEX).
# Floor 1545 puts the rule at 1533 (~15 clear of the ink). A higher floor (1566)
# was tried first and overflowed the P2 exercises flow (tight page: the 395-unit
# match_set no longer fit col 3), so the floor stays at the minimum that clears.
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "RECHNEN WIR MAL", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Данные недели", 20, "sans", False, GREY, anchor="end")
lx = MX
ly = dy + 58
for line in [
    ("2 Meter Nordmanntanne: 2 × 25 Euro", "= 50 Euro (günstig) bis 66 Euro (teuer)"),
    ("2 Meter Blaufichte: 2 × 17 Euro", "= 34 Euro (günstig) bis 44 Euro (teuer)"),
    ("Kerzen: 10 Euro + 50 Prozent", "= 15 Euro — so teuer werden Kerzen"),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + text_w(line[0], "serif", True, 24) + 14, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 36
p.para(1090, ly - 108 + 22, "Achtung: Die Preise sind je laufendem Meter angegeben — ein Baum von zwei Metern kostet also das Doppelte. Die Weihnachtsferien beginnen zuerst am Montag, dem 21. Dezember.", 20.5, "serif", False, INK, RIGHT - 1090, 1.42)

# ---- P2 exercises ----
ey = dy + 250  # section content ends ~dy+230
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ÜBUNGEN　SEITE 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на странице 8", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　WELCHES DATUM?", 25)
e.bridge("Дополните данными из статьи.")
e.ex("A2", "Заполнение пропусков", "13. Dezember", "13. Dezember",
     "Der Fahrplanwechsel ist am ___.", instr="Дополните", size=22, gap=6)
e.ex("A2", "Заполнение пропусков", "21. Dezember", "21. Dezember",
     "Die Weihnachtsferien beginnen zuerst am ___.", instr="Дополните", size=22, gap=6)
e.ex("A2", "Заполнение пропусков", "24. Dezember", "24. Dezember",
     "Heiligabend ist am ___.", instr="Дополните", size=22, gap=6)
e.ex("A2", "Заполнение пропусков", "20. Dezember", "20. Dezember",
     "Der vierte Advent ist am ___.", instr="Дополните", size=22, gap=6)
e.ex("A2", "Заполнение пропусков", "7. Dezember", "7. Dezember",
     "Flixtrain ist seit dem ___ über DB-Kanäle buchbar.", instr="Дополните", size=22, gap=6)
e.head("B　RECHNEN", 25)
e.bridge("Посчитайте с числами из статьи.")
e.ex("A2", "Заполнение пропусков", "50", "2 × 25 = 50",
     "2 Meter Nordmanntanne (günstig): 2 × 25 = ___ Euro.", instr="Посчитайте", size=22, gap=6)
e.ex("A2", "Заполнение пропусков", "66", "2 × 33 = 66",
     "2 Meter Nordmanntanne (teuer): 2 × 33 = ___ Euro.", instr="Посчитайте", size=22, gap=6)
e.ex("A2", "Заполнение пропусков", "34", "2 × 17 = 34",
     "2 Meter Blaufichte (günstig): 2 × 17 = ___ Euro.", instr="Посчитайте", size=22, gap=6)
e.ex("B1", "Заполнение пропусков", "44", "2 × 22 = 44",
     "2 Meter Blaufichte (teuer): 2 × 22 = ___ Euro.", instr="Посчитайте", size=22, gap=6)
e.ex("B1", "Заполнение пропусков", "15", "10 + 50 % = 15",
     "Kerzen für 10 Euro + 50 Prozent = ___ Euro.", instr="Посчитайте", size=22, gap=6)
e.head("C　LESEVERSTEHEN", 25)
e.bridge("Выберите правильный ответ.")
e.ex("A2", "Выбор ответа", "B", "5 часов 20 минут",
     "Hamburg–München dauert ab 13. Dezember... A. 6 Stunden · B. 5 Stunden 20 Minuten · C. 4 Stunden", size=22, gap=6)
e.ex("A2", "Выбор ответа", "A", "16 миллионов",
     "Wie viele Weihnachtsbäume werden jedes Jahr verkauft? A. rund 16 Millionen · B. rund 6 Millionen · C. rund 60 Millionen", size=22, gap=6)
e.ex("A2", "Выбор ответа", "B", "0,8 процента",
     "Die Lebensmittelpreise stiegen im November um... A. 8 Prozent · B. 0,8 Prozent · C. 30 Prozent", size=22, gap=6)
e.ex("A2", "Выбор ответа", "C", "i-Kfz-App",
     "Der digitale Führerschein kommt in der... A. DB-App · B. Spotify-App · C. i-Kfz-App", size=22, gap=6)
e.head("D　DIE WÖRTER", 25)
e.match_set("A2", "Подберите слова",
            ["der Fahrplanwechsel", "der Zwischenhalt", "die Geldbörse", "vorläufig"],
            ["noch nicht endgültig",
             "der Tag, an dem die Bahn neue Zeiten einführt",
             "das Portemonnaie",
             "ein Halt auf dem Weg"],
            ["b", "d", "c", "a"],
            ["новое расписание: b", "остановка: d", "кошелёк: c", "не окончательно: a"],
            instr="Сопоставьте")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-leben.svg")
print("P2 saved, exercises so far:", len(REG))
