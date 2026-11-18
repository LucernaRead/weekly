# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/core-it/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LINGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　语言", "La Lucerna", "聚焦语言　Tre livelli, tre strumenti　三个级别，三件工具")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　L'IMPERFETTO", 24)
a.para("Per descrivere il passato usiamo l'imperfetto: ero, andavo, leggevo. Quando ero bambino, andavo a scuola a piedi e leggevo molti libri. L'imperfetto racconta come erano le cose, non un fatto finito.", 21.5)
a.para("E per questa settimana: mentre BookCity apriva a Milano, a Torino apriva il cinema. L'imperfetto è il tempo delle descrizioni: «Mentre leggevo, pioveva».", 21.5)
a.bridge("描述过去用未完成过去时：ero、andavo、leggevo；表示背景、习惯。")
a.ex("A2", "完成句子", "andavo", "andare 未完成过去时 io：andavo",
     "Quando ero bambino, io ___ (andare) a scuola a piedi.", instr="填空", size=20.5, gap=10)
a.ex("A2", "完成句子", "leggevo", "leggere 未完成过去时 io：leggevo",
     "Da piccolo, io ___ (leggere) molti libri.", instr="填空", size=20.5, gap=10)
a.ex("A2", "完成句子", "leggevamo", "leggere 未完成过去时 noi：leggevamo",
     "Mentre noi ___ (leggere), pioveva.", instr="填空", size=20.5, gap=10)
