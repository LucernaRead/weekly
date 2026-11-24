# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · ЯЗЫК (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("ЯЗЫК　LANGUE", "Lucerna", "Фокус на язык　Три уровня, три темы　Trois niveaux, trois sujets")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　СЛОВА О КАТКЕ", 24)
a.para("О катке говорим так: каток — ледяная площадка; коньки — ботинки с лезвием; лёд — замёрзшая вода. Примеры: «Пойдём на каток!», «Надень коньки!»", 21.5)
a.para("Зимой на катке холодно: «На катке мороз, надень шапку и шарф!» Тёплая одежда — лучший друг декабря.", 21.5)
a.bridge("каток patinoire; коньки patins; лёд glace.")
a.ex("A2", "Compléter", "каток", "каток = patinoire",
     "Пойдём на ___!", instr="Compléter", size=20.5, gap=10)
a.ex("A2", "Compléter", "коньки", "коньки = patins",
     "Надень ___!", instr="Compléter", size=20.5, gap=10)
a.ex("A2", "Choix", "B", "лёд = eau gelée",
     "«Лёд» значит... A. снег с дождём · B. замёрзшая вода · C. мороз ночью", size=20.5, gap=10)
a.ex("A2", "Compléter", "шарф", "шарф = écharpe",
     "Надень шапку и ___!", instr="Compléter", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　СЛОВА КИНО И ИГР", 24)
b.para("Слова о кино и играх: релиз — выход игры или фильма; стрим — видео из игры в интернете; сериал — фильм из многих серий. Пример: «GTA VI вышла 19 ноября».", 21.5)
b.para("«Ёлки 13» выходят 10 декабря: новогодняя комедия. А сериал «Мосгаз» — про Москву 1984 года.", 21.5)
b.bridge("релиз sortie; стрим stream; сериал série.")
b.ex("B1", "Compléter", "релиз", "релиз = sortie",
     "___ GTA VI был 19 ноября.", instr="Compléter", size=20.5, gap=10)
b.ex("B1", "Compléter", "стрим", "стрим = stream",
     "Смотрим ___ из Вайс-Сити.", instr="Compléter", size=20.5, gap=10)
b.ex("B1", "Choix", "A", "сериал = série",
     "«Сериал» значит... A. фильм из многих серий · B. большая скидка · C. зимний праздник", size=20.5, gap=10)
b.ex("B1", "Compléter", "комедия", "комедия = comédie",
     "«Ёлки 13» — новогодняя ___.", instr="Compléter", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　КУДА? ГДЕ?", 24)
c.para("«На каток» — куда? Винительный падеж: «Идём на каток!». «На катке» — где? Предложный падеж: «Катаемся на катке». Запомните пару: на каток — на катке, в кино — в кино, домой — дома.", 21.5)
c.para("Пожелание — тоже по-русски: «Хорошего катания!» Говорить «с Новым годом!» — уже в декабре.", 21.5)
c.bridge("на каток à la patinoire (où aller) ; на катке à la patinoire (où être).")
c.ex("B2", "Compléter", "на каток", "на каток = à la patinoire",
     "Идём ___!", instr="Compléter", size=20.5, gap=10)
c.ex("B2", "Compléter", "на катке", "на катке = à la patinoire",
     "Катаемся ___.", instr="Compléter", size=20.5, gap=10)
c.ex("B2", "Choix", "B", "на катке = cas prépositionnel",
     "«На катке» — это... A. винительный падеж · B. предложный падеж · C. творительный падеж", size=20.5, gap=10)
c.ex("B2", "Compléter", "домой", "домой = à la maison",
     "Идём ___: уже поздно.", instr="Compléter", size=20.5, gap=10)
c.end_report()

# --- Pushkin image in the dead space below the A2/B1/B2 columns ---
ix7 = COLX[0]
iw7 = 2 * CW + GUT
image(p, "pushkin.jpg", ix7, 1200, iw7, 280)
cy7 = caption(p, ix7, 1200 + 280, iw7, "Александр Пушкин: портрет Ореста Кипренского, 1827 год. Пушкин — создатель современного русского литературного языка.",
              "Картина: Орест Кипренский — общественное достояние (Wikimedia Commons)")
print("P7 pushkin ends", cy7)

bx = COLX[3]
errs = [
    ("«Поздравляю с День хоккея!»", "→ После «с» нужен творительный падеж: «с Днём хоккея!»", "Après с : instrumental — с Днём хоккея."),
    ("«Идём на катке»", "→ «На каток» — куда? «Идём на каток!»", "On dit на каток : Идём на каток !"),
    ("«Катаюсь на каток»", "→ «На катке» — где? «Катаюсь на катке».", "À la patinoire : на катке — Катаюсь."),
    ("«Фильм выходит 10 декабрь»", "→ Родительный падеж: «10 декабря».", "Les dates sont au génitif : 10 декабря."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ОШИБКИ　LES ERREURS", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "«каток» — ледяная площадка, где катаются на коньках. «Пойдём на каток!»"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("каток = patinoire.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "СЛОВО　MOT DE LA SEMAINE", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "каток = patinoire.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "«Здравствуйте! Я учу русский язык и читаю Lucerna. 1 декабря я пойду на каток на ВДНХ!» — М. (пример от редакции)"
disc_ru = "Настоящих писем и лучших сочинений к сроку сдачи не поступило: здесь пример от редакции. Обещание переносится на VOL.7."
disc_cn = "Aucune vraie lettre ni meilleur devoir : exemple. Promesse reportée à VOL.7."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(disc_ru, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(disc_cn, "sans", False, 20, CW - 44)) * 29 + 60
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "ПИСЬМА ЧИТАТЕЛЕЙ", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, disc_ru, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, disc_cn, 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

fy = 1816
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ФРАЗЫ НЕДЕЛИ　PHRASES DE LA SEMAINE (CITÉES MOT POUR MOT)", 27, "sans", True, OLIVE)
quotes = [
    ("«1 декабря в Москве начинается зима»", "Le 1er décembre, l’hiver commence à Moscou.", "Страница 1"),
    ("«Миранчук забил два гола — на 59-й и 75-й минутах»", "Miranchuk a marqué les deux buts, aux 59e et 75e minutes.", "Страница 1"),
    ("«На этой неделе катки открываются один за другим»", "Cette semaine, les patinoires ouvrent les unes après les autres.", "Страница 2"),
    ("«GTA VI вышла 19 ноября — после 13 лет ожидания»", "GTA VI est sorti le 19 novembre, après 13 ans d’attente.", "Страница 3"),
    ("«Динамо выиграло первый круг — 32 очка после 15 туров»", "Le Dynamo a remporté la phase aller : 32 points après 15 journées.", "Страница 4"),
    ("«Нейросети вторую неделю подряд в топе запросов»", "Les réseaux de neurones sont en tête des recherches pour la deuxième semaine consécutive.", "Страница 5"),
    ("«Хоккей — часть русской зимы»", "Le hockey sur glace fait partie de l’hiver russe.", "Страница 6"),
    ("«В декабре федеральных выходных нет, но 31 декабря — выходной»", "Décembre n’a pas de jour férié fédéral, mais le 31 décembre est chômé.", "Страница 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 140
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2420
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "СЛЕДУЮЩАЯ НЕДЕЛЯ　LA SEMAINE PROCHAINE (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Итоги 16-го и 17-го туров, зимняя пауза в чемпионате. «Ёлки 13» в кино. Ваши письма. До понедельника!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-yazyk.svg")
print("P7 saved, exercises so far:", len(REG))
