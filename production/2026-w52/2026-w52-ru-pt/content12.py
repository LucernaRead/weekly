# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · ПЕРВАЯ ПОЛОСА (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL. 9　ДЕВЯТЫЙ ВЫПУСК", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "КАЖДУЮ НЕДЕЛЮ ПО-РУССКИ　TEXTO EM RUSSO　EXPLICAÇÕES EM PORTUGUÊS", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "НЕДЕЛЯ С 21 ПО 27 ДЕКАБРЯ 2026 ГОДА", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "РУССКАЯ ГАЗЕТА　VOL.9　ЁЛКИ　КАНИКУЛЫ　ЗИМА", 36, "serif", True, OLIVE, anchor="middle", spacing=6)
p.text(975, 372, "ЕЖЕНЕДЕЛЬНАЯ  ГАЗЕТА  ДЛЯ  ИЗУЧАЮЩИХ  РУССКИЙ  ЯЗЫК  —  НАСТОЯЩАЯ  РОССИЯ,  ПО-РУССКИ", 16, "sans", False, GREY, anchor="middle")
# Badge line split around the moth (x 927-1023, y 384.5-455.5): a single
# centred line at y=452 ran under the moth's lower wings (independent
# proofread round 1 finding). Left segment ends at x=905, right starts
# at x=1045, gap centred on the moth.
p.text(905, 452, "TEXTO EM RUSSO　EXPLICAÇÕES EM PORTUGUÊS", 16, "sans", False, GREY, anchor="end")
p.text(1045, 452, "— EDIÇÃO PARA LEITORES DE LÍNGUA PORTUGUESA", 16, "sans", False, GREY)
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "25 ДЕКАБРЯ — КРЕМЛЁВСКАЯ ЁЛКА!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Главная детская ёлка страны открывается в Кремле.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "ПЯТНИЦА, 25 ДЕКАБРЯ", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "детский праздник в Кремле", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "ГЛАВНАЯ ТЕМА　TEMA PRINCIPAL", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Десять дней до курантов: ёлки стоят, каникул ещё нет", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 30, "Главная ёлка — 22 декабря, а 28–30 декабря ещё на работу", 25, "serif", False, GREY)
hy += 46
p.text(MX, hy + 28, "Redação da Lucerna　Nível: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1838, tag="P1-headline")
f.para("До Нового года — десять дней. Главная ёлка страны уже стоит в Кремле, а дети ждут Кремлёвскую ёлку. Но 28, 29 и 30 декабря ещё нужно на работу и в школу.", size=24)
f.para("Главную ёлку привезли из Клина: ей 95 лет, высота — 27 метров. Во вторник, 22 декабря, её украшение закончили. Главная ёлка будет стоять до 20 января. Игрушки — по сказкам «Снегурочка» и «Серебряное копытце». 22 декабря украшение главной ёлки закончили: на ней больше двух тысяч игрушек, снежинок и ледяных кристаллов.", size=24)
f.para("В среду, 23 декабря, в Малом зале Кремля начинается «Кремлёвская ёлка 2.0», а в пятницу, 25 декабря, в Большом зале — главная Кремлёвская ёлка для детей. 25 декабря в России — обычный рабочий день: Рождество Христово здесь празднуют 7 января. А в Большом театре всю неделю идёт «Щелкунчик».", size=24)
f.para("А каникулы начнутся только 31 декабря и продлятся 11 дней — до 10 января. Пока все считают подарки и оливье, а Вологда встречает гостей как новогодняя столица. Об этом — весь наш номер. Приятного чтения!", size=24)
f.para("А в Вологде уже праздник: город — новогодняя столица, а 26 и 27 декабря там фестиваль огня. Дома же все готовят список подарков и считают, сколько стоит оливье.", size=24)
f.bridge("куранты o relógio da torre do Kremlin · каникулы os dias sem trabalho nem aulas.")
f.box("НЕДЕЛЯ В ЦИФРАХ　NÚMEROS", [
    ("27 — метров: высота главной ёлки", "serif", False, INK, 20, 1.35),
    ("25 — декабря: Кремлёвская ёлка", "serif", False, INK, 20, 1.35),
    ("11 — дней: новогодние каникулы", "serif", False, INK, 20, 1.35),
    ("357 — рублей: оливье по одной из методик", "serif", False, INK, 20, 1.35),
])
f.head("СЕЙЧАС ВЫ　A SUA VEZ", 25)
f.ex("A2", "Completar", "десять", "dez dias antes do Ano Novo",
     "До Нового года — ___ дней.", size=19.5, gap=6)
f.ex("A2", "Completar", "Клина", "a árvore vem de Klin",
     "Главную ёлку привезли из ___.", size=19.5, gap=6)
f.ex("A2", "Completar", "27", "27 metros",
     "Высота главной ёлки — ___ метров.", size=19.5, gap=6)
f.ex("A2", "Completar", "25", "25 de dezembro",
     "Кремлёвская ёлка открывается ___ декабря.", size=19.5, gap=6)
f.ex("B1", "Completar", "31", "31 de dezembro",
     "Каникулы начнутся ___ декабря.", size=19.5, gap=6)
f.ex("B1", "Completar", "11", "11 dias",
     "Каникулы продлятся ___ дней.", size=19.5, gap=6)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "О ЧЁМ ПИШУТ　NA IMPRENSA", 24, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "Главные темы недели в российских СМИ", 19, "sans", False, GREY)
