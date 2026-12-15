# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　语言", "La Lucerna", "聚焦语言　Tre livelli, tre strumenti　三个级别，三件工具")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　IL FUTURO SEMPLICE", 24)
a.para("Per parlare del futuro usiamo il futuro semplice: andremo, vedremo, uscirà. «Martedì andremo a San Siro» vuol dire che andremo, di sicuro. Il futuro è il tempo dei programmi: «Martedì vedremo la finale, venerdì vedremo un film».", 21.5)
a.para("Attenzione: con «andare» il futuro è «andrò, andrai, andrà»; con «vedere» è «vedrò». E per questa settimana: «Venerdì mangeremo il panettone, sabato giocheremo a pallavolo».", 21.5)
a.bridge("译注｜简单将来时（futuro semplice）讲的是计划和确定的事：andremo，vedremo，uscirà。")
a.ex("A2", "完成句子", "andremo", "andare al futuro, noi → andremo",
     "Martedì noi ___ (andare) a San Siro per la finale.", instr="填空", size=20.5, gap=10)
a.ex("A2", "完成句子", "vedremo", "vedere al futuro, noi → vedremo",
     "Venerdì noi ___ (vedere) una commedia al cinema.", instr="填空", size=20.5, gap=10)
a.ex("A2", "完成句子", "vincerà", "vincere al futuro, lui/lei → vincerà",
     "Chi ___ (vincere) la Supercoppa martedì sera?", instr="填空", size=20.5, gap=10)
a.ex("A2", "单选", "B", "将来用简单将来时：vedrò",
     "Martedì ___ la finale. A. vedo · B. vedrò · C. vedevo", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL CONGIUNTIVO", 24)
b.para("Dopo «è bello che» e «spero che» usiamo il congiuntivo: sia, porti, vinca. «È bello che il Natale porti i regali»: ci piace, lo speriamo.", 21.5)
b.para("Con «pensare che» serve il congiuntivo: «Penso che la Lazio vinca la Supercoppa». Ma con «so che» no: «So che la Lazio è prima».", 21.5)
b.bridge("译注｜«è bello che»、«spero che»、«penso che»后面用现在虚拟式：sia，porti，vinca。")
b.ex("B1", "完成句子", "porti", "è bello che + congiuntivo → porti",
     "È bello che il Natale ___ (portare) i regali ai bambini.", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "vinca", "pensare che + congiuntivo → vinca",
     "Penso che la Lazio ___ (vincere) la Supercoppa.", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "sia", "spero che + congiuntivo → sia",
     "Spero che la finale ___ (essere) bellissima.", instr="填空", size=20.5, gap=10)
b.ex("B1", "单选", "B", "«pensare che»后面用虚拟式：vinca",
     "«Penso che la Lazio ___.» A. vince · B. vinca · C. vincerà", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　IL PERIODO IPOTETICO", 24)
c.para("Con «se» + congiuntivo imperfetto usiamo il condizionale presente: «Se la manovra passasse, cambierebbero le tasse». È il periodo ipotetico dell'irrealtà: la condizione non è vera, è solo un'ipotesi.", 21.5)
c.para("Ma attenzione: «Se avessi tempo, leggerei di più» — il congiuntivo imperfetto dopo «se», il condizionale nella conseguenza. Non si dice «Se avrei tempo»: dopo «se» non va il condizionale.", 21.5)
c.bridge("译注｜se + 未完成虚拟式 → 现在条件式。«se»后面从不用条件式。")
c.ex("B2", "完成句子", "cambierebbero", "se + congiuntivo → condizionale",
     "Se la manovra passasse, le tasse ___ (cambiare).", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "leggeremmo", "se + congiuntivo → condizionale: leggeremmo",
     "Se avessimo tempo, noi ___ (leggere) di più.", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "avessi", "avere al congiuntivo imperfetto, io → avessi",
     "Se io ___ (avere) un biglietto, andrei a San Siro.", instr="填空", size=20.5, gap=10)
c.ex("B2", "单选", "B", "«se»加虚拟式后用条件式：resterei",
     "«Se piovesse, ___ a casa.» A. resto · B. resterei · C. restavo", size=20.5, gap=10)
c.end_report()

dy0 = b.y + 16
print("P7 B1 flow ends y=", b.y, "manzoni slot y0=", dy0)
if dy0 + 280 + 100 <= 1560:
    image(p, "manzoni.jpg", COLX[1] + 81, dy0, 260, 280)
    caption(p, COLX[1] + 81, dy0 + 280, 260, "亚历山德罗·曼佐尼，《约婚夫妇》的作者：意大利语也有他的一份功劳。",
            "照片：Francesco Hayez — Wikimedia Commons，公版")
else:
    print("  !! P7 MANZONI NOSPACE: y0=", dy0)

bx = COLX[3]
errs = [
    ("«La finale è lunedì 22 dicembre.»", "→ «La finale è martedì 22 dicembre.»", "是周二，不是周一。"),
    ("«Il manovra è legge.»", "→ «La manovra è legge.»", "阴性，不是阳性。"),
    ("«Natale è sabato 25 dicembre.»", "→ «Natale è venerdì 25 dicembre.»", "是周五，不是周六。"),
    ("«La Lazio ha 34 punti.»", "→ «La Lazio ha 39 punti.»", "是39分，不是34分。"),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 194
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERRORI TIPICI　常见错误", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 26
wt = "« la finale secca » è una sola partita che decide il trofeo."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("12月22日周二，圣西罗球场国际米兰对拉齐奥：见第1版。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA　本周生词", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "12月22日周二，圣西罗球场国际米兰对拉齐奥：见第1版。", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! A Natale scelgo il pandoro, come i più giovani. E voi?» — esempio della redazione"
li = "编辑部示例：截稿时未收到真实来信。请寄来你们的信，最好的将登载在VOL.10。"
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(li, "serif", False, 20, CW - 44)) * 29 + 8 + 20
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "LETTERE DEI LETTORI　读者来信", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, li, 20, "serif", False, GREY, CW - 44, 1.42) + 8
print("P7 col3 ends", ly + lh)

fy = 1700
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　本周金句（逐字摘自本期文章）", 27, "sans", True, OLIVE)
quotes = [
    ("«La Supercoppa torna a casa»", "利雅得四届之后，决赛回到圣西罗。", "Pagina 1"),
    ("«la finale secca»", "一场比赛决定奖杯归属。", "Pagina 1"),
    ("«Panettone o pandoro?»", "圣诞节在意大利，人人都要做选择。", "Pagina 2"),
    ("«il giorno più corto dell'anno»", "冬至，12月21日周一。", "Pagina 2"),
    ("«i Campioni di Sanremo 2027 sono 25»", "青年组两位胜者：一个惊喜。", "Pagina 3"),
    ("«prima e imbattuta»", "拉齐奥积39分，从未输过。", "Pagina 4"),
    ("«il pallone è quello della pallavolo»", "圣斯德望日没有意甲足球。", "Pagina 4"),
    ("«approvato dal governo non vuol dire già legge»", "政府的提案还不是法律。", "Pagina 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 158
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "LA PROSSIMA SETTIMANA　下期预告 (VOL.10)", 24, "sans", True, "#cac8ba")
p.para(MX + 28, py + 84, "Capodanno giovedì 31 dicembre; lo sci di Bormio il 28 e 29; la Serie A riprende sabato 2 gennaio; l'Epifania il 6 gennaio; le vostre lettere vere e i testi migliori della pagina 8. Buon anno!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
