# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · ЯЗЫК (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("ЯЗЫК　LANGUAGE", "Lucerna", "Фокус на язык　Три уровня, три темы　Three levels, three topics")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　СЛОВА О КАТКЕ", 24)
a.para("О катке говорим так: каток — ледяная площадка; коньки — ботинки с лезвием; лёд — замёрзшая вода. Примеры: «Пойдём на каток!», «Надень коньки!»", 21.5)
a.para("Зимой на катке холодно: «На катке мороз, надень шапку и шарф!» Тёплая одежда — лучший друг декабря.", 21.5)
a.bridge("каток ice rink; коньки ice skates; лёд ice.")
a.ex("A2", "fill-in", "каток", "каток = ice rink",
     "Пойдём на ___!", instr="Fill in the gap", size=20.5, gap=10)
a.ex("A2", "fill-in", "коньки", "коньки = ice skates",
     "Надень ___!", instr="Fill in the gap", size=20.5, gap=10)
a.ex("A2", "multiple choice", "B", "лёд = frozen water",
     "«Лёд» значит... A. снег с дождём · B. замёрзшая вода · C. мороз ночью", size=20.5, gap=10)
a.ex("A2", "fill-in", "шарф", "шарф = scarf",
     "Надень шапку и ___!", instr="Fill in the gap", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　СЛОВА КИНО И ИГР", 24)
b.para("Слова о кино и играх: релиз — выход игры или фильма; стрим — видео из игры в интернете; сериал — фильм из многих серий. Пример: «GTA VI вышла 19 ноября».", 21.5)
b.para("«Ёлки 13» выходят 10 декабря: новогодняя комедия. А сериал «Мосгаз» — про Москву 1984 года.", 21.5)
b.bridge("релиз release; стрим stream; сериал TV series.")
b.ex("B1", "fill-in", "релиз", "релиз = release",
     "___ GTA VI был 19 ноября.", instr="Fill in the gap", size=20.5, gap=10)
b.ex("B1", "fill-in", "стрим", "стрим = stream",
     "Смотрим ___ из Вайс-Сити.", instr="Fill in the gap", size=20.5, gap=10)
b.ex("B1", "multiple choice", "A", "сериал = TV series",
     "«Сериал» значит... A. фильм из многих серий · B. большая скидка · C. зимний праздник", size=20.5, gap=10)
b.ex("B1", "fill-in", "комедия", "комедия = comedy",
     "«Ёлки 13» — новогодняя ___.", instr="Fill in the gap", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　КУДА? ГДЕ?", 24)
c.para("«На каток» — куда? Винительный падеж: «Идём на каток!». «На катке» — где? Предложный падеж: «Катаемся на катке». Запомните пару: на каток — на катке, в кино — в кино, домой — дома.", 21.5)
c.para("Пожелание — тоже по-русски: «Хорошего катания!» Говорить «с Новым годом!» — уже в декабре.", 21.5)
c.bridge("на каток to the ice rink (where to); на катке at the ice rink (where).")
c.ex("B2", "fill-in", "на каток", "на каток = to the ice rink",
     "Идём ___!", instr="Fill in the gap", size=20.5, gap=10)
c.ex("B2", "fill-in", "на катке", "на катке = at the ice rink",
     "Катаемся ___.", instr="Fill in the gap", size=20.5, gap=10)
c.ex("B2", "multiple choice", "B", "на катке = prepositional case",
     "«На катке» — это... A. винительный падеж · B. предложный падеж · C. творительный падеж", size=20.5, gap=10)
c.ex("B2", "fill-in", "домой", "домой = home",
     "Идём ___: уже поздно.", instr="Fill in the gap", size=20.5, gap=10)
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
    ("«Поздравляю с День хоккея!»", "→ После «с» нужен творительный падеж: «с Днём хоккея!»", "с + instrumental: с Днём хоккея."),
    ("«Идём на катке»", "→ «На каток» — куда? «Идём на каток!»", "To the rink: на каток — Идём на каток!"),
    ("«Катаюсь на каток»", "→ «На катке» — где? «Катаюсь на катке».", "At the rink: на катке — Катаюсь."),
    ("«Фильм выходит 10 декабрь»", "→ Родительный падеж: «10 декабря».", "Dates take the genitive: 10 декабря."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ОШИБКИ　ERROR CLINIC", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "«каток» — ледяная площадка, где катаются на коньках. «Пойдём на каток!»"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("каток = ice rink.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "СЛОВО　WORD OF THE WEEK", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "каток = ice rink.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "«Здравствуйте! Я учу русский язык и читаю Lucerna. 1 декабря я пойду на каток на ВДНХ!» — М. (пример от редакции)"
disc_ru = "Настоящих писем и лучших сочинений к сроку сдачи не поступило: здесь пример от редакции. Обещание переносится на VOL.7."
disc_cn = "No real letters or best essays: an editorial example. Promise moves to VOL.7."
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
p.text(MX, fy + 24, "ФРАЗЫ НЕДЕЛИ　SENTENCES OF THE WEEK (QUOTED VERBATIM FROM THIS ISSUE)", 27, "sans", True, OLIVE)
quotes = [
    ("«1 декабря в Москве начинается зима»", "On 1 December, winter begins in Moscow.", "Страница 1"),
    ("«Миранчук забил два гола — на 59-й и 75-й минутах»", "Miranchuk scored both goals, in the 59th and 75th minutes.", "Страница 1"),
    ("«На этой неделе катки открываются один за другим»", "This week, one ice rink after another opens.", "Страница 2"),
    ("«GTA VI вышла 19 ноября — после 13 лет ожидания»", "GTA VI came out on 19 November — after 13 years of waiting.", "Страница 3"),
    ("«Динамо выиграло первый круг — 32 очка после 15 туров»", "Dynamo won the first half of the season — 32 points after 15 rounds.", "Страница 4"),
    ("«Нейросети вторую неделю подряд в топе запросов»", "Neural networks top the search charts for a second week running.", "Страница 5"),
    ("«Хоккей — часть русской зимы»", "Ice hockey is part of the Russian winter.", "Страница 6"),
    ("«В декабре федеральных выходных нет, но 31 декабря — выходной»", "December has no federal holidays, but 31 December is a day off.", "Страница 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 140
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2420
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "СЛЕДУЮЩАЯ НЕДЕЛЯ　NEXT ISSUE (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Итоги 16-го и 17-го туров, зимняя пауза в чемпионате. «Ёлки 13» в кино. Ваши письма. До понедельника!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-yazyk.svg")
print("P7 saved, exercises so far:", len(REG))
