# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · ТЕСТ И ОТВЕТЫ =================
CURPAGE[0] = 8
p = BSPage4()
p.band("ТЕСТ И ОТВЕТЫ　TEST EN ANTWOORDEN", "Lucerna", "PAGINA 8　Большой тест недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　ХРОНИКА НЕДЕЛИ", 21, OLIVE, 5)
f.ex("B1", "Meerkeuze", "A", "Maandag 30 november",
     "Неделя 30 ноября — 6 декабря начинается ___ ноября. (A. 30 · B. 1)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "Het winterprogramma opent op 1 december",
     "«Зима в Москве» стартует ___ декабря. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "Dag van het IJshockey op 1 december",
     "День хоккея — ___ декабря. (A. 1 · B. 5)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "„De man met de tas” vanaf 2 december in de bioscoop",
     "«Человек с мешком» выходит ___ декабря. (A. 2 · B. 3)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "„Het heksenbos” vanaf 3 december in de bioscoop",
     "«Ведьмин лес» выходит ___ декабря. (A. 2 · B. 3)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "De ijsbaan in het Gorkipark opent op 4 december",
     "Каток в Парке Горького открывается ___ декабря. (A. 4 · B. 5)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "Dag van de Vrijwilliger op 5 december",
     "День добровольца — ___ декабря. (A. 4 · B. 5)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "De derby van 6 december",
     "Дерби «Спартак» — «Динамо» будет ___ декабря. (A. 5 · B. 6)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Meerkeuze", "A", "De GUM-markt opent op 1 december",
     "Когда открывается ГУМ-ярмарка? A. 1 декабря · B. 29 ноября · C. 4 декабря", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "Meer dan 500 locaties",
     "Сколько площадок в проекте «Зима в Москве»? A. Больше 100 · B. Больше 500 · C. Больше 1000", size=13.8, gap=0)
f.ex("B2", "Meerkeuze", "A", "Rusland 2:0 Venezuela",
     "Какой счёт матча Россия — Венесуэла? A. 2:0 · B. 3:2 · C. 0:0", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "C", "Miranchuk scoorde twee keer",
     "Кто забил оба гола в матче с Венесуэлой? A. Каримов · B. Комличенко · C. Миранчук", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "C", "Speelronde 17 eindigt op 6 december",
     "Когда закрывается 17-й тур? A. 4 декабря · B. 5 декабря · C. 6 декабря", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "Weerbericht: ’s nachts tot −9 graden",
     "Что обещают синоптики? A. Жаркое лето · B. Мороз до −9 градусов · C. Дождь всю неделю", size=13.8, gap=0)
f.ex("A2", "Meerkeuze", "B", "Zenit tegen Baltika in speelronde 17",
     "Кто играет в 17-м туре с «Балтикой»? A. «Рубин» · B. «Зенит» · C. «Спартак»", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "Schaatsen kun je huren",
     "Что можно взять напрокат? A. Коньки · B. Площадку · C. Мороз", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. На этой неделе у неё обычная неделя: пять учебных дней и никаких праздников. Во вторник, 1 декабря, Маша идёт на каток на ВДНХ с друзьями: они катаются на коньках и пьют горячий чай. В четверг, 3 декабря, Маша идёт в кино с друзьями: они смотрят мультфильм «Ведьмин лес». В субботу, 5 декабря, Маша помогает волонтёрам: она раздаёт тёплые вещи. А в воскресенье, 6 декабря, Маша смотрит дерби «Спартак» — «Динамо» по телевизору.", 15, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "B", "Masja is een studente",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Meerkeuze", "B", "Op dinsdag naar de VDNCh-ijsbaan",
     "Куда Маша идёт во вторник? A. В университет · B. На каток на ВДНХ · C. На рынок", size=13.8, gap=0)
