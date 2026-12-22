# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · TAAL (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("TAAL　Язык", "De Lucerna", "Язык в фокусе　Drie niveaus, drie gereedschappen　Три уровня, три инструмента")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　OUD-EN-NIEUWWOORDEN", 24)
a.para("Drie woorden van deze week. De oliebol: een ronde bol van deeg met poedersuiker. «Op oudejaarsdag eten we oliebollen.» Sterretjes: klein vuurwerk dat vonken geeft. «Sterretjes mogen nog wel.» En de Nieuwjaarsduik: op 1 januari de koude zee in. «Om 12:00 uur is de Nieuwjaarsduik.»", 21.5)
a.bridge("de oliebol — олибол (пончик); sterretjes — бенгальские огни; de Nieuwjaarsduik — новогодний заплыв.")
a.ex("A2", "Дополните предложение", "oliebollen", "oliebollen = олиболлены (пончики)",
     "Op oudejaarsdag eten we ___ met poedersuiker.", instr="Заполните пропуск", size=20.5, gap=6)
a.ex("A2", "Дополните предложение", "sterretjes", "sterretjes = бенгальские огни",
     "Klein vuurwerk met vonken heet ___.", instr="Заполните пропуск", size=20.5, gap=6)
a.ex("A2", "Выбор ответа", "B", "Новогодний заплыв — 1 января в полдень",
     "De Nieuwjaarsduik is op... A. 31 december om middernacht · B. 1 januari om 12:00 uur · C. 3 januari om 21:00 uur", size=20.5, gap=6)
a.head("AFTELLEN TOT MIDDERNACHT", 24)
a.para("Aftellen is terugtellen: tien, negen, acht … drie, twee, één — gelukkig nieuwjaar! Om middernacht begint het nieuwe jaar. In Rotterdam en Amsterdam kijken mensen naar de show; thuis kijk je naar de klok en naar het laatste liedje van de Top 2000.", 21.5)
a.ex("A2", "Выбор ответа", "C", "Обратный отсчёт — от десяти до одного",
     "Aftellen gaat van... A. één naar tien · B. tien naar twintig · C. tien naar één", size=20.5, gap=6)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　MOGEN EN MOETEN", 24)
b.para("Met mogen zeg je wat kan of mag: «Sterretjes mogen nog wel.» «Je mag vanaf 12 jaar F1-vuurwerk kopen.» Met moeten zeg je wat nodig is: «Je moet carbidschieten vooraf melden.» En met kunnen zeg je wat mogelijk is: «De burgemeester kan een ontheffing geven.»", 21.5)
b.para("Let op de vorm: ik mag, jij mag, hij mag, wij mogen. Ik moet, jij moet, wij moeten. Ik kan, jij kunt of kan, wij kunnen. Het tweede werkwoord staat als infinitief aan het einde: «Je mag sterretjes afsteken.»", 21.5)
b.bridge("mogen — можно (разрешение); moeten — должен; kunnen — мочь. Второй глагол — инфинитив в конце предложения.")
b.ex("B1", "Дополните предложение", "mogen", "wij + mogen",
     "Wij ___ sterretjes afsteken, maar geen pijlen. (mogen)", instr="Заполните пропуск", size=20.5, gap=10)
b.ex("B1", "Дополните предложение", "moet", "je + moet",
     "Je ___ carbidschieten vooraf melden. (moeten)", instr="Заполните пропуск", size=20.5, gap=10)
b.ex("B1", "Дополните предложение", "kan", "de burgemeester + kan",
     "De burgemeester ___ een ontheffing geven. (kunnen)", instr="Заполните пропуск", size=20.5, gap=10)
