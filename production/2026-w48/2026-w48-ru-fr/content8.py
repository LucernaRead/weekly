# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · ТЕСТ И ОТВЕТЫ =================
CURPAGE[0] = 8
p = BSPage4()
p.band("ТЕСТ И ОТВЕТЫ　TEST ET RÉPONSES", "Lucerna", "PAGE 8　Большой тест недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　ХРОНИКА НЕДЕЛИ", 21, OLIVE, 5)
f.ex("B1", "Choix", "A", "Lundi 23 novembre",
     "Неделя 23–29 ноября начинается ___ ноября. (A. 23 · B. 24)", size=13.8, gap=0)
f.ex("B1", "Choix", "A", "24 novembre — Journée du morse",
     "День моржа — ___ ноября. (A. 24 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "25 novembre — Journée sans achat",
     "День отказа от покупок — ___ ноября. (A. 24 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "26 novembre — Hunger Games",
     "«Голодные игры» выходят ___ ноября. (A. 25 · B. 26)", size=13.8, gap=0)
f.ex("B1", "Choix", "A", "Black Friday le 27 novembre",
     "«Чёрная пятница» будет ___ ноября. (A. 27 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Choix", "A", "Le jeûne commence le 28 novembre",
     "Рождественский пост начинается ___ ноября. (A. 28 · B. 29)", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "Fête des mères le 29 novembre",
     "День матери будет ___ ноября. (A. 28 · B. 29)", size=13.8, gap=0)
f.ex("B1", "Choix", "A", "Le Cyber Monday, c'est le 30 novembre",
     "«Киберпонедельник» будет ___ ноября. (A. 30 · B. 27)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Choix", "B", "Journée du morse le 24 novembre",
     "Когда День моржа? A. 23 ноября · B. 24 ноября · C. 25 ноября", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "5 jours ouvrés dans la semaine",
     "Сколько рабочих дней на этой неделе? A. 3 · B. 5 · C. 7", size=13.8, gap=0)
f.ex("B2", "Choix", "A", "Ouzbékistan 2:3 Russie",
     "Какой счёт матча Узбекистан — Россия? A. 2:3 · B. 3:2 · C. 0:0", size=13.8, gap=0)
f.ex("B1", "Choix", "C", "Miranchuk marque le but de la victoire",
     "Кто забил победный гол в Ташкенте? A. Каримов · B. Комличенко · C. Миранчук", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "Black Friday sur Wildberries jusqu'au 30 novembre",
     "Когда «чёрная пятница» на Wildberries заканчивается? A. 27 ноября · B. 30 ноября · C. 2 декабря", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "Selon les météorologues : neige et froid",
     "Что обещают синоптики? A. Жаркое лето · B. Снег и мороз · C. Дождь всю неделю", size=13.8, gap=0)
