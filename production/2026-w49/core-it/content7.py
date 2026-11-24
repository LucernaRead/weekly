# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w49/core-it/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LINGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LINGUA　语言", "La Lucerna", "聚焦语言　Tre livelli, tre strumenti　三个级别，三件工具")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　IL FUTURO SEMPLICE", 24)
a.para("Per parlare del futuro usiamo il futuro semplice: andrò, vedremo, leggerò. «Domenica vedremo il sorteggio» vuol dire che lo vedremo, di sicuro. Il futuro è il tempo dei programmi: «Lunedì andrò al mercatino, martedì comprerò un libro».", 21.5)
a.para("Attenzione: con «andare» il futuro è «andrò, andrai, andrà»; con «vedere» è «vedrò». E per questa settimana: «Il 6 dicembre sapremo il girone; l'11 dicembre vedremo la finale di Sanremo Giovani».", 21.5)
a.bridge("谈未来用简单将来时：andrò、vedremo、leggerò；表示计划与确定会发生的事。")
a.ex("A2", "完成句子", "andrò", "andare 将来时 io：andrò",
     "Lunedì io ___ (andare) al mercatino del Duomo.", instr="填空", size=20.5, gap=10)
a.ex("A2", "完成句子", "vedremo", "vedere 将来时 noi：vedremo",
     "Domenica noi ___ (vedere) il sorteggio in televisione.", instr="填空", size=20.5, gap=10)
a.ex("A2", "完成句子", "comprerò", "comprare 将来时 io：comprerò",
     "Al mercatino io ___ (comprare) un regalo.", instr="填空", size=20.5, gap=10)
a.ex("A2", "单选", "B", "谈未来用将来时 vedrò",
     "Domenica ___ il sorteggio. A. vedo · B. vedrò · C. vedevo", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IL CONGIUNTIVO", 24)
b.para("Dopo «è probabile che» e «bisogna che» usiamo il congiuntivo presente: cambi, voti, trovi, decida. «È probabile che il testo cambi» vuol dire che forse cambia.", 21.5)
b.para("Con «pensare che» e «credere che» spesso serve il congiuntivo: «Penso che la Lazio vinca lo scudetto». Ma con «so che» no: «So che la Lazio è prima».", 21.5)
b.bridge("表可能、必要、认为时用虚拟式现在时：cambi、voti、trovi、decida。")
b.ex("B1", "完成句子", "cambi", "è probabile che + 虚拟式 cambi",
     "È probabile che il testo ___ (cambiare) ancora.", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "vinca", "pensare che + 虚拟式 vinca",
     "Penso che la Lazio ___ (vincere) lo scudetto.", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "trovi", "bisogna che + 虚拟式 trovi",
     "Bisogna che il governo ___ (trovare) le coperture.", instr="填空", size=20.5, gap=10)
b.ex("B1", "单选", "B", "pensare che 后用虚拟式 vinca",
     "«Penso che la Lazio ___.» A. vince · B. vinca · C. vincerà", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　IL PERIODO IPOTETICO", 24)
c.para("Con «se» + congiuntivo imperfetto usiamo il condizionale presente: «Se piovesse, resterei a casa». È il periodo ipotetico dell'irrealtà: la condizione non è vera, è solo un sogno o un desiderio.", 21.5)
c.para("Ma attenzione: «Se avessi tempo, leggerei di più» — il congiuntivo imperfetto dopo «se», il condizionale nella conseguenza. Non si dice «Se avrei tempo»: dopo «se» non va il condizionale.", 21.5)
c.bridge("非真实条件句：se + 虚拟式未完成过去时 → 条件式；se 后不用条件式。")
c.ex("B2", "完成句子", "resterei", "se + 虚拟式 → 条件式 resterei",
     "Se piovesse, io ___ (restare) a casa a leggere.", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "leggeremmo", "se + 虚拟式 → 条件式 leggeremmo",
     "Se avessimo tempo, noi ___ (leggere) di più.", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "avessi", "avere 虚拟式未完成过去时 io：avessi",
     "Se io ___ (avere) tempo, andrei a BookCity.", instr="填空", size=20.5, gap=10)
c.ex("B2", "单选", "B", "se + 虚拟式后用条件式 resterei",
     "«Se piovesse, ___ a casa.» A. resto · B. resterei · C. restavo", size=20.5, gap=10)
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
    ("«Domenica vedo il sorteggio.»", "→ «Domenica vedrò il sorteggio.» Per il futuro serve il futuro semplice.", "谈未来用将来时，不用现在时"),
    ("«Se avrei tempo, leggerei.»", "→ «Se avessi tempo, leggerei.» Dopo «se» va il congiuntivo imperfetto.", "se 后用虚拟式，不用条件式"),
    ("«Penso che la Lazio vince.»", "→ «Penso che la Lazio vinca.» Dopo «pensare che» va il congiuntivo.", "pensare che 后用虚拟式"),
    ("«Mi piace i libri.»", "→ «Mi piacciono i libri.» Il verbo «piacere» concorda con il soggetto.", "piacere 与主语性数一致"),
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
wt = "« il sorteggio » è quando si decide chi gioca contro chi: domenica 6 dicembre, alle 18, a Belfast."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("sorteggio = 抽签。见第 1 版：周日晚上意大利抽出欧洲杯预选赛对手。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PAROLA　本周生词", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "sorteggio = 抽签。见第 1 版：周日晚上意大利抽出欧洲杯预选赛对手。", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 26
lt = "«Ciao! Questa settimana vado al mercatino del Duomo. E voi?» — esempio della redazione"
li = "Esempio della redazione: nessuna lettera vera è arrivata in tempo."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(li, "serif", False, 20, CW - 44)) * 29 + 8 + len(wrap("这是编辑部示例，非真实来信。截稿时未收到真实来信与最佳作文，顺延 VOL.7。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "LETTERE DEI LETTORI", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, li, 20, "serif", False, GREY, CW - 44, 1.42) + 8
p.para(bx + 22, yy3 + 20, "这是编辑部示例，非真实来信。截稿时未收到真实来信与最佳作文，顺延 VOL.7。", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frasi della settimana (verbatim from this issue) ----
fy = 1700
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASI DELLA SETTIMANA　本周金句（逐字摘自本期文章）", 27, "sans", True, OLIVE)
quotes = [
    ("«L'Italia è testa di serie»", "意大利是第一档球队。", "Pagina 1"),
    ("«resta capolista, con 32 punti»", "继续以 32 分领跑。", "Pagina 1"),
    ("«il ponte va dal 5 all'8 dicembre»", "桥周从 12 月 5 日到 8 日。", "Pagina 2"),
    ("«sette giorni di libri, ragioni e follie»", "七天，书、理性与疯狂。", "Pagina 3"),
    ("«La partita più bella è Atalanta–Inter»", "最精彩的比赛是亚特兰大–国米。", "Pagina 4"),
    ("«sei giovani, sei canzoni, un solo posto»", "六位年轻人，六首歌，一个名额。", "Pagina 5"),
    ("«il calendario è stretto»", "日程很紧。", "Pagina 6"),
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
p.text(MX + 28, py + 44, "LA PROSSIMA SETTIMANA　下期预告 (VOL.7)", 24, "sans", True, "#cac8ba")
p.para(MX + 28, py + 84, "I risultati della 13ª giornata e la classifica aggiornata; il girone dell'Italia a Euro 2028; i vincitori del Torino Film Festival; la Coppa Italia. E poi: le vostre lettere vere e i testi migliori della pagina 8. A lunedì!", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
