# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · КУЛЬТУРА (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("КУЛЬТУРА　CULTURA", "Lucerna", "УРОВЕНЬ A2 → B1　День матери 29 ноября: история и традиции　Día de la Madre el 29 de noviembre: historia y tradiciones")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("День матери: 29 ноября", 32)
f.byline("От редакции Lucerna　Уровень чтения: A2 → B1")
f.para("В воскресенье, 29 ноября, — День матери. В России его отмечают в последнее воскресенье ноября. В 2026 году праздник выпадает на 29 ноября — в последний день нашей недели.")
f.para("Праздник молодой: его учредили в 1998 году указом президента Бориса Ельцина. Впервые День матери отметили 29 ноября 1998 года. Выходного в этот день нет: праздник всегда выпадает на воскресенье.")
f.para("Символ праздника — незабудка, нежный синий цветок. Он значит: память, верность и любовь. В школах и детских садах дети готовят открытки своими руками, учат стихи и устраивают концерты для мам.")
f.para("Поздравляют не только мам, но и бабушек — и женщин, которые готовятся стать мамами. По всей стране проходит акция «Мама, я тебя люблю!»: волонтёры раздают открытки у метро и в торговых центрах.")
f.gloss("учредили instituido · верность lealtad · волонтёры voluntarios.")
f.head("А ЧТО ПОДАРИТЬ МАМЕ?", 25)
f.para("Лучший подарок — своими руками: открытка, рисунок, стихи. А если покупать — «чёрная пятница» 27 ноября: скидки на маркетплейсах, а подарок — уже 29 ноября!")
f.para("А ещё — просто позвонить маме, если она живёт в другом городе. Или приехать в гости: время вместе — тоже подарок.")
f.gloss("своими руками hecho a mano · в гости venir de visita.")
f.end_report()

