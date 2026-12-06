# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · ТЕСТ И ОТВЕТЫ =================
CURPAGE[0] = 8
p = BSPage4()
p.band("ТЕСТ И ОТВЕТЫ　TEST AND ANSWERS", "Lucerna", "Большой тест недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　ХРОНИКА НЕДЕЛИ", 21, OLIVE, 5)
f.ex("B1", "Multiple choice", "A", "Monday 7 December",
     "Неделя 7–13 декабря начинается ___ декабря. (A. 7 · B. 1)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "4 December",
     "Каток в Парке Горького открывается ___ декабря. (A. 4 · B. 5)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "5 December",
     "Кинокаток «Москино» открывается ___ декабря. (A. 4 · B. 5)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "10 December",
     "День трёх премьер — ___ декабря. (A. 10 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "11 December",
     "«Домики добра» в районах открываются ___ декабря. (A. 1 · B. 11)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "12 December",
     "День Конституции — ___ декабря. (A. 12 · B. 13)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "12 December",
     "Ярмарки в Петербурге открываются ___ декабря. (A. 12 · B. 13)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "6 December",
     "Дерби «Спартак» — «Динамо» было ___ декабря. (A. 5 · B. 6)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Multiple choice", "A", "10 December",
     "Когда выходят «Ёлки 13»? A. 10 декабря · B. 17 декабря · C. 23 декабря", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "35 venues",
     "Сколько площадок «Московских сезонов»? A. 17 · B. 35 · C. 500", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "CSKA v Zenit 1:4",
     "Какой счёт матча ЦСКА — «Зенит»? A. 1:4 · B. 4:1 · C. 0:0", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "Glushenkov scored twice",
     "Кто забил два гола в матче ЦСКА — «Зенит»? A. Миранчук · B. Глушенков · C. Каримов", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "Trusova is the only one",
     "Кто единственная россиянка в финале Гран-при? A. Петросян · B. Трусова · C. Валиева", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "C", "34 points",
     "Сколько очков у «Зенита» после 16 туров? A. 32 · B. 33 · C. 34", size=13.8, gap=0)
f.ex("A2", "Multiple choice", "B", "Zenit v Baltika",
     "Кто играл в 17-м туре с «Балтикой»? A. «Рубин» · B. «Зенит» · C. «Спартак»", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "skates for hire",
     "Что можно взять напрокат? A. Коньки · B. Площадку · C. Мороз", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. На этой неделе у неё обычная неделя: шесть рабочих дней и один выходной. В четверг, 10 декабря, Маша идёт в кино с друзьями: они смотрят «Ёлки 13». В пятницу, 11 декабря, Маша идёт на каток в Парк Горького. В субботу, 12 декабря, Маша работает: это рабочий день, День Конституции. А в воскресенье, 13 декабря, Маша идёт на ярмарку: она покупает подарки.", 15, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "B", "Masha is a student",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Multiple choice", "B", "to the cinema with friends",
     "Куда Маша идёт в четверг? A. В университет · B. В кино с друзьями · C. На рынок", size=13.8, gap=0)
f.ex("A2", "Multiple choice", "A", "to the Gorky Park rink",
     "Куда Маша идёт в пятницу? A. На каток в Парке Горького · B. В кино · C. На ярмарку", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "C", "buys presents",
     "Что Маша делает в воскресенье? A. Смотрит футбол · B. Работает · C. Покупает подарки", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Sentence building", "В четверг Маша идёт в кино.", "Subject + verb + place",
     "в четверг / Маша / идёт в кино → ___", instr="Build the sentence", size=13.8, gap=0)
f.ex("A2", "Sentence building", "В пятницу Маша идёт на каток.", "Subject + verb + place",
     "в пятницу / Маша / идёт на каток → ___", instr="Build the sentence", size=13.8, gap=0)
f.ex("B1", "Sentence building", "В субботу Маша работает.", "Subject + verb",
     "в субботу / Маша / работает → ___", instr="Build the sentence", size=13.8, gap=0)
