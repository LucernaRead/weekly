# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LÍNGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LÍNGUA　ことば", "A Lucerna", "ことばを中心に　Três níveis, três ferramentas　3つのレベル、3つの道具")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　O 13º E AS DATAS", 24)
a.para("Para falar do 13º, usamos «em» com a data: «em 18 de dezembro». E, para o dia, «na sexta, 18». E o verbo da semana é «cair»: o 13º cai na conta na sexta, 18.", 21.5)
a.para("E «a segunda parcela» é a expressão da semana: é a parte do 13º que vem em dezembro, com os descontos. «A parcela» é uma parte do pagamento: a primeira parcela é metade do salário.", 21.5)
a.bridge("13か月目の給与について話すときは、日付に «em»（«em 18 de dezembro»）、曜日には «na sexta, 18» を使う。動詞 «cair» と単語 «parcela» も。")
a.ex("A2", "文の完成", "em", "«em»＋日付：em 18 de dezembro",
     "A segunda parcela é ___ 18 de dezembro.", instr="空所補充", size=20.5, gap=10)
a.ex("A2", "文の完成", "na", "«cair na conta»：お金が口座に入る",
     "O 13º cai ___ conta na sexta, 18.", instr="空所補充", size=20.5, gap=10)
a.ex("A2", "文の完成", "é", "«ser»の現在形（彼女）：é",
     "Que dia ___ (ser) a final da Copa?", instr="空所補充", size=20.5, gap=10)
a.ex("A2", "選択", "B", "«comparar»：«nós» の形は «comparamos»",
     "«Nós ___ os preços antes de comprar.» A. compara · B. comparamos · C. comparo", size=20.5, gap=10)
a.end_report()
a_end = a.y

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　O PRETÉRITO PERFEITO", 24)
b.para("Para contar a final em Montevidéu, usamos o pretérito perfeito: o Palmeiras venceu, Sosa marcou, Antonelli venceu. Vencer é regular no perfeito: eu venci, ele venceu.", 21.5)
b.para("E o modelo é simples: vencer → venceu; marcar → marcou; empatar → empatou. Atenção às formas do plural: venceram, marcaram, empataram.", 21.5)
b.bridge("モンテビデオの決勝を語るには、pretérito perfeito を使う：vencer、marcar、empatar の過去形、単数と複数。")
b.ex("B1", "文の完成", "venceu", "«vencer»の過去形：venceu",
     "O Palmeiras ___ (vencer) por 1 a 0.", instr="空所補充", size=20.5, gap=10)
b.ex("B1", "文の完成", "marcou", "«marcar»の過去形：marcou",
     "Sosa ___ (marcar) aos 52 minutos.", instr="空所補充", size=20.5, gap=10)
b.ex("B1", "文の完成", "empataram", "«empatar»の過去形（彼ら）：empataram",
     "Flamengo e Coritiba ___ (empatar) por 2 a 2.", instr="空所補充", size=20.5, gap=10)
