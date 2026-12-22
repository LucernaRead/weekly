# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · ЯЗЫК (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("ЯЗЫК　LÍNGUA", "Lucerna", "Три уровня, три темы")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　ПОЛНОЧЬ И ПОЛДЕНЬ", 24)
a.para("Два похожих слова: полночь — 00:00, середина ночи; полдень — 12:00, середина дня. Примеры: «В полночь бьют куранты!», «В полдень мы обедаем».", 21.5)
a.para("А ещё: куранты — часы на башне Кремля; обещание — слово, которое дают себе. «Загадай желание в полночь!», «Моё обещание — читать каждый день».", 21.5)
a.bridge("полночь meia-noite, 00:00 · полдень meio-dia, 12:00.")
a.ex("A2", "Completar", "полночь", "полночь = meia-noite, 00:00",
     "В ___ бьют куранты!", instr="Complete", size=20.5, gap=10)
a.ex("A2", "Completar", "полдень", "полдень = meio-dia, 12:00",
     "В ___ мы обедаем.", instr="Complete", size=20.5, gap=10)
a.ex("A2", "Escolha", "A", "обещание = uma promessa a si mesmo",
     "«Обещание» значит... A. слово, которое дают себе · B. часы на башне · C. середина дня", size=20.5, gap=10)
a.ex("A2", "Completar", "куранты", "куранты = o relógio da torre do Kremlin",
     "В полночь бьют ___!", instr="Complete", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　ХОЧУ, МЕЧТАЮ, ОБЕЩАЮ", 24)
b.para("Три глагола о будущем. «Я хочу» + вещь: хочу книгу. «Я мечтаю» + глагол: мечтаю летать. «Я обещаю» + глагол: обещаю читать каждый день.", 21.5)
b.para("В письме Деду Морозу все три глагола рядом: «Я хочу коньки. Я мечтаю кататься быстро. Я обещаю тренироваться каждую неделю».", 21.5)
b.bridge("хочу + uma coisa · мечтаю e обещаю + verbo.")
b.ex("B1", "Completar", "хочу", "хотеть → хочу",
     "Я ___ новую книгу. (хотеть)", instr="Complete", size=20.5, gap=10)
b.ex("B1", "Completar", "мечтаю", "мечтать → мечтаю",
     "Я ___ уметь летать. (мечтать)", instr="Complete", size=20.5, gap=10)
b.ex("B1", "Escolha", "A", "обещаю + verbo",
     "«Я обещаю...» — дальше нужен... A. глагол · B. только вещь · C. дата", size=20.5, gap=10)
b.ex("B1", "Completar", "обещаю", "обещать → обещаю",
     "Я ___ читать по-русски каждый день. (обещать)", instr="Complete", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　ВЫХОДНОЙ И ПРАЗДНИК", 24)
c.para("«Выходной» и «праздник» — не одно и то же. Праздник — особая дата в календаре, например 1 января. Выходной — день без работы: 31 декабря 2026 года — выходной, потому что день отдыха перенесли.", 21.5)
c.para("Поэтому 30 декабря рабочий день не короче обычного: перед праздником день короче, а перед перенесённым выходным — нет. А 7 января — Рождество, настоящий праздник и выходной одновременно.", 21.5)
c.bridge("праздник uma data especial, um feriado · выходной um dia sem trabalho.")
c.ex("B2", "Completar", "выходной", "31 de dezembro é dia de folga",
     "31 декабря — ___, а не праздник в календаре.", instr="Complete", size=20.5, gap=10)
c.ex("B2", "Completar", "праздник", "1 de janeiro é feriado",
     "1 января — настоящий ___.", instr="Complete", size=20.5, gap=10)
c.ex("B2", "Escolha", "A", "o dia de descanso foi transferido",
     "Почему 31 декабря — выходной? A. День отдыха перенесли · B. Это день рождения Деда Мороза · C. Так всегда было", size=20.5, gap=10)
c.ex("B2", "Completar", "короче", "короткий → короче (mais curto)",
     "30 декабря день не ___ обычного. (короткий)", instr="Complete", size=20.5, gap=10)
c.end_report()

# --- Morozko image in the dead space below the A2/B1/B2 columns ---
ix7 = COLX[0]
iw7 = 2 * CW + GUT
image(p, "morozko.jpg", ix7, 1370, iw7, 280)
cy7 = caption(p, ix7, 1370 + 280, iw7, "Morozko: uma ilustração de Ivan Bilibin, de 1932. Um conto de inverno para o Ano Novo.",
              "Ilustração: Ivan Bilibin — domínio público (Wikimedia Commons)")
print("P7 morozko ends", cy7)

bx = COLX[3]
errs = [
    ("«Поздравляю с Новый год!»", "→ Творительный падеж: «С Новым годом!»", "«С Новым годом», e não «с Новый год»: o caso instrumental."),
    ("«Новый год встречают в полдень»", "→ Новый год встречают в полночь, 00:00.", "Полдень é o meio-dia, 12:00; полночь é a meia-noite, 00:00."),
    ("«Я обещаю книгу»", "→ «Обещаю» + глагол: «обещаю читать».", "Depois de «обещаю» é preciso um verbo."),
    ("«Каникулы начнётся завтра»", "→ Каникулы — множественное число: «начнутся».", "«Каникулы начнутся» — o verbo está no plural."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ОШИБКИ　CLÍNICA DE ERROS", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "«обещание» — слово, которое дают себе или другим. «Моё обещание — читать каждый день.»"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("O verbo: обещать — я обещаю, ты обещаешь.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "СЛОВО　PALAVRA DA SEMANA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "O verbo: обещать — я обещаю, ты обещаешь.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt1 = "«Я катаюсь на коньках и жду каникул!» — А. (пример от редакции)"
lt2 = "«Я играю в игры и спрашиваю у «Алисы» рецепт оливье.» — Б. (пример от редакции)"
disc = "Sem cartas verdadeiras: exemplos da redação. Promessa: VOL.11."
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
p.text(MX, fy + 24, "ФРАЗЫ НЕДЕЛИ　FRASES DA SEMANA (palavra por palavra deste número)", 27, "sans", True, OLIVE)
quotes = [
    ("Сначала полночь наступит на Камчатке", "O Ano Novo viaja de leste para oeste.", "Página 1"),
    ("Последним Новый год встретит Калининград", "Onze fusos horários — dez horas.", "Página 1"),
    ("1 января город просыпается поздно", "O museu abre às 14:00.", "Página 2"),
    ("Четыре сказки в один день", "Cinema para toda a família a 1 de janeiro.", "Página 3"),
    ("Главное — не скорость, а слово, которое вы дали себе", "A corrida das promessas na manhã de 1 de janeiro.", "Página 4"),
    ("Пять миллионов писем", "O que pedem ao Pai Gelo.", "Página 5"),
    ("Одна ночь — а даты в разных городах в один момент разные", "A meia-noite atravessa o país durante dez horas.", "Página 6"),
    ("В письме Деду Морозу все три глагола рядом", "Quero, sonho, prometo.", "Página 7"),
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
