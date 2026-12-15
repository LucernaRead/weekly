# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1　FRONT PAGE (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL. 9", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "WEEKLY IN ENGLISH　Une fois par semaine　La vraie vie, en anglais", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WEEK OF DECEMBER 21 TO DECEMBER 27, 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "The Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "HEBDOMADAIRE ANGLAIS　VOL.9　BOXING DAY　HARRY POTTER", 36, "serif", True, OLIVE, anchor="middle", spacing=7)
p.text(975, 372, "TEXTES EN ANGLAIS　EXPLICATIONS EN FRANÇAIS — L’ÉDITION POUR LES LECTEURS FRANCOPHONES", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "BOXING DAY, FOUR COUNTRIES!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Football, cricket, sailing and ice hockey — all on Saturday, December 26.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "DECEMBER 26　One day, four sports", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Results in VOL.10", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "THE BIG STORY　À la une", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Boxing Day: One Day, Four Countries", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "By The Lucerna newsroom　Reading level: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("On Saturday, December 26, four countries play four different sports. In England, seven Premier League matches fill Boxing Day, from Aston Villa against Leeds at 12:30 to Newcastle against Manchester City at 8 p.m. Last season: one match. This season, the full day is back. One day, four countries, four sports.")
f.para("In Australia, the day starts in summer. At the Melbourne Cricket Ground, Australia play New Zealand in the Boxing Day Test, from December 26 to December 30. This is not the Ashes — there is no Ashes series this year. It is the third match of a four-Test series, and New Zealand's captain, Tom Latham, plays his 100th Test. New Zealand keeps Boxing Day too, in summer: the four countries are England, Australia, New Zealand and Canada, and Australia has two of the four sports.")
f.box("RESULTS — IN VOL.10", [
("Seven matches, Saturday, December 26. The scores are not known at press time; VOL.10 will report them. 【TO-FILL T2】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5, gap=8)
f.para("At 1 p.m. in Sydney, about a hundred yachts leave the harbour for Hobart, 628 nautical miles away. It is the 81st Sydney to Hobart race. In Edmonton, Canada's young ice hockey players open the World Juniors against Switzerland at 5 p.m. local time. Leftovers for lunch, sport all afternoon.")
f.para("Also this week: the solstice on Monday, December 21 (page 2), and Christmas Day on Friday, December 25, with songs and Harry Potter (page 3).")
f.box("NUMBER ONE — IN VOL.10", [
("Announced Friday, December 25, from 1 to 3 p.m. The winner is not known at press time; VOL.10 will report it. 【TO-FILL T1】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5, gap=8)
f.para("Why is it called Boxing Day? Nobody is sure. One story says servants opened their Christmas boxes — gifts of money and food — on the day after Christmas. Another story is about church boxes for the poor. British teams have played on December 26 for more than a hundred years. Christmas Day is for family; Boxing Day is for fresh air, leftovers and sport.")
f.bridge("Note : a fixture = un match sur la liste ; leftovers = les restes du dîner de Noël.", gap=6)
f.head("TRY IT NOW", 25, gap=6)
f.ex("A2", "Compléter la phrase", "Saturday", "Boxing Day, c’est samedi",
"Boxing Day is on ___, December 26.", size=19.5, gap=4)
f.ex("A2", "Compléter la phrase", "seven", "sept matchs de Premier League",
"There are ___ Premier League matches on Boxing Day.", size=19.5, gap=4)
f.ex("A2", "Compléter la phrase", "New Zealand", "Australie contre Nouvelle-Zélande",
"Australia play ___ in the Boxing Day Test.", size=19.5, gap=4)
f.ex("A2", "Compléter la phrase", "628", "628 milles nautiques jusqu’à Hobart",
"The yachts sail ___ nautical miles to Hobart.", size=19.5, gap=4)
f.ex("B1", "Compléter la phrase", "Switzerland", "le Canada joue contre la Suisse",
"Canada play ___ in Edmonton.", size=19.5, gap=4)
f.ex("B1", "Compléter la phrase", "Friday", "Noël, c’est vendredi",
"Christmas Day is on ___, December 25.", size=19.5, gap=4)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 668, fill=BOX)
p.text(gx + 22, gy + 40, "SEARCHES", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "OF THE WEEK", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Données d’exercice : lis les barres", 19, "sans", False, GREY)
gt = [
("boxing day fixtures", 250),
("christmas number one", 218),
("winter solstice", 186),
("sydney to hobart", 140),
("world juniors hockey", 108),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 86
p.text(gx + 22, byy + 16, "Données d’exercice pour cette leçon :", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "les barres montrent l’intérêt relatif,", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, "pas de vrais chiffres de recherche.", 19, "sans", False, GREY)

sy = 1280
p.rect(gx, sy, gw, 372, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN THIS ISSUE", 24, "sans", True, OLIVE)
som = [
("p.2", "The shortest day", "A2"),
("p.3", "Songs and Harry Potter", "A2→B1"),
("p.4", "Seven matches, one day", "B1"),
("p.5", "Young players, big ice", "B1"),
("p.6", "Winter here, summer there", "B2"),
("p.7", "Words of the week", "A2→B2"),
("p.8", "Exercises & answers", "all"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 72, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = 1652
p.text(gx, my + 24, "THE WORD OF THE WEEK", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "“fixture”", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "a match in the list. “Seven fixtures fill Boxing Day.”", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "Un fixture, c’est une date avec un match dessus.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1862, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "sydney.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
"Sydney Harbour in summer, with the bridge and the city behind the trees. On Boxing Day, the yachts leave this harbour for Hobart.",
"Dinkum — CC0, via Wikimedia Commons")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-clocks")
f2.head("ONE DAY, FOUR CLOCKS", 25)
f2.para("Melbourne starts at 10:30 in the morning. Sydney sails at 1 p.m. London kicks off at 12:30. Edmonton plays at 5 p.m.", 22.5)
f2.para("When Sydney sails, London is still in the night. One date, four clocks — and Christmas dinner is over.", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "IN BRIEF", 24, "sans", True, OLIVE)
brefs = [
("SOLSTICE", "Monday, December 21, is the shortest day of the year in Britain. (p. 2)"),
("HARRY POTTER", "Two episodes arrive on Christmas morning, Friday, December 25. (p. 3)"),
("DARTS", "The darts rest at Christmas, then play again on Sunday, December 27. (p. 5)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "LIGHTNING QUIZ", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lis la première page et choisis la bonne réponse. Réponses page 8.", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Choix multiple", "C", "Boxing Day, c’est le 26 déc.",
"Boxing Day is on... A. Dec 21　B. Dec 25　C. Dec 26", size=21)
qf.ex("A2", "Choix multiple", "B", "sept matchs de Premier League",
"Premier League matches on Boxing Day: ... A. one　B. seven　C. ten", size=21)
qf.ex("A2", "Choix multiple", "A", "Australie contre Nouvelle-Zélande",
"The Boxing Day Test is Australia against... A. New Zealand　B. England　C. India", size=21)
qf.ex("B1", "Choix multiple", "D", "les yachts naviguent vers Hobart",
"The yachts sail from Sydney to... A. Melbourne　B. Perth　C. Auckland　D. Hobart", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2　LIFE (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LIFE", "The Lucerna", "LEVEL A2　The shortest day")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("The Shortest Day — and Then the Light Comes Back", 32)
f.byline("By The Lucerna newsroom　Reading level: A2")
f.para("Monday, December 21, is the winter solstice in Britain — the shortest day of the year. The moment comes at 8:50 p.m. In London, the sun rises at about 8:04 in the morning and sets at about 3:53 in the afternoon: seven hours and forty-nine minutes of daylight. In Edinburgh there are only six hours and fifty-eight minutes. The shortest day is not the end of the light.")
f.para("On Tuesday morning, December 22, people go to Stonehenge to watch the sunrise after the solstice. English Heritage opens the stones free of charge. Parking had to be booked in advance and was already sold out at press time, so do not just turn up by car; the car park opens at 5:15 a.m. for booked cars, and the sun rises at about 8:09. It is cold and dark — then the sun comes up over the stones.")
f.para("The roads are busy too. Friday, December 18, is the busiest day on British roads, with about 24.9 million cars. From December 21 to December 23, more than 23 million cars are out every day. On Christmas Day there are no trains and no Eurostar. On Boxing Day, only a few trains run. Check before you travel — and book early.")
f.para("Christmas Day is on Friday, December 25. Because Boxing Day is a Saturday this year, Monday, December 28, is a bank holiday in Britain. In New Zealand, Christmas comes in summer: school holidays, red pōhutukawa flowers, lunch outside and a day at the beach. Same date, different season.")
f.box("THE CALENDAR", [
("Dec 21 — winter solstice, the shortest day　Dec 22 — sunrise at Stonehenge", "serif", False, INK, 21.5, 1.4),
("Dec 25 — Christmas Day, Friday　Dec 26 — Boxing Day, Saturday　Dec 28 — bank holiday", "serif", False, INK, 21.5, 1.4),
])
f.head("WHAT IS ON THIS WEEK?", 25)
f.para("On Christmas Day: the Number One at lunchtime, the King's Speech at 3 p.m., Harry Potter in the morning. Page 3 has the day.", 23.5)
f.para("How do you say it? “The days get longer after December 21.” is the sentence of the week. Then try the Christmas phrases below: three things to say this week.", 23.5)
f.gloss("the solstice = le jour le plus court de l’année ; daylight = la lumière du jour ; a bank holiday = un jour férié.")
f.end_report()

ix = COLX[3]
image(p, "stonehenge.jpg", ix, 200, CW, 440)
cy3 = caption(p, ix, 640, CW, "Stonehenge in Wiltshire, in winter sun. On Tuesday morning, people watch the first sunrise after the solstice here.",
"Tristan J. Wilson — CC0, via Wikimedia Commons")
sav = ["In London, the shortest day has seven hours and forty-nine minutes of daylight.",
"Christmas Day is on a Friday this year — December 25.",
"Monday, December 28, is a bank holiday because Boxing Day is a Saturday."]
sy3 = cy3 + 24
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in sav) + 14
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DID YOU KNOW?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "Que feras-tu le jour le plus court ? Regarderas-tu le lever du soleil, cuisineras-tu en famille ou liras-tu un livre ? Écris trois phrases en anglais pour VOL.10."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "AND YOU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P2 col3 ends", ey3 + eh)

dy = 1540
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "SAY IT: SEE YOU AFTER THE HOLIDAYS!", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Trois phrases à dire cette semaine", 20, "sans", False, GREY, anchor="end")

def phrase_panel(cx, label, sub, w=280):
    p.rect(cx - w // 2, dy + 66, w, 132, fill="#f0eee5")
    p.text(cx, dy + 126, label, 20, "serif", True, INK, anchor="middle")
    p.text(cx, dy + 168, sub, 20, "sans", False, GREY, anchor="middle")

phrase_panel(299, "Merry Christmas!", "à dire en décembre")
phrase_panel(750, "See you after the holidays!", "after the holidays = en janvier", w=380)
phrase_panel(1200, "Happy Boxing Day!", "le 26 décembre")
lx = 1370
ly = dy + 66
for line in [
    ("the solstice", "= le jour le plus court"),
    ("daylight", "= la lumière du jour"),
    ("sunrise", "= quand le soleil se lève"),
    ("leftovers", "= les restes du dîner"),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + 150, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 36

ey = dy + 265
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCISES", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8. Cherche-les par numéro de question.", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　THE DATE", 25, gap=11)
e.bridge("Complète les phrases avec le jour de la semaine.", gap=7)
e.ex("A2", "Compléter la phrase", "Monday", "le solstice, c’est lundi",
"The winter solstice is on ___, December 21.", instr="Complète", size=20.5, gap=9)
e.ex("A2", "Compléter la phrase", "Tuesday", "le lever du soleil à Stonehenge, mardi",
"People watch the sunrise on ___, December 22.", instr="Complète", size=20.5, gap=9)
e.ex("A2", "Compléter la phrase", "Friday", "Noël, c’est vendredi",
"Christmas Day is on ___, December 25.", instr="Complète", size=20.5, gap=9)
e.ex("A2", "Compléter la phrase", "Saturday", "Boxing Day, c’est samedi",
"Boxing Day is on ___, December 26.", instr="Complète", size=20.5, gap=9)
e.ex("A2", "Compléter la phrase", "Monday", "le jour férié, c’est lundi",
"The bank holiday is on ___, December 28.", instr="Complète", size=20.5, gap=9)
e.head("B　WILL", 25, gap=11)
e.bridge("Réécris avec will + verbe (les promesses et les choses qui vont arriver).", gap=7)
e.ex("A2", "Réécrire", "The days will get longer after December 21.", "get → will get",
"The days (get) longer after December 21. → ___", instr="Réécrire", size=21.5, gap=9)
e.ex("A2", "Réécrire", "The sun will rise at about 8:09.", "rise → will rise",
"The sun (rise) at about 8:09. → ___", instr="Réécrire", size=21.5, gap=9)
e.ex("A2", "Réécrire", "We will watch the sunrise at Stonehenge.", "watch → will watch",
"We (watch) the sunrise at Stonehenge. → ___", instr="Réécrire", size=21.5, gap=9)
e.ex("B1", "Réécrire", "Will it snow on Christmas Day?", "question : will d’abord",
"It (snow) on Christmas Day? → ___", instr="Réécrire", size=21.5, gap=9)
e.head("C　COMPREHENSION", 25, gap=11)
e.bridge("Lis l’article de la page 2 et choisis la bonne réponse.", gap=7)
e.ex("A2", "Choix multiple", "B", "le solstice, c’est le 21 déc.",
"The winter solstice is on... A. Tue, Dec 22　B. Mon, Dec 21　C. Fri, Dec 25", size=20.5, gap=9)
e.ex("A2", "Choix multiple", "A", "jour à Londres : 7 h 49",
"London daylight on the shortest day: ... A. 7 hours 49 minutes　B. 6 hours 58 minutes　C. 12 hours", size=20.5, gap=9)
e.ex("A2", "Choix multiple", "C", "pas de trains le jour de Noël",
"On Christmas Day there are... A. many trains　B. night trains　C. no trains", size=20.5, gap=9)
e.ex("A2", "Choix multiple", "B", "le 28 déc. est férié",
"Monday, December 28, is... A. Christmas Day　B. a bank holiday　C. the solstice", size=20.5, gap=9)
e.head("D　THE WORDS", 25, gap=11)
e.match_set("A2", "Associer les mots",
["the solstice", "daylight", "sunrise", "leftovers"],
["food left from dinner",
"when the sun comes up",
"the shortest day of the year",
"the light of the day"],
["c", "d", "b", "a"],
["solstice c", "daylight d", "sunrise b", "leftovers a"],
instr="Associer les mots", gap=10)
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
