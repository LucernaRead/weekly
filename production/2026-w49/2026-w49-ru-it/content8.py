# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · ТЕСТ И ОТВЕТЫ =================
CURPAGE[0] = 8
p = BSPage4()
p.band("ТЕСТ И ОТВЕТЫ　TEST E RISPOSTE", "Lucerna", "PAGINA 8　Большой тест недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　ХРОНИКА НЕДЕЛИ", 21, OLIVE, 5)
f.ex("B1", "Scelta multipla", "A", "Lunedì 30 novembre",
     "Неделя 30 ноября — 6 декабря начинается ___ ноября. (A. 30 · B. 1)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "Il programma invernale apre il 1º dicembre",
     "«Зима в Москве» стартует ___ декабря. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "Giornata dell’hockey il 1º dicembre",
     "День хоккея — ___ декабря. (A. 1 · B. 5)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "«L’uomo con la borsa» esce il 2 dicembre",
     "«Человек с мешком» выходит ___ декабря. (A. 2 · B. 3)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "«La foresta della strega» esce il 3 dicembre",
     "«Ведьмин лес» выходит ___ декабря. (A. 2 · B. 3)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "La pista del parco Gor’kij apre il 4 dicembre",
     "Каток в Парке Горького открывается ___ декабря. (A. 4 · B. 5)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "Giornata del volontariato il 5 dicembre",
     "День добровольца — ___ декабря. (A. 4 · B. 5)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "Il derby del 6 dicembre",
     "Дерби «Спартак» — «Динамо» будет ___ декабря. (A. 5 · B. 6)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Scelta multipla", "A", "La fiera GUM apre il 1º dicembre",
     "Когда открывается ГУМ-ярмарка? A. 1 декабря · B. 29 ноября · C. 4 декабря", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "Oltre 500 luoghi",
     "Сколько площадок в проекте «Зима в Москве»? A. Больше 100 · B. Больше 500 · C. Больше 1000", size=13.8, gap=0)
f.ex("B2", "Scelta multipla", "A", "Russia 2:0 Venezuela",
     "Какой счёт матча Россия — Венесуэла? A. 2:0 · B. 3:2 · C. 0:0", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "C", "Miranchuk ha segnato una doppietta",
     "Кто забил оба гола в матче с Венесуэлой? A. Каримов · B. Комличенко · C. Миранчук", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "C", "La 17ª giornata finisce il 6 dicembre",
     "Когда закрывается 17-й тур? A. 4 декабря · B. 5 декабря · C. 6 декабря", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "Meteo: fino a −9 gradi di notte",
     "Что обещают синоптики? A. Жаркое лето · B. Мороз до −9 градусов · C. Дождь всю неделю", size=13.8, gap=0)
