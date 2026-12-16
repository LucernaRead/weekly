# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · КУЛЬТУРА (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("КУЛЬТУРА　CULTURA", "Lucerna", "УРОВЕНЬ A2 → B1　«Щелкунчик», детские ёлки и кино")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("«Щелкунчик» в Большом: билеты — только именные", 32)
f.byline("Dalla redazione di Lucerna　Livello di lettura: A2 → B1")
f.para("Билеты в Большой — только именные: балет «Щелкунчик» Петра Чайковского в постановке Юрия Григоровича 1966 года идёт в Большом театре весь сезон — 28 спектаклей с 19 декабря по 14 января. На этой неделе: в среду и четверг, 23 и 24 декабря, — в 19:00, в пятницу и воскресенье, 25 и 27 декабря, — в 12:00, а в субботу, 26 декабря, — особый дневной спектакль.")
f.para("Билеты продают только на сайте театра, одному человеку — не больше четырёх, а часть билетов продавали на аукционе 14 и 15 декабря. Для молодёжи 14–22 лет билет стоит 1 250 рублей, для зрителей старше 60 лет — 5 000 рублей. [TO-FILL: самая низкая обычная цена билета и итоги аукциона — проверить перед печатью.] А ледовое шоу «Щелкунчик» на «Навка Арене» идёт до 10 января. [TO-FILL: отзывы и сборы ледового шоу за первую неделю — вписать перед печатью.]")
f.para("Для детей — сразу две Кремлёвские ёлки. В Малом зале с 23 декабря — «Кремлёвская ёлка 2.0» и сказка «Снежная королева», билеты — от 1 000 до 7 000 рублей. В Большом зале с 25 декабря — главная Кремлёвская ёлка и мюзикл «Волшебный сундук сказок»: спектакли в 10:30, 14:00 и 18:00, билеты — от 3 500 до 8 500 рублей. 1 января спектаклей нет — все отдыхают.")
f.para("В кино уже идёт «Ёлки 13»: фильм вышел 10 декабря, а предварительная продажа билетов — 8,4 миллиона рублей — стала рекордом серии. [TO-FILL: сборы «Ёлок 13» за первую и вторую неделю — вписать перед печатью.] С 17 декабря на экранах — «Зима в Простоквашино» и «Три богатыря и Гуси-лебеди». [TO-FILL: сборы «Зимы в Простоквашино» за первый уик-энд — вписать перед печатью.] А 1 января — сразу четыре семейных фильма, среди них «Чебурашка 3». И не забудьте: «Песня года» — по телевизору 1 и 2 января.")
f.para("Есть и необычные ёлки: «Научная ёлка» для детей, которые любят опыты, начинается 24 декабря, а Киноёлка на «Мосфильме» идёт с 19 декабря, но 21 и 22 декабря у неё выходные. Так что на этой неделе каждый ребёнок найдёт свою сказку: балет, науку или кино.")
f.gloss("именной билет un biglietto a tuo nome · аукцион una vendita a chi offre di più · предварительная продажа biglietti venduti prima del primo giorno.")
f.head("А ЧТО ВЫБРАТЬ?", 25)
f.para("Хотите балет — идите в Большой, но билеты берите только на сайте театра. Хотите сказку с детьми — выбирайте Кремлёвскую ёлку: в Малом зале дешевле, в Большом — главнее.")
f.para("А вы любите «Щелкунчика»? Смотрели ли вы балет в театре или только по телевизору? Напишите нам — какой «Щелкунчик» ваш любимый?")
f.gloss("главнее più importante e più solenne · торжественный festoso e serio.")
f.end_report()

