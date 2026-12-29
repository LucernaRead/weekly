# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　ЯЗЫК", "La Lucerna", "Язык крупным планом　Tre livelli, tre strumenti　Три уровня, три инструмента")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　PREZZI E PERCENTUALI", 24)
a.para("Ai saldi leggiamo le percentuali: «sconto del 30%», «sconto del 50%». Un cappotto da 100 euro con lo sconto del 30% costa 70 euro; con lo sconto del 50% costa 50 euro, la metà.", 21.5)
a.para("Attenzione alla parola «metà»: è femminile e non cambia. «La metà di 100 è 50». E per i prezzi diciamo «costa 70 euro», «costa 5 euro»: il verbo è costare.", 21.5)
a.bridge("Примечание — sconto 30% = платите 70%; sconto 50% = la metà.")
a.para("Esempi dalla settimana: «Il biglietto della Lotteria costa 5 euro», «Il bonus mamme è di 100 euro al mese», «Lo sconto si calcola dal prezzo più basso degli ultimi trenta giorni».", 21.5)
a.ex("A2", "Заполните пропуск", "70", "100 евро со скидкой 30% стоит 70 евро",
     "Un cappotto da 100 euro, sconto del 30%: costa ___ euro.", instr="Заполните", size=20.5, gap=10)
a.ex("A2", "Заполните пропуск", "50", "100 евро со скидкой 50% стоит 50 евро",
     "Un cappotto da 100 euro, sconto del 50%: costa ___ euro.", instr="Заполните", size=20.5, gap=10)
a.ex("A2", "Заполните пропуск", "costa", "costare: il biglietto costa 5 euro",
     "Un biglietto della Lotteria ___ 5 euro.", instr="Заполните", size=20.5, gap=10)
