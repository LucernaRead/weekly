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
a.head("A2　ПОЛНОЧЬ И ПОЛДЕНЬ", 24)
a.para("Два похожих слова: полночь — 00:00, середина ночи; полдень — 12:00, середина дня. Примеры: «В полночь бьют куранты!», «В полдень мы обедаем».", 21.5)
a.para("А ещё: куранты — часы на башне Кремля; обещание — слово, которое дают себе. «Загадай желание в полночь!», «Моё обещание — читать каждый день».", 21.5)
a.bridge("полночь midnight, 00:00 · полдень midday, 12:00.")
a.ex("A2", "Sentence completion", "полночь", "полночь = midnight, 00:00",
     "В ___ бьют куранты!", instr="Fill in", size=20.5, gap=10)
a.ex("A2", "Sentence completion", "полдень", "полдень = midday, 12:00",
     "В ___ мы обедаем.", instr="Fill in", size=20.5, gap=10)
a.ex("A2", "Multiple choice", "A", "обещание = a promise to yourself",
     "«Обещание» значит... A. слово, которое дают себе · B. часы на башне · C. середина дня", size=20.5, gap=10)
a.ex("A2", "Sentence completion", "куранты", "куранты = the Kremlin tower clock",
     "В полночь бьют ___!", instr="Fill in", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　ХОЧУ, МЕЧТАЮ, ОБЕЩАЮ", 24)
b.para("Три глагола о будущем. «Я хочу» + вещь: хочу книгу. «Я мечтаю» + глагол: мечтаю летать. «Я обещаю» + глагол: обещаю читать каждый день.", 21.5)
b.para("В письме Деду Морозу все три глагола рядом: «Я хочу коньки. Я мечтаю кататься быстро. Я обещаю тренироваться каждую неделю».", 21.5)
b.bridge("хочу + a thing · мечтаю and обещаю + a verb.")
b.ex("B1", "Sentence completion", "хочу", "хотеть → хочу",
     "Я ___ новую книгу. (хотеть)", instr="Fill in", size=20.5, gap=10)
b.ex("B1", "Sentence completion", "мечтаю", "мечтать → мечтаю",
     "Я ___ уметь летать. (мечтать)", instr="Fill in", size=20.5, gap=10)
b.ex("B1", "Multiple choice", "A", "обещаю + a verb",
     "«Я обещаю...» — дальше нужен... A. глагол · B. только вещь · C. дата", size=20.5, gap=10)
b.ex("B1", "Sentence completion", "обещаю", "обещать → обещаю",
     "Я ___ читать по-русски каждый день. (обещать)", instr="Fill in", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　ВЫХОДНОЙ И ПРАЗДНИК", 24)
c.para("«Выходной» и «праздник» — не одно и то же. Праздник — особая дата в календаре, например 1 января. Выходной — день без работы: 31 декабря 2026 года — выходной, потому что день отдыха перенесли.", 21.5)
c.para("Поэтому 30 декабря рабочий день не короче обычного: перед праздником день короче, а перед перенесённым выходным — нет. А 7 января — Рождество, настоящий праздник и выходной одновременно.", 21.5)
c.bridge("праздник a special date, a holiday · выходной a day off work.")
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
cy7 = caption(p, ix7, 1370 + 280, iw7, "Morozko: an illustration by Ivan Bilibin, 1932. A winter fairy tale for the New Year.",
              "Illustration: Ivan Bilibin — public domain (Wikimedia Commons)")
print("P7 morozko ends", cy7)

bx = COLX[3]
errs = [
    ("«Поздравляю с Новый год!»", "→ Творительный падеж: «С Новым годом!»", "«С Новым годом», not «с Новый год»: the instrumental case."),
    ("«Новый год встречают в полдень»", "→ Новый год встречают в полночь, 00:00.", "Полдень is 12:00, midday; полночь is 00:00, midnight."),
    ("«Я обещаю книгу»", "→ «Обещаю» + глагол: «обещаю читать».", "After «обещаю» you need a verb."),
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
wt = "«обещание» — слово, которое дают себе или другим. «Моё обещание — читать каждый день.»"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("The verb: обещать — я обещаю, ты обещаешь.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "СЛОВО　WORD OF THE WEEK", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "The verb: обещать — я обещаю, ты обещаешь.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt1 = "«Я катаюсь на коньках и жду каникул!» — А. (пример от редакции)"
lt2 = "«Я играю в игры и спрашиваю у «Алисы» рецепт оливье.» — Б. (пример от редакции)"
disc = "No real letters yet: editorial examples. The promise: VOL.11."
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
p.text(MX, fy + 24, "ФРАЗЫ НЕДЕЛИ　PHRASES OF THE WEEK (word for word from this issue)", 27, "sans", True, OLIVE)
quotes = [
    ("Сначала полночь наступит на Камчатке", "The New Year travels from east to west.", "Page 1"),
    ("Последним Новый год встретит Калининград", "Eleven time zones — ten hours.", "Page 1"),
    ("1 января город просыпается поздно", "The museum opens at 14:00.", "Page 2"),
    ("Четыре сказки в один день", "Cinema for the whole family on 1 January.", "Page 3"),
    ("Главное — не скорость, а слово, которое вы дали себе", "The promise run on the morning of 1 January.", "Page 4"),
    ("Пять миллионов писем", "What people ask Ded Moroz for.", "Page 5"),
    ("Одна ночь — а даты в разных городах в один момент разные", "Midnight crosses the country for ten hours.", "Page 6"),
    ("В письме Деду Морозу все три глагола рядом", "I want, I dream, I promise.", "Page 7"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 140
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2420
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "СЛЕДУЮЩАЯ НЕДЕЛЯ (VOL.11)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Рождество в четверг, 7 января, и закрытие новогодней столицы в Вологде 9 января. Каникулы закончатся 10 января, 11 января — снова на работу и в школу. Старый Новый год — 14 января. И ваши письма. До понедельника!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-yazyk.svg")
print("P7 saved, exercises so far:", len(REG))
