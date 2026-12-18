# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · ПЕРВАЯ ПОЛОСА (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL. 8　ВОСЬМОЙ ВЫПУСК", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "КАЖДУЮ НЕДЕЛЮ ПО-РУССКИ　TEXTOS EM RUSSO　EXPLICAÇÕES EM PORTUGUÊS", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "НЕДЕЛЯ С 14 ПО 20 ДЕКАБРЯ 2026 ГОДА", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "РУССКАЯ ГАЗЕТА　VOL.8　СПОРТ　КИНО　ЗИМА", 36, "serif", True, OLIVE, anchor="middle", spacing=6)
p.text(975, 372, "ЕЖЕНЕДЕЛЬНАЯ  ГАЗЕТА  ДЛЯ  ИЗУЧАЮЩИХ  РУССКИЙ  ЯЗЫК  —  НАСТОЯЩАЯ  РОССИЯ,  ПО-РУССКИ", 16, "sans", False, GREY, anchor="middle")
p.text(975, 614, "TEXTOS EM RUSSO　EXPLICAÇÕES EM PORTUGUÊS — A EDIÇÃO PARA OS LEITORES DE LÍNGUA PORTUGUESA", 16, "sans", False, GREY, anchor="middle")
# Kicker kept double-spaced (W47 D2-kicker fix): Noto Sans CJK SC space is
# only 3.58px at 16px and neighbouring glyphs overhang their advance.
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "17 ДЕКАБРЯ — ДЕНЬ БОЛЬШОГО КИНО И БАЛЕТА!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Три фильма в кино и «Щелкунчик» в Большом театре.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "ЧЕТВЕРГ, 17 ДЕКАБРЯ", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "кино и балет в один день", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "ГЛАВНАЯ ТЕМА　TEMA PRINCIPAL", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Чемпионат России: фигурное катание в Челябинске", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 30, "Петросян и Трусова, Гуменник и Кондратюк — и «Щелкунчик» в Большом", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 28, "От редакции Lucerna　Уровень чтения: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1838, tag="P1-headline")
f.para("Чемпионат России пройдёт в Челябинске: 16–21 декабря, а соревновательные дни — 17–20 декабря. У женщин — Аделия Петросян и Александра Трусова (Игнатова), у мужчин — Пётр Гуменник, Марк Кондратюк и Евгений Семененко. Всего — 18 женщин, 18 мужчин, 12 пар и 15 дуэтов.", size=24)
f.para("А Камила Валиева в Челябинск не едет: она пропустила осеннюю серию Гран-при России. Вместо чемпионата — ледовое шоу «Щелкунчик» Татьяны Навки на «Навка Арене»: Валиева играет Крысиную королеву. А в финале Гран-при в Чунцине (10–13 декабря) у женщин победила Мао Симада из Японии, а Александра Игнатова (Трусова) стала пятой; у мужчин выиграл Илья Малинин из США.", size=24)
f.para("17 декабря — день большого кино: в прокат выходят «Дюна: Часть третья», «Зима в Простоквашино» и «Три богатыря и Гуси-лебеди». А в Большом театре в тот же день начинается «Щелкунчик»: билеты — от 5 000 до 50 000 рублей, часть — через аукцион.", size=24)
f.para("А в Москве — зима: фестиваль «Путешествие в Рождество» идёт с 11 декабря по 10 января, а 20 декабря на ВДНХ — День катания на коньках. Об этом — весь наш номер. Приятного чтения!", size=24)
f.bridge("чемпионат o torneio principal · соревнование quem é mais forte")
f.box("НЕДЕЛЯ В ЦИФРАХ　EM CIFRAS", [
    ("17–20 — декабря: чемпионат России в Челябинске", "serif", False, INK, 20, 1.35),
    ("3 — золота Егора Корнева в Пекине", "serif", False, INK, 20, 1.35),
    ("21 — матч без голов: серия Овечкина", "serif", False, INK, 20, 1.35),
    ("34 — площадки квеста «Путешествие в Рождество»", "serif", False, INK, 20, 1.35),
])
f.head("СЕЙЧАС ВЫ　AGORA TU", 25)
f.ex("A2", "Completar frases", "18", "18 mulheres",
     "На чемпионате России — ___ женщин, 18 мужчин.", size=19.5, gap=6)