f.ex("A2", "Scelta multipla", "B", "Zenit contro Baltika alla 17ª giornata",
     "Кто играет в 17-м туре с «Балтикой»? A. «Рубин» · B. «Зенит» · C. «Спартак»", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "I pattini si possono noleggiare",
     "Что можно взять напрокат? A. Коньки · B. Площадку · C. Мороз", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. На этой неделе у неё обычная неделя: пять учебных дней и никаких праздников. Во вторник, 1 декабря, Маша идёт на каток на ВДНХ с друзьями: они катаются на коньках и пьют горячий чай. В четверг, 3 декабря, Маша идёт в кино с друзьями: они смотрят мультфильм «Ведьмин лес». В субботу, 5 декабря, Маша помогает волонтёрам: она раздаёт тёплые вещи. А в воскресенье, 6 декабря, Маша смотрит дерби «Спартак» — «Динамо» по телевизору.", 15, lh=1.3, split=False)
f.ex("A2", "Scelta multipla", "B", "Masha è una studentessa universitaria",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Scelta multipla", "B", "Alla pista di VDNKh martedì",
     "Куда Маша идёт во вторник? A. В университет · B. На каток на ВДНХ · C. На рынок", size=13.8, gap=0)
f.ex("A2", "Scelta multipla", "B", "Andare al cinema con gli amici giovedì",
     "Куда Маша идёт в четверг? A. В университет · B. В кино с друзьями · C. На рынок", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "Volontario sabato",
     "Что Маша делает в субботу? A. Смотрит футбол · B. Помогает волонтёрам · C. Покупает подарок", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Frasi", "Во вторник Маша идёт на каток на ВДНХ.", "Soggetto + verbo + oggetto",
     "во вторник / Маша / идёт на каток на ВДНХ → ___", instr="Frasi", size=13.8, gap=0)
f.ex("A2", "Frasi", "В четверг Маша идёт в кино.", "Soggetto + verbo + oggetto",
     "в четверг / Маша / идёт в кино → ___", instr="Frasi", size=13.8, gap=0)
f.ex("B1", "Frasi", "В субботу Маша помогает волонтёрам.", "Il tempo prima, il verbo al secondo posto",
     "в субботу / Маша / помогает волонтёрам → ___", instr="Frasi", size=13.8, gap=0)
f.ex("B1", "Frasi", "Сначала составьте список дел на неделю.", "Imperativo + oggetto",
     "сначала / составьте / список дел на неделю → ___", instr="Frasi", size=13.8, gap=0)
f.head("E　ПЕРЕВЕДИТЕ", 21, OLIVE, 5)
f.ex("A2", "Traduzione", "Martedì 1º dicembre, Giornata dell’hockey.", "Vedi pagina 6",
     "Во вторник, 1 декабря, — День хоккея. → ___", instr="Traduci in italiano", size=13.8, gap=0)
f.ex("B1", "Traduzione", "I pattini si possono noleggiare.", "Vedi pagina 2",
     "Коньки можно взять напрокат. → ___", instr="Traduci in italiano", size=13.8, gap=0)
f.ex("B1", "Traduzione", "Domenica ci sarà il derby Spartak–Dinamo.", "Vedi pagina 4",
     "В воскресенье будет дерби «Спартак» — «Динамо». → ___", instr="Traduci in italiano", size=13.8, gap=0)
f.ex("B2", "Traduzione", "Buon pattinaggio!", "una formula di augurio",
     "Хорошего катания! → ___", instr="Traduci in italiano", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Abbinamento",
            ["каток", "доброволец", "релиз", "мороз"],
            ["выход игры или фильма",
             "холод ниже нуля",
             "ледяная площадка",
             "человек, который помогает бесплатно"],
            ["c", "d", "a", "b"],
            ["pista di pattinaggio c", "volontario d", "uscita a", "gelo intenso b"],
            instr="Abbina")
f.head("G　ДИАЛОГ НА КАТКЕ", 21, OLIVE, 5)
f.ex("B1", "Scelta multipla", "A", "Vuole noleggiare i pattini",
     "— Здравствуйте! Я хочу взять коньки ___. (A. напрокат · B. списком)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "La pista è aperta fino alle 23:30",
     "— Хорошо. Каток работает до ___. (A. 23:30 · B. 19 ноября)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "tè caldo",
     "— А после катка мы будем пить ___ чай. (A. горячий · B. холодный)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "Vuole pattinare",
     "— А ещё я хочу ___ на коньках. (A. кататься · B. покупать)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "Buon pattinaggio",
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
f.bridge(f"Composizione (senza risposta unica); testo modello ({NWORDS} parole) sotto.")
f.ex("B1", "Composizione", "(Domanda aperta, testo modello qui sotto)", f"Vedi il testo modello nella sezione H di questa pagina ({NWORDS} parole)",
     "«Моя неделя 30 ноября — 6 декабря» Напишите 80–100 слов: что вы будете делать каждый день недели?", instr="Composizione", size=13.8, gap=0)
f.para("Пример: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ　SOLUZIONI — ORDINATE PER PAGINA; CERCA IL NUMERO DELL'ESERCIZIO", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Ogni risposta con una breve nota in italiano　✓ = testo modello", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— СТРАНИЦА {pg} —", 13.3, "sans", True, OLIVE, lh=1.13, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Composizione":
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
