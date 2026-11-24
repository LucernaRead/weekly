# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · КУЛЬТУРА (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("КУЛЬТУРА　CULTURA", "Lucerna", "УРОВЕНЬ A2 → B1　GTA VI и кино декабря　GTA VI y el cine de diciembre")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("GTA VI вышла: 13 лет ожидания", 32)
f.byline("От редакции Lucerna　Уровень чтения: A2 → B1")
f.para("19 ноября вышла GTA VI — самая ожидаемая игра года. GTA VI вышла 19 ноября — после 13 лет ожидания: игру ждали с 2013 года, а выход переносили два раза.")
f.para("Игра вышла только на PS5 и Xbox Series X|S, а версии для компьютера пока нет. За первые сутки игра собрала больше 2,3 миллиарда долларов — так пишут «Ведомости».")
f.para("В России игра официально не продаётся: Sony, Microsoft и Take-Two остановили продажи ещё в 2022 году. Российской картой оплатить игру нельзя — поэтому россияне ищут PS5 и смотрят стримы.")
f.para("А в декабре — кино: 2 декабря — «Человек с мешком», 3 декабря выходят мультфильм «Ведьмин лес», триллер «Вершина» и «Сказочные выходные». 10 декабря — «Ёлки 13», а 17 декабря — «Зима в Простоквашино» и «Три богатыря и Гуси-лебеди». 23 декабря — «Иван Царевич и Серый Волк 7».")
f.gloss("ожидание espera · переносили aplazaron · стрим directo.")
f.head("А ЧТО СМОТРЯТ РОССИЯНЕ?", 25)
f.para("По запросам «Яндекса», россияне смотрят сериалы «Мосгаз» — Москва 1984 года, «Тяжёлый люкс» — отец и сын Янковские, и «Полярный» — Витя Мясник уезжает на юг.")
f.para("А вы играете в GTA VI? Или ждёте версию для компьютера? Напишите нам — что вы смотрите и во что играете?")
f.gloss("сериал serie · уезжает se marcha.")
f.end_report()

ix = COLX[3]
facts = ["GTA VI вышла 19 ноября.",
         "Только PS5 и Xbox, ПК нет.",
         "За сутки — больше $2,3 млрд.",
         "10 декабря — «Ёлки 13».",
         "17 декабря — «Простоквашино».",
         "23 декабря — «Иван Царевич 7»."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "ГЛАВНОЕ — КОРОТКО", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ideas = ["В кино 3 декабря: «Ведьмин лес».",
         "Дома: сериал «Мосгаз».",
         "В декабре: «Ёлки 13» в кино."]
sy3b = sy3 + sh + 24
shb = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in ideas) + 32
p.rect(ix, sy3b, CW, shb, fill="#f0eee5")
yy3 = sy3b + 16
p.text(ix + 22, yy3 + 26, "КАК ПРОВЕСТИ ВЕЧЕР", 24, "sans", True, OLIVE)
yy3 += 52
for t in ideas:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 ends", sy3b + shb)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　EJERCICIOS DE LA PÁGINA 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　Los niveles pueden mezclarse; busca por número de ejercicio", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lee la página 3 y elige la respuesta correcta.")
e.ex("A2", "Opción múltiple", "A", "GTA VI salió el 19 de noviembre",
     "Когда вышла GTA VI? A. 19 ноября · B. 17 декабря · C. 3 декабря", size=20, gap=8)
e.ex("A2", "Opción múltiple", "B", "Solo en PS5 y Xbox",
     "На каких платформах вышла GTA VI? A. Только на ПК · B. PS5 и Xbox · C. Только на PS5", size=20, gap=8)
e.ex("A2", "Opción múltiple", "B", "«Yolki 13» se estrena el 10 de diciembre",
     "Когда выходят «Ёлки 13»? A. 3 декабря · B. 10 декабря · C. 23 декабря", size=20, gap=8)
e.ex("B1", "Opción múltiple", "B", "Ventas suspendidas desde 2022",
     "Почему GTA VI официально не продаётся в России? A. Игра не готова · B. Продажи остановили в 2022 году · C. Нет PS5", size=20, gap=8)
e.ex("B1", "Opción múltiple", "C", "Más de 2.300 millones de dólares el primer día",
     "Сколько собрала GTA VI за первые сутки? A. $2,3 млн · B. $2,3 тыс. · C. Больше $2,3 млрд", size=20, gap=8)
