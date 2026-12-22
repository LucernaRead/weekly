# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · ПЕРВАЯ ПОЛОСА (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL. 10　ДЕСЯТЫЙ ВЫПУСК", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "TEXTO EN RUSO　EXPLICACIONES EN ESPAÑOL", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "НЕДЕЛЯ С 28 ДЕКАБРЯ 2026 ГОДА ПО 3 ЯНВАРЯ 2027 ГОДА", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "РУССКАЯ ГАЗЕТА　VOL.10　ПОЛНОЧЬ　КИНО　КАНИКУЛЫ", 36, "serif", True, OLIVE, anchor="middle", spacing=6)
p.text(975, 372, "ЕЖЕНЕДЕЛЬНАЯ  ГАЗЕТА  ДЛЯ  ИЗУЧАЮЩИХ  РУССКИЙ  ЯЗЫК  —  НАСТОЯЩАЯ  РОССИЯ,  ПО-РУССКИ", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "1 ЯНВАРЯ — ЧЕТЫРЕ СКАЗКИ В КИНО!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "«Чебурашка 3» и ещё три семейных фильма — в один день.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "ПЯТНИЦА, 1 ЯНВАРЯ", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "первый день нового года", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "ГЛАВНАЯ ТЕМА　TEMA PRINCIPAL", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Одиннадцать раз полночь: от Камчатки до Калининграда", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 30, "В четверг, 31 декабря, Новый год придёт одиннадцать раз", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 28, "Redacción de Lucerna　Nivel de lectura: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1838, tag="P1-headline")
f.para("В четверг, 31 декабря, Новый год придёт одиннадцать раз. Сначала полночь наступит на Камчатке. Последним Новый год встретит Калининград.", size=24)
f.para("Страна живёт в одиннадцати часовых поясах, поэтому полночь идёт с востока на запад целых десять часов. Когда на Камчатке уже 1 января и бьют куранты, в Москве ещё 31 декабря, 15:00. А когда полночь приходит в Калининград, в Москве уже час ночи 1 января.", size=24)
f.para("В эту ночь каждый город празднует по-своему. В Вологде, новогодней столице, праздник будет на Кремлёвской площади. Поезд Деда Мороза встретит Новый год в Ярославле. А дома по телевизору с 21:00 — новогодние программы, в полночь — куранты.", size=24)
f.para("А 1 января жизнь не останавливается, а только меняет скорость. В кино — сразу четыре семейных фильма, среди них «Чебурашка 3». Утром люди бегут 2027 метров и пишут обещания на новый год. А ещё с 1 января действуют новые цифры: об этом — страница 6.", size=24)
f.para("Каникулы продлятся одиннадцать дней — с 31 декабря по 10 января. Но сначала ещё три обычных дня: 28, 29 и 30 декабря взрослые работают, а дети учатся. Среда, 30 декабря, — последний рабочий день года.", size=24)
f.bridge("полночь medianoche, 00:00 · часовой пояс un huso horario: una parte del país con una misma hora.")
f.box("НЕДЕЛЯ В ЦИФРАХ　CIFRAS", [
    ("11 — часовых поясов в стране", "serif", False, INK, 20, 1.35),
    ("10 — часов идёт полночь с востока на запад", "serif", False, INK, 20, 1.35),
    ("4 — семейных фильма в кино 1 января", "serif", False, INK, 20, 1.35),
    ("2027 — метров: забег обещаний 1 января", "serif", False, INK, 20, 1.35),
])
f.head("СЕЙЧАС ВЫ　AHORA TÚ", 25)
f.ex("A2", "Completar", "одиннадцать", "la medianoche, once veces",
     "Новый год придёт ___ раз.", size=19.5, gap=6)
f.ex("A2", "Completar", "Камчатке", "primero, en Kamchatka",
     "Сначала полночь наступит на ___.", size=19.5, gap=6)
f.ex("A2", "Completar", "Калининград", "el último, Kaliningrado",
     "Последним Новый год встретит ___.", size=19.5, gap=6)
f.ex("A2", "Completar", "десять", "diez horas",
     "Полночь идёт с востока на запад ___ часов.", size=19.5, gap=6)
