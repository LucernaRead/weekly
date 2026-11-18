# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · ТЕСТ И ОТВЕТЫ =================
CURPAGE[0] = 8
p = BSPage4()
p.band("ТЕСТ И ОТВЕТЫ　TEST EN ANTWOORDEN", "Lucerna", "PAGINA 8　Большой тест недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　ХРОНИКА НЕДЕЛИ", 21, OLIVE, 5)
f.ex("B1", "Meerkeuze", "A", "Maandag 23 november",
     "Неделя 23–29 ноября начинается ___ ноября. (A. 23 · B. 24)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "24 november — Dag van de walrus",
     "День моржа — ___ ноября. (A. 24 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "25 november — Koop-niets-dag",
     "День отказа от покупок — ___ ноября. (A. 24 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "26 november — The Hunger Games",
     "«Голодные игры» выходят ___ ноября. (A. 25 · B. 26)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "Black Friday op 27 november",
     "«Чёрная пятница» будет ___ ноября. (A. 27 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "Het vasten begint op 28 november",
     "Рождественский пост начинается ___ ноября. (A. 28 · B. 29)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "Moederdag op 29 november",
     "День матери будет ___ ноября. (A. 28 · B. 29)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "Cyber Monday is op 30 november",
     "«Киберпонедельник» будет ___ ноября. (A. 30 · B. 27)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Meerkeuze", "B", "Dag van de walrus op 24 november",
     "Когда День моржа? A. 23 ноября · B. 24 ноября · C. 25 ноября", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "5 werkdagen in de week",
     "Сколько рабочих дней на этой неделе? A. 3 · B. 5 · C. 7", size=13.8, gap=0)
f.ex("B2", "Meerkeuze", "A", "Oezbekistan 2:3 Rusland",
     "Какой счёт матча Узбекистан — Россия? A. 2:3 · B. 3:2 · C. 0:0", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "C", "Miranchuk scoort de winnende goal",
     "Кто забил победный гол в Ташкенте? A. Каримов · B. Комличенко · C. Миранчук", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "Black Friday bij Wildberries tot 30 november",
     "Когда «чёрная пятница» на Wildberries заканчивается? A. 27 ноября · B. 30 ноября · C. 2 декабря", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "Volgens de meteorologen: sneeuw en kou",
     "Что обещают синоптики? A. Жаркое лето · B. Снег и мороз · C. Дождь всю неделю", size=13.8, gap=0)
f.ex("A2", "Meerkeuze", "B", "Speelronde 16: CSKA tegen Zenit",
     "Кто играет в 16-м туре с «Зенитом»? A. «Рубин» · B. ЦСКА · C. «Спартак»", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "Een pakket moet gevolgd, opgehaald en gecontroleerd worden",
     "Что надо сделать с посылкой? A. Выбросить · B. Отследить, получить и проверить · C. Вернуть в кино", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. На этой неделе у неё обычная неделя: пять учебных дней и никаких праздников. Во вторник, 24 ноября, Маша рассказывает друзьям о Дне моржа. В четверг, 26 ноября, Маша идёт в кино с друзьями: они смотрят фильм «Голодные игры: Рассвет жатвы». В пятницу Маша покупает подарок маме на «чёрную пятницу». А в воскресенье, 29 ноября, Маша поздравляет маму с Днём матери и дарит ей открытку, сделанную своими руками.", 15, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "B", "Masja is een studente",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Meerkeuze", "B", "Dinsdag gaat over de Dag van de walrus",
     "О чём Маша рассказывает во вторник? A. О Дне матери · B. О Дне моржа · C. О Дне студента", size=13.8, gap=0)
