# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · ТЕСТ И ОТВЕТЫ =================
CURPAGE[0] = 8
p = BSPage4()
p.band("ТЕСТ И ОТВЕТЫ　TEST UND ANTWORTEN", "Lucerna", "SEITE 8　Большой тест недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　ХРОНИКА НЕДЕЛИ", 21, OLIVE, 5)
f.ex("B1", "Ankreuzen", "A", "Montag, 30. November",
     "Неделя 30 ноября — 6 декабря начинается ___ ноября. (A. 30 · B. 1)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "Winterprogramm startet am 1. Dezember",
     "«Зима в Москве» стартует ___ декабря. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "Tag des Eishockeys am 1. Dezember",
     "День хоккея — ___ декабря. (A. 1 · B. 5)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "„Der Mann mit der Tasche“ ab 2. Dezember im Kino",
     "«Человек с мешком» выходит ___ декабря. (A. 2 · B. 3)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "„Der Hexenwald“ ab 3. Dezember im Kino",
     "«Ведьмин лес» выходит ___ декабря. (A. 2 · B. 3)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "Die Gorki-Park-Eisbahn öffnet am 4. Dezember",
     "Каток в Парке Горького открывается ___ декабря. (A. 4 · B. 5)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "Tag der Freiwilligen am 5. Dezember",
     "День добровольца — ___ декабря. (A. 4 · B. 5)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "Derby am 6. Dezember",
     "Дерби «Спартак» — «Динамо» будет ___ декабря. (A. 5 · B. 6)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Ankreuzen", "A", "Der GUM-Weihnachtsmarkt öffnet am 1. Dezember",
     "Когда открывается ГУМ-ярмарка? A. 1 декабря · B. 29 ноября · C. 4 декабря", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "Über 500 Orte",
     "Сколько площадок в проекте «Зима в Москве»? A. Больше 100 · B. Больше 500 · C. Больше 1000", size=13.8, gap=0)
f.ex("B2", "Ankreuzen", "A", "Russland 2:0 Venezuela",
     "Какой счёт матча Россия — Венесуэла? A. 2:0 · B. 3:2 · C. 0:0", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "C", "Mirantschuk traf doppelt",
     "Кто забил оба гола в матче с Венесуэлой? A. Каримов · B. Комличенко · C. Миранчук", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "C", "Der 17. Spieltag endet am 6. Dezember",
     "Когда закрывается 17-й тур? A. 4 декабря · B. 5 декабря · C. 6 декабря", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "Wettervorhersage: nachts bis −9 Grad",
     "Что обещают синоптики? A. Жаркое лето · B. Мороз до −9 градусов · C. Дождь всю неделю", size=13.8, gap=0)