f.ex("B1", "Sentence building", "Сначала составьте список дел на неделю.", "the imperative",
     "сначала / составьте / список дел на неделю → ___", instr="Build the sentence", size=13.8, gap=0)
f.head("E　ПЕРЕФРАЗИРУЙТЕ", 21, OLIVE, 5)
f.ex("B1", "Paraphrase", "«Зенит» лидирует после 16 туров.", "«лидировать» = to lead",
     "После 16 туров «Зенит» — первый. → «Зенит» ___ после 16 туров. (лидировать)", instr="Paraphrase", size=13.8, gap=0)
f.ex("B1", "Paraphrase", "В финале Гран-при только одна россиянка — Трусова.", "«только одна» = the only one",
     "Трусова — единственная россиянка в финале. → В финале Гран-при ___ россиянка — Трусова. (только одна)", instr="Paraphrase", size=13.8, gap=0)
f.ex("B2", "Paraphrase", "12 декабря — не выходной день.", "«не» = negation",
     "12 декабря — рабочий день. → 12 декабря ___ выходной день. (не)", instr="Paraphrase", size=13.8, gap=0)
f.ex("B2", "Paraphrase", "Приятного катания!", "«приятного» = pleasant",
     "Хорошего катания! → ___ катания! (Приятного)", instr="Paraphrase", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Matching",
            ["дерби", "премьера", "сеанс", "агент"],
            ["первый показ фильма",
             "матч команд одного города",
             "программа, которая действует сама",
             "время катания по билету"],
            ["b", "a", "d", "c"],
            ["derby b", "premiere a", "session d", "agent c"],
            instr="Match the pairs")
f.head("G　ДИАЛОГ НА ЯРМАРКЕ", 21, OLIVE, 5)
f.ex("B1", "Multiple choice", "A", "a present for a friend",
     "— Здравствуйте! Я хочу купить ___ для друга. (A. подарок · B. каток)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "until 11 January",
     "— Хорошо. «Московские сезоны» работают до ___ января. (A. 11 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "hot tea",
     "— А после ярмарки мы будем пить ___ чай. (A. горячий · B. холодный)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "to go to the rink",
     "— А ещё я хочу ___ на каток. (A. пойти · B. купить)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "have a nice day",
     "— Спасибо! Хорошего ___! (A. дня · B. покупок)", size=13.8, gap=0)
f.head("H　НАПИШИТЕ САМИ", 21, OLIVE, 5)
MODELO = ("Моя неделя 7–13 декабря начинается в понедельник, 7 декабря. "
          "В понедельник я работаю, а вечером читаю Lucerna: итоги 17-го тура. "
          "Во вторник, 8 декабря, я пишу письмо другу: приглашаю его на каток. "
          "В среду я готовлю подарки: скоро Новый год. "
          "В четверг, 10 декабря, я иду в кино с друзьями: мы смотрим «Ёлки 13». "
          "В пятницу я иду на каток в Парк Горького. "
          "В субботу, 12 декабря, я работаю: это рабочий день, День Конституции. "
          "В воскресенье, 13 декабря, я иду на ярмарку и покупаю подарки. "
          "Мне нравится такая неделя!")
NWORDS = len(MODELO.split())
f.bridge(f"Writing task (no single answer); model text ({NWORDS} words) below.")
f.ex("B1", "writing", "(Open task; model text below)", f"See the model text in section H of this page ({NWORDS} words)",
     "«Моя неделя 7–13 декабря» Напишите 80–100 слов: что вы будете делать каждый день недели?", instr="Write", size=13.8, gap=0)
f.para("Образец: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ — ANSWER KEY — ARRANGED BY PAGE; FIND THE EXERCISE NUMBER", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Each answer comes with a one-line note in English　✓ marks the writing task", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— СТРАНИЦА {pg} —", 13.3, "sans", True, OLIVE, lh=1.13, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "writing":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, lh=1.13, gap=0.5, split=False)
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