f.ex("A2", "Meerkeuze", "B", "Met vrienden naar de bioscoop gaan op donderdag",
     "Куда Маша идёт в четверг? A. В университет · B. В кино с друзьями · C. На рынок", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "Op zondag een zelfgemaakte kaart geven",
     "Что Маша дарит маме в воскресенье? A. Цветы · B. Открытку своими руками · C. Билет в кино", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Zinnen bouwen", "Во вторник Маша рассказывает друзьям о Дне моржа.", "Onderwerp + werkwoord + lijdend voorwerp",
     "во вторник / Маша / рассказывает друзьям о Дне моржа → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("A2", "Zinnen bouwen", "В четверг Маша идёт в кино.", "Onderwerp + werkwoord + lijdend voorwerp",
     "в четверг / Маша / идёт в кино → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "Zinnen bouwen", "В пятницу Маша покупает подарок маме.", "Eerst de tijd, het werkwoord op de tweede plaats",
     "в пятницу / Маша / покупает подарок маме → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.ex("B1", "Zinnen bouwen", "Сначала составьте список покупок.", "Gebiedende wijs + lijdend voorwerp",
     "сначала / составьте / список покупок → ___", instr="Zinnen bouwen", size=13.8, gap=0)
f.head("E　ПЕРЕВЕДИТЕ", 21, OLIVE, 5)
f.ex("A2", "Vertaling", "Dinsdag 24 november, Dag van de walrus.", "Zie pagina 2",
     "Во вторник, 24 ноября, — День моржа. → ___", instr="Vertaal naar het Nederlands", size=13.8, gap=0)
f.ex("B1", "Vertaling", "Een pakket moet gevolgd, opgehaald en gecontroleerd worden.", "Zie pagina 5",
     "Посылку нужно отследить, получить и проверить. → ___", instr="Vertaal naar het Nederlands", size=13.8, gap=0)
f.ex("B1", "Vertaling", "Op dinsdag speelt Rusland tegen Venezuela.", "Let op: играть + с + instrumentalis",
     "Во вторник сборная России играет с Венесуэлой. → ___", instr="Vertaal naar het Nederlands", size=13.8, gap=0)
f.ex("B2", "Vertaling", "Fijne Moederdag, mama!", "поздравляю + с + instrumentalis",
     "Поздравляю маму с Днём матери! → ___", instr="Vertaal naar het Nederlands", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Woorden koppelen",
            ["снегопад", "незабудка", "подарок", "мороз"],
            ["синий цветок — символ Дня матери",
             "холод ниже нуля",
             "снег идёт и идёт",
             "то, что дарят маме"],
            ["c", "a", "d", "b"],
            ["sneeuwval c", "vergeet-mij-nietje a", "cadeau d", "strenge vorst b"],
            instr="Koppel")
f.head("G　ДИАЛОГ В МАГАЗИНЕ", 21, OLIVE, 5)
f.ex("B1", "Meerkeuze", "A", "Ik wil een cadeau voor mama kopen",
     "— Здравствуйте! Я хочу купить подарок ___. (A. маме · B. списком)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "Vandaag is het Black Friday",
     "— Да, сегодня у нас ___. (A. пятница · B. «чёрная пятница»)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "Controleer de kortingscode, alstublieft",
     "— Проверьте ___, пожалуйста. (A. посылку · B. промокод)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "A", "Het cadeau is een zelfgemaakte kaart",
     "— А ещё я сделала ___ своими руками. (A. открытку · B. покупку)", size=13.8, gap=0)
f.ex("B1", "Meerkeuze", "B", "Veel winkelplezier",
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
f.bridge(f"Schrijfopdracht (geen uniek antwoord); modeltekst ({NWORDS} woorden) hieronder.")
f.ex("B1", "Schrijven", "(Open opdracht, modeltekst hieronder)", f"Zie de modeltekst in deel H van deze pagina ({NWORDS} woorden)",
     "«Моя неделя 23–29 ноября» Напишите 80–100 слов: что вы будете делать каждый день недели?", instr="Schrijven", size=13.8, gap=0)
f.para("Пример: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ　ANTWOORDEN — PER PAGINA GERANGSCHIKT; ZOEK HET OPGAVENUMMER", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Elk antwoord met een korte toelichting　✓ = modeltekst", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— СТРАНИЦА {pg} —", 13.3, "sans", True, OLIVE, lh=1.13, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schrijven":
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
