# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · TAAL (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("TAAL　ЯЗЫК", "De Lucerna", "Язык в фокусе　Drie niveaus, drie gereedschappen　Три уровня, три инструмента")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　PAKJESAVONDWOORDEN", 24)
a.para("De woorden van deze week horen bij pakjesavond: pakjesavond, de surprise, het gedicht en de schoen. Pakjesavond is de avond van 5 december met de grote cadeaus. Een surprise is een cadeau in een gekke verpakking, met een gedicht erbij.", 21.5)
a.para("En de schoen: kinderen zetten 's avonds hun schoen bij de deur, met een wortel voor het paard en een verlanglijstje erin. 's Nachts komt Sinterklaas met een klein cadeautje. Onthoud ook: stemmen is kiezen — je stemt voor de Top 2000.", 21.5)
a.bridge("pakjesavond вечер подарков; de surprise сюрприз. het gedicht стихотворение; de schoen ботинок.")  # width scan (sans 20.5): default w=CW wraps to 2 clean lines (line 1 ends 。, line 2 starts het gedicht); w=400 left a leading ； on line 2.
a.ex("A2", "Дополнение предложения", "pakjesavond", "pakjesavond = вечер подарков",
     "Op 5 december is het ___.", instr="Заполните пропуск", size=20.5, gap=10)
a.ex("A2", "Дополнение предложения", "gedicht", "gedicht = стихотворение",
     "Bij een surprise hoort een ___.", instr="Заполните пропуск", size=20.5, gap=10)
a.ex("A2", "Выбор ответа", "B", "Сюрприз — подарок в забавной упаковке",
     "«De surprise» is... A. een liedje · B. een cadeau in een gekke verpakking · C. een boek", size=20.5, gap=10)
