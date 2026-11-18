# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · ТЕСТ И ОТВЕТЫ =================
CURPAGE[0] = 8
p = BSPage4()
p.band("ТЕСТ И ОТВЕТЫ　TESTE E RESPOSTAS", "Lucerna", "PÁGINA 8　Большой тест недели + все ответы")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　ХРОНИКА НЕДЕЛИ", 21, OLIVE, 5)
f.ex("B1", "Escolha múltipla", "A", "Segunda-feira, 23 de novembro",
     "Неделя 23–29 ноября начинается ___ ноября. (A. 23 · B. 24)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "24 de novembro — Dia da Morsa",
     "День моржа — ___ ноября. (A. 24 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "25 de novembro — Dia de Não Comprar Nada",
     "День отказа от покупок — ___ ноября. (A. 24 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "26 de novembro — Jogos da Fome",
     "«Голодные игры» выходят ___ ноября. (A. 25 · B. 26)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "Black Friday a 27 de novembro",
     "«Чёрная пятница» будет ___ ноября. (A. 27 · B. 28)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "O jejum começa a 28 de novembro",
     "Рождественский пост начинается ___ ноября. (A. 28 · B. 29)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Dia da Mãe a 29 de novembro",
     "День матери будет ___ ноября. (A. 28 · B. 29)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "A Cyber Monday é a 30 de novembro",
     "«Киберпонедельник» будет ___ ноября. (A. 30 · B. 27)", size=13.8, gap=0)
f.head("B　ОБЩИЕ ВОПРОСЫ", 21, OLIVE, 5)
f.ex("A2", "Escolha múltipla", "B", "Dia da Morsa a 24 de novembro",
     "Когда День моржа? A. 23 ноября · B. 24 ноября · C. 25 ноября", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "5 dias úteis na semana",
     "Сколько рабочих дней на этой неделе? A. 3 · B. 5 · C. 7", size=13.8, gap=0)
f.ex("B2", "Escolha múltipla", "A", "Usbequistão 2:3 Rússia",
     "Какой счёт матча Узбекистан — Россия? A. 2:3 · B. 3:2 · C. 0:0", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "C", "Miranchuk marca o golo da vitória",
     "Кто забил победный гол в Ташкенте? A. Каримов · B. Комличенко · C. Миранчук", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Black Friday na Wildberries até 30 de novembro",
     "Когда «чёрная пятница» на Wildberries заканчивается? A. 27 ноября · B. 30 ноября · C. 2 декабря", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Segundo os meteorologistas: neve e frio",
     "Что обещают синоптики? A. Жаркое лето · B. Снег и мороз · C. Дождь всю неделю", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "Jornada 16: CSKA contra Zenit",
     "Кто играет в 16-м туре с «Зенитом»? A. «Рубин» · B. ЦСКА · C. «Спартак»", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Uma encomenda deve ser seguida, levantada e verificada",
     "Что надо сделать с посылкой? A. Выбросить · B. Отследить, получить и проверить · C. Вернуть в кино", size=13.8, gap=0)
f.head("C　ЧИТАЙТЕ И ОТВЕЧАЙТЕ", 21, OLIVE, 5)
f.para("Маша учится в университете в Москве. На этой неделе у неё обычная неделя: пять учебных дней и никаких праздников. Во вторник, 24 ноября, Маша рассказывает друзьям о Дне моржа. В четверг, 26 ноября, Маша идёт в кино с друзьями: они смотрят фильм «Голодные игры: Рассвет жатвы». В пятницу Маша покупает подарок маме на «чёрную пятницу». А в воскресенье, 29 ноября, Маша поздравляет маму с Днём матери и дарит ей открытку, сделанную своими руками.", 15, lh=1.3, split=False)
f.ex("A2", "Escolha múltipla", "B", "A Masha é uma estudante universitária",
     "Кто такая Маша? A. Школьница · B. Студентка · C. Учительница", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "Terça-feira fala do Dia da Morsa",
     "О чём Маша рассказывает во вторник? A. О Дне матери · B. О Дне моржа · C. О Дне студента", size=13.8, gap=0)