ix = COLX[3]
facts = ["«Щелкунчик» — 28 спектаклей за сезон.",
         "23 и 24 декабря — в 19:00.",
         "Билеты — только на сайте театра.",
         "Одному человеку — не больше четырёх.",
         "Кремлёвская ёлка — с 25 декабря.",
         "«Песня года» — 1 и 2 января по ТВ."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "ГЛАВНОЕ — КОРОТКО", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ideas = ["В Большой театр: «Щелкунчик».",
         "С детьми: Кремлёвская ёлка.",
         "Дома: «Песня года» 1 января."]
sy3b = sy3 + sh + 24
shb = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ideas) + 32
p.rect(ix, sy3b, CW, shb, fill="#f0eee5")
yy3 = sy3b + 16
p.text(ix + 22, yy3 + 26, "КАК ПРОВЕСТИ ВЕЧЕР", 24, "sans", True, OLIVE)
yy3 += 52
for t in ideas:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
kino = ["10 декабря — «Ёлки 13» в кино.",
         "17 декабря — «Простоквашино» и богатыри.",
         "24 декабря — «Научная ёлка».",
         "1 января — «Чебурашка 3» и ещё три фильма."]
sy3c = sy3b + shb + 24
shc = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in kino) + 32
p.rect(ix, sy3c, CW, shc, fill=BOX)
yy3 = sy3c + 16
p.text(ix + 22, yy3 + 26, "КИНО И ЁЛКИ: ДАТЫ", 24, "sans", True, OLIVE)
yy3 += 52
for t in kino:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 ends", sy3c + shc)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　ESERCIZI DELLA PAGINA 3", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Risposte a pagina 8: cerca il numero dell’esercizio", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Leggi il testo a pagina 3 e scegli la risposta giusta.")
e.ex("A2", "Scelta multipla", "A", "28 spettacoli",
     "Сколько спектаклей «Щелкунчика» за сезон? A. 28 · B. 14 · C. 4", size=23, gap=12)
e.ex("A2", "Scelta multipla", "B", "Grigorovič",
     "Чья постановка «Щелкунчика» в Большом? A. Чайковского · B. Григоровича · C. Навки", size=23, gap=12)
e.ex("B1", "Scelta multipla", "B", "1.250 rubli",
     "Сколько стоит билет для молодёжи? A. 5 000 · B. 1 250 · C. 8 500", size=23, gap=12)
e.ex("B1", "Scelta multipla", "B", "25 dicembre",
     "Когда начинается главная Кремлёвская ёлка? A. 23 декабря · B. 25 декабря · C. 1 января", size=23, gap=12)
e.ex("B1", "Scelta multipla", "C", "1 e 2 gennaio",
     "Когда покажут «Песню года»? A. 25 декабря · B. 31 декабря · C. 1 и 2 января", size=23, gap=12)
e.head("B　ГЛАГОЛЫ И ФОРМЫ", 25)
e.bridge("Completa con il verbo nella forma giusta.")
e.ex("B1", "Completamento di frasi", "идёт", "идти → идёт",
     "«Щелкунчик» ___ в Большом всю неделю. (идти)", instr="Completa", size=23, gap=12)
e.ex("B1", "Completamento di frasi", "покажут", "показать → покажут",
     "«Песню года» ___ 1 и 2 января. (показать)", instr="Completa", size=23, gap=12)
e.ex("B1", "Completamento di frasi", "вышел", "выйти → вышел",
     "Фильм «Ёлки 13» ___ 10 декабря. (выйти)", instr="Completa", size=23, gap=12)
e.ex("A2", "Completamento di frasi", "идёт", "идти → идёт",
     "Ледовое шоу ___ до 10 января. (идти)", instr="Completa", size=23, gap=12)
e.ex("B1", "Completamento di frasi", "выбирайте", "выбирать → выбирайте",
     "___ Кремлёвскую ёлку для детей! (выбирать)", instr="Completa", size=23, gap=12)
e.head("C　КУЛЬТУРА", 25)
e.match_set("B1", "Abbinamento di parole",
            ["«Щелкунчик»", "«Снежная королева»", "«Ёлки 13»", "«Песня года»"],
            ["фильм с 10 декабря",
             "балет в Большом театре",
             "сказка в Малом зале Кремля",
             "праздник по телевизору 1 января"],
            ["b", "c", "a", "d"],
            ["«Щелкунчик» b", "«Королева» c", "«Ёлки» a", "«Песня» d"],
            instr="Collega le coppie")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Metti le parole nell’ordine giusto.")
e.ex("A2", "Costruzione di frasi", "Билеты продают только на сайте театра.", "Soggetto + verbo + luogo",
     "билеты / продают / только на сайте театра → ___", instr="Forma la frase", size=23, gap=12)
