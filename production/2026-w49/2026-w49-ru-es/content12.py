# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · ПЕРВАЯ ПОЛОСА (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL. 6　ШЕСТОЙ ВЫПУСК", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "КАЖДУЮ НЕДЕЛЮ ПО-РУССКИ　TEXTO EN RUSO　EXPLICACIONES EN ESPAÑOL", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "НЕДЕЛЯ С 30 НОЯБРЯ ПО 6 ДЕКАБРЯ 2026 ГОДА", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "РУССКАЯ ГАЗЕТА　VOL.6　ЗИМА　ФУТБОЛ　КИНО", 36, "serif", True, OLIVE, anchor="middle", spacing=6)
p.text(975, 372, "ЕЖЕНЕДЕЛЬНАЯ  ГАЗЕТА  ДЛЯ  ИЗУЧАЮЩИХ  РУССКИЙ  ЯЗЫК  —  НАСТОЯЩАЯ  РОССИЯ,  ПО-РУССКИ", 16, "sans", False, GREY, anchor="middle")
# Kicker kept double-spaced (W47 D2-kicker fix): Noto Sans CJK SC space is
# only 3.58px at 16px and neighbouring glyphs overhang their advance.
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "ЗИМА В МОСКВЕ!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "1 декабря — старт: больше 500 площадок. А в футболе — итоги 15-го тура.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "El invierno de Moscú", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Inauguración el 1 de diciembre　véase la página 2", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "ГЛАВНАЯ ТЕМА　TEMA PRINCIPAL", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Зима пришла: 1 декабря — «Зима в Москве»", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 30, "Первый мороз — минус 5, а катки уже открыты", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 28, "От редакции Lucerna　Уровень чтения: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("1 декабря в Москве начинается зима: стартует третий сезон городского проекта «Зима в Москве» — больше 500 площадок: катки, лыжни, горки, павильоны и ярмарки. Тема сезона — «Тепло большого города».", size=24)
f.para("А 17 ноября сборная России выиграла у Венесуэлы 2:0 — в Краснодаре, на «Ozon Арене». Миранчук забил два гола — на 59-й и 75-й минутах. Первый тайм — 0:0, зрителей было 31 701. Это была первая встреча сборных в истории и последний матч сборной в 2026 году: 7 побед в 10 матчах.", size=24)
f.para("В чемпионате — итоги 15-го тура: «Рубин» обыграл «Зенит» 3:1, ЦСКА проиграл «Ахмату» 1:2, а «Динамо» — первое после 15 туров, 32 очка. Об этом — на странице 4.", size=24)
f.para("А 28–30 ноября — 16-й тур. Центральный матч — ЦСКА — «Зенит» в субботу, 28 ноября. А 4–6 декабря — 17-й тур и дерби «Спартак» — «Динамо».", size=24)
f.para("И ещё: 1 декабря — первый день зимы и Всероссийский день хоккея, а 5 декабря — День добровольца. Об этом — весь наш номер. Приятного чтения!", size=24)
f.bridge("первый мороз primera helada · ретро-форма camiseta retro · в истории por primera vez en la historia.")
f.box("НЕДЕЛЯ В ЦИФРАХ　EN CIFRAS", [
    ("2:0 — счёт матча Россия — Венесуэла: оба гола — Миранчук", "serif", False, INK, 20, 1.35),
    ("59-я и 75-я — минуты, на которых забил капитан", "serif", False, INK, 20, 1.35),
    ("7 — побед сборной в 10 матчах 2026 года", "serif", False, INK, 20, 1.35),
    ("500 — площадок проекта «Зима в Москве»", "serif", False, INK, 20, 1.35),
])
f.head("СЕЙЧАС ВЫ　AHORA TÚ", 25)
f.ex("A2", "Completar", "1", "El programa de invierno arranca el 1 de diciembre",
     "«Зима в Москве» стартует ___ декабря.", size=19.5, gap=6)
f.ex("A2", "Completar", "2:0", "Rusia 2:0 Venezuela",
     "Россия выиграла у Венесуэлы ___.", size=19.5, gap=6)
