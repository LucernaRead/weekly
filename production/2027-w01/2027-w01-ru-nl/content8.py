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
f.ex("B1", "Meerkeuze", "A", "maandag 4 januari",
     "Неделя начинается в понедельник, ___ января. (A. 4 · B. 7)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "6 januari",
     "Сочельник — ___ января. (A. 4 · B. 6)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "7 januari",
     "Рождество — в четверг, ___ января. (A. 7 · B. 10)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "4 januari",
     "Мультфильм «Грузовички» вышел ___ января. (A. 7 · B. 4)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "9 januari",
     "Закрытие праздника в Вологде — ___ января. (A. 9 · B. 11)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "10 januari",
     "Каникулы закончатся в воскресенье, ___ января. (A. 7 · B. 10)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "11 januari",
     "Дети вернутся в школу ___ января. (A. 11 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "14 januari",
     "Старый Новый год — ___ января. (A. 7 · B. 14)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Meerkeuze", "A", "elf",
     "Сколько дней длятся каникулы? A. Одиннадцать · B. Десять · C. Четыре", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "Vologda",
     "Какой город — новогодняя столица? A. Москва · B. Вологда · C. Ярославль", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "28 935 roebel",
     "Какой МРОТ с 1 января 2027 года? A. 28 935 рублей · B. 27 093 рубля · C. 20 227 рублей", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "сочельник = kerstavond",
     "Как называется вечер перед Рождеством? A. Святки · B. Сочельник · C. Колядки", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "15 dagen",
     "Сколько рабочих дней в январе? A. 31 день · B. 15 дней · C. 11 дней", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "C", "om 19:00",
     "Концерт в Вологде 9 января — в ___. A. 12:00 · B. 21:00 · C. 19:00", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "in Vologda",
     "Где закроют новогоднюю столицу? A. В Москве · B. В Вологде · C. В Ярославле", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "коньки = schaatsen, te huur",
     "Что можно взять напрокат? A. Коньки · B. Куранты · C. Полночь", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. В среду, 6 января, в сочельник, Маша дома с семьёй: они ждут первую звезду и едят сочиво. В четверг, 7 января, Рождество: Маша идёт в гости. В субботу, 9 января, она смотрит хоккей, а в воскресенье, 10 января, катается на коньках. В понедельник — снова учёба.", 15, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "B", "Masja is studente",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Meerkeuze", "B", "ze eet sotsjivo",
     "Что Маша ест в сочельник? A. Оливье · B. Сочиво · C. Вареники", size=13.8, gap=0)
f.ex("A2", "Meerkeuze", "A", "ze gaat op bezoek",
     "Что Маша делает 7 января? A. Идёт в гости · B. Учится · C. Работает", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "C", "ze gaat schaatsen",
     "Что Маша делает 10 января? A. Смотрит хоккей · B. Готовит сочиво · C. Катается на коньках", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Zinnen bouwen", "В сочельник мы ждём звезду.", "onderwerp + werkwoord + voorwerp",
     "в сочельник / мы / ждём звезду → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("A2", "Zinnen bouwen", "7 января Маша идёт в гости.", "onderwerp + werkwoord + plaats",
     "7 января / Маша / идёт в гости → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "Zinnen bouwen", "Я обещаю читать каждый день.", "onderwerp + werkwoord + werkwoord",
     "я / обещаю / читать каждый день → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "Zinnen bouwen", "Сначала соберите свой рюкзак.", "de gebiedende wijs",
     "сначала / соберите / свой рюкзак → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.head("E　ПЕРЕФРАЗИРУЙТЕ", 21, OLIVE, 5)
f.ex("B1", "Parafraseren", "Сочельник — вечер перед Рождеством.", "«перед Рождеством» = voor Kerstmis",
     "6 января — сочельник. → Сочельник — вечер ___ Рождеством. (перед)", instr="Parafraseer", size=13.8, gap=0)
f.ex("B1", "Parafraseren", "В январе только пятнадцать рабочих дней.", "«только» = alleen, slechts",
     "Рабочих дней в январе — пятнадцать. → В январе ___ пятнадцать рабочих дней. (только)", instr="Parafraseer", size=13.8, gap=0)
f.ex("B2", "Parafraseren", "Рождество — не 25 декабря, а 7 января.", "«не..., а...» = niet..., maar...",
     "Рождество в России 7 января. → Рождество — ___ 25 декабря, а 7 января. (не)", instr="Parafraseer", size=13.8, gap=0)
f.ex("B2", "Parafraseren", "С Рождеством!", "een feestgroet",
     "Поздравляю вас! → ___ Рождеством! (С)", instr="Parafraseer", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Koppelen",
            ["сочельник", "Святки", "ярмарка", "каникулы"],
            ["дни после Рождества",
             "вечер перед Рождеством",
             "дни без работы и уроков",
             "праздничный рынок"],
            ["b", "a", "d", "c"],
            ["сочельник b", "Святки a", "ярмарка d", "каникулы c"],
            instr="Koppel de paren")
f.head("G　ДИАЛОГ В КИНО", 21, OLIVE, 5)
f.ex("B1", "Meerkeuze", "A", "kaartjes voor de film",
     "— Здравствуйте! Я хочу купить ___ на «Чебурашку 3». (A. билеты · B. коньки)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "tot 10 januari",
     "— Хорошо. Каникулы продлятся до ___ января. (A. 10 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "hete thee",
     "— А после кино мы будем пить ___ чай. (A. горячий · B. холодный)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "naar de ijsbaan gaan",
     "— А ещё я хочу ___ на каток. (A. пойти · B. купить)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "een fijne dag",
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
f.bridge(f"Schrijven (geen één juist antwoord); een voorbeeld ({NWORDS} woorden) staat hieronder.")
f.ex("B1", "Schrijven", "(open opdracht; voorbeeld hieronder)", f"Voorbeeld in deel H ({NWORDS} woorden)",
     "«Мои каникулы» Напишите 80–100 слов: как вы проведёте последнюю неделю каникул?", instr="Schrijven", size=13.8, gap=0)
f.para("Voorbeeld: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ — по страницам: найдите номер задания　ANTWOORDEN — ZOEK OP NUMMER", 25, "sans", True, OLIVE)
p.text(NOTE_RIGHT, 1302, "Korte uitleg bij elke oefening; ✓ — schrijven", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 13.3, "sans", True, OLIVE, lh=1.13, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schrijven":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, lh=1.13, gap=0.5, split=False)
af.end_report()
print("P8 keys end col", af.ci, "y", af.y)
img_y = af.y + 24
img_h = 200
if af.ci == 3 and img_y + img_h + 90 < 2560:
    image(p, "morozko.jpg", COLX[3], img_y, CW, img_h)
    cy8 = caption(p, COLX[3], img_y + img_h, CW, "Morozko: een illustratie van Ivan Bilibin, 1932. Een wintersprookje voor Kerstmis.",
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