f.ex("A2", "Ankreuzen", "B", "Zenit gegen Baltika am 17. Spieltag",
     "Кто играет в 17-м туре с «Балтикой»? A. «Рубин» · B. «Зенит» · C. «Спартак»", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "Schlittschuhe kann man ausleihen",
     "Что можно взять напрокат? A. Коньки · B. Площадку · C. Мороз", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. На этой неделе у неё обычная неделя: пять учебных дней и никаких праздников. Во вторник, 1 декабря, Маша идёт на каток на ВДНХ с друзьями: они катаются на коньках и пьют горячий чай. В четверг, 3 декабря, Маша идёт в кино с друзьями: они смотрят мультфильм «Ведьмин лес». В субботу, 5 декабря, Маша помогает волонтёрам: она раздаёт тёплые вещи. А в воскресенье, 6 декабря, Маша смотрит дерби «Спартак» — «Динамо» по телевизору.", 15, lh=1.3, split=False)
f.ex("A2", "Ankreuzen", "B", "Mascha ist Studentin",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Ankreuzen", "B", "Am Dienstag zur WDNCh-Eisbahn",
     "Куда Маша идёт во вторник? A. В университет · B. На каток на ВДНХ · C. На рынок", size=13.8, gap=0)
f.ex("A2", "Ankreuzen", "B", "Am Donnerstag mit Freunden ins Kino gehen",
     "Куда Маша идёт в четверг? A. В университет · B. В кино с друзьями · C. На рынок", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "Am Samstag als Freiwillige(r) helfen",
     "Что Маша делает в субботу? A. Смотрит футбол · B. Помогает волонтёрам · C. Покупает подарок", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Sätze bilden", "Во вторник Маша идёт на каток на ВДНХ.", "Subjekt + Verb + Objekt",
     "во вторник / Маша / идёт на каток на ВДНХ → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("A2", "Sätze bilden", "В четверг Маша идёт в кино.", "Subjekt + Verb + Objekt",
     "в четверг / Маша / идёт в кино → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("B1", "Sätze bilden", "В субботу Маша помогает волонтёрам.", "Zeit zuerst, Verb an zweiter Stelle",
     "в субботу / Маша / помогает волонтёрам → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("B1", "Sätze bilden", "Сначала составьте список дел на неделю.", "Imperativ + Objekt",
     "сначала / составьте / список дел на неделю → ___", instr="Sätze bilden", size=13.8, gap=0)
f.head("E　ПЕРЕВЕДИТЕ", 21, OLIVE, 5)
f.ex("A2", "Übersetzen", "Dienstag, 1. Dezember, Tag des Eishockeys.", "Siehe Seite 6",
     "Во вторник, 1 декабря, — День хоккея. → ___", instr="Ins Deutsche übersetzen", size=13.8, gap=0)
f.ex("B1", "Übersetzen", "Schlittschuhe kann man ausleihen.", "Siehe Seite 2",
     "Коньки можно взять напрокат. → ___", instr="Ins Deutsche übersetzen", size=13.8, gap=0)
f.ex("B1", "Übersetzen", "Am Sonntag gibt es das Derby Spartak gegen Dynamo.", "Siehe Seite 4",
     "В воскресенье будет дерби «Спартак» — «Динамо». → ___", instr="Ins Deutsche übersetzen", size=13.8, gap=0)
f.ex("B2", "Übersetzen", "Viel Spaß auf dem Eis!", "ein Wunsch",
     "Хорошего катания! → ___", instr="Ins Deutsche übersetzen", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Zuordnen",
            ["каток", "доброволец", "релиз", "мороз"],
            ["выход игры или фильма",
             "холод ниже нуля",
             "ледяная площадка",
             "человек, который помогает бесплатно"],
            ["c", "d", "a", "b"],
            ["Eisbahn c", "Freiwillige(r) d", "Release a", "strenger Frost b"],
            instr="Paare zuordnen")
f.head("G　ДИАЛОГ НА КАТКЕ", 21, OLIVE, 5)
f.ex("B1", "Ankreuzen", "A", "Will Schlittschuhe ausleihen",
     "— Здравствуйте! Я хочу взять коньки ___. (A. напрокат · B. списком)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "Die Eisbahn ist bis 23:30 offen",
     "— Хорошо. Каток работает до ___. (A. 23:30 · B. 19 ноября)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "heißer Tee",
     "— А после катка мы будем пить ___ чай. (A. горячий · B. холодный)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "Will Schlittschuh laufen",
     "— А ещё я хочу ___ на коньках. (A. кататься · B. покупать)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "Viel Spaß auf dem Eis",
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
f.bridge(f"Schreibaufgabe (keine eindeutige Antwort); Mustertext ({NWORDS} Wörter) unten.")
f.ex("B1", "Schreiben", "(Offene Aufgabe, Mustertext unten)", f"Mustertext in Abschnitt H dieser Seite ({NWORDS} Wörter)",
     "«Моя неделя 30 ноября — 6 декабря» Напишите 80–100 слов: что вы будете делать каждый день недели?", instr="Schreiben", size=13.8, gap=0)
f.para("Пример: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ　LÖSUNGEN — NACH SEITEN; NUMMER SUCHEN", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Kurze deutsche Erläuterung zu jeder Lösung　✓ markiert Mustertext", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— СТРАНИЦА {pg} —", 13.3, "sans", True, OLIVE, lh=1.13, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schreiben":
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
