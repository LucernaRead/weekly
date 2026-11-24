# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LÍNGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LÍNGUA　語言", "A Lucerna", "聚焦語言　Três níveis, três ferramentas　三個程度，三件工具")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　A CYBER MONDAY", 24)
a.para("Para falar da Cyber Monday e do 13º, usamos «em» com a data: «em 30 de novembro». E, para o dia, «na segunda, 30». E o verbo da semana é «cair»: o 13º cai na conta na segunda, 30.", 21.5)
a.para("E «o 13º salário» é a palavra da semana: é o salário extra de dezembro, pago em duas parcelas. «A parcela» é uma parte do pagamento: a primeira parcela é metade do salário.", 21.5)
a.bridge("說網購星期一與第十三薪用 em + 日期（em 30 de novembro）、na segunda, 30；cair 的變位；o 13º salário 與 a parcela 的意思。")
a.ex("A2", "完成句子", "em", "em + 日期：em 30 de novembro",
     "A Cyber Monday é ___ 30 de novembro.", instr="填空", size=20.5, gap=10)
a.ex("A2", "完成句子", "na", "cair na conta：到帳",
     "O 13º cai ___ conta na segunda, 30.", instr="填空", size=20.5, gap=10)
a.ex("A2", "完成句子", "é", "ser 現在式 ele 形式：é",
     "Que dia ___ (ser) a Cyber Monday?", instr="填空", size=20.5, gap=10)
a.ex("A2", "單選", "B", "comparar：nós 形式 comparamos",
     "«Nós ___ os preços antes de comprar.» A. compara · B. comparamos · C. comparo", size=20.5, gap=10)
a.end_report()
a_end = a.y

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　O PRETÉRITO PERFEITO", 24)
b.para("Para contar a final em Barranquilla, usamos o pretérito perfeito: o Boca venceu, Ascacíbar abriu, Merentiel fechou. Vencer é regular no perfeito: eu venci, ele venceu.", 21.5)
b.para("E o modelo é simples: vencer → venceu; abrir → abriu; fechar → fechou. Atenção às formas do plural: venceram, abriram, fecharam.", 21.5)
b.bridge("講巴蘭基亞決賽用過去式（pretérito perfeito）；vencer/abrir/fechar 的過去式與複數形式。")
b.ex("B1", "完成句子", "venceu", "vencer 過去式：venceu",
     "O Boca ___ (vencer) por 2 a 0.", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "abriu", "abrir 過去式：abriu",
     "Ascacíbar ___ (abrir) o placar aos 16 minutos.", instr="填空", size=20.5, gap=10)
b.ex("B1", "完成句子", "fechou", "fechar 過去式：fechou",
     "Merentiel ___ (fechar) o jogo no segundo tempo.", instr="填空", size=20.5, gap=10)