e.ex("A2", "Costruzione di frasi", "Дети смотрят сказку в Кремле.", "Soggetto + verbo + luogo",
     "дети / смотрят сказку / в Кремле → ___", instr="Forma la frase", size=23, gap=12)
e.ex("B1", "Costruzione di frasi", "Фильм вышел 10 декабря.", "Soggetto + verbo + tempo",
     "фильм / вышел / 10 декабря → ___", instr="Forma la frase", size=23, gap=12)
e.ex("B1", "Costruzione di frasi", "«Песню года» покажут 1 января.", "Soggetto + verbo + tempo",
     "«Песню года» / покажут / 1 января → ___", instr="Forma la frase", size=23, gap=12)
e.end_report()
# filler box in the empty last-column space below the exercises
fbx = COLX[3]
p.rect(fbx, 1990, CW, 500, fill="#f0eee5")
p.text(fbx + 22, 2036, "ДИАЛОГ У КАССЫ", 24, "sans", True, OLIVE)
yyf = 2082
for _ln in ["— Здравствуйте! Два билета на «Щелкунчика», пожалуйста.", "— На какое число?", "— На 27 декабря, на двенадцать часов.", "— Билеты именные: нужен паспорт.", "— Хорошо, вот мой паспорт.", "— Приятного спектакля!"]:
    yyf = p.para(fbx + 22, yyf, _ln, 21.5, "serif", False, INK, CW - 44, 1.5) + 6
p.foot(3)
p.save(f"{OUT}/p3-kultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · СПОРТ (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("СПОРТ　SPORT", "Lucerna", "УРОВЕНЬ B1　Чемпионат по фигурному катанию и хоккейное дерби")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 960, tag="P4-main")
f.title("Лёд в Челябинске и дерби в Москве", 32)
f.byline("Redazione sportiva di Lucerna　Livello: B1")
f.para("Чемпионат России закончился 20 декабря: с 17 по 20 декабря лучшие фигуристы страны выступали в Челябинске, на арене «Трактор». В воскресенье, 20 декабря, были финал танцев на льду и показательные выступления — праздник для зрителей после соревнований.")
f.para("Чемпионов мы назовём честно и точно: [TO-FILL: чемпионы России в четырёх видах — женщины, мужчины, пары и танцы на льду — вписать после 20 декабря.] Камила Валиева в Челябинске не выступала: её не было в предварительном списке участников. А итоги финала Гран-при и Кубка Первого канала за прошлую неделю — тоже здесь: [TO-FILL: итоги финала Гран-при 10–13 декабря и Кубка Первого канала 9–13 декабря — вписать перед печатью.]")
f.para("А хоккей перед Новым годом почти не отдыхает. Во вторник, 22 декабря, в Москве — дерби «Спартак» — «Динамо»: это уже вторая встреча команд за неделю. В четверг, 24 декабря, «Локомотив» играет с ЦСКА. А в воскресенье, 27 декабря, — сразу три матча: в Омске, Челябинске и Петербурге.")
f.para("Хотите не только смотреть, но и кататься? В Москве около 1 300 катков, а ГУМ-каток работает каждый день с 9:00 до 23:30. С 26 декабря там праздничные цены, поэтому приходите утром. А слова спорта — в таблице ниже: короткая программа, произвольная программа, показательные выступления.")
f.gloss("фигурист un pattinatore, un atleta sul ghiaccio · дерби una partita tra due squadre della stessa città · показательные выступления uno spettacolo dopo la gara.")
f.end_report()

bx = COLX[3]
kor = ["17–20 декабря — соревнования.",
       "20 декабря — шоу чемпионов.",
       "Арена «Трактор», Челябинск.",
       "Четыре вида соревнований."]
sy4 = 200
sh4 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in kor) + 32
p.rect(bx, sy4, CW, sh4, fill=BOX)
yy4 = sy4 + 16
p.text(bx + 22, yy4 + 26, "ФИГУРНОЕ КАТАНИЕ", 24, "sans", True, OLIVE)
yy4 += 52
for t in kor:
    yy4 = p.para(bx + 22, yy4 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ovi = ["22 декабря — дерби в Москве.",
       "24 декабря — «Локомотив» — ЦСКА.",
       "27 декабря — три матча.",
       "30 декабря — матчи года."]
sy4b = sy4 + sh4 + 24
sh4b = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ovi) + 32
p.rect(bx, sy4b, CW, sh4b, fill="#f0eee5")
yy4 = sy4b + 16
p.text(bx + 22, yy4 + 26, "ХОККЕЙ: НЕДЕЛЯ", 24, "sans", True, OLIVE)
yy4 += 52
for t in ovi:
    yy4 = p.para(bx + 22, yy4 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy4b + sh4b)

