# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　언어", "La Lucerna", "언어의 초점　Tre livelli, tre strumenti　세 수준, 세 가지 도구")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　PREZZI E PERCENTUALI", 24)
a.para("Ai saldi leggiamo le percentuali: «sconto del 30%», «sconto del 50%». Un cappotto da 100 euro con lo sconto del 30% costa 70 euro; con lo sconto del 50% costa 50 euro, la metà.", 21.5)
a.para("Attenzione alla parola «metà»: è femminile e non cambia. «La metà di 100 è 50». E per i prezzi diciamo «costa 70 euro», «costa 5 euro»: il verbo è costare.", 21.5)
a.bridge("해설 — sconto del 30% = 70%를 내요. sconto del 50% = 절반(la metà)을 내요.")
a.para("Esempi dalla settimana: «Il biglietto della Lotteria costa 5 euro», «Il bonus mamme è di 100 euro al mese», «Lo sconto si calcola dal prezzo più basso degli ultimi trenta giorni».", 21.5)
a.ex("A2", "문장을 완성하세요", "70", "30% 할인한 100유로는 70유로예요",
     "Un cappotto da 100 euro, sconto del 30%: costa ___ euro.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "문장을 완성하세요", "50", "50% 할인한 100유로는 50유로예요",
     "Un cappotto da 100 euro, sconto del 50%: costa ___ euro.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "문장을 완성하세요", "costa", "costare: il biglietto costa 5 euro",
     "Un biglietto della Lotteria ___ 5 euro.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "객관식", "B", "100의 절반은 50이에요",
     "«La metà di 100 euro è ___ euro.» A. 30 · B. 50 · C. 70", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL FUTURO SEMPLICE", 24)
b.para("Per i piani di gennaio usiamo il futuro semplice: comincerò, studierò, ascolterò. «A febbraio ascolteremo le canzoni di Sanremo»: è un piano, una promessa al futuro.", 21.5)
b.para("Attenzione ai verbi irregolari: essere → sarà, esserci → ci sarà, condurre → condurrà, andare → andrà. «Ci saranno 25 Campioni a Sanremo».", 21.5)
b.bridge("해설 — futuro semplice: -erò, -erai, -erà. 불규칙: sarà, ci sarà, condurrà.")
b.ex("B1", "문장을 완성하세요", "studierò", "studiare의 미래형, io: studierò",
     "A gennaio io ___ (studiare) un po' ogni giorno.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "문장을 완성하세요", "ascolteremo", "ascoltare의 미래형, noi: ascolteremo",
     "A febbraio noi ___ (ascoltare) le canzoni nuove.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "문장을 완성하세요", "ci saranno", "esserci의 미래형, 복수: ci saranno",
     "A Sanremo ___ (esserci) 25 Campioni.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "객관식", "B", "condurre의 미래형: condurrà",
     "«De Martino ___ il Festival.» A. conduceva · B. condurrà · C. condusse", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　CONSIGLI GENTILI", 24)
c.para("Per dare un consiglio gentile usiamo il condizionale presente: dovresti, sarebbe meglio, converrebbe. «Dovresti guardare il prezzo precedente, non solo la percentuale»: è un consiglio, non un ordine.", 21.5)
c.para("E per un desiderio: «Vorrei vincere la Lotteria» — vorrei è il condizionale di volere. Con «potrei» diciamo una possibilità: «Potrei comprare il cappotto, ma non mi serve».", 21.5)
c.bridge("해설 — 부드러운 조언: dovresti, sarebbe meglio. 바람: vorrei, potrei.")
c.para("Esempi dalla settimana: «Sarebbe meglio fare una lista prima dei saldi», «Dovresti chiedere le regole del cambio prima di pagare». Il condizionale rende il consiglio più gentile.", 21.5)
c.ex("B2", "문장을 완성하세요", "Dovresti", "dovere의 조건법, tu: dovresti",
     "___ (dovere) guardare il prezzo precedente.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "문장을 완성하세요", "Vorrei", "volere의 조건법, io: vorrei",
     "___ (volere) vincere la Lotteria Italia!", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "문장을 완성하세요", "sarebbe", "essere의 조건법: sarebbe meglio",
     "___ (essere) meglio fare una lista prima dei saldi.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "객관식", "B", "부드러운 조언: dovresti",
     "«___ chiedere prima di pagare.» A. Devi subito · B. Dovresti · C. Hai dovuto", size=20.5, gap=10)
c.end_report()

dy0 = b.y + 16
print("P7 B1 flow ends y=", b.y, "manzoni slot y0=", dy0)
if dy0 + 280 + 100 <= 1560:
    image(p, "manzoni.jpg", COLX[1] + 81, dy0, 260, 280)
    caption(p, COLX[1] + 81, dy0 + 280, 260, "«I promessi sposi»의 작가 Alessandro Manzoni: 이탈리아어는 그의 언어이기도 해요.",
            "사진: Francesco Hayez — Wikimedia Commons, 퍼블릭 도메인")
else:
    print("  !! P7 MANZONI NOSPACE: y0=", dy0)

bx = COLX[3]
errs = [
    ("«L'Epifania è giovedì 6 gennaio.»", "→ «L'Epifania è mercoledì 6 gennaio.»", "수요일이에요, 목요일이 아니에요."),
    ("«I saldi cominciano il 6 gennaio.»", "→ «I saldi cominciano il 5 gennaio.»", "이탈리아 거의 전역에서 5일에 시작해요."),
    ("«Si torna a scuola il 6 gennaio.»", "→ «Si torna a scuola il 7 gennaio.»", "7일이에요. 시칠리아에서는 1월 8일이에요."),
    ("«I Campioni di Sanremo sono 24.»", "→ «I Campioni di Sanremo sono 25.»", "25명이에요, 24명이 아니에요."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 194
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERRORI TIPICI　흔한 실수", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 26
wt = "« la calza » 베파나가 아이들에게 남기는 과자가 든 큰 양말"
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("1월 5일에서 6일 밤: 1면을 보세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "1월 5일에서 6일 밤: 1면을 보세요.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! Il mio piano per gennaio è studiare italiano ogni giorno. E voi?» — esempio della redazione"
li = "편집부의 예시예요: 진짜 편지는 제때 도착하지 않았어요. 여러분의 편지를 보내 주세요. 좋은 글은 VOL.12에 실려요."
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
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　이번 주의 문장", 27, "sans", True, OLIVE)
quotes = [
    ("«L'Epifania tutte le feste porta via»", "1월 6일의 속담이에요.", "1면"),
    ("«la chiave della città»", "우르바니아에서, 베파나에게요.", "1면"),
    ("«Lo sconto si calcola da lì»", "30일 중 가장 낮은 가격에서요.", "2면"),
    ("«la settimana normale ricomincia»", "1월 7일 목요일, 학교에서요.", "2면"),
    ("«Due storie diverse, la stessa mattina»", "베파나와 동방박사예요.", "3면"),
    ("«l'Epifania porta via le feste, ma non lo sport»", "세리에 A는 1월 6일에도 열려요.", "4면"),
    ("«Prima il dovere, poi il Festival»", "학생들과 산레모예요.", "5면"),
    ("«una legge esiste solo alla fine dell'iter»", "예산안과 Gazzetta예요.", "6면"),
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
