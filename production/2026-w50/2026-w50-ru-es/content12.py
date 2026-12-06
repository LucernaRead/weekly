# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · ПЕРВАЯ ПОЛОСА (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL. 7　СЕДЬМОЙ ВЫПУСК", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "КАЖДУЮ НЕДЕЛЮ ПО-РУССКИ　TEXTOS EN RUSO　EXPLICACIONES EN ESPAÑOL", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "НЕДЕЛЯ С 7 ПО 13 ДЕКАБРЯ 2026 ГОДА", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "РУССКАЯ ГАЗЕТА　VOL.7　ФУТБОЛ　КИНО　ЗИМА", 36, "serif", True, OLIVE, anchor="middle", spacing=6)
p.text(975, 372, "ЕЖЕНЕДЕЛЬНАЯ  ГАЗЕТА  ДЛЯ  ИЗУЧАЮЩИХ  РУССКИЙ  ЯЗЫК  —  НАСТОЯЩАЯ  РОССИЯ,  ПО-РУССКИ", 16, "sans", False, GREY, anchor="middle")
p.text(975, 614, "TEXTOS EN RUSO　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES", 16, "sans", False, GREY, anchor="middle")
# Kicker kept double-spaced (W47 D2-kicker fix): Noto Sans CJK SC space is
# only 3.58px at 16px and neighbouring glyphs overhang their advance.
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "10 ДЕКАБРЯ — ДЕНЬ ТРЁХ ПРЕМЬЕР!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "«Ёлки 13» в кино, финал Гран-при в Чунцине и «Щелкунчик» на льду.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "ЧЕТВЕРГ, 10 ДЕКАБРЯ", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "три премьеры в один день", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "ГЛАВНАЯ ТЕМА　TEMA PRINCIPAL", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Дерби «Спартак» — «Динамо»: 17-й тур перед зимней паузой", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 30, "«Зенит» лидирует, а в воскресенье — дерби", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 28, "От редакции Lucerna　Уровень чтения: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1838, tag="P1-headline")
f.para("16-й тур играли 28–30 ноября. «Зенит» разгромил ЦСКА 4:1 в Москве: дубль Максима Глушенкова. «Зенит» — первый после 16 туров, 34 очка. «Динамо» — второе, 33 очка: матч с «Крыльями Советов» закончился 0:0. «Спартак» — третий, 30 очков после 15 игр. [TO-FILL: счёт матча «Факел» — «Спартак» (30 ноября, 19:30) — вписать 7 декабря.]", size=24)
f.para("А 4–6 декабря — 17-й тур, последний перед зимней паузой. Центральный матч — дерби «Спартак» — «Динамо» в воскресенье, 6 декабря, в 17:00, на «Лукойл Арене». [TO-FILL: результаты всех 8 матчей 17-го тура и таблица после 17 туров — вписать 7 декабря.]", size=24)
f.para("10 декабря — день трёх премьер: в кино выходят «Ёлки 13», в Чунцине начинается финал Гран-при, а на «Навка Арене» стартует ледовое шоу «Щелкунчик». Александра Трусова (Игнатова) — единственная россиянка в финале Гран-при: она отобралась по двум серебрам этапов в Китае и США, 26 очков.", size=24)
f.para("А в Москве — зима: катки работают, а с 12 декабря открываются 35 площадок «Московских сезонов». 12 декабря — суббота, День Конституции: это рабочий день. Об этом — весь наш номер. Приятного чтения!", size=24)
f.bridge("дерби un partido entre equipos de la misma ciudad · пауза una pausa en el campeonato.")
f.box("НЕДЕЛЯ В ЦИФРАХ　EN CIFRAS", [
    ("4:1 — «Зенит» обыграл ЦСКА в 16-м туре", "serif", False, INK, 20, 1.35),
    ("34 — очка у «Зенита» после 16 туров", "serif", False, INK, 20, 1.35),
    ("26 — очков у Трусовой в Гран-при", "serif", False, INK, 20, 1.35),
    ("10 декабря — три премьеры в один день", "serif", False, INK, 20, 1.35),
])
f.head("СЕЙЧАС ВЫ　AHORA TÚ", 25)
f.ex("A2", "Completar", "зимней", "La jornada 17 es la última",
     "17-й тур — последний перед ___ паузой.", size=19.5, gap=6)
