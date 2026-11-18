# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LÍNGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LÍNGUA　언어", "A Lucerna", "언어에 주목　Três níveis, três ferramentas　세 가지 수준, 세 가지 도구")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　A BLACK FRIDAY", 24)
a.para("Para falar da Black Friday, usamos «em» com a data: «em 27 de novembro». E, para o dia, «na sexta, 27». E o verbo da semana é «comparar»: compare o preço antes de comprar — comparar é o verbo das ofertas.", 21.5)
a.para("E «a oferta» é a palavra da semana: uma oferta é um preço mais baixo por um tempo curto. «O desconto» é quanto o preço cai: 20% de desconto.", 21.5)
a.bridge("블랙프라이데이에 대해 얘기할 때는 em + 날짜 (em 27 de novembro), na sexta, 27을 써요. 동사 comparar의 활용. a oferta와 o desconto의 차이.")
a.ex("A2", "문장을 완성하기", "em", "em + 날짜: em 27 de novembro",
     "A Black Friday é ___ 27 de novembro.", instr="채우기", size=20.5, gap=10)
a.ex("A2", "문장을 완성하기", "numa", "cair numa sexta-feira: 금요일에 걸려요",
     "A Black Friday cai ___ sexta-feira.", instr="채우기", size=20.5, gap=10)
a.ex("A2", "문장을 완성하기", "é", "ser, 현재형, ele 형태: é",
     "Que dia ___ (ser) a Black Friday?", instr="채우기", size=20.5, gap=10)
a.ex("A2", "하나 고르기", "B", "comparar: nós 형태 comparamos",
     "«Nós ___ os preços antes de comprar.» A. compara · B. comparamos · C. comparo", size=20.5, gap=10)
a.end_report()
a_end = a.y

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　O PRETÉRITO PERFEITO", 24)
b.para("Para contar o jogo em Singapura, usamos o pretérito perfeito: o Japão venceu, Vini Jr. marcou, Sakamoto decidiu. Marcar é regular: eu marquei, ele marcou.", 21.5)
b.para("E o modelo é simples: vencer → venceu; decidir → decidiu; empatar → empatou. Atenção às formas do plural: marcaram, venceram, decidiram.", 21.5)
b.bridge("싱가포르 경기에 대해 얘기할 때는 과거형 (pretérito perfeito)을 써요. 동사 marcar의 규칙 (marcou). vencer, decidir, empatar의 과거형과 복수형.")
b.ex("B1", "문장을 완성하기", "marcou", "marcar 과거형: marcou",
     "Vini Jr. ___ (marcar) duas vezes.", instr="채우기", size=20.5, gap=10)
b.ex("B1", "문장을 완성하기", "venceu", "vencer 과거형: venceu",
     "O Japão ___ (vencer) por 3 a 2.", instr="채우기", size=20.5, gap=10)
b.ex("B1", "문장을 완성하기", "decidiu", "decidir 과거형: decidiu",
     "Sakamoto ___ (decidir) no fim do jogo.", instr="채우기", size=20.5, gap=10)
