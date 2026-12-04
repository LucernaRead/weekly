# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · ЯЗЫК (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("ЯЗЫК", "Lucerna", "Три уровня, три темы")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　СЛОВА: ДЕРБИ И ПРЕМЬЕРА", 24)
a.para("Слова недели: дерби — матч между командами одного города; премьера — первый показ фильма или спектакля. Примеры: «В воскресенье, 6 декабря, — дерби!», «10 декабря — премьера!»", 21.5)
a.para("Зимой говорим так: «Пойдём на каток!», «Надень коньки!» А перед Новым годом: «С Новым годом!»", 21.5)
a.bridge("дерби — jogo entre equipas da mesma cidade · премьера — primeira exibição.")
a.ex("A2", "Completar frases", "дерби", "derby — jogo de uma cidade",
     "В воскресенье, 6 декабря, — ___!", instr="Completar frases", size=20.5, gap=10)
a.ex("A2", "Completar frases", "премьера", "премьера — primeira exibição",
     "10 декабря — ___ «Ёлок 13»!", instr="Completar frases", size=20.5, gap=10)
a.ex("A2", "Escolha múltipla", "A", "премьера — primeira exibição",
     "«Премьера» значит... A. первый показ · B. последний матч · C. зимний праздник", size=20.5, gap=10)
a.ex("A2", "Completar frases", "каток", "каток — pista de gelo",
     "Пойдём на ___!", instr="Completar frases", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　ОТОБРАТЬСЯ", 24)
b.para("Трусова — единственная россиянка в финале Гран-при. «Единственная» — значит «только одна». А «отобраться» — значит «попасть в финал через отбор»: Трусова отобралась по двум серебрам. Пример: «Она отобралась в финал».", 21.5)
b.para("Слова о театре и кино: роль — кого играет актёр; состав — кто играет в спектакле; новелла — короткая история в фильме. Валиева играет Крысиную королеву.", 21.5)
b.bridge("единственная — só uma · отобраться — apurar-se.")
b.ex("B1", "Completar frases", "единственная", "единственная — só uma",
     "Трусова — ___ россиянка в финале.", instr="Completar frases", size=20.5, gap=10)
b.ex("B1", "Completar frases", "отобралась", "отобраться — apurou-se",
     "Она ___ в финал по двум серебрам.", instr="Completar frases", size=20.5, gap=10)
b.ex("B1", "Escolha múltipla", "A", "отобраться — apurar-se",
     "«Отобраться» значит... A. попасть через отбор · B. выиграть финал · C. уйти из спорта", size=20.5, gap=10)
b.ex("B1", "Completar frases", "Крысиную королеву", "o papel de Valieva",
     "Валиева играет ___.", instr="Completar frases", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　ПРИКАЗ И ПРОСЬБА", 24)
c.para("С Алисой говорим повелительным наклонением: «Найди цены!», «Забронируй столик!», «Вызови такси!» Повелительное наклонение — это приказ или просьба: «найди», «забронируй», «вызови».", 21.5)
c.para("А с друзьями — мягче: «Пойдём на каток!», «Давай посмотрим фильм!» Запомните: «не ждите» — отрицание: «Не ждите версию для компьютера».", 21.5)
c.bridge("повелительное наклонение — ordem ou pedido: «найди», «забронируй».")
c.ex("B2", "Completar frases", "Найди", "найти — encontra",
     "___ цены! (найти)", instr="Completar frases", size=20.5, gap=10)
c.ex("B2", "Completar frases", "Забронируй", "забронировать — reserva",
     "___ столик! (забронировать)", instr="Completar frases", size=20.5, gap=10)
c.ex("B2", "Escolha múltipla", "A", "imperativo",
     "«Вызови такси!» — это... A. повелительное наклонение · B. прошедшее время · C. будущее время", size=20.5, gap=10)
c.ex("B2", "Completar frases", "Не ждите", "не ждать — não esperem",
     "___ версию для компьютера. (не ждать)", instr="Completar frases", size=20.5, gap=10)
c.end_report()

# --- Pushkin image in the dead space below the A2/B1/B2 columns ---
ix7 = COLX[0]
iw7 = 2 * CW + GUT
image(p, "pushkin.jpg", ix7, 1200, iw7, 280)
cy7 = caption(p, ix7, 1200 + 280, iw7, "Александр Пушкин: портрет Ореста Кипренского, 1827 год. Пушкин — создатель современного русского литературного языка.",
              "Картина: Орест Кипренский — общественное достояние (Wikimedia Commons)")
print("P7 pushkin ends", cy7)

bx = COLX[3]
errs = [
    ("«Поздравляю с День Конституции!»", "→ После «с» нужен творительный падеж: «с Днём Конституции!»", "«с» + instrumental: «с Днём»."),
    ("«Идём на катке»", "→ «На каток» — куда? «Идём на каток!»", "«на каток» — para onde? «на катке» — onde?"),
    ("«Она отобралась в финал по два серебра»", "→ После «по» — дательный падеж: «по двум серебрам».", "«по двум серебрам», não «по два серебра»."),
    ("«Фильм выходит 10 декабрь»", "→ Родительный падеж: «10 декабря».", "Data: «10 декабря», genitivo."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ОШИБКИ", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "«премьера» — первый показ фильма или спектакля. «10 декабря — премьера!»"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Премьера — do francês première: «primeira».", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "СЛОВО", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Премьера — do francês première: «primeira».", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "«Здравствуйте! Я учу русский язык и читаю Lucerna. 10 декабря я пойду в кино!» — М. (пример от редакции)"
disc = "Não chegaram cartas reais nem melhores redações até o fecho: fica o exemplo da redação. A promessa passa para o VOL.8."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(disc, "serif", False, 21.5, CW - 44)) * 30.5 + 60
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "ПИСЬМА ЧИТАТЕЛЕЙ", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, disc, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

fy = 1816
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ФРАЗЫ НЕДЕЛИ (citadas à letra dos artigos desta edição)", 27, "sans", True, OLIVE)
quotes = [
    ("«Зенит» — первый после 16 туров", "O Zenit lidera: 34 pontos.", "Страница 1"),
    ("10 декабря — день трёх премьер", "Três estreias num só dia: cinema, gelo e Grande Prémio.", "Страница 1"),
    ("Самый длинный каток — в Коломенском", "O rinque de Kolomenskoe tem 1,7 quilómetros.", "Страница 2"),
    ("«Ёлки 13» — тринадцатая часть главного новогоднего фильма страны", "O filme «Yolki» já tem 16 anos.", "Страница 3"),
    ("Глушенков забил два гола", "Dois golos de Glushenkov contra o CSKA.", "Страница 4"),
    ("Играть можно только на PS5 и Xbox", "Só se pode jogar nas consolas.", "Страница 5"),
    ("GigaChat 4 сам планирует работу", "A rede neuronal trabalha sozinha.", "Страница 6"),
    ("12 декабря — обычный рабочий день", "Sábado é dia de trabalho.", "Страница 2"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 140
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2420
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "СЛЕДУЮЩАЯ НЕДЕЛЯ (VOL.8)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Итоги финала Гран-при и чемпионат России 17–20 декабря. «Зима в Простоквашино» и «Три богатыря» в кино 17 декабря. Ваши письма. До понедельника!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-yazyk.svg")
print("P7 saved, exercises so far:", len(REG))
