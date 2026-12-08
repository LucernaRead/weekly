# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · ЯЗЫК (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("ЯЗЫК　LENGUA", "Lucerna", "Три уровня, три темы")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　ЗИМА В СЛОВАХ", 24)
a.para("Слова недели: каток — ледяная площадка; метель — сильный снег с ветром; сугроб — большая куча снега. Примеры: «Пойдём на каток!», «Метель — не страшно, дома тепло!»", 21.5)
a.para("А ещё: ёлка — новогоднее дерево; мандарин — зимний фрукт; Дед Мороз — главный герой Нового года. «Наряжаем ёлку!», «Загадай желание!»", 21.5)
a.bridge("каток una pista de hielo · метель nieve con viento.")
a.ex("A2", "Completar", "каток", "каток = pista de hielo",
     "Пойдём на ___!", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Completar", "метель", "метель = nieve con viento",
     "На улице ___: снег и ветер!", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Opción múltiple", "A", "сугроб = un gran montón de nieve",
     "«Сугроб» значит... A. большая куча снега · B. ледяная площадка · C. зимний фрукт", size=20.5, gap=10)
a.ex("A2", "Completar", "мандарин", "мандарин = una fruta de invierno",
     "Зимний фрукт — ___.", instr="Completa", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　КАТАТЬСЯ И НАРЯЖАТЬ", 24)
b.para("Глаголы недели: кататься на коньках — ехать по льду; кататься с горки — ехать вниз по снегу; наряжать ёлку — вешать игрушки. «Катаемся на коньках!»", 21.5)
b.para("«Загадывать желание» — думать о мечте под Новый год. Запомните: кататься — несовершенный вид, а покататься — совершенный.", 21.5)
b.bridge("кататься ir por el hielo o la nieve · наряжать colgar los adornos.")
b.ex("B1", "Completar", "кататься", "кататься = ir por el hielo",
     "Мы любим ___ на коньках. (кататься)", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Completar", "наряжать", "наряжать = colgar los adornos",
     "Дети любят ___ ёлку. (наряжать)", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Opción múltiple", "A", "загадать желание = pensar en un sueño",
     "«Загадать желание» значит... A. подумать о мечте · B. купить подарок · C. пойти на каток", size=20.5, gap=10)
b.ex("B1", "Completar", "загадала", "загадать → загадала",
     "Она ___ желание под Новый год. (загадать)", instr="Completa", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　ЖЕЛАНИЕ: ВИД ГЛАГОЛА", 24)
c.para("«Загадывать» — несовершенный вид: действие идёт сейчас. «Загадать» — совершенный вид: действие сделано. «Я загадываю желание каждый год!»", 21.5)
c.para("А ещё: «Дед Мороз» — именительный падеж, «у Деда Мороза» — родительный. Запомните: «подарок от Деда Мороза», «письмо Деду Морозу» — дательный падеж.", 21.5)
c.bridge("загадывать el proceso · загадать el resultado.")
c.ex("B2", "Completar", "Загадываю", "загадывать → загадываю",
     "Я ___ желание каждый год. (загадывать)", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Completar", "загадал", "загадать → загадал",
     "Я ___ желание — и оно сбылось! (загадать)", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Opción múltiple", "A", "el aspecto perfectivo",
     "«Я загадал желание» — это... A. совершенный вид · B. несовершенный вид · C. будущее время", size=20.5, gap=10)
c.ex("B2", "Completar", "Деду Морозу", "el caso dativo",
     "Письмо ___: «Хочу коньки!» (Дед Мороз)", instr="Completa", size=20.5, gap=10)
c.end_report()

# --- Pushkin image in the dead space below the A2/B1/B2 columns ---
ix7 = COLX[0]
iw7 = 2 * CW + GUT
image(p, "pushkin.jpg", ix7, 1200, iw7, 280)
cy7 = caption(p, ix7, 1200 + 280, iw7, "Александр Пушкин: портрет Ореста Кипренского, 1827 год. Пушкин — создатель современного русского литературного языка.",
              "Картина: Орест Кипренский — общественное достояние (Wikimedia Commons)")
print("P7 pushkin ends", cy7)

bx = COLX[3]
errs = [
    ("«Поздравляю с 17 декабрь!»", "→ Родительный падеж: «с 17 декабря».", "Las fechas van en genitivo: «17 декабря»."),
    ("«Идём на катке»", "→ «На каток» — куда? «Идём на каток!»", "«На каток» — ¿adónde? «На катке» — ¿dónde?"),
    ("«Он катается на коньки»", "→ Творительный падеж: «на коньках».", "«На коньках», y no «на коньки»."),
    ("«В Челябинск пройдёт чемпионат»", "→ Порядок слов: «Чемпионат пройдёт в Челябинске».", "«Чемпионат» es el sujeto, va al principio."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ОШИБКИ　ERRORES", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "«метель» — сильный снег с ветром. «Метель — не страшно, дома тепло!»"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("«Метель» viene de «мести»: la nieve barre como con una escoba.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "СЛОВО　LA PALABRA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "«Метель» viene de «мести»: la nieve barre como con una escoba.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt1 = "«Я катаюсь на коньках на ВДНХ!» — А. (пример от редакции)"
lt2 = "«Я играю в GTA VI и спрашиваю у «Алисы» рецепт борща.» — Б. (пример от редакции)"
disc = "No ha llegado ninguna carta real: aquí hay ejemplos de la redacción. La promesa queda para el VOL.9."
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
p.text(MX, fy + 24, "ФРАЗЫ НЕДЕЛИ (дословно из статей этого номера)　FRASES DE LA SEMANA (CITADAS AL PIE DE LA LETRA)", 27, "sans", True, OLIVE)
quotes = [
    ("Чемпионат России пройдёт в Челябинске", "La gran cita de la temporada, en Cheliábinsk.", "Страница 1"),
    ("17 декабря — день большого кино", "Tres películas y un ballet en un día.", "Страница 1"),
    ("Квест пройдёт на 34 площадках", "Una búsqueda navideña por toda la ciudad.", "Страница 2"),
    ("«Щелкунчик» идёт в Большом с 17 декабря", "El gran ballet de Año Nuevo.", "Страница 3"),
    ("Корнев выиграл три золота", "Tres victorias del nadador en Pekín.", "Страница 4"),
    ("Овечкин забил в Калгари", "El gol tan esperado de la leyenda.", "Страница 4"),
    ("«Зима в Простоквашино» выходит 17 декабря", "Matroskin y Sharik juntos de nuevo.", "Страница 5"),
    ("Нейросеть нашла палладий", "Un programa inteligente para los químicos.", "Страница 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 140
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2420
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "СЛЕДУЮЩАЯ НЕДЕЛЯ (VOL.9)　LA PRÓXIMA SEMANA (VOL.9)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Рождество 25 декабря и Новый год. «Чебурашка 3» в кино 1 января. «Песня года» по телевизору 1 и 2 января. Зимние каникулы — и ваши письма. До понедельника!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-yazyk.svg")
print("P7 saved, exercises so far:", len(REG))
