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
a.head("A2　A CYBER MONDAY", 24)
a.para("Para falar da Cyber Monday e do 13º, usamos «em» com a data: «em 30 de novembro». E, para o dia, «na segunda, 30». E o verbo da semana é «cair»: o 13º cai na conta na segunda, 30.", 21.5)
a.para("E «o 13º salário» é a palavra da semana: é o salário extra de dezembro, pago em duas parcelas. «A parcela» é uma parte do pagamento: a primeira parcela é metade do salário.", 21.5)
a.bridge("사이버 먼데이와 13월 급여를 이야기할 때 em + 날짜(em 30 de novembro)와 na segunda, 30을 쓰는 법, cair의 활용, o 13º salário와 a parcela의 뜻.")
a.ex("A2", "문장을 완성하기", "em", "em + 날짜: em 30 de novembro",
     "A Cyber Monday é ___ 30 de novembro.", instr="채우기", size=20.5, gap=10)
a.ex("A2", "문장을 완성하기", "na", "cair na conta: 입금되다",
     "O 13º cai ___ conta na segunda, 30.", instr="채우기", size=20.5, gap=10)
a.ex("A2", "문장을 완성하기", "é", "ser, 현재형, ele 형태: é",
     "Que dia ___ (ser) a Cyber Monday?", instr="채우기", size=20.5, gap=10)
a.ex("A2", "하나 고르기", "B", "comparar: nós 형태 comparamos",
     "«Nós ___ os preços antes de comprar.» A. compara · B. comparamos · C. comparo", size=20.5, gap=10)
a.end_report()
a_end = a.y

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　O PRETÉRITO PERFEITO", 24)
b.para("Para contar a final em Barranquilla, usamos o pretérito perfeito: o Boca venceu, Ascacíbar abriu, Merentiel fechou. Vencer é regular no perfeito: eu venci, ele venceu.", 21.5)
b.para("E o modelo é simples: vencer → venceu; abrir → abriu; fechar → fechou. Atenção às formas do plural: venceram, abriram, fecharam.", 21.5)
b.bridge("바랑키야 결승을 이야기할 때 과거시제(pretérito perfeito), vencer/abrir/fechar의 과거형과 복수형.")
b.ex("B1", "문장을 완성하기", "venceu", "vencer 과거형: venceu",
     "O Boca ___ (vencer) por 2 a 0.", instr="채우기", size=20.5, gap=10)
b.ex("B1", "문장을 완성하기", "abriu", "abrir 과거형: abriu",
     "Ascacíbar ___ (abrir) o placar aos 16 minutos.", instr="채우기", size=20.5, gap=10)
b.ex("B1", "문장을 완성하기", "fechou", "fechar 과거형: fechou",
     "Merentiel ___ (fechar) o jogo no segundo tempo.", instr="채우기", size=20.5, gap=10)
