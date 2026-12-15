# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · ЯЗЫК (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("ЯЗЫК　LANGUAGE", "Lucerna", "Три уровня, три темы")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　ОБРАТНЫЙ ОТСЧЁТ", 24)
a.para("Слова недели: куранты — часы на башне Кремля; ёлка — новогоднее дерево; подарок — то, что дарят друзьям. Примеры: «Куранты бьют двенадцать!», «Подарок уже под ёлкой!»", 21.5)
a.para("А ещё: мандарин — зимний фрукт; оливье — новогодний салат; Дед Мороз — главный герой Нового года. «Наряжаем ёлку!», «Загадай желание!»", 21.5)
a.bridge("куранты the tower clock · подарок something you give.")
a.ex("A2", "Sentence completion", "куранты", "куранты = the tower clock",
     "В полночь бьют ___!", instr="Fill in", size=20.5, gap=10)
a.ex("A2", "Sentence completion", "ёлка", "ёлка = the New Year tree",
     "В Кремле стоит главная ___.", instr="Fill in", size=20.5, gap=10)
a.ex("A2", "Multiple choice", "A", "оливье = the New Year salad",
     "«Оливье» значит... A. новогодний салат · B. зимний фрукт · C. часы на башне", size=20.5, gap=10)
a.ex("A2", "Sentence completion", "мандарин", "мандарин = a winter fruit",
     "Зимний фрукт — ___.", instr="Fill in", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　СЛОВО ГОДА", 24)
b.para("Слово года — нишевый: так решили эксперты и лингвисты в декабре. «Нишевый» значит «для небольшой группы людей»: нишевый фильм, нишевая музыка, нишевый магазин.", 21.5)
b.para("Другие слова года — «жизнь» и «ИИ-агент». А в разговорной речи говорят «иишка» и «генерить» — делать картинки и тексты с помощью нейросети.", 21.5)
b.bridge("нишевый for a small group · лингвист a scholar of language.")
b.ex("B1", "Sentence completion", "нишевый", "нишевый = for a small group",
     "Этот фильм ___: его смотрят немногие. (нишевый)", instr="Fill in", size=20.5, gap=10)
b.ex("B1", "Sentence completion", "лингвисты", "лингвист = a scholar of language",
     "Слово года выбрали эксперты и ___. (лингвист)", instr="Fill in", size=20.5, gap=10)
b.ex("B1", "Multiple choice", "A", "нишевый = for a small group",
     "«Нишевый» значит... A. для небольшой группы · B. для всех людей · C. очень дорогой", size=20.5, gap=10)
b.ex("B1", "Sentence completion", "генерить", "генерить = to make with a neural network",
     "Молодёжь любит ___ картинки. (генерить)", instr="Fill in", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　ВЫХОДНОЙ И ПРАЗДНИК", 24)
c.para("«Выходной» и «праздник» — не одно и то же. Праздник — особая дата в календаре, например 1 января. Выходной — день без работы: 31 декабря 2026 года — выходной, потому что день отдыха перенесли с 4 января.", 21.5)
c.para("Поэтому 30 декабря рабочий день не короче обычного: перед праздником день короче, а перед перенесённым выходным — нет. Запомните: «с 31 декабря по 10 января — каникулы, а 11 января — на работу».", 21.5)
c.bridge("праздник a special date · выходной a day off work.")
c.ex("B2", "Sentence completion", "выходной", "31 December is a day off",
     "31 декабря — ___, а не праздник в календаре.", instr="Fill in", size=20.5, gap=10)
c.ex("B2", "Sentence completion", "праздник", "1 January is a holiday",
     "1 января — настоящий ___.", instr="Fill in", size=20.5, gap=10)
c.ex("B2", "Multiple choice", "A", "the rest day was moved",
     "Почему 31 декабря — выходной? A. День отдыха перенесли · B. Это день рождения Деда Мороза · C. Так всегда было", size=20.5, gap=10)
c.ex("B2", "Sentence completion", "короче", "короткий → короче (shorter)",
     "30 декабря день не ___ обычного. (короткий)", instr="Fill in", size=20.5, gap=10)
c.end_report()

# --- Morozko image in the dead space below the A2/B1/B2 columns ---
ix7 = COLX[0]
iw7 = 2 * CW + GUT
image(p, "morozko.jpg", ix7, 1370, iw7, 280)
cy7 = caption(p, ix7, 1370 + 280, iw7, "Morozko: an illustration by Ivan Bilibin, 1932. A winter fairy tale for December.",
              "Illustration: Ivan Bilibin — public domain (Wikimedia Commons)")
print("P7 morozko ends", cy7)

bx = COLX[3]
errs = [
    ("«Поздравляю с 25 декабрь!»", "→ Родительный падеж: «с 25 декабря».", "Dates take the genitive: «25 декабря»."),
    ("«Идём на ёлке»", "→ «На ёлку» — куда? «Идём на ёлку!»", "«На ёлку» — where to? «На ёлке» — where?"),
    ("«Поздравляю с Новый год!»", "→ Творительный падеж: «с Новым годом!»", "«С Новым годом», not «с Новый год»."),
    ("«Каникулы начнётся завтра»", "→ Каникулы — множественное число: «начнутся».", "«Каникулы начнутся» — the verb is plural."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ОШИБКИ　ERROR CLINIC", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "«нишевый» — для небольшой группы людей. «Нишевый фильм смотрят немногие.»"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("From the word «ниша»: a small place for one’s own people.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "СЛОВО　WORD OF THE WEEK", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "From the word «ниша»: a small place for one’s own people.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt1 = "«Я катаюсь на коньках и жду каникул!» — А. (пример от редакции)"
lt2 = "«Я играю в игры и спрашиваю у «Алисы» рецепт оливье.» — Б. (пример от редакции)"
disc = "No real letters had arrived — these are editorial examples. The promise carries over to VOL.10."
lh = 62 + len(wrap(lt1, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lt2, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(disc, "serif", False, 21.5, CW - 44)) * 30.5 + 60
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "ПИСЬМА ЧИТАТЕЛЕЙ", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt1, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lt2, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, disc, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

fy = 1816
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ФРАЗЫ НЕДЕЛИ (дословно из статей этого номера)　SENTENCES OF THE WEEK (QUOTED VERBATIM FROM THIS ISSUE)", 27, "sans", True, OLIVE)
quotes = [
    ("До Нового года — десять дней", "The countdown has begun.", "Page 1"),
    ("Главная ёлка будет стоять до 20 января", "Decorating finishes on 22 December.", "Page 1"),
    ("Каникулы начнутся 31 декабря", "Eleven days of rest.", "Page 2"),
    ("Билеты в Большой — только именные", "The ticket is in your name.", "Page 3"),
    ("Чемпионат России закончился 20 декабря", "The skaters competed in Chelyabinsk.", "Page 4"),
    ("Поезд Деда Мороза едет по стране", "65 cities in two months.", "Page 5"),
    ("Один салат — два разных чека", "The methods count differently.", "Page 6"),
    ("Слово года — нишевый", "A word for a small group.", "Page 7"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 140
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2420
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "СЛЕДУЮЩАЯ НЕДЕЛЯ (VOL.10)　NEXT ISSUE (VOL.10)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Новый год 31 декабря и «Чебурашка 3» в кино 1 января. «Песня года» по телевизору 1 и 2 января. Рождество 7 января, старый Новый год 14 января — и ваши письма. До понедельника!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-yazyk.svg")
print("P7 saved, exercises so far:", len(REG))
