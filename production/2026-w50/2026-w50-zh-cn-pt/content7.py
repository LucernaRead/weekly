# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-pt/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Foco de língua", "Lucerna", "语言聚焦　三个级别，三个主题　Três níveis, três temas")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冬天词语　Palavras de inverno", 24)
a.para("As palavras desta semana: 大雪 (dàxuě, Neve Grande), 降温 (jiàngwēn, da temperatura, descer), 雨夹雪 (yǔjiāxuě, chuva com neve), 偏低 (piāndī, abaixo do normal).", 21.5)
a.glossline("As palavras de medida ainda contam: 一场雪 (uma nevada), 一股冷空气 (uma massa de ar frio), 一件厚外套 (um casaco grosso).")
a.ex("A2", "完成句子", "股", "一股冷空气 — uma massa de ar frio.",
     "一___冷空气来了，气温降下来了。", instr="Completa", size=20, gap=10)
a.ex("A2", "单选", "A", "Um casaco grosso — 一件厚外套, uma das palavras de medida desta semana.",
     "冬天出门，要穿什么？ A. 一件厚外套 · B. 一场雪 · C. 一股冷空气", size=20, gap=10)
a.ex("A2", "完成句子", "雨夹雪", "yǔjiāxuě — chuva com neve; no norte, a chuva torna-se neve ou chuva com neve.",
     "北方雨转雪或者___。", instr="Completa", size=20, gap=10)
a.ex("A2", "单选", "C", "Uma queda de neve leva 场, não 股 nem 座.",
     "哪个说法对？ A. 一股雪 · B. 一座雪 · C. 一场雪", size=20, gap=10)
a.para("Mais uma para praticar: 「家里有暖气吗？」 (O aquecimento está ligado em casa?) Quando chega o inverno, pergunta primeiro e depois veste um casaco.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　Hora e datas", 24)
b.para("O chinês dá os tempos do maior para o menor: ano, mês, dia, dia da semana, parte do dia, hora. Exemplos deste número: 「12月7日星期一」 (seg. 7 dez.), 「12月9日星期三」 (qua. 9 dez.), 「12月10日星期四」 (qui. 10 dez.), 「12月12日星期六」 (sáb. 12 dez.). A maior unidade primeiro, nada fora de ordem.", 21.5)
b.glossline("Assim, o inglês «Saturday, Dec 12» torna-se 12月12日星期六.")
b.ex("B1", "单选", "A", "12 dez. é um sábado — 星期六.",
     "「12月12日」是星期几？ A. 星期六 · B. 星期五 · C. 星期日", size=20, gap=10)
b.ex("B1", "完成句子", "3", "O CET-6 dura das 15:00 às 17:25.",
     "四级上午9点到11点20分，六级下午___点到5点25分。", instr="Completa", size=20, gap=10)
b.ex("B1", "单选", "A", "Ordem do maior para o menor: 12 dez., sábado.",
     "哪个顺序对？ A. 12月12日星期六 · B. 星期六12月12日 · C. 星期六四六级12月12日", size=20, gap=10)
b.ex("B1", "完成句子", "10", "Os Prémios Nobel são entregues a 10 dez.",
     "诺贝尔奖在12月___日星期四颁奖。", instr="Completa", size=20, gap=10)
b.para("Mais duas palavras: 上午 (shàngwǔ) é a manhã, antes do meio-dia; 下午 (xiàwǔ) é a tarde; 晚上 (wǎnshang) é a noite. A 12 dez.: 上午考试，下午考试，晚上看电影。", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　预报与事实　Previsões e factos", 24)
c.para("Quando uma história envolve uma afirmação (说法), separa três tipos de frase: afirmações (说法), dados (数据) e previsões (预报). A página 6 é o exemplo: 「12月5日之后要降温」 é uma previsão do gabinete de meteorologia: esperada, ainda não contada — enquanto a percentagem de 65,0% da gripe é um dado relatado, já contado, não uma hipótese.", 21.5)
c.glossline("Pergunta perante cada número: de quem é e quando foi medido?")
c.ex("B2", "单选", "C", "Uma previsão do gabinete meteorológico.",
     "「12月5日之后要降温」在第6版里是什么？ A. 已经量完的事实 · B. 广告词 · C. 气象部门的预报", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — uma previsão, esperada, ainda não certa.",
     "「12月9日左右开放下载」是___，还没发生。", instr="Completa", size=20, gap=10)
c.ex("B2", "单选", "B", "Primeiro os dados e a fonte; o título por último.",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "数字", "shùzì — os números; primeiro os números, depois as afirmações.",
     "读新闻的时候，先看___，再看说法。", instr="Completa", size=20, gap=10)
c.para("Tenta tu: na caixa do calendário da página 1, 「12月7日」 é uma data — um dado. As palavras num anúncio são afirmações. Consegues distingui-las?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「我报名了考研，录取了。」", "→ 「我报名了考研，还没录取。」", "报名 (inscrever-se) não é 录取 (ser admitido)."),
    ("「雪场开板了，就是全开了。」", "→ 「开板了，不等于全开了。」", "开板 (abertura da época) não é 全开 (tudo aberto)."),
    ("「《偷偷藏不住》定档了，就是上映了。」", "→ 「定档了，不等于上映了。」", "定档 (programado) não é 上映 (estreado)."),
    ("「他高兴的去考试」", "→ 「他高兴地去考试。」", "地 (de) marca como se faz uma ação."),
]
eh = 74 + sum(72 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "易错诊所　Clínica de erros", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「先打准考证，再去考试。」A estrutura 先…再… faz uma coisa primeiro, depois a seguinte."
wcn = "Estrutura: 先 … 再 … — primeiro faz X, depois faz Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Estrutura frásica", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。12月7日是大雪，我想吃涮羊肉。12月12日，我要考四级。考完试，我想去看《偷偷藏不住》。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.6曾预告本期（VOL.7）刊登真实来信和最佳作文；截至11月30日截稿，仍未收到，继续征集，顺延至VOL.8。延期不是取消。Nota da redação: o VOL.6 prometeu cartas verdadeiras no VOL.7; até 30 nov. não chegou nenhuma. Adiado, não cancelado — transferido para o VOL.8."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　Cantinho dos leitores", 23, "sans", True, OLIVE)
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
p.text(MX, fy + 24, "本周金句　Frases da semana (à letra, dos artigos deste número)", 27, "sans", True, OLIVE)
quotes = [
    ("「大雪到了，采冰开始了」", "A Neve Grande chegou, e começa a colheita do gelo.", "Página 1"),
    ("「先暖后冷」", "Primeiro quente, depois frio.", "Página 6"),
    ("「得过一次，还会再得」", "Apanhaste uma vez, podes apanhar outra vez.", "Página 2"),
    ("「大圣回来了」", "O Rei Macaco voltou.", "Página 3"),
    ("「一周三赛」", "Três jogos numa semana.", "Página 4"),
    ("「一天三件事」", "Três coisas num dia.", "Página 5"),
    ("「总体偏暖」", "No conjunto, mais quente do que o normal.", "Página 6"),
    ("「先看预报，再加衣服」", "Vê primeiro a previsão, depois veste o casaco.", "Página 2"),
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
p.text(MX + 28, py + 44, "下期预告　A próxima semana (VOL.8)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.8：考研初试考完了，冰雪大世界开园了吗？冬至快到了，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
