# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-it/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Focus linguistico", "Lucerna", "语言聚焦　三个级别，三个主题　Tre livelli, tre temi")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬天词语　Parole d'inverno", 24)
a.para("Le parole di questa settimana: 大雪 (dàxuě, la Grande Neve), 降温 (jiàngwēn, abbassamento della temperatura), 雨夹雪 (yǔjiāxuě, nevischio, pioggia mista a neve), 偏低 (piāndī, sotto la norma).", 21.5)
a.glossline("Le parole di misura contano ancora: 一场雪 (una nevicata), 一股冷空气 (una massa d'aria fredda), 一件厚外套 (un cappotto pesante).")
a.ex("A2", "完成句子", "股", "一股冷空气 — una massa d'aria fredda.",
     "一___冷空气来了，气温降下来了。", instr="Completa", size=20, gap=10)
a.ex("A2", "单选", "A", "Un cappotto pesante — 一件厚外套, una delle parole di misura di questa settimana.",
     "冬天出门，要穿什么？ A. 一件厚外套 · B. 一场雪 · C. 一股冷空气", size=20, gap=10)
a.ex("A2", "完成句子", "雨夹雪", "yǔjiāxuě — nevischio; al nord, la pioggia diventa neve o nevischio.",
     "北方雨转雪或者___。", instr="Completa", size=20, gap=10)
a.ex("A2", "单选", "C", "Una nevicata prende 场, non 股 o 座.",
     "哪个说法对？ A. 一股雪 · B. 一座雪 · C. 一场雪", size=20, gap=10)
a.para("Un'altra da provare: 「家里有暖气吗？」 (Il riscaldamento è acceso a casa?) Quando arriva l'inverno, controlla prima la previsione, poi metti un cappotto.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　Ora e date", 24)
b.para("Il cinese dà i tempi dal grande al piccolo: anno, mese, giorno, giorno della settimana, momento del giorno, ora. Esempi di questo numero: 「12月7日星期一」 (lun. 7 dic.), 「12月9日星期三」 (mer. 9 dic.), 「12月10日星期四」 (gio. 10 dic.), 「12月12日星期六」 (sab. 12 dic.). L'unità più grande prima, niente fuori ordine.", 21.5)
b.glossline("Così l'inglese «Saturday, Dec 12» diventa 12月12日星期六.")
b.ex("B1", "单选", "A", "Il 12 dic. è sabato — 星期六.",
     "「12月12日」是星期几？ A. 星期六 · B. 星期五 · C. 星期日", size=20, gap=10)
b.ex("B1", "完成句子", "3", "Il CET-6 dura dalle 15:00 alle 17:25.",
     "四级上午9点到11点20分，六级下午___点到5点25分。", instr="Completa", size=20, gap=10)
b.ex("B1", "单选", "A", "Ordine dal grande al piccolo: 12 dic., sabato.",
     "哪个顺序对？ A. 12月12日星期六 · B. 星期六12月12日 · C. 星期六四六级12月12日", size=20, gap=10)
b.ex("B1", "完成句子", "10", "I Premi Nobel vengono assegnati il 10 dic.",
     "诺贝尔奖在12月___日星期四颁奖。", instr="Completa", size=20, gap=10)
b.para("Altre due parole: 上午 (shàngwǔ) è la mattina, prima di mezzogiorno; 下午 (xiàwǔ) è il pomeriggio; 晚上 (wǎnshang) è la sera. Il 12 dic.: 上午考试，下午考试，晚上看电影。", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　预报与事实　Previsioni e fatti", 24)
c.para("Quando una storia contiene un'affermazione (说法), separa tre tipi di frase: affermazioni (说法), dati (数据) e previsioni (预报). Pagina 6 è l'esempio: 「12月5日之后要降温」 è una previsione dell'ufficio meteo: attesa, non ancora contata — mentre la quota del 65,0% dell'influenza è un dato riportato, già contato, non un'ipotesi.", 21.5)
c.glossline("Chiedi per ogni numero: di chi è e quando è stato misurato?")
c.ex("B2", "单选", "C", "Una previsione dell'ufficio meteorologico.",
     "「12月5日之后要降温」在第6版里是什么？ A. 已经量完的事实 · B. 广告词 · C. 气象部门的预报", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — una previsione, attesa, non ancora certa.",
     "「12月9日左右开放下载」是___，还没发生。", instr="Completa", size=20, gap=10)
c.ex("B2", "单选", "B", "Prima i dati e la fonte; il titolo per ultimo.",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "数字", "shùzì — i numeri; controlla prima i numeri, poi le affermazioni.",
     "读新闻的时候，先看___，再看说法。", instr="Completa", size=20, gap=10)
c.para("Prova tu: nella casella del calendario a pagina 1, 「12月7日」 è una data — un dato. Le parole in una pubblicità sono affermazioni. Sai distinguerle?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「我报名了考研，录取了。」", "→ 「我报名了考研，还没录取。」", "报名 (iscriversi) non è 录取 (essere ammessi)."),
    ("「雪场开板了，就是全开了。」", "→ 「开板了，不等于全开了。」", "开板 (apertura della stagione) non è 全开 (tutto aperto)."),
    ("「《偷偷藏不住》定档了，就是上映了。」", "→ 「定档了，不等于上映了。」", "定档 (programmato) non è 上映 (uscito)."),
    ("「他高兴的去考试」", "→ 「他高兴地去考试。」", "地 (de) indica come si fa un'azione."),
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
wt = "「先打准考证，再去考试。」La struttura 先…再… fa una cosa prima, poi la successiva."
wcn = "Struttura: 先…再… — prima X, poi Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Struttura di frase", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月7日是大雪，我想吃涮羊肉。12月12日，我要考四级。考完试，我想去看《偷偷藏不住》。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.6曾预告本期（VOL.7）刊登真实来信和最佳作文；截至11月30日截稿，仍未收到，继续征集，顺延至VOL.8。延期不是取消。Nota della redazione: il VOL.6 aveva promesso lettere vere nel VOL.7; entro il 30 nov. nessuna. Rimandato, non cancellato — al VOL.8."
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
    ("「大雪到了，采冰开始了」", "La Grande Neve è qui, e comincia la raccolta del ghiaccio.", "Pagina 1"),
    ("「先暖后冷」", "Prima caldo, poi freddo.", "Pagina 6"),
    ("「得过一次，还会再得」", "Presa una volta, puoi riprenderla.", "Pagina 2"),
    ("「大圣回来了」", "Il Re Scimmia è tornato.", "Pagina 3"),
    ("「一周三赛」", "Tre partite in una settimana.", "Pagina 4"),
    ("「一天三件事」", "Tre cose in un giorno.", "Pagina 5"),
    ("「总体偏暖」", "Nel complesso più caldo della norma.", "Pagina 6"),
    ("「先看预报，再加衣服」", "Controlla prima la previsione, poi metti il cappotto.", "Pagina 2"),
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
p.text(MX + 28, py + 44, "下期预告　La prossima settimana (VOL.8)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.8：考研初试考完了，冰雪大世界开园了吗？冬至快到了，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
