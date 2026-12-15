# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　언어", "La Lucerna", "언어 집중　Tre livelli, tre strumenti　세 단계, 세 도구")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　IL FUTURO SEMPLICE", 24)
a.para("Per parlare del futuro usiamo il futuro semplice: andremo, vedremo, uscirà. «Martedì andremo a San Siro» vuol dire che andremo, di sicuro. Il futuro è il tempo dei programmi: «Martedì vedremo la finale, venerdì vedremo un film».", 21.5)
a.para("Attenzione: con «andare» il futuro è «andrò, andrai, andrà»; con «vedere» è «vedrò». E per questa settimana: «Venerdì mangeremo il panettone, sabato giocheremo a pallavolo».", 21.5)
a.bridge("해설 — 단순미래(futuro semplice)는 계획과 확실한 일을 말해요: andremo, vedremo, uscirà.")
a.ex("A2", "문장을 완성하세요", "andremo", "andare의 단순미래, noi: andremo",
     "Martedì noi ___ (andare) a San Siro per la finale.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "문장을 완성하세요", "vedremo", "vedere의 단순미래, noi: vedremo",
     "Venerdì noi ___ (vedere) una commedia al cinema.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "문장을 완성하세요", "vincerà", "vincere의 단순미래, lui/lei: vincerà",
     "Chi ___ (vincere) la Supercoppa martedì sera?", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "객관식", "B", "미래에는 단순미래를 써요: vedrò.",
     "Martedì ___ la finale. A. vedo · B. vedrò · C. vedevo", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL CONGIUNTIVO", 24)
b.para("Dopo «è bello che» e «spero che» usiamo il congiuntivo: sia, porti, vinca. «È bello che il Natale porti i regali»: ci piace, lo speriamo.", 21.5)
b.para("Con «pensare che» serve il congiuntivo: «Penso che la Lazio vinca la Supercoppa». Ma con «so che» no: «So che la Lazio è prima».", 21.5)
b.bridge("해설 — «è bello che», «spero che», «penso che» 뒤에는 현재 접속법이 와요: sia, porti, vinca.")
b.ex("B1", "문장을 완성하세요", "porti", "è bello che + 접속법: porti",
     "È bello che il Natale ___ (portare) i regali ai bambini.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "문장을 완성하세요", "vinca", "pensare che + 접속법: vinca",
     "Penso che la Lazio ___ (vincere) la Supercoppa.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "문장을 완성하세요", "sia", "spero che + 접속법: sia",
     "Spero che la finale ___ (essere) bellissima.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "객관식", "B", "«pensare che» 뒤에는 접속법을 써요: vinca.",
     "«Penso che la Lazio ___.» A. vince · B. vinca · C. vincerà", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　IL PERIODO IPOTETICO", 24)
c.para("Con «se» + congiuntivo imperfetto usiamo il condizionale presente: «Se la manovra passasse, cambierebbero le tasse». È il periodo ipotetico dell'irrealtà: la condizione non è vera, è solo un'ipotesi.", 21.5)
c.para("Ma attenzione: «Se avessi tempo, leggerei di più» — il congiuntivo imperfetto dopo «se», il condizionale nella conseguenza. Non si dice «Se avrei tempo»: dopo «se» non va il condizionale.", 21.5)
c.bridge("해설 — se + 미완료 접속법 → 현재 조건법. «se» 뒤에는 조건법을 쓰지 않아요.")
c.ex("B2", "문장을 완성하세요", "cambierebbero", "se + 접속법 → 조건법",
     "Se la manovra passasse, le tasse ___ (cambiare).", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "문장을 완성하세요", "leggeremmo", "se + 접속법 → 조건법: leggeremmo",
     "Se avessimo tempo, noi ___ (leggere) di più.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "문장을 완성하세요", "avessi", "avere의 미완료 접속법, io: avessi",
     "Se io ___ (avere) un biglietto, andrei a San Siro.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "객관식", "B", "«se» + 접속법 뒤에는 조건법을 써요: resterei.",
     "«Se piovesse, ___ a casa.» A. resto · B. resterei · C. restavo", size=20.5, gap=10)
c.end_report()

dy0 = b.y + 16
print("P7 B1 flow ends y=", b.y, "manzoni slot y0=", dy0)
if dy0 + 280 + 100 <= 1560:
    image(p, "manzoni.jpg", COLX[1] + 81, dy0, 260, 280)
    caption(p, COLX[1] + 81, dy0 + 280, 260, "«I promessi sposi»의 작가 알레산드로 만초니: 이탈리아어도 그의 것이에요.",
            "사진: 프란체스코 아예츠 — 위키미디어 공용, 퍼블릭 도메인")
else:
    print("  !! P7 MANZONI NOSPACE: y0=", dy0)

bx = COLX[3]
errs = [
    ("«La finale è lunedì 22 dicembre.»", "→ «La finale è martedì 22 dicembre.»", "월요일이 아니라 화요일이에요."),
    ("«Il manovra è legge.»", "→ «La manovra è legge.»", "남성형이 아니라 여성형이에요."),
    ("«Natale è sabato 25 dicembre.»", "→ «Natale è venerdì 25 dicembre.»", "토요일이 아니라 금요일이에요."),
    ("«La Lazio ha 34 punti.»", "→ «La Lazio ha 39 punti.»", "34가 아니라 39예요."),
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
wt = "« la finale secca » è una sola partita che decide il trofeo."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("12월 22일 화요일, 산 시로의 인테르–라치오: 1면을 보세요.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA　단어", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "12월 22일 화요일, 산 시로의 인테르–라치오: 1면을 보세요.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! A Natale scelgo il pandoro, come i più giovani. E voi?» — esempio della redazione"
li = "편집부의 예시예요. 제때 도착한 실제 편지는 없었어요. 여러분의 편지를 보내 주세요. 좋은 글은 VOL.10에 실려요."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(li, "serif", False, 20, CW - 44)) * 29 + 8 + 20
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "LETTERE DEI LETTORI　독자 편지", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, li, 20, "serif", False, GREY, CW - 44, 1.42) + 8
print("P7 col3 ends", ly + lh)

fy = 1700
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　이번 주 문장", 27, "sans", True, OLIVE)
quotes = [
    ("«La Supercoppa torna a casa»", "리야드에서 네 번 열린 뒤, 결승은 산 시로에서 열려요.", "1면"),
    ("«la finale secca»", "단 한 경기가 트로피를 결정해요.", "1면"),
    ("«Panettone o pandoro?»", "크리스마스에 이탈리아에서는 모두가 골라야 해요.", "2면"),
    ("«il giorno più corto dell'anno»", "동지, 12월 21일 월요일이에요.", "2면"),
    ("«i Campioni di Sanremo 2027 sono 25»", "조바니 부문 우승자가 두 명: 놀라운 일이에요.", "3면"),
    ("«prima e imbattuta»", "라치오는 승점 39점이고 한 번도 진 적이 없어요.", "4면"),
    ("«il pallone è quello della pallavolo»", "산토 스테파노에는 세리에 A 축구가 없어요.", "4면"),
    ("«approvato dal governo non vuol dire già legge»", "정부 제안은 아직 법이 아니에요.", "6면"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 158
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "LA PROSSIMA SETTIMANA　다음 주 (VOL.10)", 24, "sans", True, "#cac8ba")
p.para(MX + 28, py + 84, "Capodanno giovedì 31 dicembre; lo sci di Bormio il 28 e 29; la Serie A riprende sabato 2 gennaio; l'Epifania il 6 gennaio; le vostre lettere vere e i testi migliori della pagina 8. Buon anno!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
