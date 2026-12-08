# -*- coding: utf-8 -*-
# W51 zh-tw core, VOL.8: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-pt/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("Língua　Language focus", "Lucerna", "Foco na língua　Três níveis　Três temas　Three levels, three topics")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　Meteoros　Meteor words", 25)
a.para("Chega a chuva de meteoros: primeiro aprende quatro palavras: 流星雨, 極大期, 輻射點, 火流星.", 22)
a.expl("Quatro palavras da chuva de meteoros: 流星雨, 極大期, 輻射點, 火流星.")
a.para("流星雨 é muitos meteoros juntos, 極大期 é a altura em que há mais meteoros, 輻射點 é o ponto de onde os meteoros parecem sair, 火流星 é um meteoro especialmente brilhante. O máximo dos Gémeos é às 22h00 de 14 de dezembro.", 22)
a.ex("A2", "完成句子", "極大期", "O máximo dos Gémeos é às 22h00 de 14 de dezembro.",
     "雙子座流星雨12月14日晚上10點到___。", instr="Completar", size=22, gap=10)
a.ex("A2", "單選", "A", "O corpo-mãe dos Gémeos é o asteroide 3200 Faetonte.",
     "雙子座流星雨的母體是什麼？", opts=["A. 小行星3200法厄同", "B. 哈雷彗星", "C. 月亮"], size=22, gap=10)
a.ex("A2", "完成句子", "火流星", "Nos Gémeos aparecem muitas vezes 火流星 brilhantes.",
     "雙子座流星雨常常出現明亮的___。", instr="Completar", size=22, gap=10)
a.ex("A2", "單選", "C", "A chuva de meteoros vê-se a olho nu, sem telescópio.",
     "看流星雨需要望遠鏡嗎？", opts=["A. 需要", "B. 需要兩支", "C. 不用，肉眼就能看"], size=22, gap=10)
a.end_report()
# ---- P7 image: below the A2 column (free space) ----
iy7 = a.y + 16
image(p, "books.jpg", COLX[0], iy7, CW, 140)
cy7 = caption(p, COLX[0], iy7 + 140, CW,
              "舊書，越讀越有味道（資料照片）。冬天冷了，在家讀一本好書。",
              "Photo: Unknown author — CC0 (Wikimedia Commons)")
print("P7 image ends", cy7, "(A2 flow ended", a.y, ")")

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　Preços e sacos　Price words", 25)
b.para("Chega o fim do ano: aprende as palavras dos preços e dos sacos da sorte: 漲價, 福袋, 兌換, 刪帳號.", 22)
b.expl("Quatro palavras do fim do ano: 漲價, 福袋, 兌換, 刪帳號.")
b.para("漲價 é quando as coisas ficam mais caras, 福袋 é um saco cheio de surpresas, 兌換 é trocar pontos por coisas, 刪帳號 é apagar uma conta. A 50嵐 do norte aumenta os preços a 30 de dezembro; as 健康幣 podem trocar-se a partir de 1.000; as contas LINE só ligadas ao Facebook têm de ligar o telefone até 31 de dezembro.", 22)
b.ex("B1", "完成句子", "漲價", "A 50嵐 do norte aumenta os preços a 30 de dezembro.",
     "北區50嵐12月30日起___。", instr="Completar", size=22, gap=10)
b.ex("B1", "單選", "B", "Um saco da sorte da 萊爾富 custa 249 dólares.",
     "萊爾富福袋一袋幾元？", opts=["A. 231元", "B. 249元", "C. 10元"], size=22, gap=10)
b.ex("B1", "完成句子", "兌換", "As 健康幣 podem trocar-se a partir de 1.000.",
     "健康幣滿1,000幣可以___。", instr="Completar", size=22, gap=10)
b.ex("B1", "單選", "A", "As contas LINE só ligadas ao Facebook têm de ligar o telefone até 31 de dezembro.",
     "LINE只綁臉書的帳號，幾號前要綁電話？", opts=["A. 12月31日", "B. 12月14日", "C. 12月20日"], size=22, gap=10)