a.ex("A2", "单选", "B", "已完成的动作，用近过去时 sono andato",
     "Ieri ___ a Milano. A. andavo · B. sono andato · C. vado", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL CONDIZIONALE", 24)
b.para("Per i desideri usiamo il condizionale presente: vorrei, mi piacerebbe, potrei. «Vorrei andare a BookCity» vuol dire che lo desidero, non che ci vado di sicuro.", 21.5)
b.para("Con «mi piacerebbe» serve l'infinito, senza «di»: «Mi piacerebbe vedere un film». E con «vorrei» la stessa regola: «Vorrei leggere un libro nuovo».", 21.5)
b.bridge("表愿望用条件式：vorrei、mi piacerebbe、potrei；后接不定式，不加 di。")
b.ex("B1", "完成句子", "vorrei", "volere 条件式 io：vorrei",
     "Io ___ (volere) andare a BookCity lunedì.", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "piacerebbe", "piacere 条件式：piacerebbe",
     "A noi ___ (piacere) vedere un film a Torino.", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "potresti", "potere 条件式 tu：potresti",
     "Tu ___ (potere) venire con me al cinema?", instr="填空", size=20.5, gap=10)
b.ex("B1", "单选", "B", "mi piacerebbe 后直接接不定式，不加 di",
     "«Mi piacerebbe ___ un libro.» A. di leggere · B. leggere · C. leggo", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　IL PERIODO IPOTETICO", 24)
c.para("Con «se» + presente usiamo il presente o il futuro: «Se piove, resto a casa»; «Se piove, resterò a casa». È il periodo ipotetico della realtà: la condizione è possibile, e la conseguenza è vera.", 21.5)
c.para("Ma attenzione: dopo «se» non va il condizionale. Non si dice «Se piove, resterei a casa»: con il presente, la conseguenza vuole il presente o il futuro, non il condizionale.", 21.5)
c.bridge("真实条件句：se + 现在时 → 现在时/将来时；se 后不用条件式。")
c.ex("B2", "完成句子", "resto", "se + 现在时 → 现在时 resto",
     "Se piove, io ___ (restare) a casa a leggere.", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "andremo", "se + 现在时 → 将来时 andremo",
     "Se nevica, noi ___ (andare) al mercatino domani.", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "ho", "se + 现在时：ho tempo",
     "Se ___ (avere) tempo, leggo un libro stasera.", instr="填空", size=20.5, gap=10)
c.ex("B2", "单选", "B", "se + 现在时后用现在时 resto",
     "«Se piove, ___ a casa.» A. resterei · B. resto · C. restavo", size=20.5, gap=10)
c.end_report()

# ---- Manzoni image under the B1 column (measured below the flow end) ----
dy0 = b.y + 16
print("P7 B1 flow ends y=", b.y, "manzoni slot y0=", dy0)
if dy0 + 330 + 100 <= 1560:
    image(p, "manzoni.jpg", COLX[1] + 81, dy0, 260, 330)
    caption(p, COLX[1] + 81, dy0 + 330, 260, "Alessandro Manzoni, l'autore dei «Promessi sposi»: la lingua italiana è anche la sua.",
            "Foto: Francesco Hayez — Wikimedia Commons, dominio pubblico")
else:
    print("  !! P7 MANZONI NOSPACE: y0=", dy0)

# ---- col 3: errori tipici + parola + lettori ----
bx = COLX[3]
errs = [
    ("«Ieri andavo a Milano.»", "→ «Ieri sono andato a Milano.» Un fatto finito vuole il passato prossimo.", "已完成的动作，用近过去时"),
    ("«Se piove, resterei a casa.»", "→ «Se piove, resto a casa.» Dopo «se» + presente non va il condizionale.", "se + 现在时后不用条件式"),
    ("«Mi piacerebbe di andare.»", "→ «Mi piacerebbe andare.» Dopo «mi piacerebbe» non c'è «di».", "mi piacerebbe 后接不定式，不加 di"),
    ("«I libri sono interessante.»", "→ «I libri sono interessanti.» L'aggettivo concorda con il nome.", "形容词与名词性数一致"),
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
wt = "« la rimonta » è quando una squadra va sotto e poi vince: 3–1 a San Siro, il 12 novembre."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("rimonta = 逆转。本周见第 1 版与第 4 版：意大利对法国逆转，对比利时没有。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA　本周生词", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "rimonta = 逆转。本周见第 1 版与第 4 版：意大利对法国逆转，对比利时没有。", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! Questa settimana leggo a BookCity. E voi?» — esempio della redazione"
li = "Esempio della redazione: nessuna lettera vera è arrivata in tempo."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(li, "serif", False, 20, CW - 44)) * 29 + 8 + len(wrap("这是编辑部示例，非真实来信。截稿时未收到真实来信与最佳作文，顺延 VOL.6。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "LETTERE DEI LETTORI", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, li, 20, "serif", False, GREY, CW - 44, 1.42) + 8
p.para(bx + 22, yy3 + 20, "这是编辑部示例，非真实来信。截稿时未收到真实来信与最佳作文，顺延 VOL.6。", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frasi della settimana (verbatim from this issue) ----
fy = 1700
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　本周金句（逐字摘自本期文章）", 27, "sans", True, OLIVE)
quotes = [
    ("«la prima sconfitta della Francia di Zidane»", "齐达内治下法国队的首场失利。", "Pagina 1"),
    ("«All'Italia bastava un pareggio»", "意大利只需一场平局。", "Pagina 1"),
    ("«il posto vuoto non si dimentica»", "空着的位置不会被忘记。", "Pagina 2"),
    ("«sette giorni di libri, ragioni e follie»", "七天，书、理性与疯狂。", "Pagina 3"),
    ("«la strada per gli ottavi è ancora lunga»", "通往八分之一决赛的路还很长。", "Pagina 4"),
    ("«uno sconto vero deve dire il prezzo più basso»", "真正的折扣必须标明最低价。", "Pagina 5"),
    ("«i muri portanti non si toccano»", "承重墙不能动。", "Pagina 6"),
    ("«approvato dal governo non vuol dire già legge»", "政府批准不等于已经是法律。", "Pagina 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 158
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- prossima settimana ----
py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "LA PROSSIMA SETTIMANA　下期预告 (VOL.6)", 24, "sans", True, "#cac8ba")
p.para(MX + 28, py + 84, "I risultati della 12ª giornata e la classifica aggiornata; la 13ª giornata e la Champions; la manovra verso il voto. E poi: le vostre lettere vere e i testi migliori della pagina 8. A lunedì!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