ix = COLX[3]
facts = ["День матери — 29 ноября.",
         "Праздник учредили в 1998 году.",
         "Символ праздника — незабудка.",
         "Акция «Мама, я тебя люблю!».",
         "26 ноября — «Голодные игры».",
         "26 ноября — «Александр I»."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "ГЛАВНОЕ — КОРОТКО", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ideas = ["В кино 26 ноября: «Голодные игры».",
         "С мамой: открытка своими руками.",
         "В воскресенье: позвонить маме."]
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
e.ex("A2", "Opción múltiple", "C", "Día de la Madre el 29 de noviembre",
     "Когда День матери в 2026 году? A. 27 ноября · B. 28 ноября · C. 29 ноября", size=20, gap=8)
e.ex("A2", "Opción múltiple", "A", "El Día de la Madre se creó en 1998",
     "День матери учредили... A. в 1998 году · B. в 2008 году · C. в 2013 году", size=20, gap=8)
e.ex("A2", "Opción múltiple", "B", "El nomeolvides es el símbolo del Día de la Madre",
     "Символ Дня матери — это... A. роза · B. незабудка · C. ромашка", size=20, gap=8)
e.ex("A2", "Opción múltiple", "C", "Los Juegos del Hambre se estrenan el 26 de noviembre",
     "«Голодные игры: Рассвет жатвы» выходят... A. 19 ноября · B. 25 ноября · C. 26 ноября", size=20, gap=8)
e.ex("B1", "Opción múltiple", "A", "«Alejandro I» trata de un emperador",
     "«Александр I» — это фильм о... A. императоре · B. футболисте · C. художнике", size=20, gap=8)
e.head("B　ГЛАГОЛЫ И ФОРМЫ", 25)
e.bridge("Completa la forma verbal o el caso correcto.")
e.ex("B1", "Completar", "отмечают", "отмечать → отмечают",
     "День матери ___ в последнее воскресенье ноября. (отмечать)", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar", "учредили", "учредить → учредили",
     "Праздник ___ в 1998 году. (учредить)", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar", "поздравляют", "поздравлять → поздравляют",
     "В этот день ___ мам и бабушек. (поздравлять)", instr="Completar", size=20, gap=8)
e.ex("A2", "Completar", "подарить", "подарить = regalar",
     "Маме можно ___ открытку. (подарить)", instr="Completar", size=20, gap=8)
e.ex("B1", "Completar", "ноября", "29 + genitivo: ноября",
     "День матери будет 29 ___. (ноябрь)", instr="Completar", size=20, gap=8)
e.head("C　КИНО И ПРАЗДНИК", 25)
e.match_set("B1", "Emparejamiento",
            ["незабудка", "приквел", "открытка", "император"],
            ["фильм о прошлых событиях франшизы",
             "правитель страны",
             "цветок — символ Дня матери",
             "карточка с поздравлением своими руками"],
            ["c", "a", "d", "b"],
            ["nomeolvides c", "precuela a", "tarjeta de felicitación d", "emperador b"],
            instr="Empareja")
e.head("D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ", 25)
e.bridge("Forma frases correctas con las palabras.")
e.ex("A2", "Frases", "День матери будет 29 ноября.", "Sujeto + verbo + tiempo",
     "День матери / будет / 29 ноября → ___", instr="Frases", size=20, gap=8)
e.ex("A2", "Frases", "Незабудка — символ Дня матери.", "sujeto + cópula + predicativo",
     "незабудка / — символ / Дня матери → ___", instr="Frases", size=20, gap=8)
e.ex("B1", "Frases", "В четверг «Голодные игры» выходят в прокат.", "El tiempo primero, el verbo en segundo lugar",
     "в четверг / «Голодные игры» / выходят в прокат → ___", instr="Frases", size=20, gap=8)
e.ex("B1", "Frases", "Маме можно подарить открытку.", "poder + infinitivo",
     "маме / можно / подарить открытку → ___", instr="Frases", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-kultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · СПОРТ (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("СПОРТ　DEPORTE", "Lucerna", "УРОВЕНЬ B1　Сборная: 3:2 в Ташкенте + 15-й тур　La selección: 3:2 en Taskent + jornada 15")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1020, tag="P4-main")
f.title("Сборная: камбэк 3:2 в Ташкенте", 32)
f.byline("От спортивной редакции Lucerna　Уровень чтения: B1")
f.para("12 ноября сборная России играла с Узбекистаном в Ташкенте. К 70-й минуте счёт был 0:2: на 5-й минуте Виктор Мелехин забил в свои ворота, а на 46-й минуте Бехруз Каримов забил свой первый гол за сборную.")
f.para("А потом — камбэк за девять минут! Николай Комличенко, вышедший на замену, забил на 70-й и 75-й минутах, а на 79-й минуте Алексей Миранчук забил победный гол. Итог — 3:2, первая победа России над Узбекистаном в истории: прошлая встреча, в 2022 году, закончилась 0:0.")
f.para("17 ноября, во вторник, сборная играет с Венесуэлой в Краснодаре, в 19:00. Сборные раньше никогда не встречались, а этот матч — последний для сборной в 2026 году. Команда сыграет в ретро-форме — к 100-летию Никиты Симоняна.")
# PATCH-R15 (2026-11-16): 15-й тур играют 20–22 ноября, т.е. ПОСЛЕ сдачи
# номера (16 ноября). После 22 ноября заменить этот абзац на итоги тура:
# счёт всех восьми матчей + новая таблица; расписание ниже — в результаты.
f.para("А 20 ноября возвращается чемпионат: 15-й тур играют 20–22 ноября. Результаты тура на момент сдачи номера, 16 ноября, ещё неизвестны — об итогах читайте в VOL.6. А 16-й тур — 28–30 ноября, центральный матч — ЦСКА — «Зенит».")
f.gloss("вышедший на замену suplente que entró · прошлая встреча el último enfrentamiento · на момент сдачи al cierre de la edición.")
f.end_report()

bx = COLX[3]
image(p, "football1912.jpg", bx, 200, CW, 250)
cy4 = caption(p, bx, 450, CW, "Сборная России по футболу на Олимпиаде 1912 года. Футболу в России — больше ста лет.",
              "Фото: автор неизвестен, 1912 — общественное достояние (Wikimedia Commons)")
tab = ["1–2. «Зенит» и «Динамо» — 31 очко.",
       "3. «Спартак» — 29 очков.",
       "4–5. «Краснодар» и ЦСКА — 26 очков.",
       "15. «Локомотив» — зона вылета."]
sy4 = cy4 + 22
sh4 = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in tab) + 32
p.rect(bx, sy4, CW, sh4, fill=BOX)
yy4 = sy4 + 16
p.text(bx + 22, yy4 + 26, "ТАБЛИЦА: ТОП-5", 24, "sans", True, OLIVE)
yy4 += 52
for t in tab:
    yy4 = p.para(bx + 22, yy4 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy4 + sh4)

ty = 1080
p.text(MX, ty, "15-Й ТУР: РАСПИСАНИЕ　Jornada 15: calendario", 26, "sans", True, OLIVE)
fix15 = [
    ("Пт 20.11. 19:30", "«Ростов» — «Крылья Советов»"),
    ("Сб 21.11. 13:00", "«Оренбург» — «Балтика»"),
    ("Сб 21.11. 15:15", "«Акрон» — «Факел»"),
    ("Сб 21.11. 17:30", "«Рубин» — «Зенит»"),
    ("Сб 21.11. 19:45", "ЦСКА — «Ахмат»"),
    ("Вс 22.11. 14:00", "«Динамо» — «Краснодар»"),
    ("Вс 22.11. 16:30", "«Динамо» Мх — «Спартак»"),
    ("Вс 22.11. 19:00", "«Родина» — «Локомотив»"),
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
p.text(MX, ty2, "СБОРНАЯ: ТАШКЕНТ И КРАСНОДАР　Selección: Taskent y Krasnodar", 26, "sans", True, OLIVE)
nteam = ("12 ноября, четверг, 18:00 (Москва): Узбекистан — Россия 2:3, Ташкент, стадион «Пахтакор». "
         "Голы: Мелехин, 5 (в свои ворота); Каримов, 46; Комличенко, 70, 75; Миранчук, 79. "
         "17 ноября, вторник, 19:00: Россия — Венесуэла, Краснодар, «Ozon Арена». "
         "Первая встреча сборных в истории; матч посвящён 100-летию Никиты Симоняна, команда сыграет в ретро-форме. "
         "Результат матча с Венесуэлой на момент сдачи номера (16 ноября) неизвестен — итоги в VOL.6. "
         "Трансляция — «Первый канал» и Okko.")
ny = p.para(MX, ty2 + 34, nteam, 20.5, "serif", False, INK, RIGHT - MX, 1.42)
ty3 = ny + 18
p.text(MX, ty3, "16-Й ТУР: 28–30 НОЯБРЯ　Jornada 16: 28–30 de noviembre", 26, "sans", True, OLIVE)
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
yy = ty3 + 16
for col in range(2):
    cx = MX + col * (half + 28)
    y0 = yy
    for i, (d, m) in enumerate(fix16[col * 4:(col + 1) * 4]):
        p.rect(cx, y0, half, 37, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
        p.text(cx + 14, y0 + 27, d, 19.5, "sans", True, OLIVE)
        p.text(cx + 250, y0 + 27, m, 20, "serif", False, INK)
        y0 += 37
    yy = max(yy, y0)
print("P4 tables end", yy)

ey = yy + 44
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　EJERCICIOS DE LA PÁGINA 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8　Los niveles pueden mezclarse; busca por número de ejercicio", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lee la página 4 y elige la respuesta correcta.")
e.ex("B1", "Opción múltiple", "A", "Uzbekistán 2:3 Rusia",
     "Какой счёт матча Узбекистан — Россия? A. 2:3 · B. 3:2 · C. 0:0", size=19.5, gap=6)
e.ex("B1", "Opción múltiple", "B", "Doblete de Komlichenko",
     "Кто забил два гола за сборную России? A. Миранчук · B. Комличенко · C. Каримов", size=19.5, gap=6)
e.ex("B1", "Opción múltiple", "A", "La jornada 15 empieza el 20 de noviembre",
     "Когда начнётся 15-й тур? A. 20 ноября · B. 28 ноября · C. 17 ноября", size=19.5, gap=6)
e.ex("B1", "Opción múltiple", "B", "Partido destacado de la jornada 16: CSKA contra Zenit",
     "Центральный матч 16-го тура — это... A. «Рубин» — «Акрон» · B. ЦСКА — «Зенит» · C. «Факел» — «Спартак»", size=19.5, gap=6)
e.ex("B1", "Opción múltiple", "B", "Contra Venezuela en Krasnodar",
     "Сборная играет с Венесуэлой... A. в Ташкенте · B. в Краснодаре · C. в Москве", size=19.5, gap=6)
e.head("B　СЧЁТ И ДАТЫ", 25)
e.bridge("Números y resultados de la página 4.")
e.ex("A2", "Completar", "2:3", "Uzbekistán 2:3 Rusia",
     "Узбекистан — Россия ___.", instr="Completar", size=19.5, gap=6)
e.ex("B1", "Completar", "70-й", "Primer gol en el minuto 70",
     "Комличенко забил первый гол на ___ минуте.", instr="Completar", size=19.5, gap=6)
e.ex("B1", "Completar", "79-й", "Gol de la victoria en el minuto 79",
     "Миранчук забил победный гол на ___ минуте.", instr="Completar", size=19.5, gap=6)
e.ex("A2", "Completar", "19:00", "Comienza a las 19:00",
     "Матч Россия — Венесуэла начнётся в ___.", instr="Completar", size=19.5, gap=6)
e.ex("B1", "Completar", "16:30", "Comienza a las 16:30",
     "Матч ЦСКА — «Зенит» начнётся в ___.", instr="Completar", size=19.5, gap=6)
e.head("C　КОМАНДЫ И МАТЧИ", 25)
e.match_set("B1", "Emparejamiento",
            ["ЦСКА", "«Балтика»", "«Рубин»", "«Факел»"],
            ["играет с «Зенитом» 28 ноября",
             "играет со «Спартаком» 30 ноября",
             "играет с «Акроном» 28 ноября",
             "играет с «Ахматом» 28 ноября"],
            ["a", "d", "c", "b"],
            ["CSKA a", "Baltika d", "Rubin c", "Fakel b"],
            instr="Empareja")
e.head("D　ВРЕМЯ ГЛАГОЛА", 25)
e.bridge("El tiempo del verbo entre paréntesis.")
e.ex("B1", "Completar", "выиграла", "выиграть → выиграла",
     "Сборная России ___ у Узбекистана 3:2. (выиграть)", instr="Completar", size=19.5, gap=6)
e.ex("B1", "Completar", "сыграет", "сыграть → сыграет",
     "17 ноября сборная ___ с Венесуэлой. (сыграть)", instr="Completar", size=19.5, gap=6)
e.ex("B1", "Completar", "начнётся", "начаться → начнётся",
     "15-й тур ___ 20 ноября. (начаться)", instr="Completar", size=19.5, gap=6)
e.ex("B1", "Completar", "забил", "забить → забил",
     "Каримов ___ свой первый гол за сборную. (забить)", instr="Completar", size=19.5, gap=6)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
