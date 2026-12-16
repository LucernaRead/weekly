# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · ТЕСТ И ОТВЕТЫ =================
CURPAGE[0] = 8
p = BSPage4()
p.band("ТЕСТ И ОТВЕТЫ　TESTE E SOLUÇÕES", "Lucerna", "Большой тест недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　ХРОНИКА НЕДЕЛИ", 21, OLIVE, 5)
f.ex("B1", "Escolha", "A", "segunda-feira, 21 de dezembro",
     "Неделя 21–27 декабря начинается ___ декабря. (A. 21 · B. 22)", size=13.8, gap=0)
f.ex("B1", "Escolha", "B", "22 de dezembro",
     "Главную ёлку украсят к ___ декабря. (A. 21 · B. 22)", size=13.8, gap=0)
f.ex("B1", "Escolha", "A", "23 de dezembro",
     "«Кремлёвская ёлка 2.0» начинается ___ декабря. (A. 23 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Escolha", "B", "24 de dezembro",
     "«Локомотив» играет с ЦСКА ___ декабря. (A. 22 · B. 24)", size=13.8, gap=0)
f.ex("B1", "Escolha", "A", "25 de dezembro",
     "Главная Кремлёвская ёлка открывается ___ декабря. (A. 25 · B. 26)", size=13.8, gap=0)
f.ex("B1", "Escolha", "B", "31 de dezembro",
     "Зимние каникулы начинаются ___ декабря. (A. 30 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Escolha", "A", "11 de janeiro",
     "Дети вернутся в школу ___ января. (A. 11 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Escolha", "B", "7 de janeiro",
     "Рождество Христово в России — ___ января. (A. 25 · B. 7)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Escolha", "A", "27 metros",
     "Какая высота главной ёлки? A. 27 метров · B. 20 метров · C. 95 метров", size=13.8, gap=0)
f.ex("B1", "Escolha", "B", "Vologda",
     "Какой город — новогодняя столица? A. Москва · B. Вологда · C. Клин", size=13.8, gap=0)
f.ex("B1", "Escolha", "A", "357 rublos",
     "Сколько стоит оливье по низким ценам сетей? A. 357 рублей · B. 610 рублей · C. 811 рублей", size=13.8, gap=0)
f.ex("B1", "Escolha", "B", "нишевый, de nicho",
     "Какое слово стало словом года? A. Куранты · B. Нишевый · C. Оливье", size=13.8, gap=0)
f.ex("B1", "Escolha", "B", "65 cidades",
     "Сколько городов посетит поезд Деда Мороза? A. 24 · B. 65 · C. 11", size=13.8, gap=0)
f.ex("B1", "Escolha", "C", "1 250 rublos",
     "Билет в Большой для молодёжи стоит ___ рублей. A. 5 000 · B. 8 500 · C. 1 250", size=13.8, gap=0)
f.ex("B1", "Escolha", "B", "22 de dezembro",
     "Когда дерби «Спартак» — «Динамо»? A. 24 декабря · B. 22 декабря · C. 27 декабря", size=13.8, gap=0)
