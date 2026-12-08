# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · ТЕСТ И ОТВЕТЫ =================
CURPAGE[0] = 8
p = BSPage4()
p.band("ТЕСТ И ОТВЕТЫ　TEST ET RÉPONSES", "Lucerna", "Большой тест недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　ХРОНИКА НЕДЕЛИ", 21, OLIVE, 5)
f.ex("B1", "Choix", "A", "lundi 14 décembre",
     "Неделя 14–20 декабря начинается ___ декабря. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "15 décembre",
     "Дерби «Динамо» — «Спартак» в КХЛ — ___ декабря. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "Choix", "A", "17 décembre",
     "«Щелкунчик» в Большом начинается ___ декабря. (A. 17 · B. 18)", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "18 décembre",
     "«Роза Хутор» планирует открыть сезон ___ декабря. (A. 17 · B. 18)", size=13.8, gap=0)
f.ex("B1", "Choix", "A", "20 décembre",
     "День катания на коньках на ВДНХ — ___ декабря. (A. 20 · B. 21)", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "31 décembre",
     "Зимние каникулы начинаются ___ декабря. (A. 30 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Choix", "A", "11 janvier",
     "Дети вернутся за парты ___ января. (A. 11 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "10 janvier",
     "Фестиваль «Путешествие в Рождество» идёт до ___ января. (A. 11 · B. 10)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Choix", "A", "17 décembre",
     "Когда выходят «Зима в Простоквашино» и «Дюна»? A. 17 декабря · B. 10 декабря · C. 1 января", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "34 lieux",
     "Сколько площадок у рождественского квеста? A. 17 · B. 34 · C. 35", size=13.8, gap=0)
f.ex("B1", "Choix", "A", "16 médailles",
     "Сколько медалей у сборной России в Пекине? A. 16 · B. 7 · C. 21", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "les trois médailles d'or de Kornev",
     "Кто выиграл три золота в Пекине? A. Дрессел · B. Корнев · C. Овечкин", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "Troussova est la seule",
     "Кто единственная россиянка в финале Гран-при? A. Петросян · B. Трусова · C. Валиева", size=13.8, gap=0)
f.ex("B1", "Choix", "C", "44,66 secondes",
     "Рекорд Европы Корнева — ___ секунды. A. 21,31 · B. 49,96 · C. 44,66", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "Washington — Calgary 10:3",
     "Какой счёт матча «Вашингтон» — «Калгари»? A. 2:4 · B. 10:3 · C. 3:0", size=13.8, gap=0)