b.ex("B1", "하나 고르기", "B", "venceram은 vencer의 과거형 복수예요",
     "«Os japoneses ___ por 3 a 2.» A. vencem · B. venceram · C. vencerão", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　O FUTURO DO SUBJUNTIVO", 24)
c.para("Depois de «quando», «se» e «quem», o futuro pede o subjuntivo: «Quando chegar a Black Friday, compare os preços.» «Se o preço cair, compre.»", 21.5)
c.para("É o tempo da página 6: regras e condições. Chegar → chegar; cair → cair; ser → for; ter → tiver. Não confunda com o presente: é a gramática das hipóteses sobre as ofertas.", 21.5)
c.bridge("quando, se, quem 뒤에는 접속법 미래를 써요. chegar, cair, for, tiver (블랙프라이데이 쇼핑에 대한 가정).")
c.ex("B2", "문장을 완성하기", "chegar", "quando + 접속법 미래: chegar",
     "Quando ___ (chegar) a Black Friday, compare os preços.", instr="채우기", size=20.5, gap=10)
c.ex("B2", "문장을 완성하기", "cair", "se + 접속법 미래: cair",
     "Se o preço ___ (cair), compre.", instr="채우기", size=20.5, gap=10)
c.ex("B2", "문장을 완성하기", "tiver", "quem + 접속법 미래: tiver",
     "Quem ___ (ter) paciência encontra a oferta.", instr="채우기", size=20.5, gap=10)
c.ex("B2", "하나 고르기", "B", "quando + 미래 → 접속법 미래 sair",
     "«Quando ___ a nota, o país respira.» A. sai · B. sair · C. saia", size=20.5, gap=10)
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
    ("«O gabarito sai no dia 30.»", "→ «Saiu no dia 18.» O gabarito oficial saiu na quarta, 18 de novembro.", "공식 정답은 11월 18일에 이미 나왔어요. 30일이 아니에요."),
    ("«O Brasil venceu o Japão.»", "→ «Perdeu por 3 a 2.» O Japão venceu em Singapura, no sábado, 14.", "브라질은 졌고, 일본은 3대 2로 이겼어요."),
    ("«A Black Friday é no dia 20.»", "→ «É no dia 27.» A Black Friday é na sexta, 27 de novembro.", "블랙프라이데이는 11월 27일 금요일이지, 20일이 아니에요."),
    ("«A final da Copa é no dia 6 de novembro.»", "→ «É no dia 6 de dezembro.» A final é no domingo, 6 de dezembro.", "결승은 12월 6일 일요일이지, 11월 6일이 아니에요."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 198
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERROS COMUNS　흔한 실수", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 22
wt = "« a oferta »: um preço mais baixo por um tempo curto. «Black Friday» é o dia das ofertas."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("a oferta = 할인 상품, 특가; 블랙프라이데이: 일 년 중 할인이 가장 큰 날.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "A PALAVRA　이번 주 단어", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "a oferta = 할인 상품, 특가; 블랙프라이데이: 일 년 중 할인이 가장 큰 날.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 22
lt = "«Vou comparar os preços antes da Black Friday. Boas compras!» — EXEMPLO DA REDAÇÃO"
# W48 disclosure: VOL.4 promised real letters + best P8 texts for VOL.5; none had
# arrived by press time, so the labeled editor's example stands and the promise
# carries to VOL.6. No letters/texts fabricated; labeling kept verbatim in form.
disc_pt = "Nota da redação: as cartas reais e os melhores textos do VOL.4 não chegaram até o fechamento — fica o exemplo, e a promessa passa para o VOL.6."
disc_ko = "편집부 알림: VOL.4에서 약속한 실제 편지와 최고의 작문은 마감 때까지 오지 않았어요. 이번 호에는 예시를 싣고, 약속은 VOL.6으로 이어져요."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("편집부 예시예요, 실제 편지가 아니에요. 여러분의 편지를 편집부로 보내 주세요. 다음 호에서 만나요!", "sans", False, 20, CW - 44)) * 29 + 10 + len(wrap(disc_pt, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(disc_ko, "sans", False, 19.5, CW - 44)) * 29 + 22
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DOS LEITORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, "편집부 예시예요, 실제 편지가 아니에요. 여러분의 편지를 편집부로 보내 주세요. 다음 호에서 만나요!", 20, "sans", False, GREY, CW - 44, 1.42)
yy3 = p.para(bx + 22, yy3 + 10, disc_pt, 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(bx + 22, yy3 + 10, disc_ko, 19.5, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frases da semana (verbatim from this issue) ----
fy = max(1712, ly + lh + 16)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DA SEMANA　이번 주 명언（이 호 기사에서 한 자 한 자）", 27, "sans", True, OLIVE)
quotes = [
    ("«Black Friday: sexta, 27, é o dia das ofertas»", "블랙프라이데이: 11월 27일 금요일, 할인의 날이에요.", "Página 1"),
    ("«o gabarito oficial saiu na quarta, 18»", "공식 정답은 11월 18일 수요일에 발표됐어요.", "Página 1"),
    ("«O Japão venceu por 3 a 2»", "일본은 3대 2로 이겼어요.", "Página 4"),
    ("«o Natal chega com a luz»", "크리스마스는 빛과 함께 와요.", "Página 3"),
    ("«a luz vai crescendo até o Natal»", "빛은 점점 밝아져 크리스마스까지 이어져요.", "Página 3"),
    ("«A espera acabou»", "기다림은 끝났어요.", "Página 5"),
    ("«o gabarito diz as respostas, não a nota»", "공식 정답은 답을 주지만 점수는 주지 않아요.", "Página 6"),
    ("«Compare o preço antes, guarde o anúncio e compre com calma»", "먼저 가격을 비교하고 광고를 챙긴 뒤에 침착하게 사요.", "Página 2"),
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
p.text(MX + 28, py + 44, "A PRÓXIMA SEMANA　다음 호 예고 (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Domingo, 6 de dezembro: a final da Copa do Brasil, no Mané Garrincha. E o campeão do Brasileirão, os resultados de 17 a 22 de novembro — e o Natal que chega. Até segunda!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
