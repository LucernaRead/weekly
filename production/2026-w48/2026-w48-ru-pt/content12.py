# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · ПЕРВАЯ ПОЛОСА (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL. 5　ПЯТЫЙ ВЫПУСК", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "КАЖДУЮ НЕДЕЛЮ ПО-РУССКИ　TEXTOS EM RUSSO　EXPLICAÇÕES EM PORTUGUÊS", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "НЕДЕЛЯ С 23 ПО 29 НОЯБРЯ 2026 ГОДА", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "РУССКАЯ ГАЗЕТА　VOL.5　СБОРНАЯ　ДЕНЬ МАТЕРИ　КИНО", 36, "serif", True, OLIVE, anchor="middle", spacing=6)
p.text(975, 372, "ЕЖЕНЕДЕЛЬНАЯ  ГАЗЕТА  ДЛЯ  ИЗУЧАЮЩИХ  РУССКИЙ  ЯЗЫК  —  НАСТОЯЩАЯ  РОССИЯ,  ПО-РУССКИ", 16, "sans", False, GREY, anchor="middle")
# Kicker kept double-spaced (W47 D2-kicker fix): Noto Sans CJK SC space is
# only 3.58px at 16px and neighbouring glyphs overhang their advance.
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "КАМБЭК В ТАШКЕНТЕ!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Сборная выиграла 3:2. А впереди — 15-й тур и День матери.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "A reviravolta de Tasquente", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Dia da Mãe a 29 de novembro　ver página 3", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "ГЛАВНАЯ ТЕМА　TEMA PRINCIPAL", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Сборная выиграла 3:2: камбэк в Ташкенте", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 30, "0:2 к 70-й минуте — и три гола за девять минут", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 28, "От редакции Lucerna　Уровень чтения: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("В четверг, 12 ноября, сборная России играла с Узбекистаном в Ташкенте. К 70-й минуте россияне проигрывали 0:2. А потом — три гола за девять минут: Николай Комличенко забил на 70-й и 75-й минутах, а Алексей Миранчук — на 79-й. Итог — 3:2!", size=24)
f.para("Узбекистан вёл 2:0: на 5-й минуте Виктор Мелехин забил в свои ворота, а на 46-й минуте Бехруз Каримов забил свой первый гол за сборную. Но сборная России не сдалась — и увезла из Ташкента волевую победу, первую над Узбекистаном в истории.", size=24)
# PATCH-VEN (2026-11-16): матч Россия — Венесуэла состоится 17 ноября в
# 19:00, т.е. ПОСЛЕ сдачи номера (16 ноября). После 17 ноября заменить
# этот абзац на отчёт о матче: счёт, авторы голов, итог сбора.
f.para("А во вторник, 17 ноября, сборная играет с Венесуэлой в Краснодаре, в 19:00. Это первая встреча сборных в истории и последний матч сборной в 2026 году. Команда сыграет в ретро-форме — к 100-летию Никиты Симоняна.", size=24)
f.para("20 ноября возвращается чемпионат: 15-й тур играют 20–22 ноября. А 28–30 ноября — 16-й тур. Центральный матч — ЦСКА — «Зенит» в субботу, 28 ноября.", size=24)
f.para("И ещё: в пятницу, 27 ноября, — «чёрная пятница», а в воскресенье, 29 ноября, — День матери. Об этом — весь наш номер. Приятного чтения!", size=24)
f.bridge("волевая победа uma reviravolta muito suada · не сдалась nunca desistiu · в истории pela primeira vez na história.")
f.box("СБОРНАЯ В ЦИФРАХ　NÚMEROS", [
    ("3:2 — счёт матча Узбекистан — Россия: камбэк с 0:2", "serif", False, INK, 20, 1.35),
    ("9 — минут: три гола с 70-й по 79-ю минуту", "serif", False, INK, 20, 1.35),
    ("2 — гола забил Николай Комличенко, вышедший на замену", "serif", False, INK, 20, 1.35),
    ("29 — ноября: День матери — в конце недели", "serif", False, INK, 20, 1.35),
])
f.head("СЕЙЧАС ВЫ　AGORA TU", 25)
f.ex("A2", "Completar frases", "3:2", "A Rússia vence o Usbequistão 3:2",
     "Сборная России выиграла у Узбекистана ___.", size=19.5, gap=6)