f.ex("B1", "Escolha", "A", "patins de aluguer",
     "Что можно взять напрокат? A. Коньки · B. Куранты · C. Мороз", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. На этой неделе у неё обычная неделя: пять рабочих дней и два выходных. В среду, 23 декабря, Маша идёт в Большой театр: она смотрит «Щелкунчика». В пятницу, 25 декабря, Маша работает, а вечером покупает подарки. В субботу, 26 декабря, Маша наряжает ёлку дома. А в воскресенье, 27 декабря, Маша идёт на каток с друзьями.", 15, lh=1.3, split=False)
f.ex("A2", "Escolha", "B", "Masha é estudante",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Escolha", "B", "ao teatro Bolshoi",
     "Куда Маша идёт в среду? A. В университет · B. В Большой театр · C. На рынок", size=13.8, gap=0)
f.ex("A2", "Escolha", "A", "ela compra prendas",
     "Что Маша делает в пятницу вечером? A. Покупает подарки · B. Идёт на каток · C. Наряжает ёлку", size=13.8, gap=0)
f.ex("B1", "Escolha", "C", "ela vai à pista de gelo",
     "Что Маша делает в воскресенье? A. Смотрит футбол · B. Работает · C. Идёт на каток", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Frases", "В среду Маша идёт в Большой театр.", "Sujeito + verbo + lugar",
     "в среду / Маша / идёт в Большой театр → ___", instr="Forme a frase", size=13.8, gap=0)
f.ex("A2", "Frases", "В пятницу Маша покупает подарки.", "Sujeito + verbo + complemento",
     "в пятницу / Маша / покупает подарки → ___", instr="Forme a frase", size=13.8, gap=0)
f.ex("B1", "Frases", "В субботу Маша наряжает ёлку.", "Sujeito + verbo + complemento",
     "в субботу / Маша / наряжает ёлку → ___", instr="Forme a frase", size=13.8, gap=0)
f.ex("B1", "Frases", "Сначала составьте список подарков.", "o imperativo",
     "сначала / составьте / список подарков → ___", instr="Forme a frase", size=13.8, gap=0)
f.head("E　ПЕРЕФРАЗИРУЙТЕ", 21, OLIVE, 5)
f.ex("B1", "Reformular", "Главная ёлка — самая важная ёлка страны.", "«самая важная» = a mais importante",
     "Главная ёлка страны стоит в Кремле. → Главная ёлка — ___ ёлка страны. (самая важная)", instr="Reformule", size=13.8, gap=0)
f.ex("B1", "Reformular", "В поезде только один Дед Мороз.", "«только один» = o único",
     "Дед Мороз в поезде — единственный. → В поезде ___ Дед Мороз. (только один)", instr="Reformule", size=13.8, gap=0)
f.ex("B2", "Reformular", "25 декабря — не выходной день.", "«не» = a negação",
     "25 декабря — рабочий день. → 25 декабря ___ выходной день. (не)", instr="Reformule", size=13.8, gap=0)
f.ex("B2", "Reformular", "С наступающим Новым годом!", "«с наступающим» = a festa aproxima-se",
     "Скоро Новый год! → ___ Новым годом! (С наступающим)", instr="Reformule", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Associação",
            ["куранты", "нишевый", "оливье", "каникулы"],
            ["для небольшой группы людей",
             "часы на башне Кремля",
             "дни без работы и уроков",
             "новогодний салат"],
            ["b", "a", "d", "c"],
            ["куранты b", "нишевый a", "оливье d", "каникулы c"],
            instr="Ligue os pares")
f.head("G　ДИАЛОГ В МАГАЗИНЕ", 21, OLIVE, 5)
f.ex("B1", "Escolha", "A", "uma prenda para um amigo",
     "— Здравствуйте! Я хочу купить ___ для друга. (A. подарок · B. каток)", size=13.8, gap=0)
f.ex("B1", "Escolha", "A", "até 10 de janeiro, inclusive",
     "— Хорошо. Каникулы продлятся до ___ января. (A. 10 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Escolha", "A", "um chá quente",
     "— А после катка мы будем пить ___ чай. (A. горячий · B. холодный)", size=13.8, gap=0)
f.ex("B1", "Escolha", "A", "ir à pista de gelo",
     "— А ещё я хочу ___ на каток. (A. пойти · B. купить)", size=13.8, gap=0)
f.ex("B1", "Escolha", "A", "um bom dia",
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
f.bridge(f"Redação (sem resposta única); texto modelo ({NWORDS} palavras) abaixo.")
f.ex("B1", "Redação", "(pergunta aberta, texto modelo abaixo)", f"Texto modelo na secção H ({NWORDS} palavras)",
     "«Мой план на каникулы» Напишите 80–100 слов: что вы будете делать на каникулах?", instr="Escreva", size=13.8, gap=0)
f.para("Texto modelo: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ — по страницам: найдите номер задания　SOLUÇÕES — ENCONTRE O SEU EXERCÍCIO", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Uma nota curta para cada exercício; ✓ — redação", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Página {pg} —", 13.3, "sans", True, OLIVE, lh=1.13, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Redação":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, lh=1.13, gap=0.5, split=False)
af.end_report()
print("P8 keys end col", af.ci, "y", af.y)
img_y = af.y + 24
img_h = 200
if af.ci == 3 and img_y + img_h + 90 < 2560:
    image(p, "morozko.jpg", COLX[3], img_y, CW, img_h)
    cy8 = caption(p, COLX[3], img_y + img_h, CW, "Morozko: ilustração de Ivan Bilibin, 1932. Um conto de inverno para dezembro.",
                  "Ilustração: Ivan Bilibin — domínio público (Wikimedia Commons)")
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