b.ex("B1", "하나 고르기", "B", "venceram은 vencer의 과거형 복수예요",
     "«Os jogadores ___ por 2 a 0.» A. vencem · B. venceram · C. vencerão", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　O FUTURO DO SUBJUNTIVO", 24)
c.para("Depois de «quando», «se» e «quem», o futuro pede o subjuntivo: «Quando chegar a final, o país para.» «Se o Palmeiras vencer, é o quarto título.»", 21.5)
c.para("É o tempo da página 4: regras e condições. Chegar → chegar; vencer → vencer; ser → for; ter → tiver. Não confunda com o presente: é a gramática das hipóteses sobre as finais.", 21.5)
c.bridge("quando, se, quem 뒤에는 미래 접속법: chegar, vencer, for, tiver (결승에 대한 가정).")
c.ex("B2", "문장을 완성하기", "chegar", "quando + 접속법 미래: chegar",
     "Quando ___ (chegar) a final, o país para.", instr="채우기", size=20.5, gap=10)
c.ex("B2", "문장을 완성하기", "vencer", "se + 접속법 미래: vencer",
     "Se o Palmeiras ___ (vencer), é o quarto título.", instr="채우기", size=20.5, gap=10)
c.ex("B2", "문장을 완성하기", "tiver", "quem + 접속법 미래: tiver",
     "Quem ___ (ter) ingresso vai ao estádio.", instr="채우기", size=20.5, gap=10)
c.ex("B2", "하나 고르기", "B", "quando + 미래 → 접속법 미래 levantar",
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
    ("«O Flamengo é o campeão de 2025.»", "→ «É o campeão de 2026.» O décimo título veio no sábado, 21.", "플라멩구는 2026년 우승팀, 10번째 우승이에요."),
    ("«Singapura venceu o Brasil.»", "→ «O Brasil venceu por 7 a 0.» Foi na terça, 17.", "브라질이 이겼어요. 싱가포르는 0대7로 졌어요."),
    ("«A final da Copa é no dia 6 de novembro.»", "→ «É no dia 6 de dezembro.» A final é no domingo, 6 de dezembro.", "결승은 12월 6일 일요일이지, 11월 6일이 아니에요."),
    ("«A Fuvest é no sábado, 5.»", "→ «É no domingo, 6.» A Fuvest é no domingo, 6, e na segunda, 7.", "Fuvest는 12월 6일 일요일과 7일 월요일에 봐요."),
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
wt = "« o título »: o prêmio de quem vence o campeonato. «O campeão» é quem ganha o título."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("o título = 우승/타이틀; o campeão = 우승자.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "A PALAVRA　이번 주 단어", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "o título = 우승/타이틀; o campeão = 우승자.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 22
lt = "«Vou comparar os preços na Cyber Monday. Boas compras!» — EXEMPLO DA REDAÇÃO"
# W49 disclosure: VOL.5 promised real letters + best P8 texts for VOL.6; none had
# arrived by press time, so the labeled editor's example stands and the promise
# carries to VOL.7. No letters/texts fabricated; labeling kept verbatim in form.
disc_pt = "Nota da redação: as cartas reais e os melhores textos do VOL.5 não chegaram até o fechamento — fica o exemplo, e a promessa passa para o VOL.7."
disc_ko = "편집부 알림: VOL.5에서 약속한 실제 편지와 최고의 작문은 마감 때까지 오지 않았어요. 이번 호에는 예시를 싣고, 약속은 VOL.7로 이어져요."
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
    ("«Flamengo é campeão brasileiro: o décimo título»", "플라멩구는 브라질 우승팀: 10번째 우승이에요.", "Página 1"),
    ("«o Brasil venceu Singapura por 7 a 0»", "브라질이 싱가포르를 7대 0으로 이겼어요.", "Página 1"),
    ("«Na segunda, 30, o 13º cai na conta»", "월요일 30일에 13월 급여가 들어와요.", "Página 2"),
    ("«no domingo, 6, acende-se a segunda vela»", "일요일 6일에 두 번째 촛불을 켜요.", "Página 3"),
    ("«O Boca venceu por 2 a 0 e é o campeão»", "보카는 2대 0으로 이겨서 우승했어요.", "Página 4"),
    ("«no domingo, 6, duas finais no mesmo dia»", "일요일 6일, 같은 날 두 번의 결승이 있어요.", "Página 5"),
    ("«o salário por hora não é igual para todos»", "시간당 임금은 모두에게 똑같지 않아요.", "Página 6"),
    ("«a final da Copa é no domingo, 6 de dezembro»", "코파 두 브라지우 결승은 12월 6일 일요일이에요.", "Página 1"),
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
p.text(MX + 28, py + 44, "A PRÓXIMA SEMANA　다음 호 예고 (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Domingo, 6 de dezembro: a final da Copa do Brasil, no Mané Garrincha — o resultado sai no VOL.7. E o Natal que chega, com a terceira vela no dia 13. Até segunda!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
