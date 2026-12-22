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
f.ex("B1", "Ankreuzen", "A", "Montag, 28. Dezember",
     "Неделя начинается в понедельник, ___ декабря. (A. 28 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "30. Dezember",
     "Последний рабочий день года — ___ декабря. (A. 28 · B. 30)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "31. Dezember",
     "Каникулы начинаются в четверг, ___ декабря. (A. 31 · B. 30)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "1. Januar",
     "Четыре фильма выходят в пятницу, ___ января. (A. 2 · B. 1)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "2. Januar",
     "Поезд Деда Мороза в Москве с ___ января. (A. 2 · B. 7)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "3. Januar",
     "КХЛ играет снова в воскресенье, ___ января. (A. 1 · B. 3)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "11. Januar",
     "Дети вернутся в школу ___ января. (A. 11 · B. 12)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "7. Januar",
     "Рождество Христово в России — ___ января. (A. 25 · B. 7)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Ankreuzen", "A", "elf",
     "Сколько часовых поясов в стране? A. Одиннадцать · B. Десять · C. Четыре", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "Wologda",
     "Какой город — новогодняя столица? A. Москва · B. Вологда · C. Ярославль", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "28 935 Rubel",
     "Какой МРОТ с 1 января 2027 года? A. 28 935 рублей · B. 27 093 рубля · C. 20 227 рублей", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "полночь = Mitternacht",
     "Какое слово значит 00:00? A. Полдень · B. Полночь · C. Обещание", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "2027 Meter",
     "Какая дистанция у забега обещаний? A. Пять километров · B. 2027 метров · C. Одиннадцать метров", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "C", "um 14:00",
     "Третьяковка 1 января откроется в ___. A. 10:00 · B. 21:00 · C. 14:00", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "in Jaroslawl",
     "Где поезд Деда Мороза встретит Новый год? A. В Москве · B. В Ярославле · C. В Иванове", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "коньки = Schlittschuhe, zum Ausleihen",
     "Что можно взять напрокат? A. Коньки · B. Куранты · C. Полночь", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. В среду, 30 декабря, у неё последний учебный день года. В четверг, 31 декабря, Маша дома с семьёй: они готовят оливье и слушают куранты в полночь. В пятницу, 1 января, Маша идёт в кино с друзьями на «Чебурашку 3». А в воскресенье, 3 января, Маша катается на коньках.", 15, lh=1.3, split=False)
f.ex("A2", "Ankreuzen", "B", "Mascha ist Studentin",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Ankreuzen", "B", "sie hört die Kremluhr",
     "Что Маша делает в полночь 31 декабря? A. Идёт в кино · B. Слушает куранты · C. Катается на коньках", size=13.8, gap=0)
f.ex("A2", "Ankreuzen", "A", "sie geht ins Kino",
     "Что Маша делает 1 января? A. Идёт в кино · B. Учится · C. Работает", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "C", "sie läuft Schlittschuh",
     "Что Маша делает 3 января? A. Смотрит хоккей · B. Готовит оливье · C. Катается на коньках", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Sätze bilden", "В полночь мы слушаем куранты.", "Subjekt + Verb + Objekt",
     "в полночь / мы / слушаем куранты → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("A2", "Sätze bilden", "1 января Маша идёт в кино.", "Subjekt + Verb + Ort",
     "1 января / Маша / идёт в кино → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("B1", "Sätze bilden", "Я обещаю читать каждый день.", "Subjekt + Verb + Verb",
     "я / обещаю / читать каждый день → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("B1", "Sätze bilden", "Сначала напишите своё обещание.", "der Imperativ",
     "сначала / напишите / своё обещание → ___", instr="Sätze bilden", size=13.8, gap=0)
f.head("E　ПЕРЕФРАЗИРУЙТЕ", 21, OLIVE, 5)
f.ex("B1", "Umformulieren", "Полночь — середина ночи.", "«середина ночи» = Mitternacht",
     "00:00 — это полночь. → Полночь — ___ ночи. (середина)", instr="Umformulieren", size=13.8, gap=0)
f.ex("B1", "Umformulieren", "В поезде только один Дед Мороз.", "«только один» = nur einer",
     "Дед Мороз в поезде — единственный. → В поезде ___ Дед Мороз. (только один)", instr="Umformulieren", size=13.8, gap=0)
f.ex("B2", "Umformulieren", "31 декабря — не праздник в календаре.", "«не» = nicht, die Verneinung",
     "31 декабря — выходной. → 31 декабря ___ праздник в календаре. (не)", instr="Umformulieren", size=13.8, gap=0)
f.ex("B2", "Umformulieren", "С Новым годом!", "ein Festtagsgruß",
     "Поздравляю вас! → ___ Новым годом! (С)", instr="Umformulieren", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Zuordnen",
            ["полночь", "обещание", "расписание", "каникулы"],
            ["слово, которое дают себе",
             "00:00, середина ночи",
             "дни без работы и уроков",
             "когда что открывается"],
            ["b", "a", "d", "c"],
            ["полночь — b", "обещание — a", "расписание — d", "каникулы — c"],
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
MODELO = ("Моё обещание на 2027 год простое: я буду читать по-русски каждый день. "
          "В четверг, 31 декабря, я дома с семьёй: мы готовим оливье и слушаем куранты в полночь. "
          "1 января я пойду в кино с друзьями на «Чебурашку 3», а вечером посмотрю «Песню года». "
          "2 января я увижу поезд Деда Мороза в Москве. "
          "Потом я буду кататься на коньках, гулять по городу и писать письма друзьям. "
          "7 января — Рождество: мы пойдём в гости. "
          "10 января я приготовлюсь к работе, а 11 января вернусь в офис. "
          "С Новым годом!")
NWORDS = len(MODELO.split())
f.bridge(f"Aufsatz (keine einzige richtige Antwort); ein Muster ({NWORDS} Wörter) steht unten.")
f.ex("B1", "Aufsatz", "(offene Aufgabe; Muster unten)", f"Muster in Abschnitt H ({NWORDS} Wörter)",
     "«Моё обещание на 2027 год» Напишите 80–100 слов: что вы обещаете себе и как проведёте каникулы?", instr="Aufsatz", size=13.8, gap=0)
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
    cy8 = caption(p, COLX[3], img_y + img_h, CW, "„Morosko“: eine Illustration von Iwan Bilibin, 1932. Ein Wintermärchen zum neuen Jahr.",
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