f.ex("A2", "Completar", "4:1", "El Zenit vence al CSKA 4:1",
     "«Зенит» выиграл у ЦСКА ___.", size=19.5, gap=6)
f.ex("A2", "Completar", "34", "34 puntos",
     "У «Зенита» после 16 туров ___ очка.", size=19.5, gap=6)
f.ex("A2", "Completar", "6", "6 de diciembre",
     "Дерби «Спартак» — «Динамо» будет ___ декабря.", size=19.5, gap=6)
f.ex("A2", "Completar", "единственная", "la única rusa",
     "Трусова — ___ россиянка в финале Гран-при.", size=19.5, gap=6)
f.ex("B1", "Completar", "10", "10 de diciembre",
     "«Ёлки 13» выходят ___ декабря.", size=19.5, gap=6)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "О ЧЁМ ПИШУТ　LOS MEDIOS", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "Главные темы недели в российских СМИ", 19, "sans", False, GREY)
topics = [
    "17-й тур: дерби «Спартак» — «Динамо»",
    "Трусова — в финале Гран-при",
    "«Ёлки 13»: премьера 10 декабря",
    "GTA VI: почти три недели после релиза",
    "Катки и ярмарки: зима в Москве",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 26
p.text(gx + 22, gy + 636, "По российским СМИ, ноябрь — декабрь 2026 г.", 18.5, "sans", False, GREY)

sy = 1296
p.rect(gx, sy, gw, 330, fill="#f0eee5")
p.text(gx + 22, sy + 40, "В ЭТОМ НОМЕРЕ　SUMARIO", 24, "sans", True, OLIVE)
som = [
    ("Стр. 2", "Катки и ярмарки", "A2"),
    ("Стр. 3", "«Ёлки 13» и вечера", "A2→B1"),
    ("Стр. 4", "16-й тур и Гран-при", "B1"),
    ("Стр. 5", "GTA VI и ИИ-агенты", "B1"),
    ("Стр. 6", "ИИ-агенты и добрые дела", "B2"),
    ("Стр. 7", "Язык: фразы недели", "A2→B2"),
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
p.text(gx, my + 76, "«дерби»", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "дерби — матч между командами одного города. «В воскресенье, 6 декабря, — дерби!»", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "Del inglés derby — un partido entre equipos de la misma ciudad.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1880, LINE, 1.2)  # fix2: was 1856 — the rule grazed the
# «СЛОВО НЕДЕЛИ» gloss line 2 ascenders (ink top 1855.95); moved below the
# gloss and the row below shifted +12px.
iy = 1886
ix, iw = span_x(0, 2)
image(p, "redsquare_snow.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Храм Василия Блаженного в снегу: Москва, Васильевский спуск. Декабрь — в городе.",
        "Фото: Retired electrician — CC0 (Wikimedia Commons)")
f2 = Flow(p, [(COLX[2], CW)], 1886, 2300, tag="P1-snow")
f2.head("ПОГОДА НА НЕДЕЛЕ?", 25)
f2.para("[TO-FILL: прогноз погоды в Москве на 7–13 декабря — проверить 7 декабря.]", 22.5)
f2.para("Одевайтесь тепло: шапка, шарф и зимняя куртка. А на каток — коньки!", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1886, CW, 430, fill=BOX)
p.text(bx + 22, 1926, "КОРОТКО　EN BREVE", 24, "sans", True, OLIVE)
brefs = [
    ("ПОНЕДЕЛЬНИК", "7 декабря — новый номер Lucerna: итоги 17-го тура."),
    ("ЧЕТВЕРГ", "10 декабря — три премьеры: «Ёлки 13», Гран-при, «Щелкунчик»."),
    ("СУББОТА", "12 декабря — День Конституции: рабочий день; открываются «Московские сезоны»."),
]
byy = 1956
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2324
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "БЛИЦ-ВИКТОРИНА　QUIZ RELÁMPAGO", 26, "sans", True, OLIVE)
p.text(NOTE_RIGHT, qy + 36, "Lee la primera página y elige la respuesta correcta", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Opción múltiple", "C", "6 de diciembre",
      "Когда дерби «Спартак» — «Динамо»? A. 4 декабря · B. 5 декабря · C. 6 декабря", size=21)
qf.ex("A2", "Opción múltiple", "A", "CSKA — Zenit 1:4",
      "Какой счёт матча ЦСКА — «Зенит»? A. 1:4 · B. 4:1 · C. 0:0", size=21)
qf.ex("A2", "Opción múltiple", "B", "Glushenkov marcó dos goles",
      "Кто забил два гола в матче ЦСКА — «Зенит»? A. Миранчук · B. Глушенков · C. Каримов", size=21)
qf.ex("A2", "Opción múltiple", "A", "10 de diciembre",
      "Когда выходят «Ёлки 13»? A. 10 декабря · B. 17 декабря · C. 23 декабря", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-pervaya.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · ЖИЗНЬ (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("ЖИЗНЬ　VIDA", "Lucerna", "УРОВЕНЬ A2　Катки и ярмарки: куда пойти 7–13 декабря")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Катки и ярмарки: куда пойти на этой неделе", 32)
f.byline("От редакции Lucerna　Уровень чтения: A2")
f.para("На этой неделе катки работают каждый день. В парках Москвы открылись первые 17 катков с искусственным льдом: в «Сокольниках», «Царицыне», «Воронцове» и других парках. Самый длинный каток — в Коломенском, 1,7 километра. Всего зимой в парках зальют 35 катков.")
f.para("4 декабря, в пятницу, открывается каток в Парке Горького: это 95-й сезон, больше 18 000 квадратных метров. А 5 декабря — кинокаток в «Москино»: кино под открытым небом. ГУМ-каток на Красной площади работает с 29 ноября до 28 февраля, с 9:00 до 23:30; в будни первые четыре утренних сеанса — бесплатно.")
f.para("С 12 декабря по 11 января открываются 35 праздничных площадок «Московских сезонов»: катки, ёлочные базары, арт-объекты и фотозоны. На площади Революции — ярмарка и ледяная горка, а на Тверской площади — восьмиметровая ёлка. В Петербурге ярмарки на Манежной, Дворцовой и Московской площадях — с 12 декабря.")
f.para("12 декабря — суббота, День Конституции. Это памятная дата, но не выходной день: 12 декабря — обычный рабочий день. А ещё с 11 декабря «Домики добра» открываются в районах города: там принимают подарки для детей.")
f.gloss("сеанс sesión de patinaje · базар mercado festivo · подарок un regalo.")
f.head("КАК ВЫБРАТЬ КАТОК?", 25)
f.para("Хотите большой каток — идите на ВДНХ: больше 20 000 квадратных метров. Хотите каток в центре — ГУМ-каток на Красной площади. А в Парке Горького — каток с аудиоспектаклем. Коньки можно взять напрокат, а тёплую одежду — надеть дома.")
f.para("А вы уже были на катке в этом году? Напишите два предложения по-русски: где вы катались и что вам понравилось.")
f.gloss("напрокат de alquiler · понравилось le gustó.")
f.end_report()

ix = COLX[3]
last = ["4 декабря — Парк Горького.",
        "5 декабря — кинокаток «Москино».",
        "7–13 декабря — катки в парках.",
        "12 декабря — «Московские сезоны» и ярмарки в Петербурге.",
        "До 28 февраля — ГУМ-каток."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in last) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "КАТКИ: ДАТЫ", 24, "sans", True, OLIVE)
yy3 += 52
for t in last:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "А вы? Вы уже катались на коньках в этом году? Напишите два предложения по-русски и пришлите в редакцию: лучшие мы напечатаем в VOL.8 (страница 7, «Письма читателей»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "А ВЫ?　¿Y TÚ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P2 col3 ends", ey3 + eh)

siy = ey3 + eh + 24
image(p, "rink_bolotnaya.jpg", ix, siy, CW, 240)
cy2 = caption(p, ix, siy + 240, CW, "Павильон катка на Болотной площади в Москве. Зимой катки — везде: в парках, на площадях, во дворах.",
              "Фото: Retired electrician — CC0 (Wikimedia Commons)")
print("P2 winter ends", cy2)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "СЛОВА НЕДЕЛИ　LAS PALABRAS DE LA SEMANA", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Cuatro palabras sobre la pista y la feria", 20, "sans", False, GREY, anchor="end")
words = [
    ("каток", "ледяная площадка", "un lugar para patinar"),
    ("ярмарка", "праздничный рынок", "casitas, dulces y recuerdos"),
    ("подарок", "то, что дарят", "un regalo de Año Nuevo"),
    ("сеанс", "время по билету", "una sesión matutina en la pista"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, cn, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 234, "Запомните: на катке нужны коньки, а на ярмарке — тёплая одежда и хорошее настроение.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　EJERCICIOS DE LA PÁGINA 2", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Respuestas en la página 8 — busca por el número de ejercicio", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lee el texto de la página 2 y elige la respuesta correcta.")
e.ex("A2", "Opción múltiple", "B", "Kolómenskoye, 1,7 km",
     "Самый длинный каток — где? A. На ВДНХ · B. В Коломенском · C. ГУМ-каток", size=19, gap=6)
e.ex("A2", "Opción múltiple", "A", "4 de diciembre",
     "Когда открывается каток в Парке Горького? A. 4 декабря · B. 5 декабря · C. 12 декабря", size=19, gap=6)
e.ex("A2", "Opción múltiple", "B", "5 de diciembre",
     "Кинокаток в «Москино» открывается... A. 4 декабря · B. 5 декабря · C. 29 ноября", size=19, gap=6)
e.ex("A2", "Opción múltiple", "B", "35 recintos",
     "Сколько площадок «Московских сезонов»? A. 17 · B. 35 · C. 500", size=19, gap=6)
e.ex("A2", "Opción múltiple", "B", "un día laborable",
     "12 декабря — это... A. выходной день · B. рабочий день · C. праздник и выходной", size=19, gap=6)
e.head("B　СЛОВА НЕДЕЛИ", 25)
e.bridge("Completa con las palabras de la página 2.")
e.ex("A2", "Completar", "каток", "каток = pista de hielo",
     "Зимой мы идём на ___: кататься на коньках.", instr="Completa", size=19, gap=6)
e.ex("A2", "Completar", "коньки", "коньки = patines",
     "На катке нужны ___.", instr="Completa", size=19, gap=6)
e.ex("A2", "Completar", "ярмарка", "ярмарка = feria",
     "На площади Революции открывается ___.", instr="Completa", size=19, gap=6)
e.ex("B1", "Completar", "напрокат", "напрокат = de alquiler",
     "Коньки можно взять ___.", instr="Completa", size=19, gap=6)
e.ex("B1", "Completar", "подарок", "подарок = un regalo",
     "___ — это то, что дарят на Новый год.", instr="Completa", size=19, gap=6)
e.head("C　ЧИСЛА И ДАТЫ", 25)
e.bridge("Completa con los números y las fechas de las páginas 1–2.")
e.ex("A2", "Completar", "1,7", "1,7 kilómetros",
     "Самый длинный каток — ___ километра.", instr="Completa", size=19, gap=6)
e.ex("B1", "Completar", "18 000", "18 000 metros cuadrados",
     "Каток в Парке Горького — больше ___ квадратных метров.", instr="Completa", size=19, gap=6)
e.ex("A2", "Completar", "23:30", "hasta las 23:30",
     "ГУМ-каток работает каждый день до ___.", instr="Completa", size=19, gap=6)
e.ex("B1", "Completar", "11", "11 de diciembre",
     "«Домики добра» в районах открываются ___ декабря.", instr="Completa", size=19, gap=6)
e.head("D　КАТКИ И ДАТЫ", 25)
e.match_set("A2", "Emparejamiento",
            ["4 декабря", "5 декабря", "11 декабря", "12 декабря"],
            ["ярмарки в Петербурге",
             "каток в Парке Горького",
             "«Домики добра» в районах",
             "кинокаток «Москино»"],
            ["b", "d", "c", "a"],
            ["parque Gorki b", "«Москино» d", "«Домики добра» c", "San Petersburgo a"],
            instr="Relaciona las fechas")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-zhizn.svg")
print("P2 saved, exercises so far:", len(REG))