f.ex("B1", "Completar", "31", "31 de diciembre",
     "Каникулы начнутся ___ декабря.", size=19.5, gap=6)
f.ex("B1", "Completar", "четыре", "cuatro películas",
     "1 января в кино — ___ семейных фильма.", size=19.5, gap=6)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "О ЧЁМ ПИШУТ　EN LA PRENSA", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "Главные темы недели в российских СМИ", 19, "sans", False, GREY)
topics = [
    "полночь: одиннадцать раз за одну ночь",
    "«Чебурашка 3»: четыре сказки 1 января",
    "забег обещаний: 2027 метров утром",
    "каникулы: город просыпается поздно",
    "новые цифры с 1 января",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 26
p.text(gx + 22, gy + 636, "По российским СМИ, декабрь 2026 г.", 18.5, "sans", False, GREY)

sy = 1296
p.rect(gx, sy, gw, 330, fill="#f0eee5")
p.text(gx + 22, sy + 40, "В ЭТОМ НОМЕРЕ　SUMARIO", 24, "sans", True, OLIVE)
som = [
    ("Стр. 2", "Город спит поздно", "A2"),
    ("Стр. 3", "Четыре сказки", "A2→B1"),
    ("Стр. 4", "Бег и хоккей", "B1"),
    ("Стр. 5", "Письма Деду Морозу", "B1"),
    ("Стр. 6", "Новые цифры года", "B2"),
    ("Стр. 7", "Язык: хочу и обещаю", "A2→B2"),
    ("Стр. 8", "Тест и все ответы", "все"),
]
yy = sy + 82
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 108, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 37

my = 1636
p.text(gx, my + 24, "СЛОВО НЕДЕЛИ　LA PALABRA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "«полночь»", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "полночь — 00:00, середина ночи. «В полночь бьют куранты!»", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "No los confundas: полдень son las 12:00, el mediodía.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1856, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "redsquare_snow.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "La catedral de San Basilio en la nieve: Moscú, la bajada Vasílievski. La ciudad de invierno espera la medianoche.",
        "Foto: Retired electrician — CC0 (Wikimedia Commons)")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-late")
f2.head("ГОРОД ПРОСЫПАЕТСЯ ПОЗДНО", 25)
f2.para("1 января город спит дольше обычного: Третьяковская галерея откроется только в 14:00, а 31 декабря она закрыта.", 22.5)
f2.para("Зато 2 и 3 января музей работает с 10:00 до 22:00. Расписание первых дней года — на странице 2.", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "КОРОТКО　EN BREVE", 24, "sans", True, OLIVE)
brefs = [
    ("ЧЕТВЕРГ", "31 декабря — первый день каникул и новогодняя ночь."),
    ("ПЯТНИЦА", "1 января — четыре фильма и забег обещаний."),
    ("СУББОТА", "2 января — поезд Деда Мороза в Москве."),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "БЛИЦ-ВИКТОРИНА　CUESTIONARIO", 26, "sans", True, OLIVE)
p.text(NOTE_RIGHT, qy + 36, "Lee la página 1 y elige la respuesta correcta", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Opción múltiple", "B", "once",
      "Сколько раз придёт Новый год? A. Один · B. Одиннадцать · C. Двадцать четыре", size=21)
qf.ex("A2", "Opción múltiple", "A", "en Kamchatka",
      "Где полночь наступит сначала? A. На Камчатке · B. В Москве · C. В Калининграде", size=21)
qf.ex("A2", "Opción múltiple", "B", "11 días",
      "Сколько дней продлятся каникулы? A. 7 · B. 11 · C. 14", size=21)
qf.ex("A2", "Opción múltiple", "A", "a las 14:00",
      "Во сколько откроется Третьяковка 1 января? A. В 14:00 · B. В 10:00 · C. В 21:00", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-pervaya.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · ЖИЗНЬ (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("ЖИЗНЬ　VIDA", "Lucerna", "УРОВЕНЬ A2　Первые дни года: город просыпается поздно")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Город просыпается поздно: расписание первых дней года", 32)
f.byline("Redacción de Lucerna　Nivel de lectura: A2")
f.para("Каникулы начнутся в четверг, 31 декабря, и продлятся одиннадцать дней — по воскресенье, 10 января. В понедельник, 11 января, взрослые вернутся на работу, а дети — в школу. Но сначала ещё три обычных дня: понедельник 28, вторник 29 и среда 30 декабря. Последний рабочий день не короче обычного.")
f.para("1 января город просыпается поздно. Третьяковская галерея 31 декабря закрыта, 1 января открывается в 14:00 и работает до 22:00, а со 2 по 10 января — с 10:00 до 22:00 каждый день. Цирк Никулина 1 января даёт два представления — в 14:30 и 18:00, а каток в Останкине открывается в 13:00.")
f.para("Со 2 января жизнь становится обычной праздничной: на ВДНХ с 2 по 7 января — ярмарка-балаган с 12:00 до 16:00, а поезд Деда Мороза 2 и 3 января стоит в Москве, на Киевском вокзале. В субботу, 2 января, его можно увидеть с 10:00 до 21:00, в воскресенье — с 10:00 до 19:00.")
f.para("А в Вологде, новогодней столице, 31 декабря праздник будет на Кремлёвской площади, а в воскресенье, 3 января, — фестиваль реконструкторов «Богатыри Деда Мороза». [TO-FILL: место и время фестиваля 3 января в Вологде — проверить перед печатью.] Город поменьше Москвы, а праздник такой же большой.")
f.para("Как будет ходить транспорт в новогоднюю ночь? В прошлые годы метро в Москве работало всю ночь, но расписание именно этой ночи город ещё не опубликовал. [TO-FILL: официальное расписание транспорта в ночь с 31 декабря на 1 января — проверить на mos.ru перед печатью.] Хороший читатель проверяет дату новости.")
f.para("А 30 декабря в парке Победы открывается «Ледовая Москва: Школа магии»: около тридцати ледяных скульптур и шесть ледяных горок, фестиваль идёт до 10 января. [TO-FILL: окончательные цены билетов на «Ледовую Москву» — проверить перед печатью.] Лёд, свет и сказка — прямо в городе.")
f.para("Дома в эти дни тоже свой ритм: 31 декабря готовят оливье и наряжают ёлку, 1 января долго завтракают и идут в кино, а 2 и 3 января гуляют, катаются на коньках и ходят в гости. Город не спит — он просто живёт медленнее.")
f.para("Поэтому план на первые дни года лучше писать заранее: что закрыто, что открыто и во сколько.")
f.gloss("расписание un horario: cuándo abre y cierra cada cosa · представление una función en el circo o el teatro · ярмарка una feria, un mercado festivo.")
f.head("КАК ПРОВЕСТИ ТРИ ДНЯ?", 25)
f.para("Хотите музей — идите 1 января после 14:00 или 2 января утром. Хотите поезд Деда Мороза — выбирайте субботу, 2 января: в этот день он в Москве дольше.")
f.para("А вы уже катались на коньках в этом году? Напишите два предложения по-русски: где вы катались и что вам понравилось.")
f.gloss("дольше más tiempo, durante más tiempo · медленнее más despacio, no tan rápido.")
f.end_report()

ix = COLX[3]
last = ["28–30 декабря — ещё на работу.",
        "31 декабря — каникулы и полночь.",
        "1 января — кино и забег обещаний.",
        "2 января — поезд Деда Мороза в Москве.",
        "3 января — хоккей снова играет."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in last) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "НЕДЕЛЯ: ДАТЫ", 24, "sans", True, OLIVE)
yy3 += 52
for t in last:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "А вы? Вы уже катались на коньках в этом году? Напишите два предложения по-русски и пришлите в редакцию: лучшие мы напечатаем в VOL.11 (страница 7, «Письма читателей»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "А ВЫ?　¿Y TÚ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P2 col3 ends", ey3 + eh)

siy = ey3 + eh + 24
image(p, "rink_bolotnaya.jpg", ix, siy, CW, 240)
cy2 = caption(p, ix, siy + 240, CW, "El pabellón de la pista de hielo en la plaza Bolótnaya de Moscú. El 1 de enero las pistas abren más tarde de lo habitual.",
              "Foto: Retired electrician — CC0 (Wikimedia Commons)")
print("P2 winter ends", cy2)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "СЛОВА НЕДЕЛИ　PALABRAS DE LA SEMANA", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, dy + 28, "Cuatro palabras sobre la medianoche y las vacaciones", 20, "sans", False, GREY, anchor="end")
words = [
    ("полночь", "medianoche, 00:00", "suenan las campanadas a medianoche"),
    ("выходной", "un día libre, sin trabajo", "el 31 de diciembre es día libre"),
    ("обещание", "una promesa que uno se hace", "una promesa para el año nuevo"),
    ("расписание", "cuándo abre cada cosa", "el horario del museo el 1 de enero"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, cn, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 234, "Recuerda: el 31 de diciembre es día libre, pero no fiesta en el calendario: es un día de descanso trasladado, y el 1 de enero sí es fiesta de verdad.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　EJERCICIOS P. 2", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Respuestas en la página 8: busca el número del ejercicio", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lee el texto de la página 2 y elige la respuesta correcta.")
e.ex("A2", "Opción múltiple", "B", "11 días",
     "Сколько дней продлятся каникулы? A. 7 · B. 11 · C. 30", size=20, gap=9)
e.ex("A2", "Opción múltiple", "A", "30 de diciembre",
     "Какой день — последний рабочий? A. 30 декабря · B. 31 декабря · C. 1 января", size=20, gap=9)
e.ex("A2", "Opción múltiple", "B", "a las 14:00",
     "Во сколько откроется Третьяковка 1 января? A. В 10:00 · B. В 14:00 · C. В 22:00", size=20, gap=9)
e.ex("B1", "Opción múltiple", "B", "2 de enero",
     "Когда поезд Деда Мороза дольше в Москве? A. 3 января · B. 2 января · C. 31 декабря", size=20, gap=9)
e.ex("B1", "Opción múltiple", "B", "Vólogda",
     "Какой город — новогодняя столица? A. Москва · B. Вологда · C. Ярославль", size=20, gap=9)
e.head("B　СЛОВА НЕДЕЛИ", 25)
e.bridge("Completa con palabras de la página 2.")
e.ex("A2", "Completar", "полночь", "полночь = medianoche, 00:00",
     "В ___ бьют куранты.", instr="Completar", size=20, gap=9)
e.ex("A2", "Completar", "выходной", "выходной = un día libre, sin trabajo",
     "31 декабря — ___.", instr="Completar", size=20, gap=9)
e.ex("B1", "Completar", "обещание", "обещание = una promesa a uno mismo",
     "Утром 1 января люди пишут ___ на новый год.", instr="Completar", size=20, gap=9)
e.ex("B1", "Completar", "расписание", "расписание = cuándo abre cada cosa",
     "Проверьте ___ музея перед праздником.", instr="Completar", size=20, gap=9)
e.ex("B1", "Completar", "медленнее", "медленно → медленнее (más despacio)",
     "1 января город живёт ___. (медленно)", instr="Completar", size=20, gap=9)
e.head("C　ЧИСЛА И ДАТЫ", 25)
e.bridge("Completa con números y fechas de las páginas 1–2.")
e.ex("A2", "Completar", "11", "11 de enero",
     "Дети вернутся в школу ___ января.", instr="Completar", size=20, gap=9)
e.ex("B1", "Completar", "14:00", "a las 14:00",
     "Третьяковка 1 января откроется в ___.", instr="Completar", size=20, gap=9)
e.ex("A2", "Completar", "2027", "2027 metros",
     "Забег обещаний — ___ метров.", instr="Completar", size=20, gap=9)
e.ex("B1", "Completar", "30", "30 de diciembre",
     "«Ледовая Москва» открывается ___ декабря.", instr="Completar", size=20, gap=9)
e.head("D　НЕДЕЛЯ И ДАТЫ", 25)
e.match_set("A2", "Emparejamiento",
            ["28 декабря", "31 декабря", "1 января", "2 января"],
            ["поезд Деда Мороза в Москве",
             "кино и забег обещаний",
             "ещё обычный рабочий день",
             "каникулы и новогодняя ночь"],
            ["c", "d", "b", "a"],
            ["28 de diciembre c", "31 de diciembre d", "1 de enero b", "2 de enero a"],
            instr="Une las fechas")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-zhizn.svg")
print("P2 saved, exercises so far:", len(REG))
