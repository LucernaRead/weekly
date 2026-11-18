# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-it-zh-tw/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LINGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　語言", "La Lucerna", "聚焦語言　Tre livelli, tre strumenti　三個級別，三件工具")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　L'IMPERFETTO", 24)
a.para("Per descrivere il passato usiamo l'imperfetto: ero, andavo, leggevo. Quando ero bambino, andavo a scuola a piedi e leggevo molti libri. L'imperfetto racconta come erano le cose, non un fatto finito.", 21.5)
a.para("E per questa settimana: mentre BookCity apriva a Milano, a Torino apriva il cinema. L'imperfetto è il tempo delle descrizioni: «Mentre leggevo, pioveva».", 21.5)
a.bridge("描述過去用未完成過去時：ero、andavo、leggevo；表示背景、習慣。")
a.ex("A2", "完成句子", "andavo", "andare 未完成過去時 io：andavo",
     "Quando ero bambino, io ___ (andare) a scuola a piedi.", instr="填空", size=20.5, gap=10)
a.ex("A2", "完成句子", "leggevo", "leggere 未完成過去時 io：leggevo",
     "Da piccolo, io ___ (leggere) molti libri.", instr="填空", size=20.5, gap=10)
a.ex("A2", "完成句子", "leggevamo", "leggere 未完成過去時 noi：leggevamo",
     "Mentre noi ___ (leggere), pioveva.", instr="填空", size=20.5, gap=10)
a.ex("A2", "單選", "B", "已完成的動作，用近過去時 sono andato",
     "Ieri ___ a Milano. A. andavo · B. sono andato · C. vado", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL CONDIZIONALE", 24)
b.para("Per i desideri usiamo il condizionale presente: vorrei, mi piacerebbe, potrei. «Vorrei andare a BookCity» vuol dire che lo desidero, non che ci vado di sicuro.", 21.5)
b.para("Con «mi piacerebbe» serve l'infinito, senza «di»: «Mi piacerebbe vedere un film». E con «vorrei» la stessa regola: «Vorrei leggere un libro nuovo».", 21.5)
b.bridge("表願望用條件式：vorrei、mi piacerebbe、potrei；後接不定式，不加 di。")
b.ex("B1", "完成句子", "vorrei", "volere 條件式 io：vorrei",
     "Io ___ (volere) andare a BookCity lunedì.", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "piacerebbe", "piacere 條件式：piacerebbe",
     "A noi ___ (piacere) vedere un film a Torino.", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "potresti", "potere 條件式 tu：potresti",
     "Tu ___ (potere) venire con me al cinema?", instr="填空", size=20.5, gap=10)
b.ex("B1", "單選", "B", "mi piacerebbe 後直接接不定式，不加 di",
     "«Mi piacerebbe ___ un libro.» A. di leggere · B. leggere · C. leggo", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　IL PERIODO IPOTETICO", 24)
c.para("Con «se» + presente usiamo il presente o il futuro: «Se piove, resto a casa»; «Se piove, resterò a casa». È il periodo ipotetico della realtà: la condizione è possibile, e la conseguenza è vera.", 21.5)
c.para("Ma attenzione: dopo «se» non va il condizionale. Non si dice «Se piove, resterei a casa»: con il presente, la conseguenza vuole il presente o il futuro, non il condizionale.", 21.5)
c.bridge("真實條件句：se + 現在時 → 現在時／將來時；se 後不用條件式。")
c.ex("B2", "完成句子", "resto", "se + 現在時 → 現在時 resto",
     "Se piove, io ___ (restare) a casa a leggere.", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "andremo", "se + 現在時 → 將來時 andremo",
     "Se nevica, noi ___ (andare) al mercatino domani.", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "ho", "se + 現在時：ho tempo",
     "Se ___ (avere) tempo, leggo un libro stasera.", instr="填空", size=20.5, gap=10)
c.ex("B2", "單選", "B", "se + 現在時後用現在時 resto",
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
    ("«Ieri andavo a Milano.»", "→ «Ieri sono andato a Milano.» Un fatto finito vuole il passato prossimo.", "已完成的動作，用近過去時"),
    ("«Se piove, resterei a casa.»", "→ «Se piove, resto a casa.» Dopo «se» + presente non va il condizionale.", "se + 現在時後不用條件式"),
    ("«Mi piacerebbe di andare.»", "→ «Mi piacerebbe andare.» Dopo «mi piacerebbe» non c'è «di».", "mi piacerebbe 後接不定式，不加 di"),
    ("«I libri sono interessante.»", "→ «I libri sono interessanti.» L'aggettivo concorda con il nome.", "形容詞與名詞性數一致"),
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
wt = "« la rimonta » è quando una squadra va sotto e poi vince: 3–1 a San Siro, il 12 novembre."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("rimonta = 逆轉。本週見第 1 版與第 4 版：義大利對法國逆轉，對比利時沒有。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA　本週生詞", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "rimonta = 逆轉。本週見第 1 版與第 4 版：義大利對法國逆轉，對比利時沒有。", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! Questa settimana leggo a BookCity. E voi?» — esempio della redazione"
li = "Esempio della redazione: nessuna lettera vera è arrivata in tempo."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(li, "serif", False, 20, CW - 44)) * 29 + 8 + len(wrap("這是編輯部示例，非真實來信。截稿時未收到真實來信與最佳作文，順延 VOL.6。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "LETTERE DEI LETTORI", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, li, 20, "serif", False, GREY, CW - 44, 1.42) + 8
p.para(bx + 22, yy3 + 20, "這是編輯部示例，非真實來信。截稿時未收到真實來信與最佳作文，順延 VOL.6。", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frasi della settimana (verbatim from this issue) ----
fy = 1700
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　本週金句（逐字摘自本期文章）", 27, "sans", True, OLIVE)
quotes = [
    ("«la prima sconfitta della Francia di Zidane»", "席丹治下法國隊的首場失利。", "Pagina 1"),
    ("«All'Italia bastava un pareggio»", "義大利只需一場平局。", "Pagina 1"),
    ("«il posto vuoto non si dimentica»", "空著的位置不會被忘記。", "Pagina 2"),
    ("«sette giorni di libri, ragioni e follie»", "七天，書、理性與瘋狂。", "Pagina 3"),
    ("«la strada per gli ottavi è ancora lunga»", "通往八分之一決賽的路還很長。", "Pagina 4"),
    ("«uno sconto vero deve dire il prezzo più basso»", "真正的折扣必須標明最低價。", "Pagina 5"),
    ("«i muri portanti non si toccano»", "承重牆不能動。", "Pagina 6"),
    ("«approvato dal governo non vuol dire già legge»", "政府批准不等於已經是法律。", "Pagina 6"),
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
p.text(MX + 28, py + 44, "LA PROSSIMA SETTIMANA　下期預告 (VOL.6)", 24, "sans", True, "#cac8ba")
p.para(MX + 28, py + 84, "I risultati della 12ª giornata e la classifica aggiornata; la 13ª giornata e la Champions; la manovra verso il voto. E poi: le vostre lettere vere e i testi migliori della pagina 8. A lunedì!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
