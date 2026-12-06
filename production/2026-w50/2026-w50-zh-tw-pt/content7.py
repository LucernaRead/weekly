# -*- coding: utf-8 -*-
# W50 zh-tw core, VOL.7: P7 language focus.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-pt/svg")
os.makedirs(OUT, exist_ok=True)

# ============================================================ P7 · language focus
CURPAGE[0] = 7
p = BSPage4()
p.band("Língua　Language focus", "Lucerna", "Foco na língua　Três níveis　Três temas　Three levels, three topics")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　Mercado　Market words", 25)
a.para("Chega o Natal: primeiro aprende quatro palavras: 聖誕, 市集, 燈飾, 熱紅酒.", 22)
a.expl("Quatro palavras de Natal: 聖誕, 市集, 燈飾, 熱紅酒.")
a.para("聖誕 é o Natal, 市集 é um mercado, 燈飾 são as luzes de Natal, 熱紅酒 é vinho tinto aquecido: quando está frio, bebê-lo aquece. O mercado alemão de Natal em Taipé abre a 11 de dezembro: 84 bancas, domingo até às 20h00.", 22)
a.ex("A2", "完成句子", "燈飾", "As luzes de Natal da Christmasland são lindíssimas.",
     "耶誕城的___很漂亮，晚上去最美。", instr="Completar", size=22, gap=10)
a.ex("A2", "單選", "A", "O mercado alemão de Natal em Taipé é no Yuanshan Expo Park.",
     "德國聖誕市集台北場在哪裡？", opts=["A. 圓山花博公園", "B. 市民廣場", "C. 中環"], size=22, gap=10)
a.ex("A2", "完成句子", "熱紅酒", "Quando está frio, um vinho quente aquece.",
     "德國市集有熱___。", instr="Completar", size=22, gap=10)
a.ex("A2", "單選", "C", "O mercado alemão em Taipé, ao domingo, está aberto até às 20h00.",
     "德國市集台北場星期日到幾點？", opts=["A. 晚上9點", "B. 下午5點", "C. 晚上8點"], size=22, gap=10)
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
b.head("B1　Concertos　Concert words", 25)
b.para("Os concertos também têm as suas palavras: 壓軸, 開場, 完售, 最終回.", 22)
b.expl("Quatro palavras dos concertos: 壓軸, 開場, 完售, 最終回.")
b.para("壓軸 é o último cantor a subir ao palco, 開場 o primeiro, 完售 significa que os bilhetes esgotaram todos, 最終回 é o último concerto de uma digressão. Os bilhetes dos Stray Kids em Taipé esgotaram; 劉若英 canta a última etapa de 《飛行日》 a 5 de dezembro.", 22)
b.ex("B1", "完成句子", "壓軸", "盧廣仲 é o grande final de 12 de dezembro.",
     "盧廣仲是12月12日的___。", instr="Completar", size=22, gap=10)
b.ex("B1", "單選", "B", "Os bilhetes para os Stray Kids em Taipé esgotaram todos.",
     "Stray Kids台北場門票怎麼樣？", opts=["A. 還有很多票", "B. 全部賣完了", "C. 12月12日才開賣"], size=22, gap=10)
b.ex("B1", "完成句子", "最終回", "A última etapa da digressão 《飛行日》 de 劉若英 é na Taipei Arena.",
     "劉若英《飛行日》巡演的___在台北小巨蛋。", instr="Completar", size=22, gap=10)
b.ex("B1", "單選", "A", "Os JANNABI em Taipé começam às 18h00.",
     "12月5日JANNABI台北場幾點開始？", opts=["A. 18:00", "B. 19:30", "C. 18:30"], size=22, gap=10)
b.para("Primeiro aprende 壓軸, depois 開場, depois 完售 e 最終回.", 22)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　Escolhas　Time & choice", 25)
c.para("Para organizar a semana, aprende as palavras do tempo: 時間軸, 取捨, 同夜, 預算.", 22)
c.expl("Quatro palavras para organizar o tempo: 時間軸, 取捨, 同夜, 預算.")
c.para("時間軸 é uma linha com os grandes acontecimentos de cada dia. 取捨 é escolher: não dá para ver tudo, é preciso escolher primeiro uma coisa. 同夜 é a mesma noite: a 12 de dezembro, Taipé e Nova Taipé cantam na mesma noite. 預算 é quanto se pensa gastar.", 22)
c.ex("B2", "單選", "C", "Linha do tempo: primeiro, 大雪 e as regras das 零股.",
     "時間軸上，12月12日之前最早的是哪一件？", opts=["A. 演唱會", "B. 菊展閉幕", "C. 大雪、零股新制"], size=22.5, gap=10)
