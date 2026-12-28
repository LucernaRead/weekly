# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · ЯЗЫК (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("ЯЗЫК　LINGUA", "Lucerna", "Три уровня, три темы")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　СОЧЕЛЬНИК И РОЖДЕСТВО", 24)
a.para("Два важных слова недели: сочельник — вечер 6 января, перед Рождеством; Рождество — праздник 7 января. Примеры: «В сочельник ждут первую звезду», «С Рождеством!»", 21.5)
a.para("А ещё: сочиво — блюдо в сочельник из пшеницы или риса с мёдом; колядки — песни на Святки. «Мы едим сочиво», «Дети поют колядки».", 21.5)
a.bridge("сочельник vigilia di Natale, 6 gennaio · Рождество Natale, 7 gennaio.")
a.ex("A2", "Completa la frase", "сочельник", "сочельник = vigilia di Natale, 6 gennaio",
     "В ___ ждут первую звезду.", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Completa la frase", "Рождество", "Рождество = Natale, 7 gennaio",
     "7 января — ___.", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Scelta multipla", "A", "сочиво = il piatto della vigilia",
     "«Сочиво» — это... A. блюдо в сочельник · B. песня · C. каток", size=20.5, gap=10)
a.ex("A2", "Completa la frase", "колядки", "колядки = canti degli Svyatki",
     "Дети поют ___!", instr="Completa", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　ХОЧУ, МЕЧТАЮ, ОБЕЩАЮ", 24)
b.para("Три глагола о будущем. «Я хочу» + вещь: хочу книгу. «Я мечтаю» + глагол: мечтаю летать. «Я обещаю» + глагол: обещаю читать каждый день.", 21.5)
b.para("В плане на каникулы все три глагола рядом: «Я хочу коньки. Я мечтаю кататься быстро. Я обещаю тренироваться каждую неделю».", 21.5)
b.bridge("хочу + cosa · мечтаю e обещаю + verbo.")
b.ex("B1", "Completa la frase", "хочу", "хотеть → хочу",
     "Я ___ новую книгу. (хотеть)", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Completa la frase", "мечтаю", "мечтать → мечтаю",
     "Я ___ уметь летать. (мечтать)", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Scelta multipla", "A", "обещаю + verbo",
     "«Я обещаю...» — дальше нужен... A. глагол · B. только вещь · C. дата", size=20.5, gap=10)
b.ex("B1", "Completa la frase", "обещаю", "обещать → обещаю",
     "Я ___ читать по-русски каждый день. (обещать)", instr="Completa", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　СТАРЫЙ НОВЫЙ ГОД", 24)
c.para("Почему Рождество в России 7 января, а не 25 декабря? Церковь живёт по старому, юлианскому календарю, а страна с 1918 года — по новому. Разница — тринадцать дней: церковное 25 декабря — это наше 7 января.", 21.5)
c.para("Отсюда и Старый Новый год в ночь с 13 на 14 января: Новый год по старому стилю. На столе часто вареники с сюрпризом: сахар — к сладкой жизни, монетка — к деньгам, нитка — к дороге. Ёлка во многих домах стоит до этого дня.", 21.5)
c.bridge("старый стиль vecchio stile, calendario giuliano · сюрприз sorpresa nascosta dentro.")
c.ex("B2", "Completa la frase", "тринадцать", "la differenza è di 13 giorni",
     "Разница календарей — ___ дней.", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Completa la frase", "14", "14 gennaio",
     "Старый Новый год — ___ января.", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Scelta multipla", "A", "la Chiesa segue il vecchio calendario",
     "Почему Рождество 7 января? A. Церковь живёт по старому календарю · B. Так решил Дед Мороз · C. В декабре холоднее", size=20.5, gap=10)
c.ex("B2", "Completa la frase", "сладкой", "lo zucchero significa vita dolce",
     "Сахар в варенике — к ___ жизни. (сладкий)", instr="Completa", size=20.5, gap=10)
c.end_report()

# --- Morozko image in the dead space below the A2/B1/B2 columns ---
ix7 = COLX[0]
iw7 = 2 * CW + GUT
image(p, "morozko.jpg", ix7, 1370, iw7, 280)
cy7 = caption(p, ix7, 1370 + 280, iw7, "Morozko: illustrazione di Ivan Bilibin, 1932. Una fiaba invernale per Natale.",
              "Illustrazione: Ivan Bilibin — pubblico dominio (Wikimedia Commons)")
print("P7 morozko ends", cy7)

bx = COLX[3]
errs = [
    ("«Поздравляю с Рождество!»", "→ Творительный падеж: «С Рождеством!»", "«С Рождеством», non «с Рождество»: caso strumentale."),
    ("«Рождество в России 25 декабря»", "→ Рождество в России 7 января.", "La Chiesa segue il vecchio calendario."),
    ("«Я обещаю книгу»", "→ «Обещаю» + глагол: «обещаю читать».", "Dopo «обещаю» serve un verbo."),
    ("«Каникулы закончится завтра»", "→ Каникулы — множественное число: «закончатся».", "«Каникулы закончатся»: il verbo è al plurale."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ОШИБКИ　GLI ERRORI", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "«сочельник» — вечер перед Рождеством, 6 января. «В сочельник ждут первую звезду.»"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Vicino: Рождество è il 7 gennaio, gli Святки vengono dopo.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "СЛОВО　LA PAROLA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Vicino: Рождество è il 7 gennaio, gli Святки vengono dopo.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt1 = "«Я катаюсь на коньках всю неделю каникул!» — А. (пример от редакции)"
lt2 = "«Я играю в игры и спрашиваю у «Алисы» рецепт сочива.» — Б. (пример от редакции)"
disc = "Non sono arrivate lettere o temi veri: questi sono esempi della redazione. Aspettiamo le vostre lettere per il VOL.12."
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
p.text(MX, fy + 24, "ФРАЗЫ НЕДЕЛИ　FRASI DELLA SETTIMANA (parola per parola da questo numero)", 27, "sans", True, OLIVE)
quotes = [
    ("без курантов в полночь, но с ёлкой", "Una festa tranquilla di giovedì.", "Pagina 1"),
    ("Каникулы закончатся в воскресенье, 10 января", "Undici giorni di riposo.", "Pagina 1"),
    ("Город не спит — он просто живёт медленнее", "Il ritmo delle vacanze in due città.", "Pagina 2"),
    ("Сказки в кино и колядки на улице", "Cultura nella settimana di Natale.", "Pagina 3"),
    ("Хоккей без перерыва: матчи всю неделю", "La KHL gioca quasi ogni giorno.", "Pagina 4"),
    ("Каникулы школьников: последняя неделя свободы", "11 gennaio: di nuovo a scuola.", "Pagina 5"),
    ("Отдыхаем в январе больше, чем работаем", "15 giorni lavorativi e 16 giorni liberi.", "Pagina 6"),
    ("В плане на каникулы все три глагола рядом", "Voglio, sogno, prometto.", "Pagina 7"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 140
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2420
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "СЛЕДУЮЩАЯ НЕДЕЛЯ (VOL.12)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Снова на работу и в школу с понедельника, 11 января. Старый Новый год в ночь с 13 на 14 января, вареники с сюрпризом и последние колядки. А ещё — книжная ярмарка и ваши письма о коньках, играх и «Алисе». До понедельника!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-yazyk.svg")
print("P7 saved, exercises so far:", len(REG))