topics = [
    "ёлка: главная уже стоит в Кремле",
    "оливье: сколько стоит салат?",
    "подарки: сколько мы потратим?",
    "каникулы: 11 дней с 31 декабря",
    "«Щелкунчик» в Большом театре",
]
byy = gy + 150
for i, t in enumerate(topics):
    yy_t = p.para(gx + 22, byy + 22, f"{i+1}. {t}", 20, "serif", True, INK, gw - 44, 1.32)
    byy = yy_t + 26
p.text(gx + 22, gy + 636, "По российским СМИ, декабрь 2026 г.", 18.5, "sans", False, GREY)

sy = 1296
p.rect(gx, sy, gw, 330, fill="#f0eee5")
p.text(gx + 22, sy + 40, "В ЭТОМ НОМЕРЕ　SUMÁRIO", 24, "sans", True, OLIVE)
som = [
    ("Стр. 2", "Каникулы и ёлка", "A2"),
    ("Стр. 3", "«Щелкунчик»", "A2→B1"),
    ("Стр. 4", "Лёд и хоккей", "B1"),
    ("Стр. 5", "Поезд  Деда Мороза", "B1"),
    ("Стр. 6", "Оливье: два чека", "B2"),
    ("Стр. 7", "Язык: слово года", "A2→B2"),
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
p.text(gx, my + 76, "«куранты»", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "куранты — часы на Спасской башне Кремля. «Куранты бьют двенадцать!»", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "Celebra-se o Ano Novo ao som do relógio do Kremlin.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1856, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "redsquare_snow.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "A catedral de São Basílio sob a neve: Moscovo, descida Vassilievski. Dezembro na cidade.",
        "Foto: Retired electrician — CC0 (Wikimedia Commons)")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-snow")
f2.head("САМЫЙ КОРОТКИЙ ДЕНЬ", 25)
f2.para("В понедельник, 21 декабря, — зимнее солнцестояние: в Москве день — около семи часов, а в Петербурге — меньше шести.", 22.5)
f2.para("Неделя выдалась аномально тёплой: в Москве держалась оттепель около нуля, снег таял, временами шёл мокрый снег с дождём, а в выходные слегка подморозило. Одевайтесь тепло: шапка, шарф и зимняя куртка.", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "КОРОТКО　EM BREVE", 24, "sans", True, OLIVE)
brefs = [
    ("ПОНЕДЕЛЬНИК", "21 декабря — зимнее солнцестояние, самый короткий день."),
    ("ВТОРНИК", "22 декабря — главную ёлку в Кремле украсили."),
    ("ПЯТНИЦА", "25 декабря — Кремлёвская ёлка, но день рабочий."),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "БЛИЦ-ВИКТОРИНА　QUIZ RELÂMPAGO", 26, "sans", True, OLIVE)
p.text(NOTE_RIGHT, qy + 36, "Leia a página 1 e escolha a resposta certa", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Escolha", "B", "27 metros",
      "Какая высота главной ёлки? A. 20 метров · B. 27 метров · C. 95 метров", size=21)
qf.ex("A2", "Escolha", "A", "25 de dezembro",
      "Когда открывается Кремлёвская ёлка? A. 25 декабря · B. 23 декабря · C. 31 декабря", size=21)
qf.ex("A2", "Escolha", "B", "11 dias",
      "Сколько дней продлятся каникулы? A. 7 · B. 11 · C. 14", size=21)
qf.ex("A2", "Escolha", "A", "7 de janeiro",
      "Когда Рождество Христово в России? A. 7 января · B. 25 декабря · C. 14 января", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-pervaya.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · ЖИЗНЬ (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("ЖИЗНЬ　VIDA", "Lucerna", "УРОВЕНЬ A2　Каникулы, ёлка и подарки: неделя перед Новым годом")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Каникулы ещё не начались: ёлка, подарки и три рабочих дня", 32)
f.byline("Redação da Lucerna　Nível: A2")
f.para("Каникулы начнутся 31 декабря: с четверга, 31 декабря, по воскресенье, 10 января, — 11 дней. В понедельник, 11 января, взрослые вернутся на работу, а дети — в школу. Но сначала — ещё три рабочих дня: 28, 29 и 30 декабря. Среда, 30 декабря, — последний рабочий и учебный день, и он не короче обычного.", lh=1.44)
f.para("А ёлку уже выбирают. В питомниках Московской области с 14 по 30 декабря маленькая ель или сосна до метра стоит 1 200 рублей, а дерево 1,6–2 метра — 2 200 рублей. В Москве цены выше: по данным продавцов в конце ноября, ель 1,75–2 метра — около 5 200 рублей, сосна — 5 500, а пихта Нордмана — 25 800 рублей. Московские ёлочные базары открылись в воскресенье, 20 декабря: в городе около 190 официальных площадок, и работают они до 31 декабря.", lh=1.44)
f.para("Подарки тоже считают. В одном опросе средний бюджет праздника — 44 600 рублей, и 35 процентов — на подарки. В другом опросе средний бюджет только подарков — 11 000 рублей, а почти половина людей хочет потратить не больше 5 000 рублей. Это разные вопросы — поэтому и цифры разные. Подробнее — на странице 6.", lh=1.44)
f.para("А гулять уже можно: проект «Зима в Москве» идёт с 1 декабря до 28 февраля, в городе около 1 300 катков. ГУМ-каток на Красной площади работает с 9:00 до 23:30, а с субботы, 26 декабря, там нет бесплатных сеансов и действуют праздничные цены. Праздничный билет для взрослого стоит 800 рублей утром в будни и 1 100 рублей в остальное время, а детский — от 450 до 550 рублей.", lh=1.44)
f.para("А новогодняя столица в этом году — Вологда: с 12 декабря по 9 января там больше 400 событий и больше 100 ёлок. В выходные, 26 и 27 декабря, на площади Революции — фестиваль огня «ОгниВО» с 18:00. А 30 декабря в Вологду приедет поезд Деда Мороза.", lh=1.44)
f.para("В Москве праздник уже идёт: фестиваль «Путешествие в Рождество» — с 11 декабря по 10 января, а проект «Зима в Москве» объединяет больше 500 площадок: ярмарки, концерты и мастер-классы. В Коломенском — ледовая дорожка длиной почти два километра: кататься можно долго и не по кругу.", lh=1.44)
f.para("А дома ёлку ставят в воду и вешают игрушки подальше от батареи: так дерево дольше останется зелёным. Сосна обычно стоит дольше ели, а пихта почти не колется, но стоит дороже. Искусственная ёлка служит много лет, зато у настоящей — запах праздника.", lh=1.44)
f.gloss("питомник um lugar onde crescem árvores · бюджет o dinheiro que planeamos gastar · сеанс uma sessão de patinagem.")
f.head("КАК ПРОВЕСТИ ВЫХОДНЫЕ?", 25)
f.para("Хотите на каток — идите утром 26 декабря, пока не очень много людей. Хотите ёлку — сравните ель, сосну и пихту: сосна дольше стоит дома, а пихта дороже всех.", lh=1.44)
f.para("А вы уже катались на коньках в этом году? Напишите два предложения по-русски: где вы катались и что вам понравилось.", lh=1.44)
f.gloss("сравните compare: veja o que é melhor e mais barato · дольше durante mais tempo.")
f.end_report()

ix = COLX[3]
last = ["21 декабря — самый короткий день.",
        "22 декабря — главная ёлка готова.",
        "25 декабря — Кремлёвская ёлка.",
        "28–30 декабря — ещё на работу.",
        "31 декабря — каникулы, 11 дней."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 33 for t in last) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "НЕДЕЛЯ: ДАТЫ", 24, "sans", True, OLIVE)
yy3 += 52
for t in last:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "А вы? Вы уже катались на коньках в этом году? Напишите два предложения по-русски и пришлите в редакцию: лучшие мы напечатаем в VOL.10 (страница 7, «Письма читателей»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "А ВЫ?　E VOCÊ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P2 col3 ends", ey3 + eh)

siy = ey3 + eh + 24
image(p, "rink_bolotnaya.jpg", ix, siy, CW, 240)
cy2 = caption(p, ix, siy + 240, CW, "O pavilhão da pista de gelo, praça Bolotnaia, em Moscovo. No inverno há pistas por todo o lado: parques, praças, pátios.",
              "Foto: Retired electrician — CC0 (Wikimedia Commons)")
print("P2 winter ends", cy2)

dy = max(1566, f.y + 24)
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "СЛОВА НЕДЕЛИ　AS PALAVRAS", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Quatro palavras sobre a árvore e as férias", 20, "sans", False, GREY, anchor="end")
words = [
    ("куранты", "o relógio da torre do Kremlin", "as doze badaladas da meia-noite"),
    ("выходной", "um dia sem trabalho", "31 de dezembro é dia de folga"),
    ("оливье", "a salada do Ano Novo", "o olivier na mesa da festa"),
    ("подарок", "o que se oferece aos amigos", "uma prenda debaixo da árvore"),
]
for i, (t, lab, cn) in enumerate(words):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 106, t, 34, "serif", True, OLIVE)
    yy = p.para(bx + 22, dy + 140, lab, 20.5, "serif", False, INK, CW - 44, 1.32)
    p.para(bx + 22, yy + 19, cn, 19, "sans", False, GREY, CW - 44, 1.3)
p.para(MX, dy + 234, "A reter: 31 de dezembro é dia de folga, mas não é feriado no calendário: é um dia de descanso transferido.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "УПРАЖНЕНИЯ　EXERCÍCIOS P. 2", 28, "sans", True, OLIVE)
p.text(NOTE_RIGHT, ey + 28, "Soluções na pág. 8 — procure pelo número do exercício", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　ПОНИМАНИЕ", 25)
e.bridge("Leia o texto da página 2 e escolha a resposta certa.")
e.ex("A2", "Escolha", "B", "11 dias",
     "Сколько дней продлятся каникулы? A. 7 · B. 11 · C. 30", size=20, gap=9)
e.ex("A2", "Escolha", "A", "30 de dezembro",
     "Какой день — последний рабочий? A. 30 декабря · B. 31 декабря · C. 25 декабря", size=20, gap=9)
e.ex("A2", "Escolha", "B", "Vologda",
     "Какой город — новогодняя столица? A. Москва · B. Вологда · C. Клин", size=20, gap=9)
e.ex("B1", "Escolha", "B", "o abeto de Nordmann",
     "Какое дерево дороже всех в Москве? A. Ель · B. Пихта Нордмана · C. Сосна", size=20, gap=9)
e.ex("B1", "Escolha", "B", "26 de dezembro",
     "Когда на ГУМ-катке начинаются праздничные цены? A. 21 декабря · B. 26 декабря · C. 31 декабря", size=20, gap=9)
e.head("B　СЛОВА НЕДЕЛИ", 25)
e.bridge("Complete com as palavras da página 2.")
e.ex("A2", "Completar", "куранты", "куранты = o relógio da torre",
     "В полночь бьют ___.", instr="Complete", size=20, gap=9)
e.ex("A2", "Completar", "выходной", "выходной = um dia sem trabalho",
     "31 декабря — ___.", instr="Complete", size=20, gap=9)
e.ex("B1", "Completar", "оливье", "оливье = a salada do Ano Novo",
     "На столе — салат ___.", instr="Complete", size=20, gap=9)
e.ex("B1", "Completar", "подарок", "подарок = o que se oferece",
     "Под ёлкой лежит ___.", instr="Complete", size=20, gap=9)
e.ex("B1", "Completar", "сравните", "сравнить → сравните",
     "___ ель, сосну и пихту. (сравнить)", instr="Complete", size=20, gap=9)
e.head("C　ЧИСЛА И ДАТЫ", 25)
e.bridge("Complete com os números e as datas das páginas 1–2.")
e.ex("A2", "Completar", "11", "11 de janeiro",
     "Дети вернутся в школу ___ января.", instr="Complete", size=20, gap=9)
e.ex("B1", "Completar", "1 200", "1 200 rublos",
     "Маленькая ель в питомнике стоит ___ рублей.", instr="Complete", size=20, gap=9)
e.ex("A2", "Completar", "400", "mais de 400 eventos",
     "В Вологде — больше ___ событий.", instr="Complete", size=20, gap=9)
e.ex("B1", "Completar", "30", "30 de dezembro",
     "Поезд Деда Мороза приедет в Вологду ___ декабря.", instr="Complete", size=20, gap=9)
e.head("D　НЕДЕЛЯ И ДАТЫ", 25)
e.match_set("A2", "Associação",
            ["21 декабря", "22 декабря", "25 декабря", "31 декабря"],
            ["каникулы и Новый год",
             "главная ёлка готова",
             "Кремлёвская ёлка",
             "самый короткий день"],
            ["d", "b", "c", "a"],
            ["21 de dezembro d", "22 de dezembro b", "25 de dezembro c", "31 de dezembro a"],
            instr="Ligue as datas")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-zhizn.svg")
print("P2 saved, exercises so far:", len(REG))