b.ex("B1", "單選", "B", "venceram 是 vencer 的過去式複數",
     "«Os jogadores ___ por 2 a 0.» A. vencem · B. venceram · C. vencerão", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　O FUTURO DO SUBJUNTIVO", 24)
c.para("Depois de «quando», «se» e «quem», o futuro pede o subjuntivo: «Quando chegar a final, o país para.» «Se o Palmeiras vencer, é o quarto título.»", 21.5)
c.para("É o tempo da página 4: regras e condições. Chegar → chegar; vencer → vencer; ser → for; ter → tiver. Não confunda com o presente: é a gramática das hipóteses sobre as finais.", 21.5)
c.bridge("quando、se、quem 後用虛擬式未來：chegar、vencer、for、tiver（決賽的假設）。")
c.ex("B2", "完成句子", "chegar", "quando + 虛擬式未來：chegar",
     "Quando ___ (chegar) a final, o país para.", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "vencer", "se + 虛擬式未來：vencer",
     "Se o Palmeiras ___ (vencer), é o quarto título.", instr="填空", size=20.5, gap=10)
c.ex("B2", "完成句子", "tiver", "quem + 虛擬式未來：tiver",
     "Quem ___ (ter) ingresso vai ao estádio.", instr="填空", size=20.5, gap=10)
c.ex("B2", "單選", "B", "quando + 未來 → 虛擬式未來 levantar",
     "«Quando ___ a taça, o Maracanã canta.» A. levanta · B. levantar · C. levante", size=20.5, gap=10)
c.end_report()

# ---- image under the A2 column: Os Lusíadas, 1572 ----
iy7 = a_end + 30
image(p, "lusiadas.jpg", COLX[0] + 81, iy7, 260, 392)
caption(p, COLX[0], iy7 + 392, CW,
        "A primeira edição de «Os Lusíadas», de Luís de Camões, Lisboa, 1572: a língua portuguesa impressa há mais de 450 anos.",
        "Domínio público / Wikimedia Commons")
print("P7 image ends ~", iy7 + 392 + 110)

# ---- col 3: erros comuns + a palavra + cartas ----
bx = COLX[3]
errs = [
    ("«O Flamengo é o campeão de 2025.»", "→ «É o campeão de 2026.» O décimo título veio no sábado, 21.", "佛朗明哥是 2026 年冠軍，第 10 冠。"),
    ("«Singapura venceu o Brasil.»", "→ «O Brasil venceu por 7 a 0.» Foi na terça, 17.", "巴西贏了，新加坡 0 比 7 輸了。"),
    ("«A final da Copa é no dia 6 de novembro.»", "→ «É no dia 6 de dezembro.» A final é no domingo, 6 de dezembro.", "決賽在 12 月 6 日週日，不是 11 月 6 日。"),
    ("«A Fuvest é no sábado, 5.»", "→ «É no domingo, 6.» A Fuvest é no domingo, 6, e na segunda, 7.", "Fuvest 在週日 6 日、週一 7 日考。"),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 198
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERROS COMUNS　常見錯誤", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 22
wt = "« o título »: o prêmio de quem vence o campeonato. «O campeão» é quem ganha o título."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("o título = 冠軍頭銜；o campeão = 冠軍。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "A PALAVRA　本週生詞", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "o título = 冠軍頭銜；o campeão = 冠軍。", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 22
lt = "«Vou comparar os preços na Cyber Monday. Boas compras!» — EXEMPLO DA REDAÇÃO"
# W49 disclosure: VOL.5 promised real letters + best P8 texts for VOL.6; none had
# arrived by press time, so the labeled editor's example stands and the promise
# carries to VOL.7. No letters/texts fabricated; labeling kept verbatim in form.
disc_pt = "Nota da redação: as cartas reais e os melhores textos do VOL.5 não chegaram até o fechamento — fica o exemplo, e a promessa passa para o VOL.7."
disc_zh_tw = "編輯部說明：上期（VOL.5）承諾的真實來信與最佳作文截稿時未收到，本期仍刊示例，順延至下期（VOL.7）。"
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("編輯部示例，非真實來信。真實來信請寄編輯部，下期見！", "sans", False, 20, CW - 44)) * 29 + 10 + len(wrap(disc_pt, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(disc_zh_tw, "sans", False, 19.5, CW - 44)) * 29 + 22
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DOS LEITORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, "編輯部示例，非真實來信。真實來信請寄編輯部，下期見！", 20, "sans", False, GREY, CW - 44, 1.42)
yy3 = p.para(bx + 22, yy3 + 10, disc_pt, 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(bx + 22, yy3 + 10, disc_zh_tw, 19.5, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frases da semana (verbatim from this issue) ----
fy = max(1712, ly + lh + 16)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DA SEMANA　本週金句（逐字摘自本期文章）", 27, "sans", True, OLIVE)
quotes = [
    ("«Flamengo é campeão brasileiro: o décimo título»", "佛朗明哥是巴西冠軍：第十個冠軍頭銜。", "Página 1"),
    ("«o Brasil venceu Singapura por 7 a 0»", "巴西 7 比 0 贏了新加坡。", "Página 1"),
    ("«Na segunda, 30, o 13º cai na conta»", "週一 30 日，第十三薪到帳。", "Página 2"),
    ("«no domingo, 6, acende-se a segunda vela»", "週日 6 日，點燃第二支蠟燭。", "Página 3"),
    ("«O Boca venceu por 2 a 0 e é o campeão»", "博卡青年 2 比 0 贏了，是冠軍。", "Página 4"),
    ("«no domingo, 6, duas finais no mesmo dia»", "週日 6 日，同一天兩場決賽。", "Página 5"),
    ("«o salário por hora não é igual para todos»", "時薪不是人人一樣。", "Página 6"),
    ("«a final da Copa é no domingo, 6 de dezembro»", "巴西盃決賽在 12 月 6 日週日。", "Página 1"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 80
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- próxima semana ----
py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "A PRÓXIMA SEMANA　下期預告 (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Domingo, 6 de dezembro: a final da Copa do Brasil, no Mané Garrincha — o resultado sai no VOL.7. E o Natal que chega, com a terceira vela no dia 13. Até segunda!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