a.ex("A2", "Выберите ответ", "B", "Половина от 100 — 50",
     "«La metà di 100 euro è ___ euro.» A. 30 · B. 50 · C. 70", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL FUTURO SEMPLICE", 24)
b.para("Per i piani di gennaio usiamo il futuro semplice: comincerò, studierò, ascolterò. «A febbraio ascolteremo le canzoni di Sanremo»: è un piano, una promessa al futuro.", 21.5)
b.para("Attenzione ai verbi irregolari: essere → sarà, esserci → ci sarà, condurre → condurrà, andare → andrà. «Ci saranno 25 Campioni a Sanremo».", 21.5)
b.bridge("Примечание — futuro semplice: -erò, -erai, -erà; sarà, condurrà.")
b.ex("B1", "Заполните пропуск", "studierò", "studiare — будущее, io: studierò",
     "A gennaio io ___ (studiare) un po' ogni giorno.", instr="Заполните", size=20.5, gap=10)
b.ex("B1", "Заполните пропуск", "ascolteremo", "ascoltare — будущее, noi: ascolteremo",
     "A febbraio noi ___ (ascoltare) le canzoni nuove.", instr="Заполните", size=20.5, gap=10)
b.ex("B1", "Заполните пропуск", "ci saranno", "esserci — будущее, мн. число: ci saranno",
     "A Sanremo ___ (esserci) 25 Campioni.", instr="Заполните", size=20.5, gap=10)
b.ex("B1", "Выберите ответ", "B", "condurre — будущее: condurrà",
     "«De Martino ___ il Festival.» A. conduceva · B. condurrà · C. condusse", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　CONSIGLI GENTILI", 24)
c.para("Per dare un consiglio gentile usiamo il condizionale presente: dovresti, sarebbe meglio, converrebbe. «Dovresti guardare il prezzo precedente, non solo la percentuale»: è un consiglio, non un ordine.", 21.5)
c.para("E per un desiderio: «Vorrei vincere la Lotteria» — vorrei è il condizionale di volere. Con «potrei» diciamo una possibilità: «Potrei comprare il cappotto, ma non mi serve».", 21.5)
c.bridge("Примечание — советы: dovresti, sarebbe meglio; vorrei, potrei.")
c.para("Esempi dalla settimana: «Sarebbe meglio fare una lista prima dei saldi», «Dovresti chiedere le regole del cambio prima di pagare». Il condizionale rende il consiglio più gentile.", 21.5)
c.ex("B2", "Заполните пропуск", "Dovresti", "dovere — условное, tu: dovresti",
     "___ (dovere) guardare il prezzo precedente.", instr="Заполните", size=20.5, gap=10)
c.ex("B2", "Заполните пропуск", "Vorrei", "volere — условное, io: vorrei",
     "___ (volere) vincere la Lotteria Italia!", instr="Заполните", size=20.5, gap=10)
c.ex("B2", "Заполните пропуск", "sarebbe", "essere — условное: sarebbe meglio",
     "___ (essere) meglio fare una lista prima dei saldi.", instr="Заполните", size=20.5, gap=10)
c.ex("B2", "Выберите ответ", "B", "Вежливый совет: dovresti",
     "«___ chiedere prima di pagare.» A. Devi subito · B. Dovresti · C. Hai dovuto", size=20.5, gap=10)
c.end_report()

dy0 = b.y + 16
print("P7 B1 flow ends y=", b.y, "manzoni slot y0=", dy0)
if dy0 + 280 + 100 <= 1560:
    image(p, "manzoni.jpg", COLX[1] + 81, dy0, 260, 280)
    caption(p, COLX[1] + 81, dy0 + 280, 260, "Alessandro Manzoni, автор «I promessi sposi»: итальянский язык — тоже его.",
            "Фото: Francesco Hayez — Wikimedia Commons, общественное достояние")
else:
    print("  !! P7 MANZONI NOSPACE: y0=", dy0)

bx = COLX[3]
errs = [
    ("«L'Epifania è giovedì 6 gennaio.»", "→ «L'Epifania è mercoledì 6 gennaio.»", "Это среда, а не четверг."),
    ("«I saldi cominciano il 6 gennaio.»", "→ «I saldi cominciano il 5 gennaio.»", "Начинаются 5-го, почти по всей Италии."),
    ("«Si torna a scuola il 6 gennaio.»", "→ «Si torna a scuola il 7 gennaio.»", "7-го; на Сицилии 8 января."),
    ("«I Campioni di Sanremo sono 24.»", "→ «I Campioni di Sanremo sono 25.»", "Их 25, а не 24."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 194
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERRORI TIPICI　ОШИБКИ", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 26
wt = "« la calza » большой чулок со сладостями, который Бефана оставляет детям"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("В ночь с 5 на 6 января: см. страницу 1.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "В ночь с 5 на 6 января: см. страницу 1.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! Il mio piano per gennaio è studiare italiano ogni giorno. E voi?» — esempio della redazione"
li = "Пример редакции: настоящее письмо не пришло вовремя. Присылайте свои: лучшие выйдут в VOL.12."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(li, "serif", False, 20, CW - 44)) * 29 + 8 + 20
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "LETTERE DEI LETTORI", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, li, 20, "serif", False, GREY, CW - 44, 1.42) + 8
print("P7 col3 ends", ly + lh)

fy = 1700
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　ПРЕДЛОЖЕНИЯ НЕДЕЛИ", 27, "sans", True, OLIVE)
quotes = [
    ("«L'Epifania tutte le feste porta via»", "Пословица 6 января.", "Страница 1"),
    ("«la chiave della città»", "В Урбании, на Бефану.", "Страница 1"),
    ("«Lo sconto si calcola da lì»", "От самой низкой цены за тридцать дней.", "Страница 2"),
    ("«la settimana normale ricomincia»", "Четверг 7 января, в школу.", "Страница 2"),
    ("«Due storie diverse, la stessa mattina»", "Бефана и волхвы.", "Страница 3"),
    ("«l'Epifania porta via le feste, ma non lo sport»", "Serie A даже 6 января.", "Страница 4"),
    ("«Prima il dovere, poi il Festival»", "Студенты и Сан-Ремо.", "Страница 5"),
    ("«una legge esiste solo alla fine dell'iter»", "Бюджетный закон и Gazzetta.", "Страница 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 158
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "LA PROSSIMA SETTIMANA (VOL.12)", 24, "sans", True, "#cac8ba")
p.para(MX + 28, py + 84, "La Coppa Italia il 12 e 13 gennaio; lo sci a Wengen e Cortina; la Serie A continua; Sanremo si avvicina; le vostre lettere vere e i testi migliori della pagina 8.", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