f.ex("B1", "Choix", "A", "des patins à louer",
     "Что можно взять напрокат? A. Коньки · B. Площадку · C. Мороз", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. На этой неделе у неё обычная неделя: пять рабочих дней и два выходных. В четверг, 17 декабря, Маша идёт в Большой театр: она смотрит «Щелкунчика». В пятницу, 18 декабря, Маша идёт на каток на ВДНХ. В субботу, 19 декабря, Маша наряжает ёлку дома. А в воскресенье, 20 декабря, Маша идёт на ярмарку: она покупает подарки.", 15, lh=1.3, split=False)
f.ex("A2", "Choix", "B", "Macha est étudiante",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Choix", "B", "au Théâtre Bolchoï",
     "Куда Маша идёт в четверг? A. В университет · B. В Большой театр · C. На рынок", size=13.8, gap=0)
f.ex("A2", "Choix", "A", "à la patinoire de la VDNKh",
     "Куда Маша идёт в пятницу? A. На каток на ВДНХ · B. В кино · C. На ярмарку", size=13.8, gap=0)
f.ex("B1", "Choix", "C", "achète des cadeaux",
     "Что Маша делает в воскресенье? A. Смотрит футбол · B. Работает · C. Покупает подарки", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Phrases", "В четверг Маша идёт в Большой театр.", "Sujet + verbe + lieu",
     "в четверг / Маша / идёт в Большой театр → ___", instr="Formez la phrase", size=13.8, gap=0)
f.ex("A2", "Phrases", "В пятницу Маша идёт на каток.", "Sujet + verbe + lieu",
     "в пятницу / Маша / идёт на каток → ___", instr="Formez la phrase", size=13.8, gap=0)
f.ex("B1", "Phrases", "В субботу Маша наряжает ёлку.", "Sujet + verbe + complément",
     "в субботу / Маша / наряжает ёлку → ___", instr="Formez la phrase", size=13.8, gap=0)
f.ex("B1", "Phrases", "Сначала составьте список дел на неделю.", "l'impératif",
     "сначала / составьте / список дел на неделю → ___", instr="Formez la phrase", size=13.8, gap=0)
f.head("E　ПЕРЕФРАЗИРУЙТЕ", 21, OLIVE, 5)
f.ex("B1", "Reformuler", "Корнев — чемпион в трёх дисциплинах.", "«чемпион» = vainqueur",
     "У Корнева три золота в Пекине. → Корнев — ___ в трёх дисциплинах. (чемпион)", instr="Reformulez", size=13.8, gap=0)
f.ex("B1", "Reformuler", "В финале Гран-при только одна россиянка — Трусова.", "«только одна» = la seule",
     "Трусова — единственная россиянка в финале. → В финале Гран-при ___ россиянка — Трусова. (только одна)", instr="Reformulez", size=13.8, gap=0)
f.ex("B2", "Reformuler", "20 декабря — не рабочий день.", "«не» = négation",
     "20 декабря — выходной день. → 20 декабря ___ рабочий день. (не)", instr="Reformulez", size=13.8, gap=0)
f.ex("B2", "Reformuler", "Приятного катания!", "«приятного» = agréable",
     "Хорошего катания! → ___ катания! (Приятного)", instr="Reformulez", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Appariement",
            ["чемпионат", "метель", "сугроб", "каникулы"],
            ["сильный снег с ветром",
             "главный турнир страны",
             "дни без уроков",
             "большая куча снега"],
            ["b", "a", "d", "c"],
            ["championnat b", "tempête de neige a", "congère d", "vacances c"],
            instr="Associez les paires")
f.head("G　ДИАЛОГ НА КАТКЕ", 21, OLIVE, 5)
f.ex("B1", "Choix", "A", "un cadeau pour un ami",
     "— Здравствуйте! Я хочу купить ___ для друга. (A. подарок · B. каток)", size=13.8, gap=0)
f.ex("B1", "Choix", "A", "jusqu'au 10 janvier",
     "— Хорошо. «Путешествие в Рождество» идёт до ___ января. (A. 10 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Choix", "A", "du thé chaud",
     "— А после катка мы будем пить ___ чай. (A. горячий · B. холодный)", size=13.8, gap=0)
f.ex("B1", "Choix", "A", "aller à la patinoire",
     "— А ещё я хочу ___ на каток. (A. пойти · B. купить)", size=13.8, gap=0)
f.ex("B1", "Choix", "A", "bonne journée",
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
f.bridge(f"Rédaction (pas de réponse unique) ; texte modèle ({NWORDS} mots) ci-dessous.")
f.ex("B1", "Rédaction", "(Question ouverte, texte modèle ci-dessous)", f"Voir le texte modèle dans la section H de cette page ({NWORDS} mots)",
     "«Моя неделя 14–20 декабря» Напишите 80–100 слов: что вы будете делать каждый день недели?", instr="Rédaction", size=13.8, gap=0)
f.para("Образец: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ — CORRIGÉ — CLASSÉ PAR PAGE ; TROUVEZ LE NUMÉRO D'EXERCICE", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Chaque réponse avec une courte note en français　✓ = rédaction", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— СТРАНИЦА {pg} —", 13.3, "sans", True, OLIVE, lh=1.13, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Rédaction":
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
