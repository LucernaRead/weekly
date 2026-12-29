# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · ПЕРВАЯ ПОЛОСА (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL. 11　ОДИННАДЦАТЫЙ ВЫПУСК", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "TEXT IN RUSSIAN　ENGLISH EXPLANATIONS", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "НЕДЕЛЯ С 4 ПО 10 ЯНВАРЯ 2027 ГОДА", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "РУССКАЯ ГАЗЕТА　VOL.11　РОЖДЕСТВО　КИНО　КАНИКУЛЫ", 36, "serif", True, OLIVE, anchor="middle", spacing=6)
p.text(975, 372, "ЕЖЕНЕДЕЛЬНАЯ  ГАЗЕТА  ДЛЯ  ИЗУЧАЮЩИХ  РУССКИЙ  ЯЗЫК  —  НАСТОЯЩАЯ  РОССИЯ,  ПО-РУССКИ", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "7 ЯНВАРЯ — РОЖДЕСТВО!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Сочельник 6 января, а потом — Святки всю неделю.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "ЧЕТВЕРГ, 7 ЯНВАРЯ", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "тихий праздник после Нового года", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "ГЛАВНАЯ ТЕМА　LEAD STORY", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Рождество в четверг: тихая неделя каникул", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 30, "Каникулы закончатся в воскресенье, 10 января", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 28, "From the Lucerna editors　Reading level: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1838, tag="P1-headline")
f.para("7 января — Рождество. В четверг страна встречает тихий праздник: без курантов в полночь, но с ёлкой, гостями и горячим чаем.", size=24)
f.para("Неделя с 4 по 10 января — вторая половина каникул. Взрослые не работают, дети не учатся: каникулы идут с 31 декабря по 10 января, целых одиннадцать дней. А в понедельник, 11 января, все вернутся на работу и в школу.", size=24)
f.para("В Вологде, новогодней столице, праздник идёт до субботы, 9 января: уличные театры, фестиваль «Холодец» и концерт на закрытии. А в Москве до 10 января работает фестиваль «Путешествие в Рождество» — ярмарки, мастер-классы и катки.", size=24)
f.para("В кино всё ещё четыре семейные сказки, в том числе «Чебурашка 3», а хоккейная лига КХЛ играет почти каждый день. Музеи открыты, катки работают — только проверяйте расписание: в праздники оно особое.", size=24)
f.para("А после каникул — ещё один праздник: Старый Новый год в ночь с 13 на 14 января. Но сначала — тихая неделя, Рождество и последние дни отдыха. Как провести их хорошо — на страницах 2–5.", size=24)
f.bridge("сочельник Christmas Eve, the evening before Christmas · Святки the days from Christmas to Epiphany.")
f.box("НЕДЕЛЯ В ЦИФРАХ　NUMBERS", [
    ("11 — дней каникул: с 31 декабря по 10 января", "serif", False, INK, 20, 1.35),
    ("7 — января, четверг: Рождество", "serif", False, INK, 20, 1.35),
    ("9 — января: закрытие праздника в Вологде", "serif", False, INK, 20, 1.35),
    ("10 — января: последний день каникул", "serif", False, INK, 20, 1.35),
])
f.head("СЕЙЧАС ВЫ　TRY IT NOW", 25)
f.ex("A2", "Sentence completion", "Рождество", "7 January is Christmas",
     "7 января — ___.", size=19.5, gap=6)
f.ex("A2", "Sentence completion", "четверг", "Christmas is on Thursday",
     "Рождество в этом году — в ___.", size=19.5, gap=6)
f.ex("A2", "Sentence completion", "Вологде", "the closing in Vologda",
     "Праздник закроют 9 января в ___.", size=19.5, gap=6)
f.ex("A2", "Sentence completion", "одиннадцать", "eleven days",
     "Каникулы идут ___ дней.", size=19.5, gap=6)
f.ex("B1", "Sentence completion", "10", "10 January",
     "Каникулы закончатся ___ января.", size=19.5, gap=6)
f.ex("B1", "Sentence completion", "четыре", "four films",
     "В кино всё ещё ___ семейных фильма.", size=19.5, gap=6)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "О ЧЁМ ПИШУТ　IN THE NEWS", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "Главные темы недели в российских СМИ", 19, "sans", False, GREY)
