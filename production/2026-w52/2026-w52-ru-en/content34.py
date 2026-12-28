# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · КУЛЬТУРА (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("КУЛЬТУРА　CULTURE", "Lucerna", "УРОВЕНЬ A2 → B1　«Щелкунчик», детские ёлки и кино")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("«Щелкунчик» в Большом: билеты — только именные", 32)
f.byline("From the Lucerna editors　Reading level: A2 → B1")
f.para("Билеты в Большой — только именные: балет «Щелкунчик» Петра Чайковского в постановке Юрия Григоровича 1966 года идёт в Большом театре весь сезон — 28 спектаклей с 19 декабря по 14 января. На этой неделе: в среду и четверг, 23 и 24 декабря, — в 19:00, в пятницу и воскресенье, 25 и 27 декабря, — в 12:00, а в субботу, 26 декабря, — особый дневной спектакль.")
f.para("Билеты продают только на сайте театра, одному человеку — не больше четырёх, а часть билетов продавали на аукционе 14 и 15 декабря. Для молодёжи 14–22 лет билет стоит 1 250 рублей, для зрителей старше 60 лет — 5 000 рублей. Обычный билет стоит от 6 000 рублей. На аукционе продали 642 билета, а самый дорогой лот — четыре места в первом ряду партера — ушёл почти за 2,3 миллиона рублей. А ледовое шоу «Щелкунчик» на «Навка Арене» идёт до 10 января. Шоу идёт в Москве с 10 декабря, и первые зрители хвалят оркестр, костюмы и сложное катание; официальных цифр сборов организаторы пока не публиковали.")
f.para("Для детей — сразу две Кремлёвские ёлки. В Малом зале с 23 декабря — «Кремлёвская ёлка 2.0» и сказка «Снежная королева», билеты — от 1 000 до 7 000 рублей. В Большом зале с 25 декабря — главная Кремлёвская ёлка и мюзикл «Волшебный сундук сказок»: спектакли в 10:30, 14:00 и 18:00, билеты — от 3 500 до 8 500 рублей. 1 января спектаклей нет — все отдыхают.")
f.para("В кино уже идёт «Ёлки 13»: фильм вышел 10 декабря, а предварительная продажа билетов — 8,4 миллиона рублей — стала рекордом серии. За первый уик-энд фильм собрал около 219 миллионов рублей, за второй — около 184 миллионов, а всего к 20 декабря — около 478 миллионов. С 17 декабря на экранах — «Зима в Простоквашино» и «Три богатыря и Гуси-лебеди». За первый уик-энд, с 17 по 20 декабря, фильм собрал около 233 миллионов рублей и стал лидером проката. А 1 января — сразу четыре семейных фильма, среди них «Чебурашка 3». И не забудьте: «Песня года» — по телевизору 1 и 2 января.")
f.para("Есть и необычные ёлки: «Научная ёлка» для детей, которые любят опыты, начинается 24 декабря, а Киноёлка на «Мосфильме» идёт с 19 декабря, но 21 и 22 декабря у неё выходные. Так что на этой неделе каждый ребёнок найдёт свою сказку: балет, науку или кино.")
f.gloss("именной билет a ticket in your name · аукцион a sale to the highest bidder · предварительная продажа tickets sold before the first day.")
f.head("А ЧТО ВЫБРАТЬ?", 25)
f.para("Хотите балет — идите в Большой, но билеты берите только на сайте театра. Хотите сказку с детьми — выбирайте Кремлёвскую ёлку: в Малом зале дешевле, в Большом — главнее.")
f.para("А вы любите «Щелкунчика»? Смотрели ли вы балет в театре или только по телевизору? Напишите нам — какой «Щелкунчик» ваш любимый?")
f.gloss("главнее more important and more solemn · торжественный festive and serious.")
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
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　PAGE 3 EXERCISES", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Answers on page 8 — find the exercise by its number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Read the text on page 3 and choose the right answer.")
e.ex("A2", "Multiple choice", "A", "28 performances",
     "Сколько спектаклей «Щелкунчика» за сезон? A. 28 · B. 14 · C. 4", size=23, gap=12)
e.ex("A2", "Multiple choice", "B", "Grigorovich",
     "Чья постановка «Щелкунчика» в Большом? A. Чайковского · B. Григоровича · C. Навки", size=23, gap=12)
e.ex("B1", "Multiple choice", "B", "1,250 roubles",
     "Сколько стоит билет для молодёжи? A. 5 000 · B. 1 250 · C. 8 500", size=23, gap=12)