b.ex("B1", "選択", "B", "«venceram» は «vencer» の複数形の過去形",
     "«Os jogadores ___ por 1 a 0.» A. vencem · B. venceram · C. vencerão", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　O FUTURO DO SUBJUNTIVO", 24)
c.para("Depois de «quando», «se» e «quem», o futuro pede o subjuntivo: «Quando chegar a final, o país para.» «Se o Palmeiras ganhar a Copa, é o quinto título.»", 21.5)
c.para("E a crase marca a hora: «às 21h30», «às 16h», «à meia-noite». Chegar → chegar; ganhar → ganhar; ser → for; ter → tiver. Não confunda com o presente: é a gramática das hipóteses sobre as finais.", 21.5)
c.bridge("«quando» «se» «quem» のあとは futuro do subjuntivo を使う：chegar、ganhar、for、tiver。crase は時刻を示す：「às 21h30」。")
c.ex("B2", "文の完成", "chegar", "«quando»＋futuro do subjuntivo：chegar",
     "Quando ___ (chegar) a final, o país para.", instr="空所補充", size=20.5, gap=10)
c.ex("B2", "文の完成", "ganhar", "«se»＋futuro do subjuntivo：ganhar",
     "Se o Palmeiras ___ (ganhar) a Copa, é o quinto título.", instr="空所補充", size=20.5, gap=10)
c.ex("B2", "文の完成", "tiver", "«quem»＋futuro do subjuntivo：tiver",
     "Quem ___ (ter) ingresso vai ao estádio.", instr="空所補充", size=20.5, gap=10)
c.ex("B2", "選択", "B", "«quando»＋未来形は接続法 «levantar» をとる",
     "«Quando ___ a taça, o Maracanã canta.» A. levanta · B. levantar · C. levante", size=20.5, gap=10)
c.end_report()

# ---- image under the A2 column: Os Lusíadas, 1572 ----
iy7 = a_end + 30
image(p, "lusiadas.jpg", COLX[0] + 81, iy7, 260, 392)
caption(p, COLX[0], iy7 + 392, CW,
        "ルイス・デ・カモンイス『ウズ・ルジアダス』初版、リスボン、1572年：ポルトガル語は450年以上にわたり印刷されてきた。",
        "Domínio público / Wikimedia Commons")
print("P7 image ends ~", iy7 + 392 + 110)

# ---- col 3: erros comuns + a palavra + cartas ----
bx = COLX[3]
errs = [
    ("«O Palmeiras é o campeão de 2025.»", "→ «É o campeão de 2026.» O tetra veio no sábado, 28."),
    ("«A final da Copa é no dia 6 de novembro.»", "→ «É no dia 6 de dezembro.» A final é no domingo, 6 de dezembro."),
    ("«A rodada 38 é no domingo, 6.»", "→ «É na quarta, 2.» A rodada 38 é na quarta, 2, às 21h30."),
    ("«A Fuvest é no sábado, 5.»", "→ «É no domingo, 6.» A Fuvest é no domingo, 6, e na segunda, 7."),
]
eh = 86 + sum(52 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 21.5 * 1.36 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 20.5 * 1.36 + 10 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERROS COMUNS　よくある間違い", 21, "sans", True, OLIVE)
yy3 += 54
for wrong, right in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36) + 10
wy = 200 + eh + 22
wt = "« a taça »: o troféu do campeão. «O campeão» é quem ganha o título."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("a taça = トロフィー；o campeão = 勝者。", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "A PALAVRA　今週の言葉", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "a taça = トロフィー；o campeão = 勝者。", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 22
lt = "«Vou comparar os preços antes de comprar o presente de Natal. Boas compras!» — EXEMPLO DA REDAÇÃO"
lab = "編集部の例文です——本物の手紙ではありません。あなたの手紙を編集部へ送ってください！"
disc_ja = "編集部より：VOL.6の手紙も最優秀作品も届かず——例文を載せ、約束はVOL.8へ。"
lh = 115 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 21.5 * 1.42 + 20 + len(wrap(lab, "sans", False, 20, CW - 44)) * 20 * 1.42 + 10 + len(wrap(disc_ja, "serif", False, 21.5, CW - 44)) * 21.5 * 1.42
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DOS LEITORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, lab, 20, "sans", False, GREY, CW - 44, 1.42)
p.para(bx + 22, yy3 + 10, disc_ja, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frases da semana (verbatim from this issue) ----
fy = max(1712, ly + lh + 36)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DA SEMANA　今週のフレーズ（この号からの原文どおり）", 27, "sans", True, OLIVE)
quotes = [
    ("«Grêmio × Palmeiras: a final em jogo único»", "1面の見出し。", "Página 1"),
    ("«o Palmeiras venceu o Estudiantes por 1 a 0»", "リベルタドーレスの4度目の優勝。", "Página 1"),
    ("«a segunda parcela do 13º chega na sexta, 18»", "12月のお金。", "Página 2"),
    ("«no domingo, 13, acende-se a terceira vela»", "アドヴェントのピンクのろうそく。", "Página 3"),
    ("«dez jogos, uma taça e duas vagas no Z-4»", "ブラジレイロンの最終節。", "Página 4"),
    ("«a final e a Fuvest no mesmo dia»", "12月6日（日）、二つの行事。", "Página 5"),
    ("«o mínimo previsto é de R$ 1.741»", "2027年の最低賃金。", "Página 6"),
    ("«A árvore do Ibirapuera tem 57 metros»", "サンパウロでいちばん高い木。", "Página 3"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 96
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- próxima semana ----
py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "A PRÓXIMA SEMANA　来週 (VOL.8)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Domingo, 20 de dezembro: a quarta vela do Advento — e o verão começa na segunda, 21, às 17h50. Terça, 15, e quarta, 16: a reaplicação do Enem. Quarta, 16: estreia «Vingadores: Doutor Destino». Quinta, 17: estreia «Duna: Parte Três». Sábado, 26: o Encontro de Natal no Rio. E na sexta, 25: o Natal. Até segunda!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
