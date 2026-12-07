# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · ТЕСТ И ОТВЕТЫ =================
CURPAGE[0] = 8
p = BSPage4()
p.band("ТЕСТ И ОТВЕТЫ　TESTE E RESPOSTAS", "Lucerna", "Большой тест недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　ХРОНИКА НЕДЕЛИ", 21, OLIVE, 5)
f.ex("B1", "Escolha múltipla", "A", "segunda-feira 14 de dezembro",
     "Неделя 14–20 декабря начинается ___ декабря. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "15 de dezembro",
     "Дерби «Динамо» — «Спартак» в КХЛ — ___ декабря. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "17 de dezembro",
     "«Щелкунчик» в Большом начинается ___ декабря. (A. 17 · B. 18)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "18 de dezembro",
     "«Роза Хутор» планирует открыть сезон ___ декабря. (A. 17 · B. 18)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "20 de dezembro",
     "День катания на коньках на ВДНХ — ___ декабря. (A. 20 · B. 21)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "31 de dezembro",
     "Зимние каникулы начинаются ___ декабря. (A. 30 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "11 de janeiro",
     "Дети вернутся за парты ___ января. (A. 11 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "10 de janeiro",
     "Фестиваль «Путешествие в Рождество» идёт до ___ января. (A. 11 · B. 10)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Escolha múltipla", "A", "17 de dezembro",
     "Когда выходят «Зима в Простоквашино» и «Дюна»? A. 17 декабря · B. 10 декабря · C. 1 января", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "34 recintos",
     "Сколько площадок у рождественского квеста? A. 17 · B. 34 · C. 35", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "16 medalhas",
     "Сколько медалей у сборной России в Пекине? A. 16 · B. 7 · C. 21", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "três ouros de Kornev",
     "Кто выиграл три золота в Пекине? A. Дрессел · B. Корнев · C. Овечкин", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Trusova é a única",
     "Кто единственная россиянка в финале Гран-при? A. Петросян · B. Трусова · C. Валиева", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "C", "44,66 segundos",
     "Рекорд Европы Корнева — ___ секунды. A. 21,31 · B. 49,96 · C. 44,66", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Washington — Calgary 10:3",
     "Какой счёт матча «Вашингтон» — «Калгари»? A. 2:4 · B. 10:3 · C. 3:0", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "patins de aluguer",
     "Что можно взять напрокат? A. Коньки · B. Площадку · C. Мороз", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. На этой неделе у неё обычная неделя: пять рабочих дней и два выходных. В четверг, 17 декабря, Маша идёт в Большой театр: она смотрит «Щелкунчика». В пятницу, 18 декабря, Маша идёт на каток на ВДНХ. В субботу, 19 декабря, Маша наряжает ёлку дома. А в воскресенье, 20 декабря, Маша идёт на ярмарку: она покупает подарки.", 15, lh=1.3, split=False)
f.ex("A2", "Escolha múltipla", "B", "Masha é estudante",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "ao Teatro Bolshoi",
     "Куда Маша идёт в четверг? A. В университет · B. В Большой театр · C. На рынок", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "A", "para a pista de VDNKh",
     "Куда Маша идёт в пятницу? A. На каток на ВДНХ · B. В кино · C. На ярмарку", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "C", "compra presentes",
     "Что Маша делает в воскресенье? A. Смотрит футбол · B. Работает · C. Покупает подарки", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Construção de frases", "В четверг Маша идёт в Большой театр.", "Sujeito + verbo + lugar",
     "в четверг / Маша / идёт в Большой театр → ___", instr="Forma a frase", size=13.8, gap=0)
f.ex("A2", "Construção de frases", "В пятницу Маша идёт на каток.", "Sujeito + verbo + lugar",
     "в пятницу / Маша / идёт на каток → ___", instr="Forma a frase", size=13.8, gap=0)
f.ex("B1", "Construção de frases", "В субботу Маша наряжает ёлку.", "Sujeito + verbo + complemento",
     "в субботу / Маша / наряжает ёлку → ___", instr="Forma a frase", size=13.8, gap=0)
f.ex("B1", "Construção de frases", "Сначала составьте список дел на неделю.", "o imperativo",
     "сначала / составьте / список дел на неделю → ___", instr="Forma a frase", size=13.8, gap=0)
f.head("E　ПЕРЕФРАЗИРУЙТЕ", 21, OLIVE, 5)
f.ex("B1", "Parafrasear", "Корнев — чемпион в трёх дисциплинах.", "«чемпион» = vencedor",
     "У Корнева три золота в Пекине. → Корнев — ___ в трёх дисциплинах. (чемпион)", instr="Parafraseia", size=13.8, gap=0)
f.ex("B1", "Parafrasear", "В финале Гран-при только одна россиянка — Трусова.", "«только одна» = a única",
     "Трусова — единственная россиянка в финале. → В финале Гран-при ___ россиянка — Трусова. (только одна)", instr="Parafraseia", size=13.8, gap=0)
f.ex("B2", "Parafrasear", "20 декабря — не рабочий день.", "«не» = negação",
     "20 декабря — выходной день. → 20 декабря ___ рабочий день. (не)", instr="Parafraseia", size=13.8, gap=0)
f.ex("B2", "Parafrasear", "Приятного катания!", "«приятного» = agradável",
     "Хорошего катания! → ___ катания! (Приятного)", instr="Parafraseia", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Associação de palavras",
            ["чемпионат", "метель", "сугроб", "каникулы"],
            ["сильный снег с ветром",
             "главный турнир страны",
             "дни без уроков",
             "большая куча снега"],
            ["b", "a", "d", "c"],
            ["campeonato b", "nevão a", "monte de neve d", "férias c"],
            instr="Associa os pares")
f.head("G　ДИАЛОГ НА КАТКЕ", 21, OLIVE, 5)
f.ex("B1", "Escolha múltipla", "A", "um presente para um amigo",
     "— Здравствуйте! Я хочу купить ___ для друга. (A. подарок · B. каток)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "até 10 de janeiro",
     "— Хорошо. «Путешествие в Рождество» идёт до ___ января. (A. 10 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "chá quente",
     "— А после катка мы будем пить ___ чай. (A. горячий · B. холодный)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "ir para a pista",
     "— А ещё я хочу ___ на каток. (A. пойти · B. купить)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "tem um bom dia",
     "— Спасибо! Хорошего ___! (A. дня · B. покупок)", size=13.8, gap=0)
f.head("H　НАПИШИТЕ САМИ", 21, OLIVE, 5)
MODELO = ("Моя неделя 14–20 декабря начинается в понедельник, 14 декабря. "
          "В понедельник я работаю, а вечером читаю Lucerna: чемпионат в Челябинске. "
          "Во вторник, 15 декабря, я смотрю дерби «Динамо» — «Спартак» по телевизору. "
          "В среду я готовлю подарки: скоро Новый год. "
          "В четверг, 17 декабря, я иду в кино с друзьями: мы смотрим «Зиму в Простоквашино». "
          "В пятницу я иду на каток на ВДНХ. "
          "В субботу, 19 декабря, я наряжаю ёлку дома. "
          "В воскресенье, 20 декабря, я иду на ярмарку и покупаю подарки. "
          "Мне нравится такая неделя!")
NWORDS = len(MODELO.split())
f.bridge(f"Escrita (sem resposta única); texto modelo ({NWORDS} palavras) abaixo.")
f.ex("B1", "Escrita", "(Pergunta aberta, texto modelo abaixo)", f"Ver o texto modelo na secção H desta página ({NWORDS} palavras)",
     "«Моя неделя 14–20 декабря» Напишите 80–100 слов: что вы будете делать каждый день недели?", instr="Escrita", size=13.8, gap=0)
f.para("Образец: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ — por página: procure o número do exercício", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Cada resposta com uma breve nota　✓ = texto modelo", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— СТРАНИЦА {pg} —", 13.3, "sans", True, OLIVE, lh=1.13, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Escrita":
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