e.ex("B1", "Multiple choice", "B", "25 December",
     "Когда начинается главная Кремлёвская ёлка? A. 23 декабря · B. 25 декабря · C. 1 января", size=23, gap=12)
e.ex("B1", "Multiple choice", "C", "1 and 2 January",
     "Когда покажут «Песню года»? A. 25 декабря · B. 31 декабря · C. 1 и 2 января", size=23, gap=12)
e.head("B　ГЛАГОЛЫ И ФОРМЫ", 25)
e.bridge("Fill in the verb in the right form.")
e.ex("B1", "Sentence completion", "идёт", "идти → идёт",
     "«Щелкунчик» ___ в Большом всю неделю. (идти)", instr="Fill in", size=23, gap=12)
e.ex("B1", "Sentence completion", "покажут", "показать → покажут",
     "«Песню года» ___ 1 и 2 января. (показать)", instr="Fill in", size=23, gap=12)
e.ex("B1", "Sentence completion", "вышел", "выйти → вышел",
     "Фильм «Ёлки 13» ___ 10 декабря. (выйти)", instr="Fill in", size=23, gap=12)
e.ex("A2", "Sentence completion", "идёт", "идти → идёт",
     "Ледовое шоу ___ до 10 января. (идти)", instr="Fill in", size=23, gap=12)
e.ex("B1", "Sentence completion", "выбирайте", "выбирать → выбирайте",
     "___ Кремлёвскую ёлку для детей! (выбирать)", instr="Fill in", size=23, gap=12)
e.head("C　КУЛЬТУРА", 25)
e.match_set("B1", "Matching",
            ["«Щелкунчик»", "«Снежная королева»", "«Ёлки 13»", "«Песня года»"],
            ["фильм с 10 декабря",
             "балет в Большом театре",
             "сказка в Малом зале Кремля",
             "праздник по телевизору 1 января"],
            ["b", "c", "a", "d"],
            ["«Щелкунчик» b", "«Королева» c", "«Ёлки» a", "«Песня» d"],
            instr="Match the pairs")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Put the words in the right order.")
e.ex("A2", "Sentence building", "Билеты продают только на сайте театра.", "Subject + verb + place",
     "билеты / продают / только на сайте театра → ___", instr="Build the sentence", size=23, gap=12)
e.ex("A2", "Sentence building", "Дети смотрят сказку в Кремле.", "Subject + verb + place",
     "дети / смотрят сказку / в Кремле → ___", instr="Build the sentence", size=23, gap=12)
e.ex("B1", "Sentence building", "Фильм вышел 10 декабря.", "Subject + verb + time",
     "фильм / вышел / 10 декабря → ___", instr="Build the sentence", size=23, gap=12)
e.ex("B1", "Sentence building", "«Песню года» покажут 1 января.", "Subject + verb + time",
     "«Песню года» / покажут / 1 января → ___", instr="Build the sentence", size=23, gap=12)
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
f.byline("Lucerna sports desk　Level: B1")
f.para("Чемпионат России закончился 20 декабря: с 17 по 20 декабря лучшие фигуристы страны выступали в Челябинске, на арене «Трактор». В воскресенье, 20 декабря, были финал танцев на льду и показательные выступления — праздник для зрителей после соревнований.", size=23.5, lh=1.46)
f.para("Чемпионов мы назовём честно и точно: у женщин — Александра Игнатова (Трусова), у мужчин — 17-летний Лев Лазарев, в парах — Александра Бойкова и Дмитрий Козловский, в танцах на льду — Александра Степанова и Иван Букин. Камила Валиева в Челябинске не выступала: её не было в предварительном списке участников. А итоги финала Гран-при и Кубка Первого канала за прошлую неделю — тоже здесь: в финале Гран-при в китайском Чунцине победили Мао Симада и Илья Малинин, а юниорский финал выиграл Лев Лазарев; Кубок Первого канала по хоккею выиграла сборная «Россия 25», обыграв Белоруссию 5:2 и Казахстан 5:1.", size=23.5, lh=1.46)
f.para("А хоккей перед Новым годом почти не отдыхает. Во вторник, 22 декабря, в Москве — дерби «Спартак» — «Динамо»: это уже вторая встреча команд за неделю. В четверг, 24 декабря, «Локомотив» играет с ЦСКА. А в воскресенье, 27 декабря, — сразу три матча: в Омске, Челябинске и Петербурге.", size=23.5, lh=1.46)
f.para("Хотите не только смотреть, но и кататься? В Москве около 1 300 катков, а ГУМ-каток работает каждый день с 9:00 до 23:30. С 26 декабря там праздничные цены, поэтому приходите утром. А слова спорта — в таблице ниже: короткая программа, произвольная программа, показательные выступления.", size=23.5, lh=1.46)
f.gloss("фигурист a skater, an athlete on the ice · дерби a match between two teams from one city · показательные выступления a show after the competition.")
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