e.head("B　ГЛАГОЛЫ И ФОРМЫ", 25)
e.bridge("Completa la forma verbal o el caso correcto.")
e.ex("B1", "Completar", "вышла", "выйти → вышла",
     "GTA VI ___ 19 ноября. (выйти)", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar", "переносили", "переносить → переносили",
     "Выход игры ___ два раза. (переносить)", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar", "смотрят", "смотреть → смотрят",
     "Россияне ___ стримы и ищут PS5. (смотреть)", instr="Completar", size=20, gap=8)
e.ex("A2", "Completar", "ждали", "ждать → ждали",
     "Игру ___ 13 лет. (ждать)", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar", "декабря", "10 + genitivo: декабря",
     "«Ёлки 13» выходят 10 ___. (декабрь)", instr="Completar", size=20, gap=8)
e.head("C　ИГРЫ И КИНО", 25)
e.match_set("B1", "Emparejamiento",
            ["GTA VI", "«Ведьмин лес»", "«Ёлки 13»", "«Мосгаз»"],
            ["сериал про Москву 1984 года",
             "игра, вышедшая 19 ноября",
             "мультфильм, выходит 3 декабря",
             "новогодняя комедия, выходит 10 декабря"],
            ["b", "c", "d", "a"],
            ["GTA VI b", "El bosque de la bruja c", "Yolki 13 d", "Mosgaz a"],
            instr="Empareja")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Forma frases correctas con las palabras.")
e.ex("A2", "Frases", "GTA VI вышла 19 ноября.", "Sujeto + verbo + tiempo",
     "GTA VI / вышла / 19 ноября → ___", instr="Frases", size=20, gap=8)
e.ex("A2", "Frases", "Игру ждали 13 лет.", "Objeto + verbo + tiempo",
     "игру / ждали / 13 лет → ___", instr="Frases", size=20, gap=8)
e.ex("B1", "Frases", "10 декабря «Ёлки 13» выходят в прокат.", "El tiempo primero, el verbo en segundo lugar",
     "10 декабря / «Ёлки 13» / выходят в прокат → ___", instr="Frases", size=20, gap=8)
e.ex("B1", "Frases", "Россияне смотрят сериал «Мосгаз».", "Sujeto + verbo + objeto",
     "россияне / смотрят / сериал «Мосгаз» → ___", instr="Frases", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-kultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · СПОРТ (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("СПОРТ　DEPORTE", "Lucerna", "УРОВЕНЬ B1　15-й тур: итоги + 16-й тур　Jornada 15: resultados + jornada 16")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 960, tag="P4-main")
f.title("15-й тур: «Рубин» обыграл «Зенит» 3:1", 32)
f.byline("От спортивной редакции Lucerna　Уровень чтения: B1")
f.para("15-й тур играли 20–22 ноября — все восемь матчей. «Рубин» обыграл «Зенит» 3:1 в Казани: это уже четвёртое поражение «Зенита» в сезоне. А ЦСКА проиграл дома «Ахмату» 1:2 — второй раз подряд.")
f.para("Динамо выиграло первый круг — 32 очка после 15 туров. «Динамо» (Москва) — первое: 10 побед, 2 ничьи, 3 поражения, мячи 24–14. «Зенит» — второй, 31 очко, «Спартак» — третий, 30 очков.")
f.para("А сборная? 17 ноября Россия выиграла у Венесуэлы 2:0 в Краснодаре. Оба гола забил капитан Алексей Миранчук — на 59-й и 75-й минутах. Команда играла в ретро-форме: матч посвящён 100-летию Никиты Симоняна и 70-летию олимпийского золота СССР 1956 года.")
f.para("16-й тур играют 28–30 ноября. Результаты тура на момент сдачи номера, 23 ноября, ещё неизвестны — об итогах читайте в VOL.7. А 17-й тур — 4–6 декабря, последний тур перед зимней паузой.")
f.gloss("первый круг primera vuelta · поражение derrota · пауза pausa.")
f.end_report()

bx = COLX[3]
image(p, "football1912.jpg", bx, 200, CW, 250)
cy4 = caption(p, bx, 450, CW, "Сборная России по футболу на Олимпиаде 1912 года. Футболу в России — больше ста лет.",
              "Фото: автор неизвестен, 1912 — общественное достояние (Wikimedia Commons)")
tab = ["1. «Динамо» — 32 очка.",
       "2. «Зенит» — 31 очко.",
       "3. «Спартак» — 30 очков.",
       "4. «Краснодар» — 27 очков."]
sy4 = cy4 + 22
sh4 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in tab) + 32
p.rect(bx, sy4, CW, sh4, fill=BOX)
yy4 = sy4 + 16
p.text(bx + 22, yy4 + 26, "ТАБЛИЦА ПОСЛЕ 15 ТУРОВ", 24, "sans", True, OLIVE)
yy4 += 52
for t in tab:
    yy4 = p.para(bx + 22, yy4 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy4 + sh4)