ty = 1000
p.text(MX, ty, "ЧЕМПИОНАТ РОССИИ: ИТОГИ　CAMPIONATI RUSSI: RISULTATI", 26, "sans", True, OLIVE)
fix16 = [
    ("Женщины", "Чемпионка [TO-FILL: имя]"),
    ("Мужчины", "Чемпион [TO-FILL: имя]"),
    ("Пары", "Чемпионы [TO-FILL: имена]"),
    ("Танцы на льду", "Чемпионы [TO-FILL: имена]"),
    ("Вс 20.12.", "Финал танцев и показательные выступления"),
    ("Челябинск", "Арена «Трактор», 17–20 декабря"),
    ("Итоги", "[TO-FILL: все медалисты]"),
]
half = (RIGHT - MX - 28) // 2
yy = ty + 16
for col in range(2):
    cx = MX + col * (half + 28)
    y0 = ty + 16
    for i, (d, m) in enumerate(fix16[col * 4:(col + 1) * 4]):
        p.rect(cx, y0, half, 37, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
        p.text(cx + 14, y0 + 27, d, 19.5, "sans", True, OLIVE)
        p.text(cx + 250, y0 + 27, m, 20, "serif", False, INK)
        y0 += 37
    yy = max(yy, y0)
ty2 = yy + 24
p.text(MX, ty2, "КХЛ: 22–27 ДЕКАБРЯ　KHL: 22–27 DICEMBRE", 26, "sans", True, OLIVE)
fix17 = [
    ("Вт 22.12.", "«Спартак» — «Динамо» (дерби)"),
    ("Чт 24.12.", "«Локомотив» — ЦСКА"),
    ("Вс 27.12.", "«Авангард» — «Динамо» (Омск)"),
    ("Вс 27.12.", "«Трактор» — «Нефтехимик»"),
    ("Вс 27.12.", "СКА — домашний матч в Петербурге"),
    ("Ср 30.12.", "Последние матчи года в лиге"),
    ("Итоги", "[TO-FILL: счёты 22 и 24 декабря]"),
]
yy = ty2 + 16
for col in range(2):
    cx = MX + col * (half + 28)
    y0 = ty2 + 16
    for i, (d, m) in enumerate(fix17[col * 4:(col + 1) * 4]):
        p.rect(cx, y0, half, 37, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
        p.text(cx + 14, y0 + 27, d, 19.5, "sans", True, OLIVE)
        p.text(cx + 250, y0 + 27, m, 20, "serif", False, INK)
        y0 += 37
    yy = max(yy, y0)
ty3 = yy + 24
dy17 = p.para(MX, ty3 + 34, "Дерби 15 декабря уже сыграно: [TO-FILL: счёт матча «Динамо» — «Спартак» 15 декабря — вписать перед печатью.] А зимний сезон в других видах уже идёт: Кубок России по биатлону проходил в Уфе 17–20 декабря, а лыжники соревновались в Чусовом 10–13 декабря. 22 декабря команды встретятся снова. [TO-FILL: счёты матчей 22 и 24 декабря и места команд в таблице — вписать после матчей.]", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
print("P4 tables end", dy17)

ey = dy17 + 44
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　ESERCIZI DELLA PAGINA 4", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Risposte a pagina 8: cerca il numero dell’esercizio", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Leggi il testo a pagina 4 e scegli la risposta giusta.")
e.ex("B1", "Scelta multipla", "B", "a Čeljabinsk",
     "Где проходил чемпионат России? A. В Москве · B. В Челябинске · C. В Омске", size=22, gap=10)
e.ex("B1", "Scelta multipla", "C", "20 dicembre",
     "Когда закончился чемпионат? A. 17 декабря · B. 22 декабря · C. 20 декабря", size=22, gap=10)
e.ex("B1", "Scelta multipla", "A", "22 dicembre",
     "Когда дерби «Спартак» — «Динамо»? A. 22 декабря · B. 24 декабря · C. 27 декабря", size=22, gap=10)
e.ex("B1", "Scelta multipla", "B", "Lokomotiv – CSKA",
     "Кто играет 24 декабря? A. СКА — «Трактор» · B. «Локомотив» — ЦСКА · C. «Авангард» — «Динамо»", size=22, gap=10)
e.ex("B1", "Scelta multipla", "C", "circa 1.300",
     "Сколько катков в Москве? A. Около 300 · B. Около 30 · C. Около 1 300", size=22, gap=10)
e.head("B　СЧЁТ И ДАТЫ", 25)
e.bridge("Completa con i numeri e le date di pagina 4.")
e.ex("A2", "Completamento di frasi", "17", "17–20 dicembre",
     "Соревнования в Челябинске — ___–20 декабря.", instr="Completa", size=22, gap=10)
e.ex("B1", "Completamento di frasi", "22", "22 dicembre",
     "Дерби в Москве — ___ декабря.", instr="Completa", size=22, gap=10)
e.ex("B1", "Completamento di frasi", "27", "27 dicembre",
     "Три матча КХЛ — ___ декабря.", instr="Completa", size=22, gap=10)
e.ex("A2", "Completamento di frasi", "9:00", "dalle 9:00",
     "ГУМ-каток работает с ___.", instr="Completa", size=22, gap=10)
e.ex("B1", "Completamento di frasi", "30", "30 dicembre",
     "Последние матчи года — ___ декабря.", instr="Completa", size=22, gap=10)
e.head("C　СПОРТ", 25)
e.match_set("B1", "Abbinamento di parole",
            ["короткая программа", "произвольная программа", "показательные выступления", "дерби"],
            ["матч двух команд одного города",
             "первая часть соревнований фигуристов",
             "шоу после соревнований",
             "вторая часть соревнований фигуристов"],
            ["b", "d", "c", "a"],
            ["Programma corto b", "Programma libero d", "Gala di esibizione c", "Derby a"],
            instr="Collega le coppie")
e.head("D　ВРЕМЯ ГЛАГОЛА", 25)
e.bridge("Completa con il verbo nella forma giusta.")
e.ex("B1", "Completamento di frasi", "закончился", "закончиться → закончился",
     "Чемпионат ___ 20 декабря. (закончиться)", instr="Completa", size=22, gap=10)
e.ex("B1", "Completamento di frasi", "выступали", "выступать → выступали",
     "Фигуристы ___ в Челябинске. (выступать)", instr="Completa", size=22, gap=10)
e.ex("B1", "Completamento di frasi", "играет", "играть → играет",
     "24 декабря «Локомотив» ___ с ЦСКА. (играть)", instr="Completa", size=22, gap=10)
e.ex("B1", "Completamento di frasi", "приходите", "приходить → приходите",
     "___ на каток утром! (приходить)", instr="Completa", size=22, gap=10)
e.end_report()
fbx = COLX[3]
p.rect(fbx, 1780, CW, 700, fill="#f0eee5")
p.text(fbx + 22, 1826, "СЛОВА СПОРТА", 24, "sans", True, OLIVE)
yyf = 1872
for _ln in ["биатлон — sci e tiro", "лыжи — sci; lo sport sulla neve", "коньки — pattini, calzature per il ghiaccio", "шайба — il disco nero dell’hockey", "вратарь — il portiere", "гол — un gol, il disco in rete", "медаль — una medaglia per la vittoria", "чемпион — il vincitore di un torneo"]:
    yyf = p.para(fbx + 22, yyf, _ln, 21.5, "serif", False, INK, CW - 44, 1.5) + 6
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