f.ex("A2", "Completar frases", "Челябинске", "o campeonato é em Cheliabinsk",
     "Соревнования пройдут в ___.", size=19.5, gap=6)
f.ex("A2", "Completar frases", "17", "17–20 de dezembro",
     "Соревновательные дни — ___–20 декабря.", size=19.5, gap=6)
f.ex("A2", "Completar frases", "Валиева", "Valieva é a Rainha Rato",
     "___ играет Крысиную королеву в ледовом шоу.", size=19.5, gap=6)
f.ex("B1", "Completar frases", "5 000", "a partir de 5 000 rublos",
     "Билеты в Большой — от ___ рублей.", size=19.5, gap=6)
f.ex("B1", "Completar frases", "20", "20 de dezembro",
     "День катания на коньках на ВДНХ — ___ декабря.", size=19.5, gap=6)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "О ЧЁМ ПИШУТ　OS MÉDIA", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "Главные темы недели в российских СМИ", 19, "sans", False, GREY)
topics = [
    "Чемпионат России в Челябинске",
    "Корнев: три золота в Пекине",
    "Овечкин: 21 матч без голов — и гол в Калгари",
    "«Щелкунчик» в Большом с 17 декабря",
    "Кино 17 декабря: «Дюна» и «Простоквашино»",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 26
p.text(gx + 22, gy + 636, "По российским СМИ, ноябрь — декабрь 2026 г.", 18.5, "sans", False, GREY)

sy = 1296
p.rect(gx, sy, gw, 330, fill="#f0eee5")
p.text(gx + 22, sy + 40, "В ЭТОМ НОМЕРЕ　SUMÁRIO", 24, "sans", True, OLIVE)
som = [
    ("Стр. 2", "Рождество в Москве", "A2"),
    ("Стр. 3", "«Щелкунчик»", "A2→B1"),
    ("Стр. 4", "Корнев и Овечкин", "B1"),
    ("Стр. 5", "Кино 17 декабря", "B1"),
    ("Стр. 6", "Наука: палладий", "B2"),
    ("Стр. 7", "Язык: зима в словах", "A2→B2"),
    ("Стр. 8", "Тест и все ответы", "все"),
]
yy = sy + 82
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 108, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 37

my = 1636
p.text(gx, my + 24, "СЛОВО НЕДЕЛИ　A PALAVRA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "«чемпионат»", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "чемпионат — главный турнир страны. «В Челябинске — чемпионат России!»", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "Competição pelo título de campeão.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1856, LINE, 1.2)  # W47 fix: was 1844 — the rule struck
# through the descenders/CJK bottoms of the «СЛОВО НЕДЕЛИ» gloss line.
iy = 1874
ix, iw = span_x(0, 2)
image(p, "redsquare_snow.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Храм Василия Блаженного в снегу: Москва, Васильевский спуск. Декабрь — в городе.",
        "Фото: Retired electrician — CC0 (Wikimedia Commons)")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-snow")
f2.head("ПОГОДА НА НЕДЕЛЕ?", 25)
f2.para("По прогнозу на неделю 14–20 декабря: в начале недели в Москве — лёгкий снег и около −3…−4 °C, в середине недели холоднее, ночью до −8…−10 °C, а к выходным — около нуля и облачно. В начале недели на дорогах возможен гололёд.", 22.5)
f2.para("Одевайтесь тепло: шапка, шарф и зимняя куртка. А на каток — коньки!", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "КОРОТКО　EM RESUMO", 24, "sans", True, OLIVE)
brefs = [
    ("ПОНЕДЕЛЬНИК", "14 декабря — новый номер Lucerna: чемпионат в Челябинске."),
    ("ЧЕТВЕРГ", "17 декабря — «Щелкунчик» в Большом и три фильма в кино."),
    ("ВОСКРЕСЕНЬЕ", "20 декабря — День катания на коньках на ВДНХ."),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "БЛИЦ-ВИКТОРИНА　QUIZ RELÂMPAGO", 26, "sans", True, OLIVE)
p.text(NOTE_RIGHT, qy + 36, "Lê a primeira página e escolhe a resposta certa", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Escolha múltipla", "B", "Челябинск",
      "Где пройдёт чемпионат России? A. В Москве · B. В Челябинске · C. В Петербурге", size=21)
qf.ex("A2", "Escolha múltipla", "A", "17 de dezembro",
      "Когда начинаются соревнования в Челябинске? A. 17 декабря · B. 10 декабря · C. 20 декабря", size=21)
qf.ex("A2", "Escolha múltipla", "B", "três ouros de Kornev",
      "Сколько золотых медалей у Корнева? A. Одна · B. Три · C. Семь", size=21)
qf.ex("A2", "Escolha múltipla", "A", "17 de dezembro",
      "Когда выходят «Зима в Простоквашино» и «Дюна»? A. 17 декабря · B. 10 декабря · C. 1 января", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-pervaya.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · ЖИЗНЬ (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("ЖИЗНЬ　VIDA", "Lucerna", "УРОВЕНЬ A2　Рождество в Москве: куда пойти 14–20 декабря")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("«Путешествие в Рождество»: Москва уже новогодняя", 32)
f.byline("От редакции Lucerna　Уровень чтения: A2")
f.para("Фестиваль «Путешествие в Рождество» идёт с 11 декабря по 10 января: ярмарки, концерты, спектакли и мастер-классы. Вход на площадки — свободный. Квест пройдёт на 34 площадках: возьмите паспорт путешественника на любой площадке и соберите печати.")
f.para("На Манежной площади — большая ёлка и ярмарка, а в домике «Почты России» — бесплатные открытки: напишите поздравление и отправьте друзьям. Рядом, на площади Революции, — «Приусадебный вокзал» и рождественский поезд-экспресс. Проект «Зима в Москве» идёт с 1 декабря до 28 февраля 2027 года.")
f.para("В воскресенье, 20 декабря, на катках ВДНХ — День катания на коньках: с 11:00 до 20:30. А ночные сеансы — 12 и 26 декабря, 6 и 23 января: с полуночи до трёх часов ночи. Каток Северного речного вокзала — больше 9 000 квадратных метров — открыт с 20 ноября, а ГУМ-каток на Красной площади работает с 29 ноября до 28 февраля.")
f.para("А в горах — снег: курорт «Роза Хутор» планирует открыть горнолыжный сезон 18 декабря, в пятницу. Для детей до 13 лет — бесплатно: ски-пассы, прокат и занятие в горнолыжной школе — при бронировании отеля курорта. Точная дата зависит от погоды: снега должно быть достаточно. До середины апреля — 105 километров трасс.")
f.para("И — обратный отсчёт: зимние каникулы — с 31 декабря по 10 января, 11 дней. Последний учебный день — среда, 30 декабря, а за парты дети вернутся в понедельник, 11 января 2027 года. А вотчина Деда Мороза в Великом Устюге — в разгаре сезона: поезд «Мороз-экспресс» идёт из Москвы 22–28 декабря.")
f.gloss("паспорт путешественника o documento da busca · печать o carimbo da visita · обратный отсчёт a contagem decrescente até ao evento.")
f.head("КАК ПРОВЕСТИ ВЫХОДНЫЕ?", 25)
f.para("Хотите на каток — идите на ВДНХ 20 декабря: это День катания на коньках. Хотите в горы — «Роза Хутор» с 18 декабря. А хотите в сказку — поезд в Великий Устюг: билеты бронируйте заранее.")
f.para("А вы уже катались на коньках в этом году? Напишите два предложения по-русски: где вы катались и что вам понравилось.")
f.gloss("бронируйте reservem com antecedência · заранее antes da viagem.")
f.end_report()

ix = COLX[3]
last = ["11 декабря — «Путешествие в Рождество».",
        "18 декабря — «Роза Хутор»: сезон.",
        "20 декабря — День катания на коньках.",
        "22–28 декабря — «Мороз-экспресс».",
        "31 декабря — 10 января — каникулы."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in last) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "РОЖДЕСТВО: ДАТЫ", 24, "sans", True, OLIVE)
yy3 += 52
for t in last:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "А вы? Вы уже катались на коньках в этом году? Напишите два предложения по-русски и пришлите в редакцию: лучшие мы напечатаем в VOL.9 (страница 7, «Письма читателей»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "А ВЫ?　E TU?", 24, "sans", True, OLIVE)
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
p.text(MX, dy + 28, "СЛОВА НЕДЕЛИ　AS PALAVRAS DA SEMANA", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Quatro palavras sobre o Natal e as férias", 20, "sans", False, GREY, anchor="end")
words = [
    ("открытка", "поздравление по почте", "um postal gratuito na Manejnaia"),
    ("поезд-экспресс", "праздничный поезд", "o comboio do Ded Moroz"),
    ("каникулы", "дни без уроков", "férias desde 31 de dezembro"),
    ("сугроб", "большая куча снега", "montes de neve no pátio"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, cn, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 234, "Запомните: открытку можно отправить бесплатно, а на каток лучше идти в тёплой одежде.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　EXERCÍCIOS DA PÁGINA 2", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Respostas na página 8 — procura pelo número do exercício", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Lê o texto da página 2 e escolhe a resposta certa.")
e.ex("A2", "Escolha múltipla", "B", "34 recintos",
     "Сколько площадок у квеста? A. 17 · B. 34 · C. 35", size=19, gap=6)
e.ex("A2", "Escolha múltipla", "A", "11 de dezembro",
     "Когда начался фестиваль «Путешествие в Рождество»? A. 11 декабря · B. 1 декабря · C. 20 декабря", size=19, gap=6)
e.ex("A2", "Escolha múltipla", "B", "20 de dezembro",
     "Когда День катания на коньках на ВДНХ? A. 18 декабря · B. 20 декабря · C. 28 февраля", size=19, gap=6)
e.ex("B1", "Escolha múltipla", "B", "18 de dezembro",
     "Когда «Роза Хутор» планирует открыть сезон? A. 11 декабря · B. 18 декабря · C. 31 декабря", size=19, gap=6)
e.ex("B1", "Escolha múltipla", "B", "11 dias",
     "Сколько дней зимние каникулы? A. 7 · B. 11 · C. 14", size=19, gap=6)
e.head("B　СЛОВА НЕДЕЛИ", 25)
e.bridge("Completa com as palavras da página 2.")
e.ex("A2", "Completar frases", "открытку", "открытка = um postal de felicitações",
     "На Манежной можно отправить бесплатную ___.", instr="Completa", size=19, gap=6)
e.ex("A2", "Completar frases", "каникулы", "каникулы = dias sem aulas",
     "Зимние ___ — с 31 декабря по 10 января.", instr="Completa", size=19, gap=6)
e.ex("B1", "Completar frases", "сугроб", "сугроб = um grande monte de neve",
     "Во дворе — большой ___.", instr="Completa", size=19, gap=6)
e.ex("B1", "Completar frases", "бронируйте", "бронировать → бронируйте",
     "Билеты в Великий Устюг ___ заранее. (бронировать)", instr="Completa", size=19, gap=6)
e.ex("B1", "Completar frases", "печать", "печать = um carimbo de visita",
     "В паспорт путешественника ставят ___.", instr="Completa", size=19, gap=6)
e.head("C　ЧИСЛА И ДАТЫ", 25)
e.bridge("Completa com os números e as datas das páginas 1–2.")
e.ex("A2", "Completar frases", "34", "34 recintos",
     "У квеста — ___ площадки.", instr="Completa", size=19, gap=6)
e.ex("B1", "Completar frases", "9 000", "9 000 metros quadrados",
     "Каток Северного речного вокзала — больше ___ квадратных метров.", instr="Completa", size=19, gap=6)
e.ex("A2", "Completar frases", "11", "11 de janeiro",
     "Дети вернутся за парты ___ января 2027 года.", instr="Completa", size=19, gap=6)
e.ex("B1", "Completar frases", "30", "30 de dezembro",
     "Последний учебный день — ___ декабря.", instr="Completa", size=19, gap=6)
e.head("D　РОЖДЕСТВО И ДАТЫ", 25)
e.match_set("A2", "Associação de palavras",
            ["11 декабря", "18 декабря", "20 декабря", "31 декабря"],
            ["каникулы и Новый год",
             "«Путешествие в Рождество»",
             "День катания на коньках",
             "«Роза Хутор»: сезон"],
            ["b", "d", "c", "a"],
            ["11 de dezembro b", "«Роза Хутор» d", "VDNKh c", "Férias a"],
            instr="Associa as datas")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-zhizn.svg")
print("P2 saved, exercises so far:", len(REG))
