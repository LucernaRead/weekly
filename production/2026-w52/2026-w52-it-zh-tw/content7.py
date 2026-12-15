# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　語言", "La Lucerna", "認識語言　Tre livelli, tre strumenti　三個級別、三種工具")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　IL FUTURO SEMPLICE", 24)
a.para("Per parlare del futuro usiamo il futuro semplice: andremo, vedremo, uscirà. «Martedì andremo a San Siro» vuol dire che andremo, di sicuro. Il futuro è il tempo dei programmi: «Martedì vedremo la finale, venerdì vedremo un film».", 21.5)
a.para("Attenzione: con «andare» il futuro è «andrò, andrai, andrà»; con «vedere» è «vedrò». E per questa settimana: «Venerdì mangeremo il panettone, sabato giocheremo a pallavolo».", 21.5)
a.bridge("講解 — 簡單未來式（futuro semplice）談計畫與確定的事：andremo、vedremo、uscirà。")
a.ex("A2", "完成句子", "andremo", "andare al futuro, noi: andremo",
     "Martedì noi ___ (andare) a San Siro per la finale.", instr="填空", size=20.5, gap=10)
a.ex("A2", "完成句子", "vedremo", "vedere al futuro, noi: vedremo",
     "Venerdì noi ___ (vedere) una commedia al cinema.", instr="填空", size=20.5, gap=10)
a.ex("A2", "完成句子", "vincerà", "vincere al futuro, lui/lei: vincerà",
     "Chi ___ (vincere) la Supercoppa martedì sera?", instr="填空", size=20.5, gap=10)
a.ex("A2", "單選", "B", "未來用簡單未來式：vedrò。",
     "Martedì ___ la finale. A. vedo · B. vedrò · C. vedevo", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL CONGIUNTIVO", 24)
b.para("Dopo «è bello che» e «spero che» usiamo il congiuntivo: sia, porti, vinca. «È bello che il Natale porti i regali»: ci piace, lo speriamo.", 21.5)
b.para("Con «pensare che» serve il congiuntivo: «Penso che la Lazio vinca la Supercoppa». Ma con «so che» no: «So che la Lazio è prima».", 21.5)
b.bridge("講解 — «è bello che»、«spero che»、«penso che»之後用現在虛擬式：sia、porti、vinca。")
b.ex("B1", "完成句子", "porti", "è bello che + 虛擬式：porti",
     "È bello che il Natale ___ (portare) i regali ai bambini.", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "vinca", "pensare che + 虛擬式：vinca",
     "Penso che la Lazio ___ (vincere) la Supercoppa.", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "sia", "spero che + 虛擬式：sia",
     "Spero che la finale ___ (essere) bellissima.", instr="填空", size=20.5, gap=10)
b.ex("B1", "單選", "B", "«pensare che»之後用虛擬式：vinca。",
     "«Penso che la Lazio ___.» A. vince · B. vinca · C. vincerà", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　IL PERIODO IPOTETICO", 24)
c.para("Con «se» + congiuntivo imperfetto usiamo il condizionale presente: «Se la manovra passasse, cambierebbero le tasse». È il periodo ipotetico dell'irrealtà: la condizione non è vera, è solo un'ipotesi.", 21.5)
c.para("Ma attenzione: «Se avessi tempo, leggerei di più» — il congiuntivo imperfetto dopo «se», il condizionale nella conseguenza. Non si dice «Se avrei tempo»: dopo «se» non va il condizionale.", 21.5)
c.bridge("講解 — se + 未完成虛擬式 → 現在條件式；«se»之後絕不用條件式。")
c.ex("B2", "完成句子", "cambierebbero", "se + 虛擬式：用條件式",
     "Se la manovra passasse, le tasse ___ (cambiare).", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "leggeremmo", "se + 虛擬式：leggeremmo",
     "Se avessimo tempo, noi ___ (leggere) di più.", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "avessi", "avere al congiuntivo imperfetto, io: avessi",
     "Se io ___ (avere) un biglietto, andrei a San Siro.", instr="填空", size=20.5, gap=10)
c.ex("B2", "單選", "B", "«se» + 虛擬式之後用條件式：resterei。",
     "«Se piovesse, ___ a casa.» A. resto · B. resterei · C. restavo", size=20.5, gap=10)
c.end_report()

dy0 = b.y + 16
print("P7 B1 flow ends y=", b.y, "manzoni slot y0=", dy0)
if dy0 + 280 + 100 <= 1560:
    image(p, "manzoni.jpg", COLX[1] + 81, dy0, 260, 280)
    caption(p, COLX[1] + 81, dy0 + 280, 260, "Alessandro Manzoni，《I promessi sposi》的作者：義大利語也是他的語言。",
            "圖片：Francesco Hayez — Wikimedia Commons，公有領域")
else:
    print("  !! P7 MANZONI NOSPACE: y0=", dy0)

bx = COLX[3]
errs = [
    ("«La finale è lunedì 22 dicembre.»", "→ «La finale è martedì 22 dicembre.»", "是週二，不是週一。"),
    ("«Il manovra è legge.»", "→ «La manovra è legge.»", "是陰性，不是陽性。"),
    ("«Natale è sabato 25 dicembre.»", "→ «Natale è venerdì 25 dicembre.»", "是週五，不是週六。"),
    ("«La Lazio ha 34 punti.»", "→ «La Lazio ha 39 punti.»", "是39，不是34。"),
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
wt = "« la finale secca » è una sola partita che decide il trofeo."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("12月22日週二，聖西羅國際米蘭對拉齊奧：見第1版。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA　本週詞彙", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "12月22日週二，聖西羅國際米蘭對拉齊奧：見第1版。", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! A Natale scelgo il pandoro, come i più giovani. E voi?» — esempio della redazione"
li = "編輯部範例：真正的來信未及時送達。請寄來你們的信：佳作將刊登在VOL.10。"
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(li, "serif", False, 20, CW - 44)) * 29 + 8 + 20
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "LETTERE DEI LETTORI　讀者來信", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, li, 20, "serif", False, GREY, CW - 44, 1.42) + 8
print("P7 col3 ends", ly + lh)

fy = 1700
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　本週金句（摘自本期文章）", 27, "sans", True, OLIVE)
quotes = [
    ("«La Supercoppa torna a casa»", "在利雅德辦了四屆之後，決賽回到聖西羅。", "第1版"),
    ("«la finale secca»", "一場比賽決定獎盃。", "第1版"),
    ("«Panettone o pandoro?»", "聖誕節在義大利，人人都要做選擇。", "第2版"),
    ("«il giorno più corto dell'anno»", "冬至，12月21日週一。", "第2版"),
    ("«i Campioni di Sanremo 2027 sono 25»", "青年組有兩位勝者：出人意料。", "第3版"),
    ("«prima e imbattuta»", "拉齊奧積分39分，從未輸過。", "第4版"),
    ("«il pallone è quello della pallavolo»", "聖斯德望日沒有義甲足球賽。", "第4版"),
    ("«approvato dal governo non vuol dire già legge»", "政府的提案還不是法律。", "第6版"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 158
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "LA PROSSIMA SETTIMANA　下期預告 (VOL.10)", 24, "sans", True, "#cac8ba")
p.para(MX + 28, py + 84, "Capodanno giovedì 31 dicembre; lo sci di Bormio il 28 e 29; la Serie A riprende sabato 2 gennaio; l'Epifania il 6 gennaio; le vostre lettere vere e i testi migliori della pagina 8. Buon anno!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
