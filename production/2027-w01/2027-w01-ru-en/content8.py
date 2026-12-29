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
f.ex("B1", "Multiple choice", "A", "Monday 4 January",
     "Неделя начинается в понедельник, ___ января. (A. 4 · B. 7)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "6 January",
     "Сочельник — ___ января. (A. 4 · B. 6)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "7 January",
     "Рождество — в четверг, ___ января. (A. 7 · B. 10)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "4 January",
     "Мультфильм «Грузовички» вышел ___ января. (A. 7 · B. 4)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "9 January",
     "Закрытие праздника в Вологде — ___ января. (A. 9 · B. 11)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "10 January",
     "Каникулы закончатся в воскресенье, ___ января. (A. 7 · B. 10)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "11 January",
     "Дети вернутся в школу ___ января. (A. 11 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "14 January",
     "Старый Новый год — ___ января. (A. 7 · B. 14)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Multiple choice", "A", "eleven",
     "Сколько дней длятся каникулы? A. Одиннадцать · B. Десять · C. Четыре", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "Vologda",
     "Какой город — новогодняя столица? A. Москва · B. Вологда · C. Ярославль", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "28,935 roubles",
     "Какой МРОТ с 1 января 2027 года? A. 28 935 рублей · B. 27 093 рубля · C. 20 227 рублей", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "сочельник = Christmas Eve",
     "Как называется вечер перед Рождеством? A. Святки · B. Сочельник · C. Колядки", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "15 days",
     "Сколько рабочих дней в январе? A. 31 день · B. 15 дней · C. 11 дней", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "C", "at 19:00",
     "Концерт в Вологде 9 января — в ___. A. 12:00 · B. 21:00 · C. 19:00", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "in Vologda",
     "Где закроют новогоднюю столицу? A. В Москве · B. В Вологде · C. В Ярославле", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "коньки = skates, for hire",
     "Что можно взять напрокат? A. Коньки · B. Куранты · C. Полночь", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. В среду, 6 января, в сочельник, Маша дома с семьёй: они ждут первую звезду и едят сочиво. В четверг, 7 января, Рождество: Маша идёт в гости. В субботу, 9 января, она смотрит хоккей, а в воскресенье, 10 января, катается на коньках. В понедельник — снова учёба.", 15, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "B", "Masha is a student",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Multiple choice", "B", "she eats sochivo",
     "Что Маша ест в сочельник? A. Оливье · B. Сочиво · C. Вареники", size=13.8, gap=0)
f.ex("A2", "Multiple choice", "A", "she goes visiting",
     "Что Маша делает 7 января? A. Идёт в гости · B. Учится · C. Работает", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "C", "she goes skating",
     "Что Маша делает 10 января? A. Смотрит хоккей · B. Готовит сочиво · C. Катается на коньках", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Sentence building", "В сочельник мы ждём звезду.", "subject + verb + object",
     "в сочельник / мы / ждём звезду → ___", instr="Build the sentence", size=13.8, gap=0)
f.ex("A2", "Sentence building", "7 января Маша идёт в гости.", "subject + verb + place",
     "7 января / Маша / идёт в гости → ___", instr="Build the sentence", size=13.8, gap=0)
f.ex("B1", "Sentence building", "Я обещаю читать каждый день.", "subject + verb + verb",
     "я / обещаю / читать каждый день → ___", instr="Build the sentence", size=13.8, gap=0)
f.ex("B1", "Sentence building", "Сначала соберите свой рюкзак.", "the imperative",
     "сначала / соберите / свой рюкзак → ___", instr="Build the sentence", size=13.8, gap=0)
f.head("E　ПЕРЕФРАЗИРУЙТЕ", 21, OLIVE, 5)
f.ex("B1", "Paraphrase", "Сочельник — вечер перед Рождеством.", "«перед Рождеством» = before Christmas",
     "6 января — сочельник. → Сочельник — вечер ___ Рождеством. (перед)", instr="Paraphrase", size=13.8, gap=0)
