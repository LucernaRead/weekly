# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-it/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Focus linguistico", "Lucerna", "语言聚焦　三个级别，三个主题　Tre livelli, tre temi")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　流行语里的新词　Parole nuove", 24)
a.para("Le parole di questa settimana: 词元 (cíyuán, Token), 手搓 (shǒucuō, fare a mano, non con l'AI), 夯爆了 (hāngbào le, esplodere, diventare virale). Dieci parole di moda sono uscite il 1° dic., e 词元登顶了 — Token è al primo posto.", 21.5)
a.glossline("Le parole di misura contano ancora: 一个词元 (un token), 一句流行语 (una parola di moda), 一部手机 (un telefono).")
a.ex("A2", "单选", "B", "Token, l'unità di base che conta l'AI.",
     "「词元」是什么意思？ A. 一个词典 · B. Token，AI算字的基本单位 · C. 一个词语", size=20, gap=10)
a.ex("A2", "完成句子", "手搓", "shǒucuō — fare a mano, non con l'AI.",
     "不用AI模板，自己动手做，叫___。", instr="Completa", size=20, gap=10)
a.ex("A2", "单选", "C", "Una parola di moda prende 句, non 股 o 座.",
     "哪个说法对？ A. 一股词元 · B. 一座流行语 · C. 一句流行语", size=20, gap=10)
a.ex("A2", "完成句子", "夯爆了", "hāngbào le — esplodere, diventare virale.",
     "这部电影一上映就___了，到处都在说。", instr="Completa", size=20, gap=10)
a.para("Un'altra da provare: 「手搓」是今年的新词：不用AI模板，自己动手做。AI越厉害，手搓越值钱。", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　流行语的句式　Modelli", 24)
b.para("Le parole di moda cinesi amano un modello: ××友好型 (favorevole a ××) e 新大众×× (la nuova massa ××). La ×× è uno spazio — ci puoi mettere molte parole. La novità è il modello, non la parola.", 21.5)
b.glossline("Così anche 「中国购物开箱」 (China Haul) è un modello: creator stranieri che condividono video di shopping in Cina.")
b.ex("B1", "单选", "A", "La ×× è uno spazio — ci stanno molte parole.",
     "「××友好型」里的××是什么意思？ A. 可以换成很多词 · B. 一个固定的词 · C. 一个人名", size=20, gap=10)
b.ex("B1", "完成句子", "友好型", "Favorevole agli anziani.",
     "对老年人友好的设计，叫老年___。", instr="Completa", size=20, gap=10)
b.ex("B1", "单选", "B", "Creator stranieri: video di shopping in Cina.",
     "「中国购物开箱」是什么？ A. 在中国买东西 · B. 海外博主分享在华购物开箱视频 · C. 一个购物网站", size=20, gap=10)
b.ex("B1", "完成句子", "一人公司", "Azienda di una persona, gestita con agenti AI.",
     "一个人借助AI智能体闭环创业，叫___。", instr="Completa", size=20, gap=10)
b.para("Altre due parole: 不烧心 (bù shāoxīn) e 大结果 (dà jiéguǒ). 不烧心是说吃了不难受；大结果是说把小快乐、小收获也叫“大结果”，反着说。流行语里，有一半和AI有关。", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　十个词，一张快照　Istantanea", 24)
c.para("Le dieci parole di moda del 2026 sono un'istantanea dell'anno: cinque delle dieci parlano di AI — 词元、手搓、××友好型、新大众××、一人公司。L'AI ha cambiato il modo di lavorare, e le parole sono cambiate con lei.", 21.5)
c.glossline("Chiedi per ogni parola di moda: chi la usa, e da dove viene?")
c.ex("B2", "单选", "C", "Cinque delle dieci parlano di AI.",
     "十个流行语里，有几个和AI直接相关？ A. 两个 · B. 三个 · C. 五个", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "Un'istantanea dell'anno.",
     "十个词就是2026年中国社会的一张___。", instr="Completa", size=20, gap=10)
c.ex("B2", "单选", "A", "Assenza dibattuta; le liste non sono unanimi.",
     "「画地为牢」落选了，说明什么？ A. 有人争论，榜单不是人人都同意 · B. 这个词没人用 · C. 这个词是错的", size=20, gap=10)
c.ex("B2", "完成句子", "中式DNA觉醒", "La decima parola: il risveglio del DNA cinese.",
     "十大流行语的第十个是___。", instr="Completa", size=20, gap=10)
c.para("Prova tu: in questo numero, quali parole saranno ancora vive l'anno prossimo? 词元，还是手搓？", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「开园了，就是开幕式开了。」", "→ 「开园了，不等于开幕式开了。」", "L'apertura di un parco non è una cerimonia."),
    ("「预售破了1亿，就是票房1亿。」", "→ 「预售破了1亿，不等于票房1亿。」", "Le prevendite non sono il botteghino."),
    ("「报名人数347万，就是录取347万。」", "→ 「报名人数不是录取人数。」", "I candidati non sono gli ammessi."),
    ("「曲线拐头了，就是考研又热了。」", "→ 「拐头了，不等于又热了。」", "Una svolta non è un boom."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易错诊所　Clinica degli errori", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「这不是一道菜，而是一整套知识和实践。」不是…而是…：先说不是什么，再说是什么。"
wcn = "Struttura: 不是 … 而是 … — non X, ma Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Struttura di frase", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月16日，我想去看《复仇者联盟5》。12月19日，我哥哥要考考研，我给他加油。12月20日，我想去哈尔滨看冰雪大世界。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.6曾预告VOL.7刊登真实来信和最佳作文；截至12月7日，仍未收到，顺延至VOL.9。延期不是取消。Nota della redazione: nessuna lettera vera entro il 7 dic. Rimandata al VOL.9, non cancellata."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　Angolo dei lettori", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- P7 image (brush) below the letters box ----
iy7 = col3_end + 12
image(p, "brush.jpg", bx, iy7, CW, 130)
cy7 = caption(p, bx, iy7 + 130, CW, "毛笔（资料图）。写中文，先从一笔一画开始。",
              "Photo: Mx. Granger — CC0 (Wikimedia Commons)")
img_end = cy7
print("P7 image ends", img_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, img_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Frasi della settimana (alla lettera, dagli articoli di questo numero)", 27, "sans", True, OLIVE)
quotes = [
    ("「预售破亿」", "Le prevendite hanno superato i 100 milioni di ¥.", "Pagina 1"),
    ("「去之前，先看公告」", "Prima di partire, controlla l'avviso.", "Pagina 2"),
    ("「三餐四季」", "Tre pasti al giorno, quattro stagioni all'anno.", "Pagina 3"),
    ("「先看出发，再看过弯」", "Guarda la partenza, poi le curve.", "Pagina 4"),
    ("「先考这一轮」", "Prima viene il turno scritto.", "Pagina 5"),
    ("「曲线第一次拐了头」", "La curva ha girato per la prima volta.", "Pagina 6"),
    ("「词元登顶」", "Token prende il primo posto.", "Pagina 7"),
    ("「先看数字，再看说法」", "Controlla prima i numeri, poi le affermazioni.", "Pagina 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　La prossima settimana (VOL.9)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.9：冬至到了，跨年夜《沙丘3》来了，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