f.ex("A2", "Completar", "500", "Más de 500 recintos",
     "В проекте «Зима в Москве» больше ___ площадок.", size=19.5, gap=6)
f.ex("A2", "Completar", "28", "El CSKA contra el Zenit el 28 de noviembre",
     "Центральный матч 16-го тура — ЦСКА — «Зенит» ___ ноября.", size=19.5, gap=6)
f.ex("A2", "Completar", "6", "El derbi del 6 de diciembre",
     "Дерби «Спартак» — «Динамо» будет ___ декабря.", size=19.5, gap=6)
f.ex("B1", "Completar", "7", "La selección ganó 7 de 10 en 2026",
     "Сборная выиграла ___ матчей из 10 в 2026 году.", size=19.5, gap=6)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "О ЧЁМ ПИШУТ", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "СМИ　LOS MEDIOS", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Главные темы недели в российских СМИ", 19, "sans", False, GREY)
topics = [
    "«Зима в Москве»: 1 декабря",
    "Сборная: 2:0 с Венесуэлой",
    "15-й тур: «Рубин» — «Зенит» 3:1",
    "GTA VI: вышла 19 ноября",
    "Катки: ВДНХ, ГУМ и Парк Горького",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 26
p.text(gx + 22, gy + 636, "По российским СМИ, ноябрь 2026 г.", 18.5, "sans", False, GREY)
p.text(gx + 22, gy + 664, "Según los medios rusos, noviembre de 2026", 19, "sans", False, GREY)

sy = 1296
p.rect(gx, sy, gw, 330, fill="#f0eee5")
p.text(gx + 22, sy + 40, "В ЭТОМ НОМЕРЕ　SUMARIO", 24, "sans", True, OLIVE)
som = [
    ("Стр. 2", "Катки Москвы", "A2"),
    ("Стр. 3", "GTA VI и кино", "A2→B1"),
    ("Стр. 4", "15-й тур: итоги + 16-й тур", "B1"),
    ("Стр. 5", "GTA VI и «Алиса»", "B1"),
    ("Стр. 6", "Хоккей и волонтёры", "B2"),
    ("Стр. 7", "Фразы недели", "A2→B2"),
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
p.text(gx, my + 76, "«каток»", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "каток — ледяная площадка, где катаются на коньках. «Пойдём на каток!»", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "каток = pista de hielo.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1856, LINE, 1.2)  # W47 fix: was 1844 — the rule struck
# through the descenders/CJK bottoms of the «СЛОВО НЕДЕЛИ» gloss line.
iy = 1874
ix, iw = span_x(0, 2)
image(p, "redsquare_snow.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Храм Василия Блаженного в снегу: Москва, Васильевский спуск. Зима — в городе.",
        "Фото: Retired electrician — CC0 (Wikimedia Commons)")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-snow")
f2.head("ПЕРВЫЙ МОРОЗ?", 25)
f2.para("Синоптики обещают: 30 ноября в Москве днём −5 градусов, ночью −8. 1–3 декабря — около −5 днём и −7…−9 ночью. Снег был 24–26 ноября.", 22.5)
f2.para("Одевайтесь тепло: шапка, шарф и зимняя куртка. А на каток — коньки!", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "КОРОТКО　EN BREVE", 24, "sans", True, OLIVE)
brefs = [
    ("ПОНЕДЕЛЬНИК", "30 ноября — 16-й тур: «Факел» — «Спартак» в 19:30."),
    ("ВТОРНИК", "1 декабря — старт «Зимы в Москве» и День хоккея."),
    ("СУББОТА", "5 декабря — День добровольца. Помогите другим!"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "БЛИЦ-ВИКТОРИНА　QUIZ RELÁMPAGO", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lee la primera página y elige la respuesta correcta　Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Opción múltiple", "A", "El programa de invierno arranca el 1 de diciembre",
      "Когда стартует «Зима в Москве»? A. 1 декабря · B. 24 ноября · C. 17 ноября", size=21)
qf.ex("A2", "Opción múltiple", "B", "Miranchuk marcó un doblete",
      "Кто забил оба гола в матче с Венесуэлой? A. Комличенко · B. Миранчук · C. Каримов", size=21)
qf.ex("A2", "Opción múltiple", "A", "Rusia 2:0 Venezuela",
      "Какой счёт матча Россия — Венесуэла? A. 2:0 · B. 3:2 · C. 0:0", size=21)
qf.ex("A2", "Opción múltiple", "C", "El derbi del 6 de diciembre",
      "Когда дерби «Спартак» — «Динамо»? A. 4 декабря · B. 5 декабря · C. 6 декабря", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-pervaya.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · ЖИЗНЬ (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("ЖИЗНЬ　VIDA", "Lucerna", "УРОВЕНЬ A2　Катки Москвы: куда пойти　Las pistas de hielo de Moscú: adónde ir")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Катки Москвы: куда пойти на коньках", 32)
f.byline("От редакции Lucerna　Уровень чтения: A2")
f.para("На этой неделе катки открываются один за другим. 24 ноября открылся самый большой каток Москвы — на ВДНХ: больше 20 000 квадратных метров, дорожки вокруг фонтанов. А 20 ноября открылись катки на Северном речном вокзале и в Сколкове.")
f.para("27 ноября открываются катки в Коломенском, «Воронцово», «Саду Эрмитаж» и «Сокольниках». 29 ноября — ГУМ-каток на Красной площади: он работает до 28 февраля, с 9:00 до 23:30.")
f.para("4 декабря, в пятницу, открывается каток в Парке Горького: больше 18 000 квадратных метров, дорожки — 2,3 километра. Вход — с 18:00, программа — с 19:00 до 22:00. А 5 декабря — кинокаток в «Москино»: кино под открытым небом.")
f.para("1 декабря на Красной площади открывается ГУМ-ярмарка: домики, угощения и сувениры народных промыслов. Вход бесплатный, а работает ярмарка до 28 февраля.")
f.gloss("каток pista de hielo · коньки patines · ярмарка feria.")
f.head("КАК ВЫБРАТЬ КАТОК?", 25)
f.para("Хотите большой каток — идите на ВДНХ. Хотите каток в центре — ГУМ-каток на Красной площади. А в Парке Горького — каток с аудиоспектаклем. Коньки можно взять напрокат, а тёплую одежду — надеть дома.")
f.para("А вы уже были на катке в этом году? Напишите два предложения по-русски: где вы катались и что вам понравилось.")
f.gloss("напрокат de alquiler · понравилось le gustó.")
f.end_report()

ix = COLX[3]
last = ["20 ноября — Речной вокзал, Сколково.",
        "24 ноября — ВДНХ, самый большой.",
        "27 ноября — Коломенское и другие.",
        "29 ноября — ГУМ-каток.",
        "4 декабря — Парк Горького.",
        "5 декабря — кинокаток «Москино»."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in last) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "КАТКИ: ДАТЫ", 24, "sans", True, OLIVE)
yy3 += 52
for t in last:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "А вы? Вы уже катались на коньках в этом году? Напишите два предложения по-русски и пришлите в редакцию: лучшие мы напечатаем в VOL.7 (страница 7, «Письма читателей»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("¿Y tú? Dos frases en ruso: una pista que visitaste y cómo te fue.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "А ВЫ?　¿Y TÚ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "¿Y tú? Dos frases en ruso: una pista que visitaste y cómo te fue.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

siy = ey3 + eh + 24
image(p, "rink_bolotnaya.jpg", ix, siy, CW, 240)
cy2 = caption(p, ix, siy + 240, CW, "Павильон катка на Болотной площади в Москве, декабрь. Катки открываются один за другим.",
              "Фото: Retired electrician — CC0 (Wikimedia Commons)")
print("P2 winter ends", cy2)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "СЛОВА НЕДЕЛИ　LAS PALABRAS DE LA SEMANA", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Четыре слова о катке и зиме　Cuatro palabras sobre la pista y el invierno", 20, "sans", False, GREY, anchor="end")
words = [
    ("каток", "ледяная площадка", "pista de hielo"),
    ("коньки", "ботинки с лезвием", "patines"),
    ("ярмарка", "праздничный рынок", "feria"),
    ("снег", "белые хлопья зимой", "nieve"),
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
p.text(RIGHT, ey + 28, "Respuestas en la página 8　Los niveles pueden mezclarse; busca por número de ejercicio", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lee la página 2 y elige la respuesta correcta.")
e.ex("A2", "Opción múltiple", "B", "La pista más grande está en VDNKh",
     "Самый большой каток Москвы — это... A. ГУМ-каток · B. каток на ВДНХ · C. каток в Сколкове", size=19, gap=6)
e.ex("A2", "Opción múltiple", "C", "La pista GUM abre el 29 de noviembre",
     "ГУМ-каток открывается... A. 24 ноября · B. 27 ноября · C. 29 ноября", size=19, gap=6)
e.ex("A2", "Opción múltiple", "A", "La pista del parque Gorki abre el 4 de diciembre",
     "Каток в Парке Горького открывается... A. 4 декабря · B. 5 декабря · C. 1 декабря", size=19, gap=6)
e.ex("A2", "Opción múltiple", "A", "La feria GUM dura hasta el 28 de febrero",
     "ГУМ-ярмарка работает... A. до 28 февраля · B. до 31 декабря · C. до 1 декабря", size=19, gap=6)
e.ex("A2", "Opción múltiple", "B", "La pista de cine Moskino abre el 5 de diciembre",
     "Кинокаток в «Москино» открывается... A. 4 декабря · B. 5 декабря · C. 29 ноября", size=19, gap=6)
e.head("B　СЛОВА НЕДЕЛИ", 25)
e.bridge("Completa con las palabras de la página 2.")
e.ex("A2", "Completar", "каток", "каток = pista de hielo",
     "Зимой мы идём на ___: кататься на коньках.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "коньки", "коньки = patines",
     "На катке нужны ___.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "ярмарка", "ярмарка = feria",
     "На Красной площади открывается ГУМ-___.", instr="Completar", size=19, gap=6)
e.ex("B1", "Completar", "напрокат", "напрокат = de alquiler",
     "Коньки можно взять ___.", instr="Completar", size=19, gap=6)
e.ex("B1", "Completar", "площадка", "площадка = recinto",
     "Каток — это ледяная ___.", instr="Completar", size=19, gap=6)
e.head("C　ЧИСЛА И ДАТЫ", 25)
e.bridge("Números y fechas de las páginas 1–2.")
e.ex("A2", "Completar", "20 000", "La pista de VDNKh tiene más de 20.000 m²",
     "Каток на ВДНХ — больше ___ квадратных метров.", instr="Completar", size=19, gap=6)
e.ex("B1", "Completar", "2,3", "La pista de hielo del parque Gorki mide 2,3 km",
     "Дорожки катка в Парке Горького — ___ километра.", instr="Completar", size=19, gap=6)
e.ex("A2", "Completar", "23:30", "La pista GUM abre hasta las 23:30",
     "ГУМ-каток работает каждый день до ___.", instr="Completar", size=19, gap=6)
e.ex("B1", "Completar", "18:00", "Entrada desde las 18:00",
     "В Парк Горького вход с ___.", instr="Completar", size=19, gap=6)
e.head("D　КАТКИ И ДАТЫ", 25)
e.match_set("A2", "Emparejamiento",
            ["24 ноября", "29 ноября", "4 декабря", "5 декабря"],
            ["ГУМ-каток",
             "кинокаток «Москино»",
             "каток на ВДНХ",
             "каток в Парке Горького"],
            ["c", "a", "d", "b"],
            ["VDNKh c", "pista GUM a", "parque Gorki d", "pista de cine Moskino b"],
            instr="Relaciona fechas y pistas")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-zhizn.svg")
print("P2 saved, exercises so far:", len(REG))