f.ex("A2", "Completar frases", "70-й", "A reviravolta começa aos 70 minutos",
     "Комличенко забил первый гол на ___ минуте.", size=19.5, gap=6)
f.ex("A2", "Completar frases", "17", "17 de novembro — contra a Venezuela",
     "Сборная играет с Венесуэлой ___ ноября.", size=19.5, gap=6)
f.ex("A2", "Completar frases", "27", "Black Friday a 27 de novembro",
     "«Чёрная пятница» будет ___ ноября.", size=19.5, gap=6)
f.ex("A2", "Completar frases", "29", "Dia da Mãe a 29 de novembro",
     "День матери будет ___ ноября.", size=19.5, gap=6)
f.ex("B1", "Completar frases", "9", "Três golos em nove minutos",
     "Три гола сборная забила за ___ минут.", size=19.5, gap=6)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "О ЧЁМ ПИШУТ", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "СМИ　DIZEM OS MEDIA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Главные темы недели в российских СМИ", 19, "sans", False, GREY)
topics = [
    "Сборная: камбэк 3:2 в Ташкенте",
    "Венесуэла: первый матч в истории",
    "«Чёрная пятница»: 27 ноября",
    "День матери: 29 ноября",
    "Кино 26 ноября: «Голодные игры»",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 26
p.text(gx + 22, gy + 636, "По российским СМИ, ноябрь 2026 г.", 18.5, "sans", False, GREY)
p.text(gx + 22, gy + 664, "Segundo os media russos, novembro de 2026", 19, "sans", False, GREY)

sy = 1296
p.rect(gx, sy, gw, 330, fill="#f0eee5")
p.text(gx + 22, sy + 40, "В ЭТОМ НОМЕРЕ　SUMÁRIO", 24, "sans", True, OLIVE)
som = [
    ("Стр. 2", "Акварель, День матери", "A2"),
    ("Стр. 3", "День матери", "A2→B1"),
    ("Стр. 4", "Сборная и 15-й тур", "B1"),
    ("Стр. 5", "«Чёрная пятница»", "B1"),
    ("Стр. 6", "Неделя 23–29 ноября", "B2"),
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
p.text(gx, my + 24, "СЛОВО НЕДЕЛИ　PALAVRA SEMANAL", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "«камбэк»", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "от английского comeback: команда проигрывала — и выиграла. «Камбэк за девять минут!»", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "камбэк = uma reviravolta (a perder).", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1856, LINE, 1.2)  # W47 fix: was 1844 — the rule struck
# through the descenders/CJK bottoms of the «СЛОВО НЕДЕЛИ» gloss line.
iy = 1874
ix, iw = span_x(0, 2)
image(p, "snowflake.jpg", ix, iy, iw, 320, par="xMidYMax slice")
caption(p, ix, iy + 320, iw,
        "Снежинка под микроскопом: фото Уилсона Бентли. Каждая снежинка — единственная в своём роде.",
        "Фото: Уилсон Бентли — общественное достояние (Wikimedia Commons)")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-snow")
f2.head("ПЕРВЫЙ СНЕГ?", 25)
f2.para("Синоптики обещают снег 23–24 ноября. Днём будет около 0…+1 градуса, ночью — от −2 до −3. К концу недели — морознее: ночью до −7 градусов.", 22.5)
f2.para("Устойчивый снег ляжет в конце ноября — начале декабря. Не забудьте тёплую одежду и зимние шины!", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "КОРОТКО　EM RESUMO", 24, "sans", True, OLIVE)
brefs = [
    ("ВТОРНИК", "24 ноября — День моржа. А 25 ноября — день отказа от покупок."),
    ("ЧЕТВЕРГ", "26 ноября — в кино «Голодные игры» и «Александр I»."),
    ("ВОСКРЕСЕНЬЕ", "29 ноября — День матери. Поздравьте маму!"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "БЛИЦ-ВИКТОРИНА　QUIZ RELÂMPAGO", 26, "sans", True, OLIVE)
p.text(NOTE_RIGHT, qy + 36, "Lê a primeira página e escolhe a resposta certa　Respostas na página 8", 20, "sans", False, GREY, anchor="end")  # fix1 R2-D2
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Escolha múltipla", "A", "Usbequistão 2:3 Rússia",
      "Какой счёт матча Узбекистан — Россия? A. 2:3 · B. 3:2 · C. 0:0", size=21)
qf.ex("A2", "Escolha múltipla", "C", "O golo da vitória de Miranchuk aos 79 minutos",
      "Кто забил победный гол? A. Каримов · B. Комличенко · C. Миранчук", size=21)
qf.ex("A2", "Escolha múltipla", "B", "17 de novembro — contra a Venezuela",
      "Когда сборная играет с Венесуэлой? A. 12 ноября · B. 17 ноября · C. 20 ноября", size=21)
qf.ex("A2", "Escolha múltipla", "C", "Dia da Mãe a 29 de novembro",
      "Когда День матери в 2026 году? A. 27 ноября · B. 28 ноября · C. 29 ноября", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-pervaya.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · ЖИЗНЬ (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("ЖИЗНЬ　VIDA", "Lucerna", "УРОВЕНЬ A2　Неделя 23–29 ноября: праздники и погода　23–29 de novembro: festas e tempo")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Неделя 23–29 ноября: акварель, морж и День матери", 32)
f.byline("От редакции Lucerna　Уровень чтения: A2")
f.para("Неделя с 23 по 29 ноября — последняя полная неделя осени. Впереди — зима: устойчивый снег ляжет в конце ноября — начале декабря. А пока — снег, мороз и короткие дни: солнце садится около 16:10.")
f.para("На этой неделе — праздники на каждый день. В понедельник, 23 ноября, — Международный день акварели: день водяных красок. Во вторник, 24 ноября, — День моржа: моржей охраняют с 2008 года, по инициативе Всемирного фонда дикой природы.")
f.para("В среду, 25 ноября, — Всемирный день отказа от покупок: день без покупок — прямо перед «чёрной пятницей»! А в четверг, 26 ноября, — Всемирный день информации. В пятницу, 27 ноября, — День морской пехоты и «чёрная пятница».")
f.para("В субботу, 28 ноября, начинается Рождественский пост: он продлится до 6 января. А в воскресенье, 29 ноября, — День матери: главный праздник недели. О нём — на странице 3.")
f.gloss("акварель aquarela · морж morsa · пост jejum.")
f.head("ЧТО ПОЖЕЛАТЬ МАМЕ?", 25)
f.para("Маме можно пожелать: «С Днём матери! Спасибо за заботу!» А ещё — подарить открытку, сделанную своими руками, или цветы: незабудку, нежный синий цветок праздника.")
f.para("А вы что подарите маме? Напишите два предложения по-русски: одно — поздравление, одно — про подарок.")
f.gloss("заботу carinho · своими руками feito à mão.")
f.end_report()

ix = COLX[3]
last = ["23 ноября — День акварели.",
        "24 ноября — День моржа.",
        "25 ноября — день отказа от покупок.",
        "26 ноября — День информации.",
        "27 ноября — «чёрная пятница».",
        "28 ноября — начало поста.",
        "29 ноября — День матери."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in last) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "ПРАЗДНИКИ НЕДЕЛИ", 24, "sans", True, OLIVE)
yy3 += 52
for t in last:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "А вы? Что вы подарите маме на День матери? Напишите два предложения по-русски и пришлите в редакцию: лучшие мы напечатаем в VOL.6 (страница 7, «Письма читателей»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("E tu? Escreve duas frases em russo: uma para a mãe, outra sobre uma prenda.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "А ВЫ?　E TU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "E tu? Escreve duas frases em russo: uma para a mãe, outra sobre uma prenda.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

siy = ey3 + eh + 24
image(p, "yuon_winter.jpg", ix, siy, CW, 240)
cy2 = caption(p, ix, siy + 240, CW, "«Зима. Ростов»: картина Константина Юона. Зима в городе — снег, крыши и дым из труб.",
              "Картина: Константин Юон — общественное достояние (Wikimedia Commons)")
print("P2 winter ends", cy2)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "СЛОВА НЕДЕЛИ　AS PALAVRAS DA SEMANA", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Четыре слова о зимней погоде　Quatro palavras sobre o tempo de inverno", 20, "sans", False, GREY, anchor="end")
words = [
    ("снегопад", "снег идёт и идёт", "queda de neve"),
    ("мороз", "холод ниже нуля", "geada forte"),
    ("метель", "снег и ветер", "nevasca"),
    ("сугроб", "большая куча снега", "monte de neve"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, cn, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 234, "Запомните: в мороз идёт снегопад, а в метель снег летит в лицо. Синоптики советуют: не забывайте о зимних шинах и тёплой одежде.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　EXERCÍCIOS DA PÁGINA 2", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, EX_NOTE, 20, "sans", False, GREY, anchor="end")  # fix1 R2-D3
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lê a página 2 e escolhe a resposta correta.")
e.ex("A2", "Escolha múltipla", "A", "Dia da Aquarela a 23 de novembro",
     "Международный день акварели — это... A. 23 ноября · B. 24 ноября · C. 29 ноября", size=19, gap=6)
e.ex("A2", "Escolha múltipla", "B", "Dia da Morsa a 24 de novembro",
     "День моржа отмечают... A. 23 ноября · B. 24 ноября · C. 27 ноября", size=19, gap=6)
e.ex("A2", "Escolha múltipla", "A", "Dia de Não Comprar Nada a 25 de novembro",
     "День отказа от покупок — это... A. 25 ноября · B. 26 ноября · C. 27 ноября", size=19, gap=6)
e.ex("A2", "Escolha múltipla", "A", "O jejum começa a 28 de novembro",
     "Рождественский пост начинается... A. 28 ноября · B. 29 ноября · C. 6 января", size=19, gap=6)
e.ex("A2", "Escolha múltipla", "C", "Dia da Mãe a 29 de novembro",
     "День матери — это... A. 27 ноября · B. 28 ноября · C. 29 ноября", size=19, gap=6)
e.head("B　СЛОВА НЕДЕЛИ", 25)
e.bridge("Completa com as palavras da página 2.")
e.ex("A2", "Completar frases", "снегопад", "снегопад = queda de neve",
     "Сейчас ___: снег идёт и идёт.", instr="Completar frases", size=19, gap=6)
e.ex("A2", "Completar frases", "мороз", "мороз = geada forte",
     "Ночью будет ___: до −7 градусов.", instr="Completar frases", size=19, gap=6)
e.ex("A2", "Completar frases", "метель", "метель = nevasca",
     "Снег и ветер — это ___.", instr="Completar frases", size=19, gap=6)
e.ex("B1", "Completar frases", "сугроб", "сугроб = monte de neve",
     "У дороги лежит большой ___.", instr="Completar frases", size=19, gap=6)
e.ex("B1", "Completar frases", "незабудка", "незабудка = não-me-esqueças",
     "Символ Дня матери — цветок ___.", instr="Completar frases", size=19, gap=6)
e.head("C　ЧИСЛА И ДАТЫ", 25)
e.bridge("Números e datas das páginas 1–2.")
e.ex("A2", "Completar frases", "2008", "O Dia da Morsa foi criado em 2008",
     "День моржа учредили в ___ году.", instr="Completar frases", size=19, gap=6)
e.ex("B1", "Completar frases", "16:10", "Escurece por volta das 16:10",
     "В Москве солнце садится около ___.", instr="Completar frases", size=19, gap=6)
e.ex("A2", "Completar frases", "6", "O jejum dura até 6 de janeiro do próximo ano",
     "Рождественский пост продлится до ___ января.", instr="Completar frases", size=19, gap=6)
e.ex("B1", "Completar frases", "29", "Dia da Mãe a 29 de novembro",
     "День матери — ___ ноября.", instr="Completar frases", size=19, gap=6)
e.head("D　ПРАЗДНИКИ НЕДЕЛИ", 25)
e.match_set("A2", "Associação de palavras",
            ["23 ноября", "24 ноября", "25 ноября", "29 ноября"],
            ["День матери",
             "День моржа",
             "День акварели",
             "день отказа от покупок"],
            ["c", "b", "d", "a"],
            ["Dia da Aquarela c", "Dia da Morsa b", "Dia de Não Comprar Nada d", "Dia da Mãe a"],
            instr="Associa")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-zhizn.svg")
print("P2 saved, exercises so far:", len(REG))
