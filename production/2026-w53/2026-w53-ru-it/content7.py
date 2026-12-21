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
a.head("A2　ПОЛНОЧЬ И ПОЛДЕНЬ", 24)
a.para("Два похожих слова: полночь — 00:00, середина ночи; полдень — 12:00, середина дня. Примеры: «В полночь бьют куранты!», «В полдень мы обедаем».", 21.5)
a.para("А ещё: куранты — часы на башне Кремля; обещание — слово, которое дают себе. «Загадай желание в полночь!», «Моё обещание — читать каждый день».", 21.5)
a.bridge("полночь mezzanotte, 00:00 · полдень mezzogiorno, 12:00.")
a.ex("A2", "Completa la frase", "полночь", "полночь = mezzanotte, 00:00",
     "В ___ бьют куранты!", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Completa la frase", "полдень", "полдень = mezzogiorno, 12:00",
     "В ___ мы обедаем.", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Scelta multipla", "A", "обещание = una promessa a se stessi",
     "«Обещание» значит... A. слово, которое дают себе · B. часы на башне · C. середина дня", size=20.5, gap=10)
a.ex("A2", "Completa la frase", "куранты", "куранты = l’orologio della torre del Cremlino",
     "В полночь бьют ___!", instr="Completa", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　ХОЧУ, МЕЧТАЮ, ОБЕЩАЮ", 24)
b.para("Три глагола о будущем. «Я хочу» + вещь: хочу книгу. «Я мечтаю» + глагол: мечтаю летать. «Я обещаю» + глагол: обещаю читать каждый день.", 21.5)
b.para("В письме Деду Морозу все три глагола рядом: «Я хочу коньки. Я мечтаю кататься быстро. Я обещаю тренироваться каждую неделю».", 21.5)
b.bridge("хочу + una cosa · мечтаю e обещаю + un verbo.")
b.ex("B1", "Completa la frase", "хочу", "хотеть → хочу",
     "Я ___ новую книгу. (хотеть)", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Completa la frase", "мечтаю", "мечтать → мечтаю",
     "Я ___ уметь летать. (мечтать)", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Scelta multipla", "A", "обещаю + un verbo",
     "«Я обещаю...» — дальше нужен... A. глагол · B. только вещь · C. дата", size=20.5, gap=10)
b.ex("B1", "Completa la frase", "обещаю", "обещать → обещаю",
     "Я ___ читать по-русски каждый день. (обещать)", instr="Completa", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　ВЫХОДНОЙ И ПРАЗДНИК", 24)
c.para("«Выходной» и «праздник» — не одно и то же. Праздник — особая дата в календаре, например 1 января. Выходной — день без работы: 31 декабря 2026 года — выходной, потому что день отдыха перенесли.", 21.5)
c.para("Поэтому 30 декабря рабочий день не короче обычного: перед праздником день короче, а перед перенесённым выходным — нет. А 7 января — Рождество, настоящий праздник и выходной одновременно.", 21.5)
c.bridge("праздник una data speciale, una festa · выходной un giorno senza lavoro.")
c.ex("B2", "Completa la frase", "выходной", "il 31 dicembre è un giorno libero",
     "31 декабря — ___, а не праздник в календаре.", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Completa la frase", "праздник", "il 1° gennaio è una festa",
     "1 января — настоящий ___.", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Scelta multipla", "A", "il giorno di riposo è stato spostato",
     "Почему 31 декабря — выходной? A. День отдыха перенесли · B. Это день рождения Деда Мороза · C. Так всегда было", size=20.5, gap=10)
c.ex("B2", "Completa la frase", "короче", "короткий → короче (più corto)",
     "30 декабря день не ___ обычного. (короткий)", instr="Completa", size=20.5, gap=10)
c.end_report()

# --- Morozko image in the dead space below the A2/B1/B2 columns ---
ix7 = COLX[0]
iw7 = 2 * CW + GUT
image(p, "morozko.jpg", ix7, 1370, iw7, 280)
cy7 = caption(p, ix7, 1370 + 280, iw7, "Morozko: un’illustrazione di Ivan Bilibin, 1932. Una fiaba d’inverno per l’anno nuovo.",
              "Illustrazione: Ivan Bilibin — pubblico dominio (Wikimedia Commons)")
print("P7 morozko ends", cy7)

bx = COLX[3]
errs = [
    ("«Поздравляю с Новый год!»", "→ Творительный падеж: «С Новым годом!»", "«С Новым годом», non «с Новый год»: il caso strumentale."),
    ("«Новый год встречают в полдень»", "→ Новый год встречают в полночь, 00:00.", "Полдень è mezzogiorno, le 12:00; полночь è mezzanotte, le 00:00."),
    ("«Я обещаю книгу»", "→ «Обещаю» + глагол: «обещаю читать».", "Dopo «обещаю» serve un verbo."),
    ("«Каникулы начнётся завтра»", "→ Каникулы — множественное число: «начнутся».", "«Каникулы начнутся»: il verbo è al plurale."),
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
wt = "«обещание» — слово, которое дают себе или другим. «Моё обещание — читать каждый день.»"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Il verbo: обещать — я обещаю, ты обещаешь.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "СЛОВО　LA PAROLA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Il verbo: обещать — я обещаю, ты обещаешь.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt1 = "«Я катаюсь на коньках и жду каникул!» — А. (пример от редакции)"
lt2 = "«Я играю в игры и спрашиваю у «Алисы» рецепт оливье.» — Б. (пример от редакции)"
disc = "Nessuna lettera vera finora: esempi della redazione. La promessa: VOL.11."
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
    ("Сначала полночь наступит на Камчатке", "L’anno nuovo viaggia da est a ovest.", "Pagina 1"),
    ("Последним Новый год встретит Калининград", "Undici fusi orari — dieci ore.", "Pagina 1"),
    ("1 января город просыпается поздно", "Il museo apre alle 14:00.", "Pagina 2"),
    ("Четыре сказки в один день", "Cinema per tutta la famiglia il 1° gennaio.", "Pagina 3"),
    ("Главное — не скорость, а слово, которое вы дали себе", "La corsa delle promesse la mattina del 1° gennaio.", "Pagina 4"),
    ("Пять миллионов писем", "Che cosa si chiede a Ded Moroz.", "Pagina 5"),
    ("Одна ночь — а даты в разных городах в один момент разные", "La mezzanotte attraversa il paese per dieci ore.", "Pagina 6"),
    ("В письме Деду Морозу все три глагола рядом", "Voglio, sogno, prometto.", "Pagina 7"),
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
