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
f.ex("B1", "Multiple choice", "A", "Monday 28 December",
     "Неделя начинается в понедельник, ___ декабря. (A. 28 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "30 December",
     "Последний рабочий день года — ___ декабря. (A. 28 · B. 30)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "31 December",
     "Каникулы начинаются в четверг, ___ декабря. (A. 31 · B. 30)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "1 January",
     "Четыре фильма выходят в пятницу, ___ января. (A. 2 · B. 1)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "2 January",
     "Поезд Деда Мороза в Москве с ___ января. (A. 2 · B. 7)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "3 January",
     "КХЛ играет снова в воскресенье, ___ января. (A. 1 · B. 3)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "11 January",
     "Дети вернутся в школу ___ января. (A. 11 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "7 January",
     "Рождество Христово в России — ___ января. (A. 25 · B. 7)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Multiple choice", "A", "eleven",
     "Сколько часовых поясов в стране? A. Одиннадцать · B. Десять · C. Четыре", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "Vologda",
     "Какой город — новогодняя столица? A. Москва · B. Вологда · C. Ярославль", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "28,935 roubles",
     "Какой МРОТ с 1 января 2027 года? A. 28 935 рублей · B. 27 093 рубля · C. 20 227 рублей", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "полночь = midnight",
     "Какое слово значит 00:00? A. Полдень · B. Полночь · C. Обещание", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "2027 metres",
     "Какая дистанция у забега обещаний? A. Пять километров · B. 2027 метров · C. Одиннадцать метров", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "C", "at 14:00",
     "Третьяковка 1 января откроется в ___. A. 10:00 · B. 21:00 · C. 14:00", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "B", "in Yaroslavl",
     "Где поезд Деда Мороза встретит Новый год? A. В Москве · B. В Ярославле · C. В Иванове", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "A", "коньки = skates, for hire",
     "Что можно взять напрокат? A. Коньки · B. Куранты · C. Полночь", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. В среду, 30 декабря, у неё последний учебный день года. В четверг, 31 декабря, Маша дома с семьёй: они готовят оливье и слушают куранты в полночь. В пятницу, 1 января, Маша идёт в кино с друзьями на «Чебурашку 3». А в воскресенье, 3 января, Маша катается на коньках.", 15, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "B", "Masha is a student",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Multiple choice", "B", "she listens to the Kremlin clock",
     "Что Маша делает в полночь 31 декабря? A. Идёт в кино · B. Слушает куранты · C. Катается на коньках", size=13.8, gap=0)
f.ex("A2", "Multiple choice", "A", "she goes to the cinema",
     "Что Маша делает 1 января? A. Идёт в кино · B. Учится · C. Работает", size=13.8, gap=0)
f.ex("B1", "Multiple choice", "C", "she goes skating",
     "Что Маша делает 3 января? A. Смотрит хоккей · B. Готовит оливье · C. Катается на коньках", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Sentence building", "В полночь мы слушаем куранты.", "subject + verb + object",
     "в полночь / мы / слушаем куранты → ___", instr="Build the sentence", size=13.8, gap=0)
f.ex("A2", "Sentence building", "1 января Маша идёт в кино.", "subject + verb + place",
     "1 января / Маша / идёт в кино → ___", instr="Build the sentence", size=13.8, gap=0)
f.ex("B1", "Sentence building", "Я обещаю читать каждый день.", "subject + verb + verb",
     "я / обещаю / читать каждый день → ___", instr="Build the sentence", size=13.8, gap=0)
f.ex("B1", "Sentence building", "Сначала напишите своё обещание.", "the imperative",
     "сначала / напишите / своё обещание → ___", instr="Build the sentence", size=13.8, gap=0)
f.head("E　ПЕРЕФРАЗИРУЙТЕ", 21, OLIVE, 5)
f.ex("B1", "Paraphrase", "Полночь — середина ночи.", "«середина ночи» = midnight",
     "00:00 — это полночь. → Полночь — ___ ночи. (середина)", instr="Paraphrase", size=13.8, gap=0)
f.ex("B1", "Paraphrase", "В поезде только один Дед Мороз.", "«только один» = only one",
     "Дед Мороз в поезде — единственный. → В поезде ___ Дед Мороз. (только один)", instr="Paraphrase", size=13.8, gap=0)
f.ex("B2", "Paraphrase", "31 декабря — не праздник в календаре.", "«не» = not, the negative",
     "31 декабря — выходной. → 31 декабря ___ праздник в календаре. (не)", instr="Paraphrase", size=13.8, gap=0)
f.ex("B2", "Paraphrase", "С Новым годом!", "a holiday greeting",
     "Поздравляю вас! → ___ Новым годом! (С)", instr="Paraphrase", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Matching",
            ["полночь", "обещание", "расписание", "каникулы"],
            ["слово, которое дают себе",
             "00:00, середина ночи",
             "дни без работы и уроков",
             "когда что открывается"],
            ["b", "a", "d", "c"],
            ["полночь b", "обещание a", "расписание d", "каникулы c"],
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
MODELO = ("Моё обещание на 2027 год простое: я буду читать по-русски каждый день. "
          "В четверг, 31 декабря, я дома с семьёй: мы готовим оливье и слушаем куранты в полночь. "
          "1 января я пойду в кино с друзьями на «Чебурашку 3», а вечером посмотрю «Песню года». "
          "2 января я увижу поезд Деда Мороза в Москве. "
          "Потом я буду кататься на коньках, гулять по городу и писать письма друзьям. "
          "7 января — Рождество: мы пойдём в гости. "
          "10 января я приготовлюсь к работе, а 11 января вернусь в офис. "
          "С Новым годом!")
NWORDS = len(MODELO.split())
f.bridge(f"Writing (no single right answer); a model ({NWORDS} words) is below.")
f.ex("B1", "writing", "(open task; model below)", f"Model in section H ({NWORDS} words)",
     "«Моё обещание на 2027 год» Напишите 80–100 слов: что вы обещаете себе и как проведёте каникулы?", instr="Write", size=13.8, gap=0)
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
    cy8 = caption(p, COLX[3], img_y + img_h, CW, "Morozko: an illustration by Ivan Bilibin, 1932. A winter fairy tale for the New Year.",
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
