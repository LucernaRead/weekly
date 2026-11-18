# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · ТЕСТ И ОТВЕТЫ =================
CURPAGE[0] = 8
p = BSPage4()
p.band("ТЕСТ И ОТВЕТЫ　TEST UND ANTWORTEN", "Lucerna", "SEITE 8　Большой тест недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　ХРОНИКА НЕДЕЛИ", 21, OLIVE, 5)
f.ex("B1", "Ankreuzen", "A", "Montag, 23. November",
     "Неделя 23–29 ноября начинается ___ ноября. (A. 23 · B. 24)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "24. November — Tag des Walrosses",
     "День моржа — ___ ноября. (A. 24 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "25. November — Kauf-nichts-Tag",
     "День отказа от покупок — ___ ноября. (A. 24 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "26. November — Die Tribute von Panem",
     "«Голодные игры» выходят ___ ноября. (A. 25 · B. 26)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "Black Friday am 27. November",
     "«Чёрная пятница» будет ___ ноября. (A. 27 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "Das Fasten beginnt am 28. November",
     "Рождественский пост начинается ___ ноября. (A. 28 · B. 29)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "Muttertag am 29. November",
     "День матери будет ___ ноября. (A. 28 · B. 29)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "Cyber Monday ist der 30. November",
     "«Киберпонедельник» будет ___ ноября. (A. 30 · B. 27)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Ankreuzen", "B", "Tag des Walrosses am 24. November",
     "Когда День моржа? A. 23 ноября · B. 24 ноября · C. 25 ноября", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "5 Arbeitstage in der Woche",
     "Сколько рабочих дней на этой неделе? A. 3 · B. 5 · C. 7", size=13.8, gap=0)
f.ex("B2", "Ankreuzen", "A", "Usbekistan 2:3 Russland",
     "Какой счёт матча Узбекистан — Россия? A. 2:3 · B. 3:2 · C. 0:0", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "C", "Mirantschuk schießt den Siegtreffer",
     "Кто забил победный гол в Ташкенте? A. Каримов · B. Комличенко · C. Миранчук", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "Black Friday bei Wildberries bis 30. November",
     "Когда «чёрная пятница» на Wildberries заканчивается? A. 27 ноября · B. 30 ноября · C. 2 декабря", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "Die Meteorologen sagen: Schnee und Kälte",
     "Что обещают синоптики? A. Жаркое лето · B. Снег и мороз · C. Дождь всю неделю", size=13.8, gap=0)