b.para("Primeiro aprende 漲價, depois 福袋, depois 兌換 e 刪帳號.", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　Corrida　Race words", 25)
c.para("Chega a maratona: aprende as palavras da corrida: 封路, 起跑, 限額, 金標籤.", 22)
c.expl("Quatro palavras da maratona: 封路, 起跑, 限額, 金標籤.")
c.para("封路 é fechar a estrada, 起跑 é o início da corrida, 限額 é o número máximo de participantes, 金標籤 é o selo que a World Athletics dá às provas de alto nível. A Maratona de Taipé arranca às 6h30 de 20 de dezembro; a maratona completa tem limite de 9.000 pessoas.", 22)
c.ex("B2", "單選", "C", "A Maratona de Taipé arranca às 6h30 de 20 de dezembro.",
     "臺北馬拉松幾點起跑？", opts=["A. 上午9點", "B. 下午5點", "C. 上午6點半"], size=22.5, gap=10)
c.ex("B2", "完成句子", "封路", "No dia da maratona há fecho de estradas na cidade.",
     "馬拉松當天___管制，影響全市交通。", instr="Completar", size=22, gap=10)
c.ex("B2", "單選", "B", "A maratona completa tem limite de 9.000 pessoas.",
     "臺北馬拉松全馬限額幾人？", opts=["A. 19,000人", "B. 9,000人", "C. 2.8萬人"], size=22.5, gap=10)
c.ex("B2", "完成句子", "金標籤", "A Maratona de Taipé é uma prova com selo de ouro.",
     "臺北馬拉松是___賽事。", instr="Completar", size=22, gap=10)
c.para("Não é preciso aprender muitas palavras da corrida: bastam quatro, e a maratona fica clara.", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「流星雨12月14日白天看」", "→「極大期是12月14日晚上10點，白天看不到流星雨」", "O máximo é às 22h00, não de dia."),
    ("「50嵐漲價是全台一起漲」", "→「這次公告的是北區門市，南北售價本來就不一樣」", "Desta vez, o aumento foi anunciado pelas lojas do norte."),
    ("「臺北馬拉松12月19日開跑」", "→「12月19日是耶誕歡樂早餐跑，馬拉松是12月20日星期日早上6點半」", "Dia 19 é a corrida de pequeno-almoço; a maratona é dia 20."),
]
eh = 74 + sum(72 + len(wrap("✗ " + r[0], "serif", True, 21.5, CW - 44)) * 29.24 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 27.88 + len(wrap(r[2], "sans", False, 19.5, CW - 44)) * 26.52 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "Clínica de erros　Error clinic", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, en in errs:
    yy3 = p.para(bx + 22, yy3 + 21, "✗ " + wrong, 21.5, "serif", True, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, en, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 12
wt = "「越晚，流星越多。」 A estrutura 「越……越……」 significa: quanto mais uma coisa, mais a outra. Tenta fazer uma frase: ___越___，___越___."
wcn = "Estrutura: 越……越……. Tenta fazer uma frase."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "Estrutura　Sentence frame", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：12月14日晚上，我想和爸爸去圓山河濱公園看雙子座流星雨，聽說每小時有150顆。12月20日早上，我想去市政府前廣場看臺北馬拉松起跑，幫跑者加油。——台北小讀者（編輯範例）」"
lcn = "Exemplo da redação, não uma carta real. A promessa passa para o VOL.9."
lt2 = "Aviso: o VOL.7 prometeu cartas reais dos leitores e a melhor redação a partir deste número, mas não recebemos cartas publicáveis. Este número traz ainda exemplos da redação; a tua carta segue no próximo."
lh = 164 + (len(wrap(lt, "serif", False, 21.5, CW - 44)) + len(wrap(lt2, "serif", False, 21.5, CW - 44))) * 30.53 + (len(wrap(lcn, "sans", False, 20, CW - 44)) - 1) * 28.4
# exact draw model: lead-in 89 + lt/lt2 block lines x30.53 + gaps 31/30 + lcn lines
# (last baseline + descent 6 + pad 8). The old 62/12/26 formula under-counted
# the lead-in and inter-para gaps by ~20px (caught by occlusion audit, build 10).
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "Canto dos leitores　Readers' corner", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, lt2, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, lcn, 20, "sans", False, GREY, CW - 44, 1.42)
col3_end = ly + lh
print("P7 col3 ends", col3_end)

# ---- phrases of the week (verbatim from this issue) ----
fy = max(1712, col3_end + 24)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "As frases da semana　Phrases of the week — word for word from this issue's articles", 27, "sans", True, OLIVE)
quotes = [
    ("「雙子座流星雨今晚到極大」", "A chuva de meteoros Gémeos tem hoje o máximo.", "p. 1"),
    ("「《沙丘》星期二先上，《復聯》星期三接著來」", "Dois filmes em dois dias seguidos.", "p. 3"),
    ("「臺北馬拉松星期日早上六點半起跑」", "A maratona arranca no domingo de manhã.", "p. 4"),
    ("「暖冬還沒走，首波冷氣團還沒來」", "O inverno ainda não chegou a sério.", "p. 2"),
    ("「劉德華星期五在紅館開唱」", "劉德華 abre o concerto na sexta-feira.", "p. 3"),
    ("「莫內《睡蓮》來台北了」", "Os Monets verdadeiros estão em exposição em Taipé.", "p. 3"),
    ("「福袋一袋249元，頭獎是台積電股票」", "O grande prémio do saco da sorte é uma ação.", "p. 5"),
    ("「先看時間軸，再排一週的行程」", "Primeiro vê a linha do tempo, depois organiza.", "p. 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, en, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 128
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, en + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- next week ----
py = fy + 66 + 4 * 128 + 18
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "Antevisão do próximo número　Next week (VOL.9)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽後續，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
