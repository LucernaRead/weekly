# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　語言", "La Lucerna", "語言焦點　Tre livelli, tre strumenti　三個程度、三樣工具")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　PREZZI E PERCENTUALI", 24)
a.para("Ai saldi leggiamo le percentuali: «sconto del 30%», «sconto del 50%». Un cappotto da 100 euro con lo sconto del 30% costa 70 euro; con lo sconto del 50% costa 50 euro, la metà.", 21.5)
a.para("Attenzione alla parola «metà»: è femminile e non cambia. «La metà di 100 è 50». E per i prezzi diciamo «costa 70 euro», «costa 5 euro»: il verbo è costare.", 21.5)
a.bridge("講解 — sconto del 30% = 付70%。sconto del 50% = 付一半（la metà）。")
a.para("Esempi dalla settimana: «Il biglietto della Lotteria costa 5 euro», «Il bonus mamme è di 100 euro al mese», «Lo sconto si calcola dal prezzo più basso degli ultimi trenta giorni».", 21.5)
a.ex("A2", "完成句子", "70", "打七折的100歐元是70歐元",
     "Un cappotto da 100 euro, sconto del 30%: costa ___ euro.", instr="完成句子", size=20.5, gap=10)
a.ex("A2", "完成句子", "50", "打五折的100歐元是50歐元",
     "Un cappotto da 100 euro, sconto del 50%: costa ___ euro.", instr="完成句子", size=20.5, gap=10)
a.ex("A2", "完成句子", "costa", "costare: il biglietto costa 5 euro",
     "Un biglietto della Lotteria ___ 5 euro.", instr="完成句子", size=20.5, gap=10)
a.ex("A2", "單選", "B", "100的一半是50",
     "«La metà di 100 euro è ___ euro.» A. 30 · B. 50 · C. 70", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL FUTURO SEMPLICE", 24)
b.para("Per i piani di gennaio usiamo il futuro semplice: comincerò, studierò, ascolterò. «A febbraio ascolteremo le canzoni di Sanremo»: è un piano, una promessa al futuro.", 21.5)
b.para("Attenzione ai verbi irregolari: essere → sarà, esserci → ci sarà, condurre → condurrà, andare → andrà. «Ci saranno 25 Campioni a Sanremo».", 21.5)
b.bridge("講解 — futuro semplice：-erò、-erai、-erà；不規則：sarà、ci sarà、condurrà。")
b.ex("B1", "完成句子", "studierò", "studiare的未來式，io：studierò",
     "A gennaio io ___ (studiare) un po' ogni giorno.", instr="完成句子", size=20.5, gap=10)
b.ex("B1", "完成句子", "ascolteremo", "ascoltare的未來式，noi：ascolteremo",
     "A febbraio noi ___ (ascoltare) le canzoni nuove.", instr="完成句子", size=20.5, gap=10)
b.ex("B1", "完成句子", "ci saranno", "esserci的未來式，複數：ci saranno",
     "A Sanremo ___ (esserci) 25 Campioni.", instr="完成句子", size=20.5, gap=10)
b.ex("B1", "單選", "B", "condurre的未來式：condurrà",
     "«De Martino ___ il Festival.» A. conduceva · B. condurrà · C. condusse", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　CONSIGLI GENTILI", 24)
c.para("Per dare un consiglio gentile usiamo il condizionale presente: dovresti, sarebbe meglio, converrebbe. «Dovresti guardare il prezzo precedente, non solo la percentuale»: è un consiglio, non un ordine.", 21.5)
c.para("E per un desiderio: «Vorrei vincere la Lotteria» — vorrei è il condizionale di volere. Con «potrei» diciamo una possibilità: «Potrei comprare il cappotto, ma non mi serve».", 21.5)
c.bridge("講解 — 委婉建議：dovresti、sarebbe meglio；願望：vorrei、potrei。")
c.para("Esempi dalla settimana: «Sarebbe meglio fare una lista prima dei saldi», «Dovresti chiedere le regole del cambio prima di pagare». Il condizionale rende il consiglio più gentile.", 21.5)
c.ex("B2", "完成句子", "Dovresti", "dovere的條件式，tu：dovresti",
     "___ (dovere) guardare il prezzo precedente.", instr="完成句子", size=20.5, gap=10)
c.ex("B2", "完成句子", "Vorrei", "volere的條件式，io：vorrei",
     "___ (volere) vincere la Lotteria Italia!", instr="完成句子", size=20.5, gap=10)
c.ex("B2", "完成句子", "sarebbe", "essere的條件式：sarebbe meglio",
     "___ (essere) meglio fare una lista prima dei saldi.", instr="完成句子", size=20.5, gap=10)
c.ex("B2", "單選", "B", "委婉建議：dovresti",
     "«___ chiedere prima di pagare.» A. Devi subito · B. Dovresti · C. Hai dovuto", size=20.5, gap=10)
c.end_report()

dy0 = b.y + 16
print("P7 B1 flow ends y=", b.y, "manzoni slot y0=", dy0)
if dy0 + 280 + 100 <= 1560:
    image(p, "manzoni.jpg", COLX[1] + 81, dy0, 260, 280)
    caption(p, COLX[1] + 81, dy0 + 280, 260, "Alessandro Manzoni，《約婚夫婦》作者：義大利語也有他的一份。",
            "照片：Francesco Hayez — Wikimedia Commons，公版")
else:
    print("  !! P7 MANZONI NOSPACE: y0=", dy0)

bx = COLX[3]
errs = [
    ("«L'Epifania è giovedì 6 gennaio.»", "→ «L'Epifania è mercoledì 6 gennaio.»", "是星期三，不是星期四。"),
    ("«I saldi cominciano il 6 gennaio.»", "→ «I saldi cominciano il 5 gennaio.»", "幾乎全義大利都在5日開始。"),
    ("«Si torna a scuola il 6 gennaio.»", "→ «Si torna a scuola il 7 gennaio.»", "7日；西西里是1月8日。"),
    ("«I Campioni di Sanremo sono 24.»", "→ «I Campioni di Sanremo sono 25.»", "是25位，不是24位。"),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 194
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERRORI TIPICI　常見錯誤", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 26
wt = "« la calza » 貝法娜留給孩子、裝滿甜點的大襪子"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("1月5日到6日的夜晚：見第1版。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "1月5日到6日的夜晚：見第1版。", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! Il mio piano per gennaio è studiare italiano ogni giorno. E voi?» — esempio della redazione"
li = "編輯部範例：沒有真正的讀者來信及時寄到。寄來你們的：佳作登在VOL.12。"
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
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　本週金句", 27, "sans", True, OLIVE)
quotes = [
    ("«L'Epifania tutte le feste porta via»", "1月6日的諺語。", "第1版"),
    ("«la chiave della città»", "在烏爾巴尼亞，貝法娜節。", "第1版"),
    ("«Lo sconto si calcola da lì»", "從三十天內的最低價算起。", "第2版"),
    ("«la settimana normale ricomincia»", "1月7日星期四，在學校。", "第2版"),
    ("«Due storie diverse, la stessa mattina»", "貝法娜與三王。", "第3版"),
    ("«l'Epifania porta via le feste, ma non lo sport»", "義甲1月6日也有比賽。", "第4版"),
    ("«Prima il dovere, poi il Festival»", "學生與聖雷莫。", "第5版"),
    ("«una legge esiste solo alla fine dell'iter»", "預算法案與Gazzetta。", "第6版"),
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