f.ex("A2", "Ankreuzen", "B", "16. Spieltag: ZSKA gegen Zenit",
     "Кто играет в 16-м туре с «Зенитом»? A. «Рубин» · B. ЦСКА · C. «Спартак»", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "Ein Paket muss verfolgt, abgeholt, geprüft werden",
     "Что надо сделать с посылкой? A. Выбросить · B. Отследить, получить и проверить · C. Вернуть в кино", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. На этой неделе у неё обычная неделя: пять учебных дней и никаких праздников. Во вторник, 24 ноября, Маша рассказывает друзьям о Дне моржа. В четверг, 26 ноября, Маша идёт в кино с друзьями: они смотрят фильм «Голодные игры: Рассвет жатвы». В пятницу Маша покупает подарок маме на «чёрную пятницу». А в воскресенье, 29 ноября, Маша поздравляет маму с Днём матери и дарит ей открытку, сделанную своими руками.", 15, lh=1.3, split=False)
f.ex("A2", "Ankreuzen", "B", "Mascha ist Studentin",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Ankreuzen", "B", "Am Dienstag geht es um den Tag des Walrosses",
     "О чём Маша рассказывает во вторник? A. О Дне матери · B. О Дне моржа · C. О Дне студента", size=13.8, gap=0)
f.ex("A2", "Ankreuzen", "B", "Am Donnerstag mit Freunden ins Kino gehen",
     "Куда Маша идёт в четверг? A. В университет · B. В кино с друзьями · C. На рынок", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "Am Sonntag eine selbst gemachte Karte schenken",
     "Что Маша дарит маме в воскресенье? A. Цветы · B. Открытку своими руками · C. Билет в кино", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Sätze bilden", "Во вторник Маша рассказывает друзьям о Дне моржа.", "Subjekt + Verb + Objekt",
     "во вторник / Маша / рассказывает друзьям о Дне моржа → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("A2", "Sätze bilden", "В четверг Маша идёт в кино.", "Subjekt + Verb + Objekt",
     "в четверг / Маша / идёт в кино → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("B1", "Sätze bilden", "В пятницу Маша покупает подарок маме.", "Zeit zuerst, Verb an zweiter Stelle",
     "в пятницу / Маша / покупает подарок маме → ___", instr="Sätze bilden", size=13.8, gap=0)
f.ex("B1", "Sätze bilden", "Сначала составьте список покупок.", "Imperativ + Objekt",
     "сначала / составьте / список покупок → ___", instr="Sätze bilden", size=13.8, gap=0)
f.head("E　ПЕРЕВЕДИТЕ", 21, OLIVE, 5)
f.ex("A2", "Übersetzen", "Dienstag, 24. November, Tag des Walrosses.", "Siehe Seite 2",
     "Во вторник, 24 ноября, — День моржа. → ___", instr="Ins Deutsche übersetzen", size=13.8, gap=0)
f.ex("B1", "Übersetzen", "Ein Paket muss verfolgt, abgeholt und geprüft werden.", "Siehe Seite 5",
     "Посылку нужно отследить, получить и проверить. → ___", instr="Ins Deutsche übersetzen", size=13.8, gap=0)
f.ex("B1", "Übersetzen", "Am Dienstag spielt Russland gegen Venezuela.", "Achtung: играть + с + Instrumental",
     "Во вторник сборная России играет с Венесуэлой. → ___", instr="Ins Deutsche übersetzen", size=13.8, gap=0)
f.ex("B2", "Übersetzen", "Alles Gute zum Muttertag, Mama!", "поздравляю + с + Instrumental",
     "Поздравляю маму с Днём матери! → ___", instr="Ins Deutsche übersetzen", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Zuordnen",
            ["снегопад", "незабудка", "подарок", "мороз"],
            ["синий цветок — символ Дня матери",
             "холод ниже нуля",
             "снег идёт и идёт",
             "то, что дарят маме"],
            ["c", "a", "d", "b"],
            ["Schneefall c", "Vergissmeinnicht a", "Geschenk d", "strenger Frost b"],
            instr="Paare zuordnen")
f.head("G　ДИАЛОГ В МАГАЗИНЕ", 21, OLIVE, 5)
f.ex("B1", "Ankreuzen", "A", "Ich will Mama ein Geschenk kaufen",
     "— Здравствуйте! Я хочу купить подарок ___. (A. маме · B. списком)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "Heute Black Friday",
     "— Да, сегодня у нас ___. (A. пятница · B. «чёрная пятница»)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "Bitte den Rabattcode prüfen",
     "— Проверьте ___, пожалуйста. (A. посылку · B. промокод)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "A", "Das Geschenk ist eine selbst gemachte Karte",
     "— А ещё я сделала ___ своими руками. (A. открытку · B. покупку)", size=13.8, gap=0)
f.ex("B1", "Ankreuzen", "B", "Viel Freude beim Einkaufen",
     "— Спасибо! Хороших ___! (A. скидок · B. покупок)", size=13.8, gap=0)
f.head("H　НАПИШИТЕ САМИ", 21, OLIVE, 5)
MODELO = ("Моя неделя 23–29 ноября начинается в понедельник, 23 ноября. "
          "В понедельник я работаю, а вечером читаю книгу. "
          "Во вторник, 24 ноября, я рассказываю друзьям о Дне моржа. "
          "В среду я пишу письмо маме: спасибо за заботу! "
          "В четверг, 26 ноября, я иду в кино с друзьями: мы смотрим фильм «Голодные игры: Рассвет жатвы». "
          "В пятницу я покупаю подарок маме на «чёрную пятницу» и проверяю промокод. "
          "В субботу я получаю посылку, проверяю покупку и смотрю футбол: начинается 16-й тур! "
          "В воскресенье, 29 ноября, я поздравляю маму с Днём матери и дарю ей открытку. "
          "Мне нравится такая неделя!")
NWORDS = len(MODELO.split())
f.bridge(f"Schreibaufgabe (keine eindeutige Antwort); Mustertext ({NWORDS} Wörter) unten.")
f.ex("B1", "Schreiben", "(Offene Aufgabe, Mustertext unten)", f"Mustertext in Abschnitt H dieser Seite ({NWORDS} Wörter)",
     "«Моя неделя 23–29 ноября» Напишите 80–100 слов: что вы будете делать каждый день недели?", instr="Schreiben", size=13.8, gap=0)
f.para("Пример: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ　LÖSUNGEN — NACH SEITEN; NUMMER SUCHEN", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Kurze deutsche Erläuterung zu jeder Lösung　✓ markiert Mustertext", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— СТРАНИЦА {pg} —", 13.3, "sans", True, OLIVE, lh=1.13, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schreiben":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.0, lh=1.13, gap=0.5, split=False)
af.end_report()
print("P8 keys end col", af.ci, "y", af.y)
# --- Morozko image in the free space below the keys (last column only) ---
img_y = af.y + 24
img_h = 200
if af.ci == 3 and img_y + img_h + 90 < 2560:
    image(p, "morozko.jpg", COLX[3], img_y, CW, img_h)
    cy8 = caption(p, COLX[3], img_y + img_h, CW, "«Морозко»: иллюстрация Ивана Билибина, 1932 год. Зимняя сказка — к ноябрю.",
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