a.ex("A2", "Дополнение предложения", "schoen", "schoen = ботинок",
     "Kinderen zetten hun ___ bij de deur.", instr="Заполните пропуск", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　HET PERFECTUM", 24)
b.para("Nederlands vertelt over het verleden met het perfectum: hebben of zijn + voltooid deelwoord. Voorbeelden: «Ik heb gestemd voor de Top 2000.» «Gijs Naber heeft Stefan de Walle opgevolgd.» «Last Christmas is geklommen naar nummer 13.»", 21.5)
b.para("Let op: zijn gebruik je bij gaan, komen, klimmen en blijven — «Ik ben naar Groningen gegaan.» Het voltooid deelwoord eindigt vaak op -d of -t: gestemd, gemaakt, gekeken. Of het is onregelmatig: gezongen, gewonnen, geschreven.", 21.5)
b.bridge("gestemd проголосовал; gemaakt сделал; gekeken посмотрел; gezongen спел. Перфект говорит о том, что уже произошло.")  # v2: drops 现在 so 现在完成时 is not split across lines (orig wrapped 现在完 | 成时…). 3 lines, last line starts with 讲.
b.ex("B1", "Дополнение предложения", "heb gestemd", "Перфект stemmen: heb gestemd",
     "Ik ___ (stemmen) voor de Top 2000.", instr="Заполните пропуск", size=20.5, gap=10)
b.ex("B1", "Дополнение предложения", "heeft opgevolgd", "Перфект opvolgen: heeft opgevolgd",
     "Gijs Naber ___ (opvolgen) Stefan de Walle.", instr="Заполните пропуск", size=20.5, gap=10)
b.ex("B1", "Дополнение предложения", "is geklommen", "klimmen употребляется с zijn: is geklommen",
     "Last Christmas ___ (klimmen) naar nummer 13.", instr="Заполните пропуск", size=20.5, gap=10)
b.ex("B1", "Выбор ответа", "B", "heb gestemd — это перфект",
     "«Heb gestemd» is... A. de verleden tijd · B. het perfectum · C. de toekomst", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　ZINNEN MET ALS", 24)
c.para("Met «als» zeg je wanneer iets gebeurt, of wat er dan gebeurt: «Als het zaterdag is, is het pakjesavond.» «Als je stemt, kies je je favoriete liedjes.» De als-zin staat vooraan of achteraan; het werkwoord staat dan op de tweede plaats in de hoofdzin.", 21.5)
c.para("Voorbeeld: «Als de stembus in Groningen is, ga ik kijken.» «Ik ga kijken, als de stembus in Groningen is.» Een als-zin is geen reden — het is een voorwaarde: dit gebeurt, als dat gebeurt.", 21.5)
c.bridge("als если, когда; als het zaterdag is если суббота; als je stemt если ты голосуешь.", w=370)
c.ex("B2", "Дополнение предложения", "als", "als = если, когда",
     "___ het zaterdag is, is het pakjesavond.", instr="Заполните пропуск", size=20.5, gap=10)
c.ex("B2", "Выбор ответа", "B", "Придаточное с als выражает условие, а не вопрос",
     "«Als je stemt, kies je je favoriete liedjes» is... A. een vraag · B. een voorwaarde · C. een bevel", size=20.5, gap=10)
c.ex("B2", "Дополнение предложения", "ga", "В главном предложении после придаточного с als глагол стоит на втором месте: ga ik",
     "Als de stembus in Groningen is, ___ ik kijken.", instr="Заполните пропуск", size=20.5, gap=10)
c.ex("B2", "Дополнение предложения", "is", "zijn в конце придаточного с als: is",
     "Ik ga kijken, als de stembus in Groningen ___.", instr="Заполните пропуск", size=20.5, gap=10)
c.end_report()

# ---- col 3: pas op + het woord + brieven ----
bx = COLX[3]
errs = [
    ("«De pakjesavond speelt zaterdag.»", "→ Fout: pakjesavond is een avond, geen speler: «Pakjesavond is zaterdag.»", "Пакьесавонд — это вечер, а не игрок."),
    ("«Ik zet een schoen.»", "→ «De schoen zetten» vraagt een bezittelijk woord: «Ik zet mijn schoen.»", "Скажи mijn schoen (мой ботинок)."),
    ("«Ik heb gestemmen voor de Top 2000.»", "→ Het voltooid deelwoord is gestemd: «Ik heb gestemd.»", "Причастие stemmen: gestemd."),
    ("«Als het zaterdag is, ik blijf thuis.»", "→ Na de als-zin staat het werkwoord vooraan: «... blijf ik thuis.»", "После als глагол первый: blijf ik thuis."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 192
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "PAS OP!　РАЗБОР ОШИБОК", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 18
wt = "«pakjesavond» betekent: de avond van 5 december met de grote cadeaus."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("pakjesavond = Пакьесавонд: вечер 5 декабря, вечер больших подарков.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "HET WOORD　СЛОВО НЕДЕЛИ", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "pakjesavond = Пакьесавонд: вечер 5 декабря, вечер больших подарков.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 18
lt = "«Hallo! Ik ben Bram en ik leer Nederlands. Zaterdag is het pakjesavond: ik heb een surprise gemaakt met een gedicht van vier regels. En maandag stem ik voor de Top 2000!» — Bram (voorbeeldbrief van de redactie)"
dt_nl = "Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.7."
dt_zh = "Писем и сочинений пока нет — образец; обещание в VOL.7."
dt_zh_w = CW - 32
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(dt_nl, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(dt_zh, "sans", False, 20, dt_zh_w)) * 29 + 10 + len(wrap("Присылай свои — VOL.7!", "sans", False, 20, CW - 44)) * 29 + 34 + 50
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "BRIEVEN VAN LEZERS", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, dt_nl, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, dt_zh, 20, "sans", False, GREY, dt_zh_w, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Присылай свои — VOL.7!", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- P7 photo (W47: every page carries a public-domain image) ----
ix7, iw7 = span_x(0, 2)
image(p, "boeken.jpg", ix7, 1580, iw7, 240)
cy7 = caption(p, ix7, 1820, iw7, "Boeken in een boekwinkel. In december leest heel Nederland — en zingt mee met de Top 2000.",
              "Foto: Cristina Gottardi / Unsplash — CC0")
print("P7 photo ends", cy7)

# ---- zinnen van de week (verbatim from this issue) ----
fy = 1951
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ZINNEN VAN DE WEEK　Фразы недели (дословно из статей этого номера)", 27, "sans", True, OLIVE)
quotes = [
    ("«Op zaterdag 5 december is het pakjesavond»", "В субботу, 5 декабря, — Пакьесавонд.", "Pagina 1"),
    ("«De eerste aflevering trok 2,3 miljoen kijkers»", "Первый выпуск посмотрели 2,3 миллиона зрителей.", "Pagina 1"),
    ("«Stemmen kan tot maandag 7 december 16:00 uur»", "Голосование заканчивается в понедельник, 7 декабря, в 16:00.", "Pagina 1"),
    ("«Op 5 december pakjesavond, op 6 december de tweede advent»", "5 декабря — Пакьесавонд, 6 декабря — второе воскресенье Адвента.", "Pagina 2"),
    ("«Bovenaan staat nog steeds Babydoll van Jamie Miller»", "Babydoll Джейми Миллер по-прежнему на первом месте.", "Pagina 3"),
    ("«PSV won met 1–4 bij NEC en staat bovenaan met 29 punten»", "ПСВ выиграл на выезде у НЕК 4:1 и лидирует с 29 очками.", "Pagina 4"),
    ("«De Top 2000 Stembus rijdt een week lang door Nederland»", "Автобус для голосования Top 2000 неделю ездит по Нидерландам.", "Pagina 5"),
    ("«Een traditie leeft als mensen haar blijven vieren»", "Традиция живёт, пока люди продолжают её отмечать.", "Pagina 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 90 + (16 if (i % 4) >= 3 else 0)
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- volgende week ----
py = 2439
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "VOLGENDE WEEK　На следующей неделе (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Maandag 7 december hoor je de top 10 van de Top 2000 — en in december: meer Europees voetbal, op 8, 9 en 10 december. Verder: jullie brieven en de beste teksten van pagina 8. En de kerstmarkten gaan door. Tot maandag!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-taal.svg")
print("P7 saved, exercises so far:", len(REG))