ty = max(1000, f.y + 36)
p.text(MX, ty, "ЧЕМПИОНАТ РОССИИ: ИТОГИ　RUSSIAN CHAMPIONSHIPS: RESULTS", 26, "sans", True, OLIVE)
fix16 = [
    ("Женщины", "Чемпионка Александра Игнатова (Трусова)"),
    ("Мужчины", "Чемпион Лев Лазарев"),
    ("Пары", "Чемпионы Александра Бойкова — Дмитрий Козловский"),
    ("Танцы на льду", "Чемпионы Александра Степанова — Иван Букин"),
    ("Вс 20.12.", "Финал танцев и показательные выступления"),
    ("Челябинск", "Арена «Трактор», 17–20 декабря"),
    ("Итоги", "Серебро: Захарова; Семененко; Мишина — Галлямов; Кагановская — Некрасов. Бронза: Плескачева; Дикиджи; Чикмарева — Янченков; Пасечник — Чиризано."),
]
half = (RIGHT - MX - 28) // 2
def _p4_table(items, ytop):
    """Two-column rows with wrapped cells; the last (long) row spans the
    full width so its text wraps inside the page. Returns bottom y."""
    body, last = items[:-1], items[-1]
    per = (len(body) + 1) // 2
    ends = []
    for col in range(2):
        cx = MX + col * (half + 28)
        y0 = ytop
        for i, (d, m) in enumerate(body[col * per:(col + 1) * per]):
            lines = wrap(m, "serif", False, 20, half - 264)
            rh = max(37, len(lines) * 28 + 14)
            p.rect(cx, y0, half, rh, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
            p.text(cx + 14, y0 + 27, d, 19.5, "sans", True, OLIVE)
            ym = y0 + 27
            for ln in lines:
                p.text(cx + 250, ym, ln, 20, "serif", False, INK)
                ym += 28
            y0 += rh
        ends.append(y0)
    yy = max(ends)
    d, m = last
    lines = wrap(m, "serif", False, 20, RIGHT - MX - 264)
    rh = max(37, len(lines) * 28 + 14)
    p.rect(MX, yy, RIGHT - MX, rh, fill="#efe8d2")
    p.text(MX + 14, yy + 27, d, 19.5, "sans", True, OLIVE)
    ym = yy + 27
    for ln in lines:
        p.text(MX + 250, ym, ln, 20, "serif", False, INK)
        ym += 28
    return yy + rh
yy = _p4_table(fix16, ty + 16)
ty2 = yy + 24
p.text(MX, ty2, "КХЛ: 22–27 ДЕКАБРЯ　KHL: 22–27 DECEMBER", 26, "sans", True, OLIVE)
fix17 = [
    ("Вт 22.12.", "«Спартак» — «Динамо» (дерби)"),
    ("Чт 24.12.", "«Локомотив» — ЦСКА"),
    ("Вс 27.12.", "«Авангард» — «Динамо» (Омск)"),
    ("Вс 27.12.", "«Трактор» — «Нефтехимик»"),
    ("Вс 27.12.", "СКА — домашний матч в Петербурге"),
    ("Ср 30.12.", "Последние матчи года в лиге"),
    ("Итоги", "22.12. «Спартак» — «Динамо» 1:2. 24.12. «Локомотив» — ЦСКА 2:3 Б."),
]
yy = _p4_table(fix17, ty2 + 16)
ty3 = yy + 24
dy17 = p.para(MX, ty3 + 34, "Дерби 15 декабря уже сыграно: «Спартак» выиграл у «Динамо» 2:1, забив два гола в третьем периоде. А зимний сезон в других видах уже идёт: Кубок России по биатлону проходил в Уфе 17–20 декабря, а лыжники соревновались в Чусовом 10–13 декабря. 22 декабря команды встретились снова, и «Динамо» взяло реванш — 2:1. После матча «Динамо» шло четвёртым на Западе с 47 очками, а «Спартак» — шестым с 45 очками. 24 декабря ЦСКА выиграл у «Локомотива» по буллитам — 3:2 и остался первым на Западе (57 очков), «Локомотив» — второй (53).", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
print("P4 tables end", dy17)

ey = dy17 + 44
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　PAGE 4 EXERCISES", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Answers on page 8 — find the exercise by its number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Read the text on page 4 and choose the right answer.")
e.ex("B1", "Multiple choice", "B", "in Chelyabinsk",
     "Где проходил чемпионат России? A. В Москве · B. В Челябинске · C. В Омске", size=22, gap=8)
e.ex("B1", "Multiple choice", "C", "20 December",
     "Когда закончился чемпионат? A. 17 декабря · B. 22 декабря · C. 20 декабря", size=22, gap=8)
e.ex("B1", "Multiple choice", "A", "22 December",
     "Когда дерби «Спартак» — «Динамо»? A. 22 декабря · B. 24 декабря · C. 27 декабря", size=22, gap=8)
e.ex("B1", "Multiple choice", "B", "Lokomotiv v CSKA",
     "Кто играет 24 декабря? A. СКА — «Трактор» · B. «Локомотив» — ЦСКА · C. «Авангард» — «Динамо»", size=22, gap=8)
e.ex("B1", "Multiple choice", "C", "about 1,300",
     "Сколько катков в Москве? A. Около 300 · B. Около 30 · C. Около 1 300", size=22, gap=8)
e.head("B　СЧЁТ И ДАТЫ", 25)
e.bridge("Fill in with numbers and dates from page 4.")
e.ex("A2", "Sentence completion", "17", "17–20 December",
     "Соревнования в Челябинске — ___–20 декабря.", instr="Fill in", size=22, gap=8)
e.ex("B1", "Sentence completion", "22", "22 December",
     "Дерби в Москве — ___ декабря.", instr="Fill in", size=22, gap=8)
e.ex("B1", "Sentence completion", "27", "27 December",
     "Три матча КХЛ — ___ декабря.", instr="Fill in", size=22, gap=8)
e.ex("A2", "Sentence completion", "9:00", "from 9:00",
     "ГУМ-каток работает с ___.", instr="Fill in", size=22, gap=8)
e.ex("B1", "Sentence completion", "30", "30 December",
     "Последние матчи года — ___ декабря.", instr="Fill in", size=22, gap=8)
e.head("C　СПОРТ", 25)
e.match_set("B1", "Matching",
            ["короткая программа", "произвольная программа", "показательные выступления", "дерби"],
            ["матч двух команд одного города",
             "первая часть соревнований фигуристов",
             "шоу после соревнований",
             "вторая часть соревнований фигуристов"],
            ["b", "d", "c", "a"],
            ["Short programme b", "Free programme d", "Exhibition gala c", "Derby a"],
            instr="Match the pairs")
e.head("D　ВРЕМЯ ГЛАГОЛА", 25)
e.bridge("Fill in the verb in the right form.")
e.ex("B1", "Sentence completion", "закончился", "закончиться → закончился",
     "Чемпионат ___ 20 декабря. (закончиться)", instr="Fill in", size=22, gap=8)
e.ex("B1", "Sentence completion", "выступали", "выступать → выступали",
     "Фигуристы ___ в Челябинске. (выступать)", instr="Fill in", size=22, gap=8)
e.ex("B1", "Sentence completion", "играет", "играть → играет",
     "24 декабря «Локомотив» ___ с ЦСКА. (играть)", instr="Fill in", size=22, gap=8)
e.ex("B1", "Sentence completion", "приходите", "приходить → приходите",
     "___ на каток утром! (приходить)", instr="Fill in", size=22, gap=8)
e.end_report()
fbx = COLX[3]
p.rect(fbx, 1880, CW, 600, fill="#f0eee5")
p.text(fbx + 22, 1926, "СЛОВА СПОРТА", 24, "sans", True, OLIVE)
yyf = 1972
for _ln in ["биатлон — skiing and shooting", "лыжи — skis; skiing on snow", "коньки — skates, footwear for the ice", "шайба — the black puck in hockey", "вратарь — the goalkeeper", "гол — a goal, the puck in the net", "медаль — a medal for winning", "чемпион — the winner of a tournament"]:
    yyf = p.para(fbx + 22, yyf, _ln, 20, "serif", False, INK, CW - 44, 1.4) + 4
print("P4 filler ends", yyf)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