f.ex("B1", "Paraphrase", "В январе только пятнадцать рабочих дней.", "«только» = only, just",
     "Рабочих дней в январе — пятнадцать. → В январе ___ пятнадцать рабочих дней. (только)", instr="Paraphrase", size=13.8, gap=0)
f.ex("B2", "Paraphrase", "Рождество — не 25 декабря, а 7 января.", "«не..., а...» = not..., but...",
     "Рождество в России 7 января. → Рождество — ___ 25 декабря, а 7 января. (не)", instr="Paraphrase", size=13.8, gap=0)
f.ex("B2", "Paraphrase", "С Рождеством!", "a holiday greeting",
     "Поздравляю вас! → ___ Рождеством! (С)", instr="Paraphrase", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Matching",
            ["сочельник", "Святки", "ярмарка", "каникулы"],
            ["дни после Рождества",
             "вечер перед Рождеством",
             "дни без работы и уроков",
             "праздничный рынок"],
            ["b", "a", "d", "c"],
            ["сочельник b", "Святки a", "ярмарка d", "каникулы c"],
            instr="Match the pairs")
f.head("G　ДИАЛОГ В КИНО", 21, OLIVE, 5)
f.ex("B1", "Multiple choice", "A", "tickets for the film",
     "— Здравствуйте! Я хочу купить ___ на «Чебурашку 3». (A. билеты · B. коньки)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "until 10 January",
     "— Хорошо. Каникулы продлятся до ___ января. (A. 10 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "hot tea",
     "— А после кино мы будем пить ___ чай. (A. горячий · B. холодный)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "to go to the rink",
     "— А ещё я хочу ___ на каток. (A. пойти · B. купить)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "have a nice day",
     "— Спасибо! Хорошего ___! (A. дня · B. покупок)", size=13.8, gap=0)
f.head("H　НАПИШИТЕ САМИ", 21, OLIVE, 5)
MODELO = ("Мои каникулы заканчиваются, но неделя ещё тихая и хорошая. "
          "В среду, 6 января, в сочельник, я дома с семьёй: мы ждём первую звезду и едим сочиво. "
          "7 января — Рождество: мы пойдём в гости и будем петь колядки. "
          "В пятницу я посмотрю хоккей, а в субботу поеду на каток с друзьями. "
          "В воскресенье, 10 января, я соберу рюкзак и приготовлюсь к учёбе. "
          "11 января — снова в университет. А 14 января — Старый Новый год и вареники с сюрпризом! "
          "С Рождеством!")
NWORDS = len(MODELO.split())
f.bridge(f"Writing (no single right answer); a model ({NWORDS} words) is below.")
f.ex("B1", "writing", "(open task; model below)", f"Model in section H ({NWORDS} words)",
     "«Мои каникулы» Напишите 80–100 слов: как вы проведёте последнюю неделю каникул?", instr="Write", size=13.8, gap=0)
f.para("Model: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ — по страницам: найдите номер задания　ANSWERS — FIND YOUR EXERCISE BY NUMBER", 25, "sans", True, OLIVE)
p.text(NOTE_RIGHT, 1302, "A short note for every exercise; ✓ — writing", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGE {pg} —", 13.3, "sans", True, OLIVE, lh=1.13, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "writing":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, lh=1.13, gap=0.5, split=False)
af.end_report()
print("P8 keys end col", af.ci, "y", af.y)
img_y = af.y + 24
img_h = 200
if af.ci == 3 and img_y + img_h + 90 < 2560:
    image(p, "morozko.jpg", COLX[3], img_y, CW, img_h)
    cy8 = caption(p, COLX[3], img_y + img_h, CW, "Morozko: an illustration by Ivan Bilibin, 1932. A winter fairy tale for Christmas.",
                  "Illustration: Ivan Bilibin — public domain (Wikimedia Commons)")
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
