# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · ТЕСТ И ОТВЕТЫ =================
CURPAGE[0] = 8
p = BSPage4()
p.band("ТЕСТ И ОТВЕТЫ　TEST EN ANTWOORDEN", "Lucerna", "Большой тест недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　ХРОНИКА НЕДЕЛИ", 21, OLIVE, 5)
f.ex("B1", "Meerkeuze", "A", "maandag 21 december",
     "Неделя 21–27 декабря начинается ___ декабря. (A. 21 · B. 22)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "22 december",
     "Главную ёлку украсят к ___ декабря. (A. 21 · B. 22)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "23 december",
     "«Кремлёвская ёлка 2.0» начинается ___ декабря. (A. 23 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "24 december",
     "«Локомотив» играет с ЦСКА ___ декабря. (A. 22 · B. 24)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "25 december",
     "Главная Кремлёвская ёлка открывается ___ декабря. (A. 25 · B. 26)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "31 december",
     "Зимние каникулы начинаются ___ декабря. (A. 30 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "11 januari",
     "Дети вернутся в школу ___ января. (A. 11 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "7 januari",
     "Рождество Христово в России — ___ января. (A. 25 · B. 7)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Meerkeuze", "A", "27 meter",
     "Какая высота главной ёлки? A. 27 метров · B. 20 метров · C. 95 метров", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "Vologda",
     "Какой город — новогодняя столица? A. Москва · B. Вологда · C. Клин", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "357 roebel",
     "Сколько стоит оливье по низким ценам сетей? A. 357 рублей · B. 610 рублей · C. 811 рублей", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "нишевый, niche",
     "Какое слово стало словом года? A. Куранты · B. Нишевый · C. Оливье", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "65 steden",
     "Сколько городов посетит поезд Деда Мороза? A. 24 · B. 65 · C. 11", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "C", "1.250 roebel",
     "Билет в Большой для молодёжи стоит ___ рублей. A. 5 000 · B. 8 500 · C. 1 250", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "22 december",
     "Когда дерби «Спартак» — «Динамо»? A. 24 декабря · B. 22 декабря · C. 27 декабря", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "schaatsen te huur",
     "Что можно взять напрокат? A. Коньки · B. Куранты · C. Мороз", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. На этой неделе у неё обычная неделя: пять рабочих дней и два выходных. В среду, 23 декабря, Маша идёт в Большой театр: она смотрит «Щелкунчика». В пятницу, 25 декабря, Маша работает, а вечером покупает подарки. В субботу, 26 декабря, Маша наряжает ёлку дома. А в воскресенье, 27 декабря, Маша идёт на каток с друзьями.", 15, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "B", "Masja is studente",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Meerkeuze", "B", "naar het Bolsjoj-theater",
     "Куда Маша идёт в среду? A. В университет · B. В Большой театр · C. На рынок", size=13.8, gap=0)
f.ex("A2", "Meerkeuze", "A", "koopt cadeaus",
     "Что Маша делает в пятницу вечером? A. Покупает подарки · B. Идёт на каток · C. Наряжает ёлку", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "C", "gaat naar de ijsbaan",
     "Что Маша делает в воскресенье? A. Смотрит футбол · B. Работает · C. Идёт на каток", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Zinnen maken", "В среду Маша идёт в Большой театр.", "Onderwerp + werkwoord + plaats",
     "в среду / Маша / идёт в Большой театр → ___", instr="Maak de zin", size=13.8, gap=0)
f.ex("A2", "Zinnen maken", "В пятницу Маша покупает подарки.", "Onderwerp + werkwoord + lijdend voorwerp",
     "в пятницу / Маша / покупает подарки → ___", instr="Maak de zin", size=13.8, gap=0)
f.ex("B1", "Zinnen maken", "В субботу Маша наряжает ёлку.", "Onderwerp + werkwoord + lijdend voorwerp",
     "в субботу / Маша / наряжает ёлку → ___", instr="Maak de zin", size=13.8, gap=0)
f.ex("B1", "Zinnen maken", "Сначала составьте список подарков.", "de gebiedende wijs",
     "сначала / составьте / список подарков → ___", instr="Maak de zin", size=13.8, gap=0)
f.head("E　ПЕРЕФРАЗИРУЙТЕ", 21, OLIVE, 5)
f.ex("B1", "Anders zeggen", "Главная ёлка — самая важная ёлка страны.", "«самая важная» = de belangrijkste",
     "Главная ёлка страны стоит в Кремле. → Главная ёлка — ___ ёлка страны. (самая важная)", instr="Zeg het anders", size=13.8, gap=0)
f.ex("B1", "Anders zeggen", "В поезде только один Дед Мороз.", "«только один» = de enige",
     "Дед Мороз в поезде — единственный. → В поезде ___ Дед Мороз. (только один)", instr="Zeg het anders", size=13.8, gap=0)
f.ex("B2", "Anders zeggen", "25 декабря — не выходной день.", "«не» = ontkenning",
     "25 декабря — рабочий день. → 25 декабря ___ выходной день. (не)", instr="Zeg het anders", size=13.8, gap=0)
f.ex("B2", "Anders zeggen", "С наступающим Новым годом!", "«с наступающим» = het feest komt eraan",
     "Скоро Новый год! → ___ Новым годом! (С наступающим)", instr="Zeg het anders", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Koppelen",
            ["куранты", "нишевый", "оливье", "каникулы"],
            ["для небольшой группы людей",
             "часы на башне Кремля",
             "дни без работы и уроков",
             "новогодний салат"],
            ["b", "a", "d", "c"],
            ["куранты b", "нишевый a", "оливье d", "каникулы c"],
            instr="Verbind de paren")
f.head("G　ДИАЛОГ В МАГАЗИНЕ", 21, OLIVE, 5)
f.ex("B1", "Meerkeuze", "A", "een cadeau voor een vriend",
     "— Здравствуйте! Я хочу купить ___ для друга. (A. подарок · B. каток)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "tot en met 10 januari",
     "— Хорошо. Каникулы продлятся до ___ января. (A. 10 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "hete thee",
     "— А после катка мы будем пить ___ чай. (A. горячий · B. холодный)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "naar de ijsbaan gaan",
     "— А ещё я хочу ___ на каток. (A. пойти · B. купить)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "een fijne dag",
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
f.bridge(f"Opstel (geen één juist antwoord); een voorbeeld ({NWORDS} woorden) staat hieronder.")
f.ex("B1", "Opstel", "(open opdracht; voorbeeld hieronder)", f"Voorbeeld in deel H ({NWORDS} woorden)",
     "«Мой план на каникулы» Напишите 80–100 слов: что вы будете делать на каникулах?", instr="Schrijf", size=13.8, gap=0)
f.para("Voorbeeld: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ — по страницам: найдите номер задания　ANTWOORDEN PER PAGINA", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Bij elk antwoord een korte toelichting　✓ = opstel", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Pagina {pg} —", 13.3, "sans", True, OLIVE, lh=1.13, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Opstel":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, lh=1.13, gap=0.5, split=False)
af.end_report()
print("P8 keys end col", af.ci, "y", af.y)
img_y = af.y + 24
img_h = 200
if af.ci == 3 and img_y + img_h + 90 < 2560:
    image(p, "morozko.jpg", COLX[3], img_y, CW, img_h)
    cy8 = caption(p, COLX[3], img_y + img_h, CW, "Morozko: een illustratie van Ivan Bilibin, 1932. Een wintersprookje voor december.",
                  "Illustratie: Ivan Bilibin — publiek domein (Wikimedia Commons)")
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