topics = [
    "Рождество в четверг, 7 января",
    "Вологда закрывает праздник 9 января",
    "четыре сказки всё ещё в кино",
    "хоккей почти каждый день",
    "11 января — снова на работу",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 26
p.text(gx + 22, gy + 636, "По российским СМИ, январь 2027 г.", 18.5, "sans", False, GREY)

sy = 1296
p.rect(gx, sy, gw, 330, fill="#f0eee5")
p.text(gx + 22, sy + 40, "В ЭТОМ НОМЕРЕ　THIS ISSUE", 24, "sans", True, OLIVE)
som = [
    ("Стр. 2", "Вологда и Москва", "A2"),
    ("Стр. 3", "Кино и Святки", "A2→B1"),
    ("Стр. 4", "Хоккей и катки", "B1"),
    ("Стр. 5", "Каникулы школьников", "B1"),
    ("Стр. 6", "Январь в цифрах", "B2"),
    ("Стр. 7", "Язык: Рождество", "A2→B2"),
    ("Стр. 8", "Тест и все ответы", "все"),
]
yy = sy + 82
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 108, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 37

my = 1636
p.text(gx, my + 24, "СЛОВО НЕДЕЛИ　THE WORD", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "сочельник", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "сочельник — вечер 6 января перед Рождеством. «В сочельник ждут первую звезду!»", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "Not to confuse: Святки come after Christmas.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1856, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "redsquare_snow.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "St Basil’s Cathedral in the snow: Moscow, Vasilyevsky Descent. The winter city waits for Christmas.",
        "Photo: Retired electrician — CC0 (Wikimedia Commons)")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-late")
f2.head("ПОСЛЕДНИЕ ДНИ КАНИКУЛ", 25)
f2.para("В воскресенье, 10 января, каникулы закончатся: фестиваль «Путешествие в Рождество» в Москве работает последний день.", 22.5)
f2.para("А в понедельник, 11 января, взрослые пойдут на работу, а дети — в школу. План недели — на странице 2.", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "КОРОТКО　IN BRIEF", 24, "sans", True, OLIVE)
brefs = [
    ("СРЕДА", "6 января — сочельник, вечер перед Рождеством."),
    ("ЧЕТВЕРГ", "7 января — Рождество, тихий семейный праздник."),
    ("СУББОТА", "9 января — закрытие праздника в Вологде."),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "БЛИЦ-ВИКТОРИНА　QUICK QUIZ", 26, "sans", True, OLIVE)
p.text(NOTE_RIGHT, qy + 36, "Read page 1 and choose the right answer", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Multiple choice", "B", "7 January",
      "Когда Рождество? A. 25 декабря · B. 7 января · C. 14 января", size=21)
qf.ex("A2", "Multiple choice", "A", "on Thursday",
      "В какой день Рождество? A. В четверг · B. В понедельник · C. В воскресенье", size=21)
qf.ex("A2", "Multiple choice", "B", "11 days",
      "Сколько дней длятся каникулы? A. 7 · B. 11 · C. 14", size=21)
qf.ex("A2", "Multiple choice", "A", "9 January",
      "Когда закрытие в Вологде? A. 9 января · B. 4 января · C. 11 января", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-pervaya.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · ЖИЗНЬ (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("ЖИЗНЬ　LIFE", "Lucerna", "УРОВЕНЬ A2　Вторая половина каникул: праздники в двух городах")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Вологда и Москва: последние дни каникул", 32)
f.byline("From the Lucerna editors　Reading level: A2")
f.para("Каникулы идут с четверга, 31 декабря, по воскресенье, 10 января — одиннадцать дней. Неделя с 4 по 10 января — их вторая половина. В понедельник, 11 января, взрослые вернутся на работу, а дети — в школу. А всего в январе только пятнадцать рабочих дней.")
f.para("В Вологде, новогодней столице, праздник идёт до 9 января. На Кремлёвской площади — ярмарка каждый день с 11:00 до 21:00 и шестнадцатиметровая ёлка. С 4 по 6 января там уличные театры «КружеВО историй» с 15:00, а 5 января в 18:00 — дискотека в аэропорту города.")
f.para("6 января в Вологде — фестиваль русской кухни «Холодец» с 11:00. 7 января в 12:00 на Кремлёвской площади — «Рождество на Русском Севере», а 8 января — фестиваль «Время Рождества». В музее «Семёнково» 7 и 8 января колядки: «Приходила Коляда».")
f.para("В субботу, 9 января, Вологда закрывает праздник: в 12:00 — молодёжная ёлка, а в 19:00 — концерт Вани Дмитриенко и торжественное закрытие, вход свободный. Город поменьше Москвы, а праздник такой же большой: больше четырёхсот событий за месяц.")
f.para("А в Москве до 10 января работает фестиваль «Путешествие в Рождество»: около ста площадок, каждый день с 11:00 до 20:00, вход свободный. На Манежной площади — «Город ёлочных игрушек». Как будет ходить транспорт в рождественскую ночь, город ещё не объявил. [TO-FILL: официальное расписание транспорта в ночь с 6 на 7 января — проверить перед печатью.]")
f.para("Катки в эти дни — и спорт, и театр. На ВДНХ в ночь с 6 на 7 января катаются с 00:00 до 03:00, взрослый билет по афише — 1000 рублей без проката. А 7 января там сеансы в 14:30 и 19:00, утреннего сеанса нет. В Парке Горького до 10 января на льду играют спектакли.")
f.para("Дома в эти дни тоже свой ритм: 6 января, в сочельник, ждут первую звезду и едят сочиво, 7 января ходят в гости, а 9 и 10 января потихоньку готовятся к работе и школе. Город не спит — он просто живёт медленнее.")
f.para("Поэтому план на последние дни каникул лучше писать заранее: что закрыто, что открыто и во сколько.")
f.gloss("ярмарка a festive fair or market · сочельник Christmas Eve · прокат hire, when you take a thing for a time.")
f.head("КАК ПРОВЕСТИ НЕДЕЛЮ?", 25)
f.para("Хотите большой праздник — езжайте в Вологду к 9 января. Хотите тихо и дома — сочельник 6 января и гости 7 января. Хотите лёд — ночной каток на ВДНХ.")
f.para("А вы уже катались на коньках в этом году? Напишите два предложения по-русски: где вы катались и что вам понравилось. Лучшие письма — в VOL.12.")
f.gloss("тихо quietly, without noise · медленнее more slowly, not so fast.")
f.end_report()

ix = COLX[3]
last = ["4–6 января — театры в Вологде.",
        "6 января — сочельник дома.",
        "7 января — Рождество.",
        "9 января — закрытие в Вологде.",
        "10 января — последний день каникул."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in last) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "НЕДЕЛЯ: ДАТЫ", 24, "sans", True, OLIVE)
yy3 += 52
for t in last:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "А вы? Вы уже катались на коньках в этом году? Напишите два предложения по-русски и пришлите в редакцию: лучшие мы напечатаем в VOL.12 (страница 7, «Письма читателей»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "А ВЫ?　OVER TO YOU", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P2 col3 ends", ey3 + eh)

siy = ey3 + eh + 24
image(p, "rink_bolotnaya.jpg", ix, siy, CW, 240)
cy2 = caption(p, ix, siy + 240, CW, "The rink pavilion on Bolotnaya Square in Moscow. In the holidays the rink is both sport and theatre.",
              "Photo: Retired electrician — CC0 (Wikimedia Commons)")
print("P2 winter ends", cy2)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "СЛОВА НЕДЕЛИ　WORDS OF THE WEEK", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Four words about Christmas and the holidays", 20, "sans", False, GREY, anchor="end")
words = [
    ("сочельник", "Christmas Eve", "on Christmas Eve they wait for the star"),
    ("Святки", "the days after Christmas", "at Svyatki they sing carols"),
    ("ярмарка", "a festive fair or market", "a fair on the square"),
    ("закрытие", "the last day of the festival", "the closing on 9 January"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, cn, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 234, "Remember: 7 January is both a holiday and a day off, while 9 and 10 January are an ordinary Saturday and Sunday.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　PAGE 2 EXERCISES", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Answers on page 8 — find the exercise by its number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Read the text on page 2 and choose the right answer.")
e.ex("A2", "Multiple choice", "B", "11 days",
     "Сколько дней длятся каникулы? A. 7 · B. 11 · C. 30", size=20, gap=9)
e.ex("A2", "Multiple choice", "A", "11 January",
     "Когда взрослые вернутся на работу? A. 11 января · B. 7 января · C. 10 января", size=20, gap=9)
e.ex("A2", "Multiple choice", "B", "at 19:00",
     "Во сколько концерт на закрытии в Вологде? A. В 12:00 · B. В 19:00 · C. В 21:00", size=20, gap=9)
e.ex("B1", "Multiple choice", "B", "9 January",
     "Когда Вологда закрывает праздник? A. 7 января · B. 9 января · C. 11 января", size=20, gap=9)
e.ex("B1", "Multiple choice", "B", "Vologda",
     "Какой город — новогодняя столица? A. Москва · B. Вологда · C. Ярославль", size=20, gap=9)
e.head("B　СЛОВА НЕДЕЛИ", 25)
e.bridge("Fill in with words from page 2.")
e.ex("A2", "Sentence completion", "сочельник", "сочельник = Christmas Eve, 6 January",
     "В ___ ждут первую звезду.", instr="Fill in", size=20, gap=9)
e.ex("A2", "Sentence completion", "Святки", "Святки = the days after Christmas",
     "На ___ поют колядки.", instr="Fill in", size=20, gap=9)
e.ex("B1", "Sentence completion", "ярмарка", "ярмарка = a festive fair",
     "На площади работает праздничная ___.", instr="Fill in", size=20, gap=9)
e.ex("B1", "Sentence completion", "закрытие", "закрытие = the closing, the last day",
     "9 января в Вологде — ___ праздника.", instr="Fill in", size=20, gap=9)
e.ex("B1", "Sentence completion", "медленнее", "медленно → медленнее (more slowly)",
     "В каникулы город живёт ___. (медленно)", instr="Fill in", size=20, gap=9)
e.head("C　ЧИСЛА И ДАТЫ", 25)
e.bridge("Fill in with numbers and dates from pages 1–2.")
e.ex("A2", "Sentence completion", "11", "11 January",
     "Дети вернутся в школу ___ января.", instr="Fill in", size=20, gap=9)
e.ex("B1", "Sentence completion", "19:00", "at 19:00",
     "Концерт в Вологде 9 января — в ___.", instr="Fill in", size=20, gap=9)
e.ex("A2", "Sentence completion", "15", "15 working days",
     "В январе только ___ рабочих дней.", instr="Fill in", size=20, gap=9)
e.ex("B1", "Sentence completion", "10", "10 January",
     "Фестиваль в Москве работает до ___ января.", instr="Fill in", size=20, gap=9)
e.head("D　НЕДЕЛЯ И ДАТЫ", 25)
e.match_set("A2", "Matching",
            ["6 января", "7 января", "9 января", "10 января"],
            ["последний день каникул",
             "Рождество",
             "сочельник",
             "закрытие в Вологде"],
            ["c", "b", "d", "a"],
            ["6 January c", "7 January b", "9 January d", "10 January a"],
            instr="Match the dates")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-zhizn.svg")
print("P2 saved, exercises so far:", len(REG))
