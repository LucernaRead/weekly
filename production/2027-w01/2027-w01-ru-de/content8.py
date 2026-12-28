# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · ТЕСТ И ОТВЕТЫ =================
CURPAGE[0] = 8
p = BSPage4()
p.band("ТЕСТ И ОТВЕТЫ　TEST UND ANTWORTEN", "Lucerna", "Большой тест недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　ХРОНИКА НЕДЕЛИ", 21, OLIVE, 5)
f.ex("B1", "Ankreuzen", "A", "Montag, 4. Januar",
     "Неделя начинается в понедельник, ___ января. (A. 4 · B. 7)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "6. Januar",
     "Сочельник — ___ января. (A. 4 · B. 6)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "7. Januar",
     "Рождество — в четверг, ___ января. (A. 7 · B. 10)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "4. Januar",
     "Мультфильм «Грузовички» вышел ___ января. (A. 7 · B. 4)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "9. Januar",
     "Закрытие праздника в Вологде — ___ января. (A. 9 · B. 11)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "10. Januar",
     "Каникулы закончатся в воскресенье, ___ января. (A. 7 · B. 10)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "11. Januar",
     "Дети вернутся в школу ___ января. (A. 11 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "14. Januar",
     "Старый Новый год — ___ января. (A. 7 · B. 14)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Ankreuzen", "A", "elf",
     "Сколько дней длятся каникулы? A. Одиннадцать · B. Десять · C. Четыре", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "Wologda",
     "Какой город — новогодняя столица? A. Москва · B. Вологда · C. Ярославль", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "28 935 Rubel",
     "Какой МРОТ с 1 января 2027 года? A. 28 935 рублей · B. 27 093 рубля · C. 20 227 рублей", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "сочельник = der Heiligabend",
     "Как называется вечер перед Рождеством? A. Святки · B. Сочельник · C. Колядки", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "15 Tage",
     "Сколько рабочих дней в январе? A. 31 день · B. 15 дней · C. 11 дней", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "C", "um 19:00",
     "Концерт в Вологде 9 января — в ___. A. 12:00 · B. 21:00 · C. 19:00", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "in Wologda",
     "Где закроют новогоднюю столицу? A. В Москве · B. В Вологде · C. В Ярославле", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "коньки = Schlittschuhe, zum Ausleihen",
     "Что можно взять напрокат? A. Коньки · B. Куранты · C. Полночь", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. В среду, 6 января, в сочельник, Маша дома с семьёй: они ждут первую звезду и едят сочиво. В четверг, 7 января, Рождество: Маша идёт в гости. В субботу, 9 января, она смотрит хоккей, а в воскресенье, 10 января, катается на коньках. В понедельник — снова учёба.", 15, lh=1.3, split=False)
f.ex("A2", "Ankreuzen", "B", "Mascha ist Studentin",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Ankreuzen", "B", "sie isst Sotschiwo",
     "Что Маша ест в сочельник? A. Оливье · B. Сочиво · C. Вареники", size=13.8, gap=0)
f.ex("A2", "Ankreuzen", "A", "sie geht zu Besuch",
     "Что Маша делает 7 января? A. Идёт в гости · B. Учится · C. Работает", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "C", "sie läuft Schlittschuh",
     "Что Маша делает 10 января? A. Смотрит хоккей · B. Готовит сочиво · C. Катается на коньках", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Sätze bilden", "В сочельник мы ждём звезду.", "Subjekt + Verb + Objekt",
     "в сочельник / мы / ждём звезду → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("A2", "Sätze bilden", "7 января Маша идёт в гости.", "Subjekt + Verb + Ort",
     "7 января / Маша / идёт в гости → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("B1", "Sätze bilden", "Я обещаю читать каждый день.", "Subjekt + Verb + Verb",
     "я / обещаю / читать каждый день → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("B1", "Sätze bilden", "Сначала соберите свой рюкзак.", "der Imperativ",
     "сначала / соберите / свой рюкзак → ___", instr="Sätze bilden", size=13.8, gap=0)
f.head("E　ПЕРЕФРАЗИРУЙТЕ", 21, OLIVE, 5)
f.ex("B1", "Umformulieren", "Сочельник — вечер перед Рождеством.", "«перед Рождеством» = vor Weihnachten",
     "6 января — сочельник. → Сочельник — вечер ___ Рождеством. (перед)", instr="Umformulieren", size=13.8, gap=0)
f.ex("B1", "Umformulieren", "В январе только пятнадцать рабочих дней.", "«только» = nur, wenig",
     "Рабочих дней в январе — пятнадцать. → В январе ___ пятнадцать рабочих дней. (только)", instr="Umformulieren", size=13.8, gap=0)
f.ex("B2", "Umformulieren", "Рождество — не 25 декабря, а 7 января.", "«не..., а...» = nicht ..., sondern ... (Gegensatz)",
     "Рождество в России 7 января. → Рождество — ___ 25 декабря, а 7 января. (не)", instr="Umformulieren", size=13.8, gap=0)
f.ex("B2", "Umformulieren", "С Рождеством!", "ein Festtagsgruß",
     "Поздравляю вас! → ___ Рождеством! (С)", instr="Umformulieren", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Zuordnen",
            ["сочельник", "Святки", "ярмарка", "каникулы"],
            ["дни после Рождества",
             "вечер перед Рождеством",
             "дни без работы и уроков",
             "праздничный рынок"],
            ["b", "a", "d", "c"],
            ["сочельник — b", "Святки — a", "ярмарка — d", "каникулы — c"],
            instr="Zuordnen")
f.head("G　ДИАЛОГ В КИНО", 21, OLIVE, 5)
f.ex("B1", "Ankreuzen", "A", "Karten für den Film",
     "— Здравствуйте! Я хочу купить ___ на «Чебурашку 3». (A. билеты · B. коньки)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "bis 10. Januar",
     "— Хорошо. Каникулы продлятся до ___ января. (A. 10 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "heißer Tee",
     "— А после кино мы будем пить ___ чай. (A. горячий · B. холодный)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "zur Eisbahn gehen",
     "— А ещё я хочу ___ на каток. (A. пойти · B. купить)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "einen schönen Tag",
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
f.bridge(f"Aufsatz (keine einzige richtige Antwort); ein Muster ({NWORDS} Wörter) steht unten.")
f.ex("B1", "Aufsatz", "(offene Aufgabe; Muster unten)", f"Muster in Abschnitt H ({NWORDS} Wörter)",
     "«Мои каникулы» Напишите 80–100 слов: как вы проведёте последнюю неделю каникул?", instr="Aufsatz", size=13.8, gap=0)
f.para("Muster: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ　ANTWORTEN NACH SEITEN", 25, "sans", True, OLIVE)
p.text(NOTE_RIGHT, 1302, "Zu jeder Aufgabe eine kurze Erläuterung; ✓ — Aufsatz", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— SEITE {pg} —", 13.3, "sans", True, OLIVE, lh=1.13, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Aufsatz":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, lh=1.13, gap=0.5, split=False)
af.end_report()
print("P8 keys end col", af.ci, "y", af.y)
img_y = af.y + 24
img_h = 200
if af.ci == 3 and img_y + img_h + 90 < 2560:
    image(p, "morozko.jpg", COLX[3], img_y, CW, img_h)
    cy8 = caption(p, COLX[3], img_y + img_h, CW, "„Morosko“: eine Illustration von Iwan Bilibin, 1932. Ein Wintermärchen zu Weihnachten.",
                  "Illustration: Iwan Bilibin — gemeinfrei (Wikimedia Commons)")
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
