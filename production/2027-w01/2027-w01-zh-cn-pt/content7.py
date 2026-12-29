# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *
OUT = "/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-zh-cn-pt/svg"
os.makedirs(OUT, exist_ok=True)
# ================= P7 词语精讲 =================
CURPAGE[0] = 7
p = BSPage4()
p.band("词语　Língua em foco", "Lucerna", "语言聚焦　三个级别，三个主题　Três níveis, três temas")
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　本周的量词　Classificadores", 24)
a.para("Esta semana pede classificadores: 一场球赛 (um jogo), 一届冰雪节 (uma edição de um festival), 一份年货 (um conjunto de produtos de Ano Novo), 一碗腊八粥 (uma tigela de papa Laba).", 21.5)
a.glossline("Diga: 我看了一场球赛，买了一份年货。")
a.ex("A2", "单选", "B", "Um jogo leva 场.", "哪个说法对？ A. 一座球赛 · B. 一场球赛 · C. 一碗球赛", size=20, gap=10)
a.ex("A2", "完成句子", "届", "Uma edição de festival leva 届.", "今年是第43___冰雪节。", instr="Complete", size=20, gap=10)
a.ex("A2", "单选", "C", "Uma tigela de papa leva 碗.", "哪个说法对？ A. 一场腊八粥 · B. 一届腊八粥 · C. 一碗腊八粥", size=20, gap=10)
a.ex("A2", "完成句子", "年货", "Produtos de Ano Novo.", "过年以前，我买了一份___。", instr="Complete", size=20, gap=10)
a.para("Mais: 一张车票，一班火车。回家还是留下来，先买票。", 21.5)
a.para("Pratique: 一场球赛、一届冰雪节、一份年货、一碗腊八粥。 Diga cada um em voz alta e depois faça uma frase: 我买了一份年货。", 21.5)
a.para("Palavras da semana: 年货 niánhuò, 小寒 xiǎohán, 腊月 làyuè. De qual precisa primeiro? Escreva uma frase: 我需要……", 21.5)
a.end_report()
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　先…再…　Primeiro, depois", 24)
b.para("O padrão 先…再… significa primeiro fazer uma coisa, depois outra: 先列单，再下单。 先看规则，再看数字。 A ordem importa: primeiro, depois.", 21.5)
b.glossline("Também: 过年以前，先买年货 — comprar produtos de Ano Novo antes da festa.")
b.ex("B1", "单选", "A", "Primeiro a lista, depois a encomenda.", "“先列单，再下单”是什么意思？ A. 先列单，后下单 · B. 先下单，后列单 · C. 不列单也不下单", size=20, gap=10)
b.ex("B1", "完成句子", "再", "Primeiro as regras, depois os números.", "先看规则，___看数字。", instr="Complete", size=20, gap=10)
b.ex("B1", "单选", "B", "Produtos comprados para o Ano Novo.", "“年货”是什么意思？ A. 年轻人的货 · B. 过年以前买的东西 · C. 一年的工作", size=20, gap=10)
b.ex("B1", "完成句子", "年货", "Produtos de Ano Novo.", "过年以前买的东西，叫___。", instr="Complete", size=20, gap=10)
b.para("Experimente: 先买票，再出发。先保暖，再出门。", 21.5)
b.para("Mais prática: 先返岗，再买年货。先看排片，再买票。 Faça duas frases com 先…再… sobre a sua semana.", 21.5)
b.para("Diga sobre o frio: 天气越冷，越要穿暖。年货越早买，越不慌。 A sua vez: faça uma frase sobre esta semana.", 21.5)
b.end_report()
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　满减与口径　Leia as regras", 24)
c.para("Duas palavras explicam a venda: 满减 (desconto a partir de um valor) e 返利 (retorno). Uma tira dinheiro na caixa, a outra devolve dinheiro depois. 规则是价格的一张快照 (um instantâneo do preço)。", 21.5)
c.glossline("Pergunte a cada oferta: qual é a condição e qual é o limite?")
c.ex("B2", "单选", "C", "Só poupa quando o total atinge o valor.", "“满减”强调什么？ A. 每件都便宜 · B. 先涨价 · C. 凑满才减", size=20, gap=10)
c.ex("B2", "完成句子", "30", "30 yuans de desconto em cada 200.", "每满200元减___元。", instr="Complete", size=20, gap=10)
c.ex("B2", "单选", "A", "Dinheiro de volta depois, não desconto agora.", "“返利”是什么？ A. 买完以后返的钱 · B. 下单时少付的钱 · C. 一首歌", size=20, gap=10)
c.ex("B2", "完成句子", "快照", "Um instantâneo do preço.", "第7版说：规则是价格的一张___。", instr="Complete", size=20, gap=10)
c.para("Experimente: 你买年货先看什么？用中文写一句。", 21.5)
c.para("Mais uma palavra: 实付 (shífù) — valor realmente pago. 满200减30，实付170元。 Use-a ao ler uma conta.", 21.5)
c.para("Pense: o que importa mais — 满减， 返利， ou 实付？ Escreva a resposta em chinês, com uma razão: 因为……", 21.5)
c.end_report()
bx = COLX[3]
errs = [
    ("「小寒是最冷的一天。」", "→ 「小寒冷，还没到最冷。」", "O Frio Menor é frio, não o mais frio."),
    ("「满减就是每件都便宜。」", "→ 「满减是凑满才减。」", "O desconto a partir de um valor exige que o total atinja o valor."),
    ("「返利就是下单时少付。」", "→ 「返利是买完以后返的钱。」", "Um retorno volta depois."),
    ("「年货节都在同一天开售。」", "→ 「平台不同，日期不同。」", "Tmall a 7 de jan., JD a 14 de jan."),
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
wt = "「先列单，再下单。」先…再…：先做一件，再做下一件。"
wcn = "Estrutura: 先 … 再 … — primeiro …, depois …."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "本周句式　Estrutura de frase", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「你好！我是小林。1月4日返岗，1月5日小寒，我穿了厚外套。周末我想去看冰雪，再买一份年货。我的2027年愿望是“稳”。你们呢？」"
lcn = "编辑部示例信，不是真实来信。上期预告本期刊登真实来信和最佳作文；截至12月28日，仍未收到，顺延至VOL.12。延期不是取消（TO-FILL-7，到期2027-01-11）。 Nota da redação: sem cartas reais até 28 de dez. Adiado para o VOL.12, não cancelado."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(lcn, "sans", False, 20, CW - 44)) * 29 + 26
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "读者园地　Cantinho dos leitores", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)
iy7 = col3_end + 12
image(p, "brush.jpg", bx, iy7, CW, 126)
cy7 = caption(p, bx, iy7 + 126, CW, "Um pincel (foto de arquivo). Escrever o desejo de Ano Novo começa traço a traço.", "Foto: Mx. Granger — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7)
fy = max(1712, cy7 + 44)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "本周金句　Frases da semana (textuais, dos artigos desta edição)", 27, "sans", True, OLIVE)
quotes = [
    ("「小寒遇上冰雪节」", "O Frio Menor encontra o festival do gelo.", "pág. 1"),
    ("「过年以前，先买年货」", "Comprar produtos de Ano Novo antes da festa.", "pág. 2"),
    ("「明天，会更好」", "Amanhã será melhor.", "pág. 3"),
    ("「返岗第一天晚上，球赛先到」", "Volta ao trabalho, e os jogos vêm primeiro.", "pág. 4"),
    ("「先爱自己，再爱世界」", "Ame-se primeiro, depois o mundo.", "pág. 5"),
    ("「先看规则，再看数字」", "Verifique primeiro as regras, depois os números.", "pág. 6"),
    ("「满减不是直降」", "Desconto a partir de um valor não é desconto direto.", "pág. 6"),
    ("「北方看冰雪，南方买年货」", "Gelo no norte, produtos de Ano Novo no sul.", "pág. 1"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 110
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
py = fy + 66 + 4 * 110 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "下期预告　Na próxima semana (VOL.12)", 24, "sans", True, GOOSE)
p.para(MX + 28, py + 84, "下期是VOL.12：1月14日京东年货节开售，1月15日腊八喝粥，春运的票一天一天近，还有你们的来信和第8版最佳作文。下周见！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-ciyu.svg")
print("P7 saved, exercises so far:", len(REG))