f.ex("A2", "Escolha múltipla", "B", "Ir ao cinema com amigos na quinta-feira",
     "Куда Маша идёт в четверг? A. В университет · B. В кино с друзьями · C. На рынок", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "No domingo, oferecer um cartão feito à mão",
     "Что Маша дарит маме в воскресенье? A. Цветы · B. Открытку своими руками · C. Билет в кино", size=13.8, gap=0)
f.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 21, OLIVE, 5)
f.ex("A2", "Construção de frases", "Во вторник Маша рассказывает друзьям о Дне моржа.", "Sujeito + verbo + objeto",
     "во вторник / Маша / рассказывает друзьям о Дне моржа → ___", instr="Construção de frases", size=13.8, gap=0)
f.ex("A2", "Construção de frases", "В четверг Маша идёт в кино.", "Sujeito + verbo + objeto",
     "в четверг / Маша / идёт в кино → ___", instr="Construção de frases", size=13.8, gap=0)
f.ex("B1", "Construção de frases", "В пятницу Маша покупает подарок маме.", "O tempo primeiro, o verbo em segundo",
     "в пятницу / Маша / покупает подарок маме → ___", instr="Construção de frases", size=13.8, gap=0)
f.ex("B1", "Construção de frases", "Сначала составьте список покупок.", "Imperativo + objeto",
     "сначала / составьте / список покупок → ___", instr="Construção de frases", size=13.8, gap=0)
f.head("E　ПЕРЕВЕДИТЕ", 21, OLIVE, 5)
f.ex("A2", "Tradução", "Terça-feira, 24 de novembro, Dia da Morsa.", "Ver página 2",
     "Во вторник, 24 ноября, — День моржа. → ___", instr="Traduzir para português", size=13.8, gap=0)
f.ex("B1", "Tradução", "Uma encomenda deve ser seguida, levantada e verificada.", "Ver página 5",
     "Посылку нужно отследить, получить и проверить. → ___", instr="Traduzir para português", size=13.8, gap=0)
f.ex("B1", "Tradução", "Na terça-feira a Rússia joga contra a Venezuela.", "Atenção: играть + с + instrumental",
     "Во вторник сборная России играет с Венесуэлой. → ___", instr="Traduzir para português", size=13.8, gap=0)
f.ex("B2", "Tradução", "Feliz Dia da Mãe!", "поздравляю + с + instrumental",
     "Поздравляю маму с Днём матери! → ___", instr="Traduzir para português", size=13.8, gap=0)
f.head("F　СЛОВА НЕДЕЛИ", 21, OLIVE, 5)
f.match_set("B2", "Associação de palavras",
            ["снегопад", "незабудка", "подарок", "мороз"],
            ["синий цветок — символ Дня матери",
             "холод ниже нуля",
             "снег идёт и идёт",
             "то, что дарят маме"],
            ["c", "a", "d", "b"],
            ["queda de neve c", "não-me-esqueças a", "prenda d", "geada forte b"],
            instr="Associa")
f.head("G　ДИАЛОГ В МАГАЗИНЕ", 21, OLIVE, 5)
f.ex("B1", "Escolha múltipla", "A", "Quero comprar uma prenda para a mãe",
     "— Здравствуйте! Я хочу купить подарок ___. (A. маме · B. списком)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Hoje é Black Friday",
     "— Да, сегодня у нас ___. (A. пятница · B. «чёрная пятница»)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Verifica o código promocional, por favor",
     "— Проверьте ___, пожалуйста. (A. посылку · B. промокод)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "A", "A prenda é um cartão feito à mão",
     "— А ещё я сделала ___ своими руками. (A. открытку · B. покупку)", size=13.8, gap=0)
f.ex("B1", "Escolha múltipla", "B", "Boas compras",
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
f.bridge(f"Escrita (sem resposta única); texto modelo ({NWORDS} palavras) abaixo.")
f.ex("B1", "Escrita", "(Pergunta aberta, texto modelo abaixo)", f"Ver o texto modelo na secção H desta página ({NWORDS} palavras)",
     "«Моя неделя 23–29 ноября» Напишите 80–100 слов: что вы будете делать каждый день недели?", instr="Escrita", size=13.8, gap=0)
f.para("Пример: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ОТВЕТЫ　RESPOSTAS — ORDENADAS POR PÁGINA; PROCURE O NÚMERO", 25, "sans", True, OLIVE)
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
