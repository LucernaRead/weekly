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
p.text(MX, 92, "VOL.9", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "ELKE WEEK IN HET NEDERLANDS　РАЗ В НЕДЕЛЮ", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WEEK VAN 21 DECEMBER TOT EN MET 27 DECEMBER 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "De Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "НИДЕРЛАНДСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.9　RADIO　TOP 2000", 36, "serif", True, OLIVE, anchor="middle", spacing=8)
p.text(975, 372, "ТЕКСТ НА НИДЕРЛАНДСКОМ　ПОЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# band
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "EEN WEEK VOL RADIO!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Het Glazen Huis sluit donderdag, de Top 2000 begint vrijdag.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Рождество под радио", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "На этой неделе: десятка Top 2000　Итоги 16-го тура", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
# "Van Glazen Huis naar Top 2000" = 24 non-whitespace characters, within LIMITS.headline 56.
hy = 590
p.text(MX, hy + 26, "HET NIEUWS　Главная тема", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Van Glazen Huis naar Top 2000", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Van de redactie van De Lucerna　Leesniveau: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Nederland luistert de kerst door. Donderdag 24 december om 20:00 uur sluit het Glazen Huis in Arnhem. Diezelfde avond om 23:00 uur is de Openingsshow van de Top 2000 op NPO 1 — en om middernacht, vrijdag 25 december om 00:00 uur, begint de lijst zelf.")
f.para("Eerst de liefdadigheid: van vrijdag 18 tot donderdag 24 december maken de dj\u2019s Barend van Deelen, Wijnand Speelman en Nellie Benner 24 uur per dag radio in het Glazen Huis op de Markt in Arnhem. Het geld gaat naar de Nederlandse Brandwonden Stichting.")
f.para("Daarna de lijst: de 28e Top 2000 van NPO Radio 2. De top 10 is bekend sinds maandag 7 december en de hele lijst sinds maandag 14 december (pagina 3). Queen staat met «Bohemian Rhapsody» voor de 23e keer op nummer 1. De verrassing is «Jolene» van Dolly Parton: van plek 98 naar plek 10.")
f.para("Het eerste liedje hoor je om middernacht: nummer 2000 is «Touch Me» van The Doors. Tim Op het Broek trapt af; dertien dj\u2019s presenteren de lijst tot oudejaarsavond.")
f.para("Eerst een week doneren, daarna een week meezingen. De eindstand hoor je donderdag om 20:00 uur. 【TO-FILL T1 — eindstand Serious Request, 24 december 20:00 uur, NPO 3FM】")
f.bridge("Прим. | het Glazen Huis «Стеклянный дом» (благотворительная радиостудия) · de eindstand итог сборов · doneren жертвовать · meezingen подпевать.")
f.box("DE WEEK IN CIJFERS　В цифрах", [
    ("24 — december 20:00 uur: het Glazen Huis sluit (24 дек. в 20:00 закрывается)", "serif", False, INK, 20, 1.35),
    ("25 — december 00:00 uur: de Top 2000 begint (25 дек. в полночь — старт эфира)", "serif", False, INK, 20, 1.35),
    ("23 — keer nummer 1 voor «Bohemian Rhapsody» (№ 1 в 23-й раз)", "serif", False, INK, 20, 1.35),
    ("88 — plekken stijgt «Jolene»: van 98 naar 10 (поднялась на 88 мест)", "serif", False, INK, 20, 1.35),
])
f.head("NU JIJ　Теперь вы", 25)
f.ex("A2", "Дополните предложение", "24", "«Стеклянный дом» закрывается 24 декабря в 20:00",
     "Het Glazen Huis sluit op ___ december om 20:00 uur.", size=19.5, gap=6)
f.ex("A2", "Дополните предложение", "25", "Top 2000 стартует 25 декабря в полночь",
     "De Top 2000 begint op ___ december om 00:00 uur.", size=19.5, gap=6)
f.ex("A2", "Дополните предложение", "Brandwonden", "Сборы — Нидерландскому фонду помощи при ожогах",
     "Het geld gaat naar de Nederlandse ___ Stichting.", size=19.5, gap=6)
f.ex("A2", "Дополните предложение", "23", "Bohemian Rhapsody — № 1 в 23-й раз",
     "«Bohemian Rhapsody» staat voor de ___e keer op nummer 1.", size=19.5, gap=6)
f.ex("A2", "Дополните предложение", "98", "Jolene поднялась с 98-го места на 10-е",
     "«Jolene» stijgt van plek ___ naar plek 10.", size=19.5, gap=6)
f.ex("B1", "Дополните предложение", "Touch Me", "№ 2000 — Touch Me группы The Doors",
     "Nummer 2000 is «___» van The Doors.", size=19.5, gap=6)
f.end_report()

# ---- deze week agenda (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "DEZE WEEK", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "　Неделя по дням", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Agenda van de week　Главное за неделю", 19, "sans", False, GREY)
gt = [
    ("MA 21", "Winterzonnewende 21:50"),
    ("DI 22", "WK darts: tweede ronde"),
    ("WO 23", "WK darts: laatste dag ronde 2"),
    ("DO 24", "Glazen Huis sluit 20:00"),
    ("VR 25", "Top 2000 begint 00:00"),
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
    ("Pag. 2", "Kerst aan tafel", "A2"),
    ("Pag. 3", "Top 2000: de top 10", "A2→B1"),
    ("Pag. 4", "Schaatsen en voetbal", "B1"),
    ("Pag. 5", "Efteling en radio", "B1"),
    ("Pag. 6", "Vuurwerkverbod", "B2"),
    ("Pag. 7", "Rangtelwoorden", "A2→B2"),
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
p.text(gx, my + 76, "«het Glazen Huis»", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "een glazen radiostudio waar dj\u2019s een week radio maken voor een goed doel.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 26, "«Стеклянный дом»: благотворительная радиостудия на неделю.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1853, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "gracht.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Een boot in een Amsterdamse gracht. Binnen staat de radio aan: eerst Serious Request, daarna de Top 2000. (meer op pagina 3)",
        "Foto: W. Punt / Anefo, Nationaal Archief — CC0")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-extra")
f2.head("WAT IS DE TOP 2000?", 25)
f2.para("De Top 2000 is een lijst van 2000 liedjes, gekozen door luisteraars van NPO Radio 2.", 22.5)
f2.para("De lijst klinkt van eerste kerstdag tot oudejaarsavond: van nummer 2000 naar nummer 1.", 22.5)
f2.end_report()
# col 3 IN HET KORT
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN HET KORT　Коротко", 24, "sans", True, OLIVE)
brefs = [
    ("BELASTINGPLAN · P.6", "De Eerste Kamer stemde dinsdag 15 december. 【TO-FILL T2 — uitslag stemming Belastingplan, eerstekamer.nl】"),
    ("VOETBAL · P.4", "Speelronde 16: Groningen – Feyenoord werd 6–5. Alle uitslagen op pagina 4."),
    ("SCHAATSEN · P.4", "NK Allround & Sprint begint zondag 27 december in Thialf."),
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
qf.ex("A2", "Выбор ответа", "B", "«Стеклянный дом» закрывается 24 декабря в 20:00",
      "Het Glazen Huis sluit op... A. 23 december · B. 24 december · C. 25 december", size=21)
qf.ex("A2", "Выбор ответа", "B", "Top 2000 стартует 25 декабря в полночь",
      "De Top 2000 begint op... A. 24 december, 20:00 uur · B. 25 december, 00:00 uur · C. 31 december", size=21)
qf.ex("A2", "Выбор ответа", "A", "№ 1 — Bohemian Rhapsody",
      "Op nummer 1 staat... A. «Bohemian Rhapsody» · B. «Jolene» · C. «Avond»", size=21)
qf.ex("A2", "Выбор ответа", "B", "Jolene поднялась на 10-е место",
      "«Jolene» staat nu op plek... A. 98 · B. 10 · C. 1", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-voorpagina.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LEVEN (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LEVEN　Жизнь", "De Lucerna", "NIVEAU A2　Kerst aan tafel en de kortste dag　Рождество за столом и самый короткий день")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Twee kerstdagen, één lange tafel", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2")
f.para("Vrijdag 25 december is het Eerste Kerstdag en zaterdag 26 december Tweede Kerstdag. Allebei zijn het officiële feestdagen. Donderdag 24 december, kerstavond, is dat niet — maar de meeste winkels sluiten die dag om 19:00 uur.")
f.para("De kerstvakantie van de scholen loopt van zaterdag 19 december tot en met zondag 3 januari, in het hele land tegelijk. Maandag 4 januari begint de school weer. Twee vrije dagen plus vakantie: veel gezinnen eten op eerste kerstdag bij de ene familie en op tweede kerstdag bij de andere.")
f.para("Wat staat er op tafel? In Nederland is dat vaak gourmetten: iedereen zit rond een elektrisch gourmetstel en bakt in een klein pannetje zijn eigen stukjes vlees, vis en groente. Het eten duurt uren — dat is juist de bedoeling. Erbij horen kerststol, een brood met vruchten en amandelspijs, en kerstkransjes, koekjes in de vorm van een krans. Cadeaus zijn in Nederland vooral iets van Sinterklaas op 5 december; met Kerstmis draait het om samen eten.")
f.para("Maandag 21 december is de kortste dag van het jaar. Om 21:50 uur is de winterzonnewende. In Amsterdam komt de zon op om 08:48 uur en gaat hij onder om 16:29 uur: 7 uur en 41 minuten licht. Daarna worden de dagen weer langer — eerst heel langzaam, met minder dan een halve minuut per dag.")
f.para("Boodschappen doen? Naar verwachting zijn woensdag 23 en donderdag 24 december de drukste dagen in de supermarkt — dat was de afgelopen jaren ook zo. Wie slim is, koopt de kerststol eerder. Op 25 en 26 december zijn de meeste winkels dicht; sommige supermarkten zijn open, dat verschilt per gemeente.")
f.para("En het woord van het jaar? Van Dale maakt het Woord van het Jaar 2026 bekend op dinsdag 15 december. Dit jaar kiest de redactie zelf; er is geen stemming. 【TO-FILL T3 — Van Dale Woord van het Jaar 2026, 15 december】")
f.para("Kortom: maandag de kortste dag, donderdag vroeg de winkels dicht, vrijdag en zaterdag aan tafel. En de radio staat de hele week aan (pagina 1).")
f.para("Wat is gourmetten precies? Het woord komt uit het Frans, maar de gewoonte is typisch Nederlands. Op tafel staat een elektrisch apparaat met kleine pannetjes. Iedereen krijgt een pannetje en bakt daarin kleine stukjes vlees, vis, groente en kaas. Er zijn sausjes, stokbrood en salades. Kinderen mogen zelf koken — de kok zit gewoon aan tafel.")
f.para("Naast kerststol zijn er kerstkransjes: koekjes in de vorm van een krans, vaak met een lintje in de kerstboom gehangen. En op oudejaarsavond eet Nederland oliebollen — maar dat is volgende week (pagina 6). Eerst kerst: twee dagen, twee tafels, en overal de radio aan.")
f.head("DRIE DINGEN VOOR KERST", 23)
f.para("Eén: koop op tijd — woensdag en donderdag is het druk. Twee: gourmet langzaam — iedereen bakt zijn eigen pannetje. Drie: zet de radio aan — de Top 2000 begint om middernacht.")
f.box("ZO ONTHOUD JE HET　Запомните", [
    ("«Op 21 december is de kortste dag, op 24 december sluiten de winkels om 19:00 uur — en op 25 december begint de Top 2000.»", "serif", False, INK, 21.5, 1.4),
])
f.gloss("gourmetten жарка в малых сковородках за столом · de kerststol рождественский кекс с фруктами · de winterzonnewende солнцестояние зимой · de feestdag праздник · de supermarkt супермаркет")
f.end_report()

# col 3: image + facts + en jij (sequential, measured)
ix = COLX[3]
image(p, "westertoren.jpg", ix, 200, CW, 272)
cy3 = caption(p, ix, 472, CW, "De Westertoren in Amsterdam. Op 21 december gaat de zon al om 16:29 uur onder — de kortste dag van het jaar.",
              "Foto: Wim van Rossem / Anefo, Nationaal Archief — CC0")
facts = ["Eerste Kerstdag: vrijdag 25 december. Tweede Kerstdag: zaterdag 26 december.",
         "Kerstavond (24 december) is geen officiële feestdag; winkels sluiten om 19:00 uur.",
         "Kerstvakantie: 19 december tot en met 3 januari, in het hele land.",
         "Kortste dag: maandag 21 december."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 40
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "WIST JE DAT?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Wat eet jij met Kerstmis — gourmetten, of iets anders? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie: de mooiste komen in VOL.10 (pagina 7, «Brieven van lezers»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Что вы едите на Рождество — gourmetten или что-то другое? Пришлите два предложения по-нидерландски.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　А вы?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Что вы едите на Рождество — gourmetten или что-то другое? Пришлите два предложения по-нидерландски.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

# ---- kerstmarkt row: 4 boxes ----
dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "KERST IN VIER WOORDEN　Четыре ключевых слова", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Wat hoort bij Kerstmis in Nederland?　Что относится к нидерландскому Рождеству?", 20, "sans", False, GREY, anchor="end")
codes = [
    ("TAFEL", "gourmetten", "Gourmetten: каждый жарит сам, не спеша"),
    ("BROOD", "de kerststol", "Рождественский кекс: фрукты и миндальная начинка"),
    ("RADIO", "de Top 2000", "Радиочарт: от Рождества до Нового года"),
    ("LICHT", "de zonnewende", "Солнцестояние: дальше дни длиннее"),
]
for i, (t, lab, cn) in enumerate(codes):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 110, t, 32, "serif", True, OLIVE)
    lx = bx + 22 + text_w(t, "serif", True, 32) + 14
    lw = bx + CW - 22 - lx
    yy = p.para(lx, dy + 92, lab, 21.5, "serif", False, INK, lw, 1.36)
    p.para(lx, yy + 20, cn, 19, "sans", False, GREY, lw, 1.3)
p.para(MX, dy + 234, "Let op: kerstavond is geen feestdag, maar de winkels sluiten wel vroeg. Meer over de radioweek lees je op pagina 1 en 3.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P2 exercises ----
ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Упражнения, с. 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Ответы на с. 8　Уровни перемешаны; ищите по номеру", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Прочитайте статью на с. 2 и выберите верный ответ.")
e.ex("A2", "Выбор ответа", "B", "Первый день Рождества — пятница, 25 декабря",
     "Eerste Kerstdag is op... A. 24 december · B. 25 december · C. 26 december", size=20, gap=8)
e.ex("A2", "Выбор ответа", "B", "Рождественские каникулы по 3 января",
     "De kerstvakantie duurt tot... A. 27 december · B. 3 januari · C. 4 januari", size=20, gap=8)
e.ex("A2", "Выбор ответа", "A", "При gourmetten каждый жарит в своей сковородке",
     "Bij gourmetten... A. bakt iedereen zijn eigen pannetje · B. kookt één persoon voor iedereen · C. eet je in een restaurant", size=20, gap=8)
e.ex("A2", "Выбор ответа", "A", "Самый короткий день — 21 декабря",
     "De kortste dag is op... A. 21 december · B. 24 december · C. 25 december", size=20, gap=8)
e.ex("A2", "Выбор ответа", "B", "В сочельник магазины закрываются в 19:00",
     "Op kerstavond sluiten de meeste winkels om... A. 17:00 uur · B. 19:00 uur · C. 21:00 uur", size=20, gap=8)
e.head("B　WOORDEN", 25)
e.bridge("Заполните пропуски словами со с. 2.")
e.ex("A2", "Дополните предложение", "kerstvakantie", "kerstvakantie = рождественские каникулы",
     "Van 19 december tot 3 januari is de ___.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополните предложение", "gourmetten", "gourmetten = жарка в сковородках за столом",
     "Aan tafel gaan we ___: iedereen bakt zijn eigen pannetje.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополните предложение", "kerststol", "kerststol = рождественский кекс с фруктами",
     "De ___ is een brood met vruchten en amandelspijs.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополните предложение", "winterzonnewende", "winterzonnewende = зимнее солнцестояние",
     "Op 21 december om 21:50 uur is de ___.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополните предложение", "supermarkt", "supermarkt = супермаркет",
     "Op 23 en 24 december is het druk in de ___.", instr="Заполните пропуск", size=20, gap=8)
e.head("C　CIJFERS", 25)
e.bridge("Заполните пропуски числами со с. 2.")
e.ex("A2", "Дополните предложение", "19:00", "В сочельник магазины закрываются в 19:00",
     "Op kerstavond sluiten de winkels om ___ uur.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополните предложение", "21:50", "Солнцестояние в 21:50",
     "De winterzonnewende is om ___ uur.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополните предложение", "41", "Световой день в Амстердаме: 7 ч 41 мин",
     "In Amsterdam is er 7 uur en ___ minuten licht.", instr="Заполните пропуск", size=20, gap=8)
e.ex("A2", "Дополните предложение", "3", "Рождественские каникулы по 3 января",
     "De kerstvakantie duurt tot ___ januari.", instr="Заполните пропуск", size=20, gap=8)
e.head("D　WOORDEN", 25)
e.match_set("A2", "Подберите слова",
            ["de kerstvakantie", "gourmetten", "de kerststol", "de winterzonnewende"],
            ["in een klein pannetje je eigen eten bakken aan tafel",
             "de tijd dat de scholen dicht zijn met Kerstmis",
             "het moment waarop de dagen weer langer worden",
             "een brood met vruchten en amandelspijs"],
            ["b", "a", "d", "c"],
            ["kerstvakantie = рождественские каникулы b", "gourmetten = жарка за столом a", "kerststol = рождественский кекс d", "winterzonnewende = солнцестояние c"],
            instr="Сопоставьте слова")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-leven.svg")
print("P2 saved, exercises so far:", len(REG))