ty = 1000
p.text(MX, ty, "15-Й ТУР: РЕЗУЛЬТАТЫ　Resultados de la jornada 15", 26, "sans", True, OLIVE)
fix15 = [
    ("Пт 20.11.", "«Ростов» — «Крылья Советов» 3:0"),
    ("Сб 21.11.", "«Оренбург» — «Балтика» 0:2"),
    ("Сб 21.11.", "«Акрон» — «Факел» 0:2"),
    ("Сб 21.11.", "«Рубин» — «Зенит» 3:1"),
    ("Сб 21.11.", "ЦСКА — «Ахмат» 1:2"),
    ("Вс 22.11.", "«Динамо» — «Краснодар» 1:1"),
    ("Вс 22.11.", "«Динамо» Мх — «Спартак» 1:1"),
    ("Вс 22.11.", "«Родина» — «Локомотив» 0:1"),
]
half = (RIGHT - MX - 28) // 2
yy = ty + 16
for col in range(2):
    cx = MX + col * (half + 28)
    y0 = yy
    for i, (d, m) in enumerate(fix15[col * 4:(col + 1) * 4]):
        p.rect(cx, y0, half, 37, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
        p.text(cx + 14, y0 + 27, d, 19.5, "sans", True, OLIVE)
        p.text(cx + 250, y0 + 27, m, 20, "serif", False, INK)
        y0 += 37
    yy = max(yy, y0)
ty2 = yy + 24
p.text(MX, ty2, "16-Й ТУР: 28–30 НОЯБРЯ　Jornada 16: 28–30 de noviembre", 26, "sans", True, OLIVE)
fix16 = [
    ("Сб 28.11. 14:00", "«Рубин» — «Акрон»"),
    ("Сб 28.11. 16:30", "ЦСКА — «Зенит»"),
    ("Сб 28.11. 19:00", "«Балтика» — «Ахмат»"),
    ("Вс 29.11. 13:00", "«Оренбург» — «Родина»"),
    ("Вс 29.11. 15:15", "«Ростов» — «Краснодар»"),
    ("Вс 29.11. 17:30", "«Крылья Советов» — «Динамо»"),
    ("Вс 29.11. 19:45", "«Локомотив» — «Динамо» Мх"),
    ("Пн 30.11. 19:30", "«Факел» — «Спартак»"),
]
yy = ty2 + 16
for col in range(2):
    cx = MX + col * (half + 28)
    y0 = yy
    for i, (d, m) in enumerate(fix16[col * 4:(col + 1) * 4]):
        p.rect(cx, y0, half, 37, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
        p.text(cx + 14, y0 + 27, d, 19.5, "sans", True, OLIVE)
        p.text(cx + 250, y0 + 27, m, 20, "serif", False, INK)
        y0 += 37
    yy = max(yy, y0)
ty3 = yy + 24
p.text(MX, ty3, "17-Й ТУР: 4–6 ДЕКАБРЯ　Jornada 17: 4–6 de diciembre", 26, "sans", True, OLIVE)
dy17 = p.para(MX, ty3 + 34, "4 декабря, пятница, 19:30: «Динамо» Мх — «Крылья Советов». 5 декабря: «Акрон» — «Оренбург», «Родина» — ЦСКА, «Зенит» — «Балтика», «Ахмат» — «Локомотив». 6 декабря: «Факел» — «Ростов», дерби «Спартак» — «Динамо» (17:00) и «Краснодар» — «Рубин».", 20.5, "serif", False, INK, RIGHT - MX, 1.42)
print("P4 tables end", dy17)

ey = dy17 + 44
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　EJERCICIOS DE LA PÁGINA 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　Los niveles pueden mezclarse; busca por número de ejercicio", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lee la página 4 y elige la respuesta correcta.")
e.ex("B1", "Opción múltiple", "A", "El Rubin ganó 3:1 al Zenit",
     "Какой счёт матча «Рубин» — «Зенит»? A. 3:1 · B. 1:2 · C. 1:1", size=19.5, gap=6)
e.ex("B1", "Opción múltiple", "C", "El Dinamo ganó la primera vuelta",
     "Кто выиграл первый круг? A. «Зенит» · B. «Спартак» · C. «Динамо»", size=19.5, gap=6)
e.ex("B1", "Opción múltiple", "B", "El Dinamo, con 32 puntos",
     "Сколько очков у «Динамо» после 15 туров? A. 31 · B. 32 · C. 30", size=19.5, gap=6)
e.ex("B1", "Opción múltiple", "B", "El derbi del 6 de diciembre",
     "Когда дерби «Спартак» — «Динамо»? A. 5 декабря · B. 6 декабря · C. 4 декабря", size=19.5, gap=6)
e.ex("B1", "Opción múltiple", "C", "Miranchuk marcó un doblete",
     "Кто забил оба гола в матче с Венесуэлой? A. Каримов · B. Комличенко · C. Миранчук", size=19.5, gap=6)
e.head("B　СЧЁТ И ДАТЫ", 25)
e.bridge("Números y resultados de la página 4.")
e.ex("A2", "Completar", "3:1", "Rubin 3:1 Zenit",
     "«Рубин» — «Зенит» ___.", instr="Completar", size=19.5, gap=6)
e.ex("B1", "Completar", "32", "El Dinamo, con 32 puntos",
     "У «Динамо» после 15 туров ___ очка.", instr="Completar", size=19.5, gap=6)
e.ex("B1", "Completar", "75-й", "Segundo gol en el minuto 75",
     "Миранчук забил второй гол на ___ минуте.", instr="Completar", size=19.5, gap=6)
e.ex("A2", "Completar", "19:30", "Empieza a las 19:30",
     "Матч «Факел» — «Спартак» начнётся в ___.", instr="Completar", size=19.5, gap=6)
e.ex("B1", "Completar", "17:00", "Empieza a las 17:00",
     "Дерби «Спартак» — «Динамо» начнётся в ___.", instr="Completar", size=19.5, gap=6)
e.head("C　КОМАНДЫ И МАТЧИ", 25)
e.match_set("B1", "Emparejamiento",
            ["«Рубин»", "ЦСКА", "«Балтика»", "«Факел»"],
            ["играет с «Зенитом» 28 ноября",
             "играет со «Спартаком» 30 ноября",
             "играет с «Акроном» 28 ноября",
             "играет с «Ахматом» 28 ноября"],
            ["c", "a", "d", "b"],
            ["Rubin c", "CSKA a", "Baltika d", "Fakel b"],
            instr="Empareja")
e.head("D　ВРЕМЯ ГЛАГОЛА", 25)
e.bridge("El tiempo del verbo entre paréntesis.")
e.ex("B1", "Completar", "выиграла", "выиграть → выиграла",
     "Россия ___ у Венесуэлы 2:0. (выиграть)", instr="Completar", size=19.5, gap=6)
e.ex("B1", "Completar", "обыграл", "обыграть → обыграл",
     "«Рубин» ___ «Зенит» 3:1. (обыграть)", instr="Completar", size=19.5, gap=6)
e.ex("B1", "Completar", "проиграл", "проиграть → проиграл",
     "ЦСКА ___ «Ахмату» 1:2. (проиграть)", instr="Completar", size=19.5, gap=6)
e.ex("B1", "Completar", "начнётся", "начаться → начнётся",
     "17-й тур ___ 4 декабря. (начаться)", instr="Completar", size=19.5, gap=6)
e.end_report()
# --- Andreeva / Trusova box in the free space below the exercises (col 3) ---
abx = COLX[3]
aby = 2100
atext = ("Мирра Андреева выиграла Итоговый турнир WTA: в финале — 7:5, 6:3 против Элины Свитолиной. "
         "Пять побед в пяти матчах — и ни одного проигранного сета. "
         "Первая россиянка-победительница с Марии Шараповой (2004). "
         "По итогам сезона — второе место в рейтинге WTA. "
         "Александра Игнатова (Трусова) — в финале Гран-при ISU (10–13 декабря, Чунцин).")
ah = 62 + len(wrap(atext, "serif", False, 20.5, CW - 44)) * 29 + 32
p.rect(abx, aby, CW, ah, fill="#f0eee5")
ayy = aby + 16
p.text(abx + 22, ayy + 26, "АНДРЕЕВА — ЧЕМПИОНКА", 24, "sans", True, OLIVE)
ayy += 52
ayy = p.para(abx + 22, ayy + 21, atext, 20.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 andreeva ends", ayy)
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