b.ex("B1", "Выбор ответа", "A", "Форма mogen при wij — mogen",
     "«Wij ___ naar de show kijken.» A. mogen · B. mag · C. magt", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　INVERSIE NA TIJD", 24)
c.para("Begint de zin met een tijd, dan komt het werkwoord op de tweede plaats en het onderwerp erna: «Op 31 december eten we oliebollen.» «Om middernacht begint het nieuwe jaar.» «Zaterdag kijken wij naar Wie is de Mol?»", 21.5)
c.para("Niet: «Op 31 december we eten oliebollen.» Maar: «Op 31 december eten we oliebollen.» Het werkwoord blijft altijd op plaats twee — dat is de regel van de Nederlandse zin.", 21.5)
c.bridge("Если предложение начинается со времени, глагол второй, подлежащее после него: Op 31 december eten we…", w=370)
c.ex("B2", "Дополните предложение", "eten", "Настоящее от eten: eten we",
     "Op 31 december ___ (eten) we oliebollen.", instr="Заполните пропуск", size=20.5, gap=10)
c.ex("B2", "Дополните предложение", "begint", "Настоящее от beginnen: begint",
     "Om middernacht ___ (beginnen) het nieuwe jaar.", instr="Заполните пропуск", size=20.5, gap=10)
c.ex("B2", "Дополните предложение", "kijken", "Настоящее от kijken: kijken wij",
     "Zaterdag ___ (kijken) wij naar «Wie is de Mol?».", instr="Заполните пропуск", size=20.5, gap=10)
c.ex("B2", "Выбор ответа", "B", "Время в начале — глагол на втором месте",
     "In «Op 1 januari duiken wij de zee in» staat het werkwoord... A. aan het einde · B. op de tweede plaats · C. op de eerste plaats", size=20.5, gap=10)
c.end_report()

# ---- col 3: pas op + het woord + brieven ----
bx = COLX[3]
errs = [
    ("«Ik mag geen vuurpijlen afsteken niet.»", "→ Eén keer «niet» is genoeg: «Ik mag geen vuurpijlen afsteken.»", "geen уже отрицание — niet добавлять не нужно."),
    ("«Op 31 december we eten oliebollen.»", "→ «Op 31 december eten we oliebollen.» (werkwoord op plaats twee)", "Время в начале, глагол второй: eten we."),
    ("«Ik kijk naar Wie is de Mol?»", "→ Dat klopt! Kijken doe je naar een programma.", "После kijken — naar: kijken naar tv."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 192
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "PAS OP!　Типичные ошибки", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 18
wt = "«sterretjes» betekent: klein F1-vuurwerk dat vonken geeft. Het mag het hele jaar door, vanaf 12 jaar."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("sterretjes = бенгальские огни: маленький фейерверк F1, можно круглый год, с 12 лет.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "HET WOORD　Слово недели", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "sterretjes = бенгальские огни: маленький фейерверк F1, можно круглый год, с 12 лет.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 18
lt = "«Hallo! Ik ben Joris en ik leer Nederlands. Op oudejaarsavond eet ik oliebollen en kijk ik naar de conference. Om middernacht tel ik af: tien, negen, acht … gelukkig nieuwjaar!» — Joris (voorbeeldbrief van de redactie)"
dt_nl = "Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.11."
dt_zh = "Настоящих писем нет: печатаем пример; обещание — на VOL.11."
dt_zh_w = CW - 32
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(dt_nl, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(dt_zh, "sans", False, 20, dt_zh_w)) * 29 + 10 + len(wrap("Пример, а не настоящее письмо. Присылайте тексты — VOL.11!", "sans", False, 20, CW - 44)) * 29 + 34 + 50
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "BRIEVEN VAN LEZERS", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, dt_nl, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, dt_zh, 20, "sans", False, GREY, dt_zh_w, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Пример, а не настоящее письмо. Присылайте тексты — VOL.11!", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- P7 photo ----
ix7, iw7 = span_x(0, 2)
image(p, "poes-oliebollen.jpg", ix7, 1580, iw7, 240)
cy7 = caption(p, ix7, 1820, iw7, "Een poes bij de oliebollen en de wekker (archiefbeeld). Aftellen tot middernacht — ook de poes wacht mee.",
              "Foto: Hans Peters / Anefo, Nationaal Archief — CC0")
print("P7 photo ends", cy7)

# ---- zinnen van de week (verbatim from this issue) ----
fy = 1951
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ZINNEN VAN DE WEEK　Предложения недели (дословно из статей этого выпуска)", 27, "sans", True, OLIVE)
quotes = [
    ("«Dit jaar steekt Nederland zelf geen vuurwerk af.»", "В этом году Нидерланды сами фейерверки не запускают.", "Pagina 1"),
    ("«Sterretjes mogen, pijlen niet.»", "Бенгальские огни можно, а ракеты-фейерверки нельзя.", "Pagina 1"),
    ("«Op 30 en 31 december staat er een lange rij bij de oliebollenkraam en bij de bakker.»", "30 и 31 декабря у палаток с олиболленами и у пекаря — длинные очереди.", "Pagina 2"),
    ("«Eén cabaretier staat alleen op het podium en vertelt grappen over het hele jaar.»", "Один артист кабаре стоит на сцене и шутит про весь год.", "Pagina 3"),
    ("«Maandag 28 december is de finaledag van het NK Allround & Sprint in Thialf in Heerenveen.»", "28 декабря, понедельник: день финалов NK Allround & Sprint, Thialf, Херенвен.", "Pagina 4"),
    ("«Zaterdag 2 januari om 20:30 uur begint op NPO 1 het 27e seizoen van «Wie is de Mol?».»", "В субботу, 2 января, в 20:30 на NPO 1 начинается 27-й сезон «Wie is de Mol?».", "Pagina 5"),
    ("«Alleen F1 mag nog: sterretjes, knalerwten, trektouwtjes en kleine fonteintjes, het hele jaar door en vanaf 12 jaar.»", "Разрешена только категория F1: бенгальские огни, хлопающие горошины, хлопушки на шнурке и маленькие фонтанчики — круглый год и с 12 лет.", "Pagina 6"),
    ("«Klein beginnen werkt beter dan groot beloven.»", "Начинать с малого лучше, чем давать большие обещания.", "Pagina 5"),
]
colw = (RIGHT - MX - GUT) // 2
col_y = [fy + 66, fy + 66]
for i, (q, cn, pg) in enumerate(quotes):
    col = i // 4
    cx = MX + col * (colw + GUT)
    yyq = p.para(cx, col_y[col] + 10, q, 21.5, "serif", False, INK, colw, 1.38)
    yyc = p.para(cx, yyq + 9, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
    col_y[col] = yyc

# ---- volgende week ----
py = 2439
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "VOLGENDE WEEK　На следующей неделе (VOL.11)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Volgende week: de school begint weer op maandag 4 januari. De Eredivisie start weer op vrijdag 8 januari, en op dezelfde dag begint het EK schaatsen in Thialf. Wij vertellen hoe de eerste oudejaarsavond zonder eigen vuurwerk was. En jullie brieven en de beste teksten van pagina 8. Tot maandag!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-taal.svg")
print("P7 saved, exercises so far:", len(REG))
