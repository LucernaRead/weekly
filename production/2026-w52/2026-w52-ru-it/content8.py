# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · ТЕСТ И ОТВЕТЫ =================
CURPAGE[0] = 8
p = BSPage4()
p.band("ТЕСТ И ОТВЕТЫ　TEST E RISPOSTE", "Lucerna", "Большой тест недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　ХРОНИКА НЕДЕЛИ", 21, OLIVE, 5)
f.ex("B1", "Scelta multipla", "A", "lunedì 21 dicembre",
     "Неделя 21–27 декабря начинается ___ декабря. (A. 21 · B. 22)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "22 dicembre",
     "Главную ёлку украсят к ___ декабря. (A. 21 · B. 22)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "23 dicembre",
     "«Кремлёвская ёлка 2.0» начинается ___ декабря. (A. 23 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "24 dicembre",
     "«Локомотив» играет с ЦСКА ___ декабря. (A. 22 · B. 24)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "25 dicembre",
     "Главная Кремлёвская ёлка открывается ___ декабря. (A. 25 · B. 26)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "31 dicembre",
     "Зимние каникулы начинаются ___ декабря. (A. 30 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "11 gennaio",
     "Дети вернутся в школу ___ января. (A. 11 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "7 gennaio",
     "Рождество Христово в России — ___ января. (A. 25 · B. 7)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Scelta multipla", "A", "27 metri",
     "Какая высота главной ёлки? A. 27 метров · B. 20 метров · C. 95 метров", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "Vologda",
     "Какой город — новогодняя столица? A. Москва · B. Вологда · C. Клин", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "357 rubli",
     "Сколько стоит оливье по низким ценам сетей? A. 357 рублей · B. 610 рублей · C. 811 рублей", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "нишевый, di nicchia",
     "Какое слово стало словом года? A. Куранты · B. Нишевый · C. Оливье", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "65 città",
     "Сколько городов посетит поезд Деда Мороза? A. 24 · B. 65 · C. 11", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "C", "1.250 rubli",
     "Билет в Большой для молодёжи стоит ___ рублей. A. 5 000 · B. 8 500 · C. 1 250", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "22 dicembre",
     "Когда дерби «Спартак» — «Динамо»? A. 24 декабря · B. 22 декабря · C. 27 декабря", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "pattini a noleggio",
     "Что можно взять напрокат? A. Коньки · B. Куранты · C. Мороз", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. На этой неделе у неё обычная неделя: пять рабочих дней и два выходных. В среду, 23 декабря, Маша идёт в Большой театр: она смотрит «Щелкунчика». В пятницу, 25 декабря, Маша работает, а вечером покупает подарки. В субботу, 26 декабря, Маша наряжает ёлку дома. А в воскресенье, 27 декабря, Маша идёт на каток с друзьями.", 15, lh=1.3, split=False)
f.ex("A2", "Scelta multipla", "B", "Maša è una studentessa",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Scelta multipla", "B", "al teatro Bol’šoj",
     "Куда Маша идёт в среду? A. В университет · B. В Большой театр · C. На рынок", size=13.8, gap=0)
f.ex("A2", "Scelta multipla", "A", "compra i regali",
     "Что Маша делает в пятницу вечером? A. Покупает подарки · B. Идёт на каток · C. Наряжает ёлку", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "C", "va alla pista di pattinaggio",
     "Что Маша делает в воскресенье? A. Смотрит футбол · B. Работает · C. Идёт на каток", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Costruzione di frasi", "В среду Маша идёт в Большой театр.", "Soggetto + verbo + luogo",
     "в среду / Маша / идёт в Большой театр → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("A2", "Costruzione di frasi", "В пятницу Маша покупает подарки.", "Soggetto + verbo + complemento",
     "в пятницу / Маша / покупает подарки → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Costruzione di frasi", "В субботу Маша наряжает ёлку.", "Soggetto + verbo + complemento",
     "в субботу / Маша / наряжает ёлку → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Costruzione di frasi", "Сначала составьте список подарков.", "l’imperativo",
     "сначала / составьте / список подарков → ___", instr="Forma la frase", size=13.8, gap=0)
f.head("E　ПЕРЕФРАЗИРУЙТЕ", 21, OLIVE, 5)
f.ex("B1", "Parafrasi", "Главная ёлка — самая важная ёлка страны.", "«самая важная» = la più importante",
     "Главная ёлка страны стоит в Кремле. → Главная ёлка — ___ ёлка страны. (самая важная)", instr="Parafrasa", size=13.8, gap=0)
f.ex("B1", "Parafrasi", "В поезде только один Дед Мороз.", "«только один» = l’unico",
     "Дед Мороз в поезде — единственный. → В поезде ___ Дед Мороз. (только один)", instr="Parafrasa", size=13.8, gap=0)
f.ex("B2", "Parafrasi", "25 декабря — не выходной день.", "«не» = negazione",
     "25 декабря — рабочий день. → 25 декабря ___ выходной день. (не)", instr="Parafrasa", size=13.8, gap=0)
f.ex("B2", "Parafrasi", "С наступающим Новым годом!", "«с наступающим» = la festa è vicina",
     "Скоро Новый год! → ___ Новым годом! (С наступающим)", instr="Parafrasa", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Abbinamento di parole",
            ["куранты", "нишевый", "оливье", "каникулы"],
            ["для небольшой группы людей",
             "часы на башне Кремля",
             "дни без работы и уроков",
             "новогодний салат"],
            ["b", "a", "d", "c"],
            ["куранты b", "нишевый a", "оливье d", "каникулы c"],
            instr="Collega le coppie")
f.head("G　ДИАЛОГ В МАГАЗИНЕ", 21, OLIVE, 5)
f.ex("B1", "Scelta multipla", "A", "un regalo per un amico",
     "— Здравствуйте! Я хочу купить ___ для друга. (A. подарок · B. каток)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "fino al 10 gennaio",
     "— Хорошо. Каникулы продлятся до ___ января. (A. 10 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "tè caldo",
     "— А после катка мы будем пить ___ чай. (A. горячий · B. холодный)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "andare alla pista di pattinaggio",
     "— А ещё я хочу ___ на каток. (A. пойти · B. купить)", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "buona giornata",
     "— Спасибо! Хорошего ___! (A. дня · B. покупок)", size=13.8, gap=0)
f.head("H　НАПИШИТЕ САМИ", 21, OLIVE, 5)
MODELO = ("Мой план на каникулы начинается 31 декабря. "
          "В четверг, 31 декабря, я дома с семьёй: мы наряжаем ёлку и готовим оливье. "
          "В полночь мы слушаем куранты и загадываем желания. "
          "1 января я иду в кино с друзьями: мы смотрим «Чебурашку 3». "
          "2 января я смотрю «Песню года» по телевизору. "
          "Потом я катаюсь на коньках, читаю книги и гуляю по городу. "
          "7 января — Рождество: мы идём в гости. "
          "10 января я готовлюсь к работе, а 11 января возвращаюсь в офис. "
          "Мне нравятся такие каникулы!")
NWORDS = len(MODELO.split())
f.bridge(f"Tema (senza un’unica risposta); testo modello ({NWORDS} parole) sotto.")
f.ex("B1", "Tema", "(compito aperto, testo modello sotto)", f"Testo modello nella sezione H ({NWORDS} parole)",
     "«Мой план на каникулы» Напишите 80–100 слов: что вы будете делать на каникулах?", instr="Tema", size=13.8, gap=0)
f.para("Testo modello: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ — по страницам: найдите номер задания　RISPOSTE — CERCA IL NUMERO DELL’ESERCIZIO", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Una nota breve per risposta　✓ = tema", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 13.3, "sans", True, OLIVE, lh=1.13, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Tema":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, lh=1.13, gap=0.5, split=False)
af.end_report()
print("P8 keys end col", af.ci, "y", af.y)
img_y = af.y + 24
img_h = 200
if af.ci == 3 and img_y + img_h + 90 < 2560:
    image(p, "morozko.jpg", COLX[3], img_y, CW, img_h)
    cy8 = caption(p, COLX[3], img_y + img_h, CW, "Morozko: illustrazione di Ivan Bilibin, 1932. Una fiaba d’inverno per dicembre.",
                  "Illustrazione: Ivan Bilibin — pubblico dominio (Wikimedia Commons)")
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