f.ex("A2", "Choix", "B", "16e journée : CSKA contre Zenit",
     "Кто играет в 16-м туре с «Зенитом»? A. «Рубин» · B. ЦСКА · C. «Спартак»", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "Un colis doit être suivi, retiré, vérifié",
     "Что надо сделать с посылкой? A. Выбросить · B. Отследить, получить и проверить · C. Вернуть в кино", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. На этой неделе у неё обычная неделя: пять учебных дней и никаких праздников. Во вторник, 24 ноября, Маша рассказывает друзьям о Дне моржа. В четверг, 26 ноября, Маша идёт в кино с друзьями: они смотрят фильм «Голодные игры: Рассвет жатвы». В пятницу Маша покупает подарок маме на «чёрную пятницу». А в воскресенье, 29 ноября, Маша поздравляет маму с Днём матери и дарит ей открытку, сделанную своими руками.", 15, lh=1.3, split=False)
f.ex("A2", "Choix", "B", "Macha est étudiante",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Choix", "B", "Mardi parle de la Journée du morse",
     "О чём Маша рассказывает во вторник? A. О Дне матери · B. О Дне моржа · C. О Дне студента", size=13.8, gap=0)
f.ex("A2", "Choix", "B", "Aller au cinéma avec des amis jeudi",
     "Куда Маша идёт в четверг? A. В университет · B. В кино с друзьями · C. На рынок", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "Dimanche, offrir une carte faite main",
     "Что Маша дарит маме в воскресенье? A. Цветы · B. Открытку своими руками · C. Билет в кино", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Phrases", "Во вторник Маша рассказывает друзьям о Дне моржа.", "Sujet + verbe + objet",
     "во вторник / Маша / рассказывает друзьям о Дне моржа → ___", instr="Phrases", size=13.8, gap=0)
f.ex("A2", "Phrases", "В четверг Маша идёт в кино.", "Sujet + verbe + objet",
     "в четверг / Маша / идёт в кино → ___", instr="Phrases", size=13.8, gap=0)
f.ex("B1", "Phrases", "В пятницу Маша покупает подарок маме.", "Le temps d'abord, le verbe en deuxième",
     "в пятницу / Маша / покупает подарок маме → ___", instr="Phrases", size=13.8, gap=0)
f.ex("B1", "Phrases", "Сначала составьте список покупок.", "Impératif + objet",
     "сначала / составьте / список покупок → ___", instr="Phrases", size=13.8, gap=0)
f.head("E　ПЕРЕВЕДИТЕ", 21, OLIVE, 5)
f.ex("A2", "Traduction", "Mardi 24 novembre, Journée du morse.", "Voir page 2",
     "Во вторник, 24 ноября, — День моржа. → ___", instr="Traduire en français", size=13.8, gap=0)
f.ex("B1", "Traduction", "Un colis doit être suivi, retiré et vérifié.", "Voir page 5",
     "Посылку нужно отследить, получить и проверить. → ___", instr="Traduire en français", size=13.8, gap=0)
f.ex("B1", "Traduction", "Mardi, la Russie joue contre le Venezuela.", "Attention : играть + с + instrumental",
     "Во вторник сборная России играет с Венесуэлой. → ___", instr="Traduire en français", size=13.8, gap=0)
f.ex("B2", "Traduction", "Bonne Fête des mères, maman !", "поздравляю + с + instrumental",
     "Поздравляю маму с Днём матери! → ___", instr="Traduire en français", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Appariement",
            ["снегопад", "незабудка", "подарок", "мороз"],
            ["синий цветок — символ Дня матери",
             "холод ниже нуля",
             "снег идёт и идёт",
             "то, что дарят маме"],
            ["c", "a", "d", "b"],
            ["chute de neige c", "myosotis a", "cadeau d", "grand froid b"],
            instr="Associer")
f.head("G　ДИАЛОГ В МАГАЗИНЕ", 21, OLIVE, 5)
f.ex("B1", "Choix", "A", "Je veux acheter un cadeau pour maman",
     "— Здравствуйте! Я хочу купить подарок ___. (A. маме · B. списком)", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "Black Friday aujourd'hui",
     "— Да, сегодня у нас ___. (A. пятница · B. «чёрная пятница»)", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "Vérifiez le code promo",
     "— Проверьте ___, пожалуйста. (A. посылку · B. промокод)", size=13.8, gap=0)
f.ex("B1", "Choix", "A", "Le cadeau est une carte faite main",
     "— А ещё я сделала ___ своими руками. (A. открытку · B. покупку)", size=13.8, gap=0)
f.ex("B1", "Choix", "B", "Bon shopping",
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
f.bridge(f"Rédaction (pas de réponse unique) ; texte modèle ({NWORDS} mots) ci-dessous.")
f.ex("B1", "Rédaction", "(Question ouverte, texte modèle ci-dessous)", f"Voir le texte modèle dans la section H de cette page ({NWORDS} mots)",
     "«Моя неделя 23–29 ноября» Напишите 80–100 слов: что вы будете делать каждый день недели?", instr="Rédaction", size=13.8, gap=0)
f.para("Пример: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ　CORRIGÉ — CLASSÉ PAR PAGE ; TROUVEZ LE NUMÉRO D'EXERCICE", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Chaque réponse avec une courte note en français　✓ = texte modèle", 19.5, "sans", False, GREY, anchor="end")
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