f.ex("A2", "Meerkeuze", "B", "Met vrienden naar de bioscoop gaan op donderdag",
     "Куда Маша идёт в четверг? A. В университет · B. В кино с друзьями · C. На рынок", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "Op zaterdag als vrijwilliger",
     "Что Маша делает в субботу? A. Смотрит футбол · B. Помогает волонтёрам · C. Покупает подарок", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Zinnen bouwen", "Во вторник Маша идёт на каток на ВДНХ.", "Onderwerp + werkwoord + lijdend voorwerp",
     "во вторник / Маша / идёт на каток на ВДНХ → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("A2", "Zinnen bouwen", "В четверг Маша идёт в кино.", "Onderwerp + werkwoord + lijdend voorwerp",
     "в четверг / Маша / идёт в кино → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "Zinnen bouwen", "В субботу Маша помогает волонтёрам.", "Eerst de tijd, het werkwoord op de tweede plaats",
     "в субботу / Маша / помогает волонтёрам → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "Zinnen bouwen", "Сначала составьте список дел на неделю.", "Gebiedende wijs + lijdend voorwerp",
     "сначала / составьте / список дел на неделю → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.head("E　ПЕРЕВЕДИТЕ", 21, OLIVE, 5)
f.ex("A2", "Vertaling", "Dinsdag 1 december, Dag van het IJshockey.", "Zie pagina 6",
     "Во вторник, 1 декабря, — День хоккея. → ___", instr="Vertaal naar het Nederlands", size=13.8, gap=0)
f.ex("B1", "Vertaling", "Schaatsen kun je huren.", "Zie pagina 2",
     "Коньки можно взять напрокат. → ___", instr="Vertaal naar het Nederlands", size=13.8, gap=0)
f.ex("B1", "Vertaling", "Op zondag is er de derby Spartak–Dynamo.", "Zie pagina 4",
     "В воскресенье будет дерби «Спартак» — «Динамо». → ___", instr="Vertaal naar het Nederlands", size=13.8, gap=0)
f.ex("B2", "Vertaling", "Veel plezier op het ijs!", "een wens",
     "Хорошего катания! → ___", instr="Vertaal naar het Nederlands", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Woorden koppelen",
            ["каток", "доброволец", "релиз", "мороз"],
            ["выход игры или фильма",
             "холод ниже нуля",
             "ледяная площадка",
             "человек, который помогает бесплатно"],
            ["c", "d", "a", "b"],
            ["ijsbaan c", "vrijwilliger d", "release a", "strenge vorst b"],
            instr="Koppel")
f.head("G　ДИАЛОГ НА КАТКЕ", 21, OLIVE, 5)
f.ex("B1", "Meerkeuze", "A", "Wil schaatsen huren",
     "— Здравствуйте! Я хочу взять коньки ___. (A. напрокат · B. списком)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "De ijsbaan is open tot 23:30",
     "— Хорошо. Каток работает до ___. (A. 23:30 · B. 19 ноября)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "warme thee",
     "— А после катка мы будем пить ___ чай. (A. горячий · B. холодный)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "Wil schaatsen",
     "— А ещё я хочу ___ на коньках. (A. кататься · B. покупать)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "Veel plezier op het ijs",
     "— Спасибо! Хорошего ___! (A. катания · B. покупок)", size=13.8, gap=0)
f.head("H　НАПИШИТЕ САМИ", 21, OLIVE, 5)
MODELO = ("Моя неделя 30 ноября — 6 декабря начинается в понедельник, 30 ноября. "
          "В понедельник я работаю, а вечером смотрю футбол: «Факел» — «Спартак». "
          "Во вторник, 1 декабря, я иду на каток на ВДНХ: начинается «Зима в Москве». "
          "В среду я пишу письмо другу: приглашаю его на каток. "
          "В четверг, 3 декабря, я иду в кино с друзьями: мы смотрим мультфильм «Ведьмин лес». "
          "В пятницу я иду на каток в Парк Горького: он открывается 4 декабря. "
          "В субботу, 5 декабря, я помогаю волонтёрам. "
          "В воскресенье, 6 декабря, я смотрю дерби «Спартак» — «Динамо». "
          "Мне нравится такая неделя!")
NWORDS = len(MODELO.split())
f.bridge(f"Schrijfopdracht (geen uniek antwoord); modeltekst ({NWORDS} woorden) hieronder.")
f.ex("B1", "Schrijven", "(Open opdracht, modeltekst hieronder)", f"Zie de modeltekst in deel H van deze pagina ({NWORDS} woorden)",
     "«Моя неделя 30 ноября — 6 декабря» Напишите 80–100 слов: что вы будете делать каждый день недели?", instr="Schrijven", size=13.8, gap=0)
f.para("Пример: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ　ANTWOORDEN — PER PAGINA GERANGSCHIKT; ZOEK HET OPGAVENUMMER", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Elk antwoord met een korte toelichting　✓ = modeltekst", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— СТРАНИЦА {pg} —", 13.3, "sans", True, OLIVE, lh=1.13, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schrijven":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, lh=1.06, gap=0.5, split=False)
af.end_report()
print("P8 keys end col", af.ci, "y", af.y)
# --- Morozko image in the free space below the keys (last column only) ---
img_y = af.y + 24
img_h = 200
if af.ci == 3 and img_y + img_h + 90 < 2560:
    image(p, "morozko.jpg", COLX[3], img_y, CW, img_h)
    cy8 = caption(p, COLX[3], img_y + img_h, CW, "«Морозко»: иллюстрация Ивана Билибина, 1932 год. Зимняя сказка — к декабрю.",
                  "Иллюстрация: Иван Билибин — общественное достояние (Wikimedia Commons)")
    print("P8 morozko ends", cy8)
else:
    print("P8 morozko SKIPPED: no room (col", af.ci, "y", af.y, ")")
p.foot(8)
p.save(f"{OUT}/p8-test.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("by type", dict(Counter(e["type"] for e in REG)))
print("model words:", NWORDS)
