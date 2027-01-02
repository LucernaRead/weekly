# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · VOORPAGINA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL.10", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "ELKE WEEK IN HET NEDERLANDS　РАЗ В НЕДЕЛЮ", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WEEK VAN 28 DECEMBER 2026 TOT EN MET 3 JANUARI 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "De Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "НИДЕРЛАНДСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.10　OUD EN NIEUW", 36, "serif", True, OLIVE, anchor="middle", spacing=8)
p.text(975, 372, "ТЕКСТ НА НИДЕРЛАНДСКОМ　ПОЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "EEN NIEUW JAAR, ZONDER EIGEN VUURWERK!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Sterretjes mogen, pijlen niet. En op 1 januari duikt Nederland het koude water in.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Первый Новый год без своих фейерверков", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "На этой неделе: шоу　Заплыв　Финалы на льду", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
# "Het eerste oud en nieuw zonder eigen vuurwerk" = 38 non-whitespace chars, within LIMITS.headline 56.
hy = 590
p.text(MX, hy + 26, "HET NIEUWS　Главная тема", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Het eerste oud en nieuw zonder eigen vuurwerk", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Van de redactie van De Lucerna　Leesniveau: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Dit jaar steekt Nederland zelf geen vuurwerk af. Donderdag 31 december is oudejaarsavond, de eerste jaarwisseling met het landelijke vuurwerkverbod. Sinds 1 augustus 2026 mag je als particulier geen F2-, F3- en F4-vuurwerk meer kopen, bezitten of afsteken.")
f.para("Wat mag nog wel? Alleen het lichtste vuurwerk, categorie F1: sterretjes, knalerwten en kleine fonteintjes. Dat mag het hele jaar door, vanaf 12 jaar. Vuurpijlen en rotjes zijn verboden.")
f.para("Kijken mag nog steeds. In Rotterdam is er bij de Erasmusbrug «Het Nationale Vuurwerk», een professionele show. In Amsterdam is er op het Museumplein «Electric Fireworks»: een gratis licht- en lasershow. Ook Utrecht, Tilburg en Den Haag hebben een show in de stad.")
f.para("En de volgende ochtend? Vrijdag 1 januari om 12:00 uur is de Nieuwjaarsduik in Scheveningen: duizenden mensen rennen met een oranje muts de koude zee in. Daarna is er erwtensoep.")
f.para("Hoe de avond echt was: de politie meldde beduidend minder meldingen en incidenten dan vorig jaar, maar wel honderden aanhoudingen — meer dan in eerdere jaren. In Oldenzaal overleed een 40-jarige man door zwaar vuurwerk.")
f.bridge("jaarwisseling переход года · vuurwerkverbod запрет фейерверков · sterretjes бенгальские огни · Nieuwjaarsduik заплыв 1 января.")
f.box("DE WEEK IN CIJFERS　В цифрах", [
    ("31 — december: oudejaarsavond, de eerste zonder eigen vuurwerk (31 декабря)", "serif", False, INK, 20, 1.35),
    ("12 — jaar: vanaf deze leeftijd mag F1-vuurwerk, zoals sterretjes (F1 с 12 лет)", "serif", False, INK, 20, 1.35),
    ("1 — januari 12:00 uur: Nieuwjaarsduik in Scheveningen (заплыв в 12:00)", "serif", False, INK, 20, 1.35),
    ("3 — januari 21:00 uur: finale van het WK darts (финал в 21:00)", "serif", False, INK, 20, 1.35),
])
f.head("NU JIJ　Теперь вы", 25)
f.ex("A2", "Дополните предложение", "31", "Канун Нового года — четверг, 31 декабря",
     "Oudejaarsavond is op donderdag ___ december.", size=19.5, gap=6)
f.ex("A2", "Дополните предложение", "1", "Запрет действует с 1 августа 2026 года",
     "Het vuurwerkverbod geldt sinds ___ augustus 2026.", size=19.5, gap=6)
f.ex("A2", "Дополните предложение", "F1", "Разрешены только фейерверки категории F1",
     "Alleen vuurwerk van categorie ___ mag nog, zoals sterretjes.", size=19.5, gap=6)
f.ex("A2", "Дополните предложение", "Erasmusbrug", "Шоу в Роттердаме — у моста Эразма",
     "In Rotterdam is de grote show bij de ___.", size=19.5, gap=6)
f.ex("A2", "Дополните предложение", "12:00", "Новогодний заплыв — 1 января в 12:00",
     "De Nieuwjaarsduik begint op 1 januari om ___ uur.", size=19.5, gap=6)
f.ex("B1", "Дополните предложение", "Museumplein", "Световое шоу — на Museumplein",
     "In Amsterdam is de lichtshow op het ___.", size=19.5, gap=6)
f.end_report()

# ---- deze week agenda (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "DEZE WEEK", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "　Неделя по дням", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Agenda van de week　Главное за неделю", 19, "sans", False, GREY)
gt = [
    ("MA 28", "NK schaatsen: finales"),
    ("DO 31", "Oudejaarsavond"),
    ("VR 1", "Nieuwjaarsduik 12:00"),
    ("ZA 2", "Wie is de Mol? 20:30"),
    ("ZO 3", "WK darts: finale 21:00"),
]
byy = gy + 150
for i, (lab, vol) in enumerate(gt):
    p.text(gx + 22, byy + 22, lab, 20, "serif", True, OLIVE)
    p.text(gx + 110, byy + 22, vol, 20, "serif", False, INK)
    byy += 62
p.text(gx + 22, byy + 16, "Alle data en tijden staan ook", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "in de artikelen op pagina 2–6.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, "Неделя по дням: статьи на с. 2–6", 19, "sans", False, GREY)

# ---- inhoud (col 3) ----
sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN DEZE EDITIE　В этом выпуске", 24, "sans", True, OLIVE)
som = [
    ("Pag. 2", "Oliebollen en carbid", "A2"),
    ("Pag. 3", "Cabaret en Top 2000", "A2→B1"),
    ("Pag. 4", "Finales op ijs en bord", "B1"),
    ("Pag. 5", "Wie is de Mol?", "B1"),
    ("Pag. 6", "De wet en het lot", "B2"),
    ("Pag. 7", "Mogen en moeten", "A2→B2"),
    ("Pag. 8", "Oefeningen en antwoorden", "alle"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 102, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- woord van de week (col 3) ----
my = 1652
p.text(gx, my + 24, "HET WOORD VAN DE WEEK", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "«sterretjes»", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "klein vuurwerk dat vonken geeft; het mag nog wel, vanaf 12 jaar.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 26, "Бенгальские огни: маленький фейерверк с искрами, разрешён с 12 лет.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1853, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "gracht-winter.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Een bevroren gracht in Amsterdam (archiefbeeld). Op oudejaarsavond is er op het Museumplein een lichtshow in plaats van eigen vuurwerk. (meer op pagina 6)",
        "Foto: Hans Peters / Anefo, Nationaal Archief — CC0")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-extra")
f2.head("WAT IS DE NIEUWJAARSDUIK?", 25)
f2.para("Op 1 januari om 12:00 uur rennen duizenden mensen in Scheveningen de zee in, met een oranje muts op.", 22.5)
f2.para("Het water is koud, de soep daarna is warm: erwtensoep voor iedereen die meedoet.", 22.5)
f2.end_report()
# col 3 IN HET KORT
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN HET KORT　Коротко", 24, "sans", True, OLIVE)
brefs = [
    ("SERIOUS REQUEST · P.3", "Het Glazen Huis sloot donderdag 24 december om 20:00 uur. De eindstand: 18.647.121 euro voor de Nederlandse Brandwonden Stichting."),
    ("TOP 2000 · P.3", "Het laatste uur: donderdag 23:00–00:00 uur, van nummer 9 naar nummer 1."),
    ("SCHAATSEN · P.4", "Maandag 28 december zijn de finales van het NK in Thialf."),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- quiz bliksem ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "BLIKSEMQUIZ　Блиц-опрос", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Прочитайте первую полосу и выберите　Ответы на с. 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Выбор ответа", "B", "Канун Нового года — 31 декабря",
     "Oudejaarsavond is op... A. 25 december · B. 31 december · C. 1 januari", size=21)
qf.ex("A2", "Выбор ответа", "A", "Бенгальские огни ещё разрешены",
     "Wat mag nog wel? A. sterretjes · B. vuurpijlen · C. rotjes", size=21)
qf.ex("A2", "Выбор ответа", "B", "Новогодний заплыв — в Схевенингене",
     "De Nieuwjaarsduik is in... A. Rotterdam · B. Scheveningen · C. Utrecht", size=21)
qf.ex("A2", "Выбор ответа", "C", "Финал ЧМ по дартсу — 3 января в 21:00",
     "De finale van het WK darts is op... A. 28 december · B. 31 december · C. 3 januari", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-voorpagina.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LEVEN (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LEVEN　Жизнь", "De Lucerna", "NIVEAU A2　Oliebollen, carbid en de laatste vakantiedagen　Олиболлены, карбид и конец каникул")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("In de rij voor oliebollen", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2")
f.para("Donderdag 31 december is oudejaarsdag. Het is geen officiële feestdag, maar bijna iedereen is vrij of werkt kort. Vrijdag 1 januari, Nieuwjaarsdag, is wel een officiële feestdag. Omdat 1 januari dit jaar een vrijdag is, duurt het weekend extra lang.")
f.para("Wat eet Nederland op oudejaarsdag? Oliebollen! Dat zijn ronde bollen van deeg, gebakken in hete olie, met poedersuiker erop. Er zijn oliebollen zonder vulling en oliebollen met krenten en rozijnen. Ook appelflappen horen erbij: bladerdeeg met appel en kaneel.")
f.para("Op 30 en 31 december staat er een lange rij bij de oliebollenkraam en bij de bakker. Veel bakkers bakken alleen op die twee dagen oliebollen — bestellen is slim, want in de middag is alles vaak op. Bij één bakkerij kostte een oliebol dit jaar 1,50 euro; tien stuks kosten daar 14 euro. Dat is één bakkerij, geen landelijke prijs.")
f.para("In het oosten en noorden van het land hoor je op oudejaarsdag een ander geluid: carbidschieten. In een melkbus gaat carbid met water; het gas dat ontstaat, wordt aangestoken en de bal vliegt met een harde knal weg. Carbid is geen vuurwerk, dus het valt niet onder het landelijke vuurwerkverbod. Elke gemeente maakt eigen regels: vaak mag het op 31 december vanaf 10:00 uur, buiten de bebouwde kom, en je moet het vooraf melden.")
f.para("En dan is er nog het lot: op 31 december is de Oudejaarstrekking van de Staatsloterij. De hoofdprijs is 30 miljoen euro voor een heel lot; een half lot wint de helft. De uitslag: de hoofdprijs viel op twee halve loten met nummer CD 60869, verkocht in Delft en Utrecht. Beide winnaars krijgen 15 miljoen euro. Veel families kopen samen één lot en kijken om middernacht naar de nummers.")
f.para("De kerstvakantie van de scholen loopt tot en met zondag 3 januari. Maandag 4 januari begint de school weer, in het hele land tegelijk. Zondag is dus de laatste vakantiedag: oliebollen opeten, de Top 2000 is voorbij, en vroeg naar bed — of toch nog even schaatsen kijken (pagina 4).")
f.para("Kortom: woensdag en donderdag in de rij voor oliebollen, donderdagmiddag carbid in het oosten, donderdagavond sterretjes en een show in de stad — en vrijdag om 12:00 uur de zee in (pagina 1).")
f.para("De regels verschillen per gemeente: in Zutphen melden tot en met 28 december, in Hof van Twente op 31 december van 10:00 tot 16:00 uur zonder melding, op Terschelling alleen op twee plekken.")
f.para("Na middernacht is het rustig op straat. Op 1 januari slaapt Nederland uit, kijkt naar de Nieuwjaarsduik en eet erwtensoep: dikke soep met erwten en worst. En dan beginnen de goede voornemens (pagina 5).")
f.head("DRIE DINGEN VOOR OUDJAAR", 23)
f.para("Eén: bestel oliebollen op tijd — in de middag zijn ze op. Twee: sterretjes mogen, pijlen niet. Drie: kijk om middernacht naar de show in je stad, of naar de uitslag van de loterij.")
f.box("ZO ONTHOUD JE HET　Запомните", [
    ("«Op 31 december eten we oliebollen, om middernacht kijken we naar het licht — en op 1 januari duiken we de zee in.»", "serif", False, INK, 21.5, 1.4),
])
f.gloss("oliebol пончик · poedersuiker сахарная пудра · carbidschieten стрельба карбидом · melkbus бидон · loterij лотерея.")
f.end_report()

# col 3: image + facts + en jij (sequential, measured)
ix = COLX[3]
image(p, "oliebollen.jpg", ix, 200, CW, 272)
cy3 = caption(p, ix, 472, CW, "Een bakker met een blad vol oliebollen (archiefbeeld). Op 30 en 31 december staat er overal een rij.",
              "Foto: Rob Bogaerts / Anefo, Nationaal Archief — CC0")
facts = ["Oudejaarsdag: donderdag 31 december. Geen officiële feestdag.",
         "Nieuwjaarsdag: vrijdag 1 januari. Wel een officiële feestdag.",
         "Carbidschieten: vaak vanaf 10:00 uur, regels per gemeente.",
         "Kerstvakantie tot en met zondag 3 januari; school vanaf maandag 4 januari."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 84
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "WIST JE DAT?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Wat eet jij op oudejaarsavond — oliebollen, of iets anders? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie: de mooiste komen in VOL.11 (pagina 7, «Brieven van lezers»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Что вы едите в канун Нового года — олиболлены или что-то другое? Напишите два предложения по-нидерландски и пришлите нам.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　А вы?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Что вы едите в канун Нового года — олиболлены или что-то другое? Напишите два предложения по-нидерландски и пришлите нам.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- vier woorden row: 4 boxes ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "OUD EN NIEUW IN VIER WOORDEN　Четыре ключевых слова", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Wat hoort bij oud en nieuw in Nederland?　Что относится к нидерландскому Новому году?", 20, "sans", False, GREY, anchor="end")
codes = [
    ("ETEN", "de oliebollen", "Олиболлены: сахарная пудра, очередь"),
    ("KNAL", "het carbidschieten", "Стрельба карбидом: традиция востока и севера"),
    ("LICHT", "de sterretjes", "Бенгальские огни: F1, ещё можно"),
    ("WATER", "de Nieuwjaarsduik", "Заплыв: 1 января в полдень — в море"),
]
for i, (t, lab, cn) in enumerate(codes):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 110, t, 32, "serif", True, OLIVE)
    lx = bx + 22 + text_w(t, "serif", True, 32) + 14
    lw = bx + CW - 22 - lx
    yy = p.para(lx, dy + 92, lab, 21.5, "serif", False, INK, lw, 1.36)
    p.para(lx, yy + 20, cn, 19, "sans", False, GREY, lw, 1.3)
p.para(MX, dy + 234, "Let op: carbid is geen vuurwerk. De regels verschillen per gemeente — vraag het na in je eigen gemeente. Meer over de wet lees je op pagina 6.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Упражнения, с. 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на с. 8　Уровни перемешаны; ищите по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Статья на с. 2: выберите верный ответ.")
e.ex("A2", "Выбор ответа", "B", "Новый год — пятница, 1 января, официальный праздник",
     "Nieuwjaarsdag is op... A. 31 december · B. 1 januari · C. 3 januari", size=20, gap=8)
e.ex("A2", "Выбор ответа", "A", "На олиболленах — сахарная пудра",
     "Op oliebollen zit... A. poedersuiker · B. kaas · C. chocolade", size=20, gap=8)
e.ex("A2", "Выбор ответа", "B", "Стрельба карбидом вне запрета фейерверков",
     "Carbidschieten... A. is verboden in heel Nederland · B. valt niet onder het vuurwerkverbod · C. mag alleen in Amsterdam", size=20, gap=8)
e.ex("A2", "Выбор ответа", "C", "Главный приз за целый билет — 30 млн евро",
     "De hoofdprijs van de Oudejaarstrekking is... A. 3 miljoen euro · B. 15 miljoen euro · C. 30 miljoen euro", size=20, gap=8)
e.ex("A2", "Выбор ответа", "B", "Школа начинается в понедельник, 4 января",
     "De school begint weer op... A. zondag 3 januari · B. maandag 4 januari · C. vrijdag 8 januari", size=20, gap=8)
e.head("B　WOORDEN", 25)
e.bridge("Заполните пропуски словами со с. 2.")
e.ex("A2", "Дополните предложение", "oliebollen", "oliebollen = олиболлены (пончики)",
     "Op oudejaarsdag eten we ___ met poedersuiker.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополните предложение", "melkbus", "melkbus = молочный бидон",
     "Bij carbidschieten gaat het carbid in een ___.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополните предложение", "poedersuiker", "poedersuiker = сахарная пудра",
     "Er zit witte ___ op de oliebollen.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополните предложение", "kerstvakantie", "kerstvakantie = рождественские каникулы",
     "Tot en met 3 januari is de ___ van de scholen.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополните предложение", "loterij", "loterij = лотерея",
     "De Oudejaarstrekking is van de Staats___.", instr="Заполните пропуск", size=20, gap=8)
e.head("C　CIJFERS", 25)
e.bridge("Числа со с. 2: заполните пропуски.")
e.ex("A2", "Дополните предложение", "10:00", "Стрельба карбидом обычно разрешена с 10:00",
     "Carbidschieten mag vaak vanaf ___ uur.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополните предложение", "30", "Главный приз — 30 млн евро",
     "De hoofdprijs is ___ miljoen euro.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополните предложение", "1,50", "Один олибол в той пекарне — 1,50 евро",
     "Bij één bakkerij kost een oliebol ___ euro.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополните предложение", "3", "Каникулы по 3 января включительно",
     "De kerstvakantie duurt tot en met ___ januari.", instr="Заполните пропуск", size=20, gap=8)
e.head("D　WOORDEN", 25)
e.match_set("A2", "Подберите слова",
            ["de oliebol", "het carbidschieten", "de poedersuiker", "de Nieuwjaarsduik"],
            ["met een harde knal een bal uit een melkbus schieten",
             "op 1 januari om 12:00 uur de koude zee in rennen",
             "een ronde bol van deeg, gebakken in hete olie",
             "wit poeder dat je over oliebollen strooit"],
            ["c", "a", "d", "b"],
            ["oliebol = олибол (пончик) c", "carbidschieten = стрельба карбидом a", "poedersuiker = сахарная пудра d", "Nieuwjaarsduik = новогодний заплыв b"],
            instr="Сопоставьте слова")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-leven.svg")
print("P2 saved, exercises so far:", len(REG))