c.ex("B2", "完成句子", "時間軸", "Primeiro vê a linha do tempo, depois decide a que ir.",
     "先看___，再決定去哪一件。", instr="Completar", size=22, gap=10)
c.ex("B2", "單選", "B", "Na noite de 12 de dezembro há dois grandes espetáculos.",
     "12月12日同一晚有幾場大秀？", opts=["A. 1場", "B. 2場", "C. 4場"], size=22.5, gap=10)
c.ex("B2", "完成句子", "取捨", "Não dá para ver tudo: é preciso aprender a escolher.",
     "同一天看不完所有活動，要學會___。", instr="Completar", size=22, gap=10)
c.para("Não é preciso aprender muitas palavras do tempo: bastam quatro, e a semana fica clara.", 22)
c.end_report()

# ---- col 3: error clinic + frame + letters ----
bx = COLX[3]
errs = [
    ("「阿凡達12月19日上映」", "→「《阿凡達：火與燼》典藏版12月8日發行；12月19日是去年首映一週年，不是新上映」", "19 de dezembro marca um ano da estreia do ano passado; a edição de colecionador sai a 8 de dezembro."),
    ("「德國市集台北場星期日到晚上9點」", "→「台北場星期日到晚上8點，星期五、六才到晚上9點」", "Ao domingo até às 20h00, não às 21h00."),
    ("「TPBL 12月11日是星期六」", "→「12月11日是星期五，12日是星期六，13日是星期日」", "11 de dezembro é sexta-feira, 12 é sábado, 13 é domingo."),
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
wt = "「耶誕城不但有演唱會，而且有聖誕市集。」 「不但……而且……」 significa: não só isto, mas também aquilo. Tenta fazer uma frase: ___不但___，而且___."
wcn = "Estrutura: 不但……而且……. Tenta fazer uma frase."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(wcn, "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill=BOX)
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "Estrutura　Sentence frame", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, wcn, 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 12
lt = "「編輯好：12月12日晚上，我想和爸爸去新北市民廣場看耶誕城演唱會，看盧廣仲壓軸。12月13日，我想去士林官邸看菊展，菊展那天閉幕。——台北小讀者（編輯範例）」"
lcn = "Exemplo da redação, não uma carta real. A promessa passa para o VOL.8."
lt2 = "Aviso: o VOL.6 prometeu cartas reais dos leitores e a melhor redação a partir deste número, mas não recebemos cartas publicáveis. Este número tem ainda exemplos da redação; a tua carta segue."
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
    ("「盧廣仲和玖壹壹壓軸登場」", "盧廣仲 e os 玖壹壹 são os grandes finais, um por noite.", "p. 1"),
    ("「大雪在12月7日報到」", "大雪 cai a 7 de dezembro.", "p. 2"),
    ("「德國聖誕市集台北場開幕」", "O mercado alemão de Natal em Taipé abre a 11 de dezembro.", "p. 1"),
    ("「香港冬日巡禮有三區小鎮」", "O WinterFest de Hong Kong tem três zonas: Central, Tsim Sha Tsui e Causeway Bay.", "p. 3"),
    ("「菊展12月13日閉幕」", "A exposição de crisântemos termina a 13 de dezembro.", "p. 3"),
    ("「TPBL本週四場比賽」", "Esta semana, a TPBL tem quatro jogos.", "p. 4"),
    ("「Stray Kids台北只有一場」", "Os Stray Kids fazem um só concerto em Taipé.", "p. 5"),
    ("「先選一件，其他的留到下次」", "Escolhe primeiro a coisa que mais queres ver.", "p. 6"),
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
p.text(MX + 28, py + 44, "Antevisão do próximo número　Next week (VOL.8)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "下週：德國聖誕市集桃園場開幕、HBL複賽新竹開打、台中耶誕嘉年華，還有你們的來信和第8版最佳作文。下週見！", 21, "serif", False, ONCLOTH, RIGHT - MX - 56, 1.36)
print("P7 teaser ends", py + 118)
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
