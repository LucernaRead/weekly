# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-zh-cn-pt/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Foco de língua", "Lucerna", "语言聚焦　三个级别，三个主题　Três níveis, três temas")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　冠军与供暖　Campeão", 24)
a.para("Palavras desta semana: 冠军 (guànjūn, o campeão), 亚军 (yàjūn, o segundo), 供暖 (gōngnuǎn, o aquecimento central), 暖气 (nuǎnqì, o aquecimento, um radiador), 寒潮 (háncháo, uma vaga de frio), 保暖 (bǎonuǎn, manter-se aquecido).", 21.5)
a.glossline("Os classificadores continuam a importar: 一座奖杯 (um troféu), 一股冷空气 (uma massa de ar frio), 一件厚外套 (um casaco grosso).")
a.ex("A2", "完成句子", "座", "奖杯 leva o classificador 座 zuò.",
     "BLG捧起了___奖杯。", instr="Completa", size=20, gap=10)
a.ex("A2", "单选", "A", "冠军 significa o campeão, o vencedor.",
     "「冠军」是什么意思？ A. 比赛里第一名 · B. 比赛里第二名 · C. 练习赛", size=20, gap=10)
a.ex("A2", "完成句子", "冠军", "guànjūn — o campeão; BLG ganhou-o a 15 nov.",
     "11月15日，BLG拿了___。", instr="Completa", size=20, gap=10)
a.ex("A2", "单选", "A", "Um casaco grosso leva 件, não 座 nem 股.",
     "哪个说法对？ A. 一件厚外套 · B. 一座厚外套 · C. 一股厚外套", size=20, gap=10)
a.para("Mais uma para praticar: 「家里有暖气吗？」 (O aquecimento está ligado em casa?) Quando chega o inverno, pergunta primeiro e depois veste um casaco.", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　时间与日期　Hora e datas", 24)
b.para("O chinês dá os tempos do maior para o menor: ano, mês, dia, dia da semana, parte do dia, hora. Exemplos deste número: 「11月27日星期五」 (sex. 27 nov.), 「11月28日星期六」 (sáb. 28 nov.), 「11月29日星期日」 (dom. 29 nov.). A maior unidade primeiro, nada fora de ordem.", 21.5)
b.glossline("Portanto, o inglês «Friday, Nov 27» fica 11月27日星期五.")
b.ex("B1", "单选", "A", "A 27 nov. é sexta-feira — 星期五.",
     "「11月27日」是星期几？ A. 星期五 · B. 星期六 · C. 星期日", size=20, gap=10)
b.ex("B1", "完成句子", "五", "A Black Friday é na sexta-feira, 27 nov.",
     "黑五在11月27日星期___。", instr="Completa", size=20, gap=10)
b.ex("B1", "单选", "A", "Ordem do maior para o menor: 27 nov., sexta-feira.",
     "哪个顺序对？ A. 11月27日星期五 · B. 星期五11月27日 · C. 星期五黑五11月27日", size=20, gap=10)
b.ex("B1", "完成句子", "29", "A semana da ópera encerra a 29 nov.",
     "粤剧周闭幕在11月___日。", instr="Completa", size=20, gap=10)
b.para("Mais duas palavras: 凌晨 (língchén) são as horas pequenas depois da meia-noite, antes do amanhecer; 傍晚 (bàngwǎn) é o curto intervalo mesmo antes de escurecer.", 21.5)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　读新闻　Ler as notícias", 24)
c.para("Quando uma notícia contém uma afirmação (说法), separa três tipos de frases: afirmações (说法), dados (数据) e previsões (预报). A página 6 é o exemplo: 「降温6到10℃」 é uma previsão do serviço meteorológico: esperada, ainda não contada — enquanto a reserva de carvão de 2.1亿吨 é um dado publicado, já contado, não uma suposição.", 21.5)
c.glossline("Pergunta perante cada número: de quem é e quando foi medido?")
c.ex("B2", "单选", "B", "「降温6到10℃」 é uma previsão do serviço meteorológico.",
     "「降温6到10℃」在第6版里是什么？ A. 已经量完的事实 · B. 气象部门的预报 · C. 广告词", size=20, gap=10)
c.ex("B2", "完成句子", "数据", "shùjù — números medidos, não afirmações.",
     "读新闻的时候，先看___，再看说法。", instr="Completa", size=20, gap=10)
c.ex("B2", "单选", "B", "Primeiro os dados e a fonte; o título por último.",
     "读新闻时，哪个做法最好？ A. 只看标题 · B. 先看数字和来源 · C. 只看评论", size=20, gap=10)
c.ex("B2", "完成句子", "预报", "yùbào — uma previsão, ainda não um facto.",
     "「两股冷空气要来了」是___，还没发生。", instr="Completa", size=20, gap=10)
c.para("Experimenta tu: no quadro do calendário da página 1, 「11月27日」 é uma data — um dado. As palavras de um anúncio são afirmações. Consegues distingui-las?", 21.5)
c.end_report()

# ---- col 3: error clinic + frame + letters + image ----
bx = COLX[3]
errs = [
    ("「他开心的去开暖气」", "→ 「他开心地去开暖气。」", "地 (de) marca como se faz uma ação."),
    ("「暖气来的很快」", "→ 「暖气来得很快。」", "得 (de) liga verbo + grau: 来得快."),
    ("「我买了两件外套件」", "→ 「我买了两件外套。」", "Ordem: número + classificador + substantivo."),
    ("「黑五在星期五11月27日」", "→ 「黑五在11月27日，星期五。」", "As horas vão do maior ao menor: o dia da semana por último."),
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
wt = "「先看预报，再加衣服。」A estrutura 先…再… dá a ordem das ações."
wcn = "Estrutura: 先 … 再 … — primeiro X, depois Y."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Estrutura frásica", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。11月15日凌晨3点，我早起看了S16总决赛，BLG 3比1赢了GEN，真好看！11月27日黑五，我想买一件厚外套。你们呢？」"
lcn = "编辑部示例信，不是真实来信。VOL.4曾预告本期刊登真实来信和最佳作文；截至11月16日截稿，仍未收到，继续征集。延期不是取消。Nota da redação: VOL.4 prometeu cartas reais em VOL.5; nenhuma chegou até 16 nov. Adiado, não cancelado."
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
              "Foto: Mx. Granger — CC0 (Wikimedia Commons)")
img_end = cy7
print("P7 image ends", img_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, img_end + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Frases da semana (à letra, dos artigos deste número)", 27, "sans", True, OLIVE)
quotes = [
    ("「BLG是冠军」", "O campeão é BLG.", "Página 4"),
    ("「供暖来了」", "O aquecimento está ligado.", "Página 2"),
    ("「粤剧唱了二十四天」", "A ópera cantou durante vinte e quatro dias.", "Página 3"),
    ("「让一追三」", "Perdeu uma, depois ganhou três.", "Página 1"),
    ("「黑五买进口货」", "A Black Friday é para as importações.", "Página 5"),
    ("「先看数据，再看广告」", "Primeiro os dados, depois a publicidade.", "Página 6"),
    ("「先打开看一看，再确认收货」", "Abre e verifica primeiro, depois confirma.", "Página 5"),
    ("「冬天怎么过」", "Como passar o inverno.", "Página 2"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 120
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 120 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　Na próxima semana (VOL.6)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.6：冬天更冷了，雪下得大不大？还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
