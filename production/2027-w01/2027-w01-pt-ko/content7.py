# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LÍNGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LÍNGUA", "A Lucerna", "Três níveis, três ferramentas")

a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　O RECOMEÇO E AS DATAS", 24)
a.para("Para falar do recomeço, usamos «em» com a data: «em 4 de janeiro». E, para o dia, «na segunda, 4». A escola «volta» na segunda; o mercado «abre» na segunda; a posse «é» na terça. Três verbos da semana: voltar, abrir, ser.", 21.5)
a.para("E o recomeço tem duas casas: em Portugal, é a volta às aulas, de casaco e mochila; no Brasil, é a posse, de fato e gravata em Brasília. «Bom recomeço dos dois lados» — a mesma segunda-feira, dois calendários.", 21.5)
a.bridge("다시 시작을 말할 때는 날짜에 «em»을 쓰고(«em 4 de janeiro»), 요일에는 «na segunda, 4»처럼 써요. 동사 voltar, abrir, ser도 기억하세요.")
a.ex("A2", "문장 완성", "em", "날짜 앞의 «em»: em 4 de janeiro",
     "As aulas voltam ___ 4 de janeiro.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "문장 완성", "na", "«na segunda, 4»: 요일 앞의 «na»",
     "O mercado abre ___ segunda, 4.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "문장 완성", "recomeço", "recomeço = 쉬는 기간 뒤에 다시 시작하기",
     "Começar outra vez, depois da pausa, é o ___.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "선택", "B", "«A posse»는 임기가 공식적으로 시작되는 취임이에요",
     "O início oficial de um cargo é a... A. pausa · B. posse · C. fava", size=20.5, gap=10)
a.end_report()
a_end = a.y

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　O PRETÉRITO PERFEITO", 24)
b.para("Para contar o que já aconteceu, usamos o pretérito perfeito: «o Famalicão eliminou o Braga», «a edição fechou em 28 de dezembro», «o TSE diplomou o presidente em 10 de dezembro». É o passado com data marcada.", 21.5)
b.para("E o modelo é simples: -ar vira -ou (eliminou, fechou, diplomou); -er vira -eu (venceu); -ir vira -iu (abriu). Atenção aos irregulares da semana: ser → foi, trazer → trouxe, ter → teve.", 21.5)
b.bridge("날짜가 있는 과거에는 pretérito perfeito를 써요: eliminou, fechou, diplomou, foi, trouxe. 날짜가 늘 함께 와요.")
b.ex("B1", "문장 완성", "eliminou", "eliminar의 과거형(ele): eliminou",
     "O Famalicão ___ (eliminar) o Braga nos penáltis.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "문장 완성", "fechou", "fechar의 과거형(ela): fechou",
     "Esta edição ___ (fechar) em 28 de dezembro.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "문장 완성", "diplomou", "diplomar의 과거형(ele): diplomou",
     "O TSE ___ (diplomar) o presidente em 10 de dezembro.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "선택", "B", "«foi»는 «ser»의 pretérito perfeito예요",
     "«A festa ___ na quarta, 6.» A. é ontem · B. foi · C. vai ser ontem", instr="빈칸 채우기", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　O FUTURO DO SUBJUNTIVO", 24)
c.para("Depois de «quando», «se» e «quem», o futuro pede o subjuntivo: «Quando abrir a janela, os clubes contratam.» «Se o Famalicão vencer, chega à final.»", 21.5)
c.para("E a crase marca a hora: os jogos são «às 20h15»; a posse é «na terça, 5»; o prazo nacional vai «até 1º de fevereiro». Abrir → abrir; vencer → vencer; ser → for; ter → tiver. É a gramática das hipóteses da semana.", 21.5)
c.bridge("«quando», «se», «quem» 뒤에는 미래 접속법을 써요: abrir, vencer, for, tiver. 시간 앞의 crase도 보세요: «às 20h15».")
c.ex("B2", "문장 완성", "abrir", "«quando» + 미래 접속법: abrir",
     "Quando ___ (abrir) a janela, os clubes contratam.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "문장 완성", "vencer", "«se» + 미래 접속법: vencer",
     "Se o Famalicão ___ (vencer), chega à final.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "문장 완성", "tiver", "«quem» + 미래 접속법: tiver",
     "Quem ___ (ter) bilhete entra no estádio de Leiria.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "선택", "B", "«quando» 뒤의 미래에는 접속법 «abrir»를 써요",
     "«Quando ___ a janela, os clubes contratam.» A. abre · B. abrir · C. abra", instr="빈칸 채우기", size=20.5, gap=10)
c.end_report()

iy7 = a_end + 30
image(p, "copacabana-noite.jpg", COLX[0] + 81, iy7, 260, 220)
caption(p, COLX[0], iy7 + 220, CW,
        "밤의 리우 Copacabana예요. 포르투갈이 학교로 돌아가는 동안 브라질은 여름방학을 보내고 있어요.",
        "Foto: Wilfredor / Wikimedia Commons — CC0")
print("P7 image ends ~", iy7 + 220 + 110)

bx = COLX[3]
errs = [
    ("«A posse do presidente é no dia 1º.»", "→ «É na terça, 5 de janeiro.» A EC 111 mudou a data."),
    ("«Os saldos começam todos no dia 4.»", "→ «Não há data oficial.» Cada loja escolhe o período."),
    ("«O salário novo é pago no dia 4.»", "→ «Vale desde o dia 1º; é pago em fevereiro.»"),
    ("«As aulas voltam no dia 4 no Brasil.»", "→ «Voltam no dia 4 em Portugal.» No Brasil, só em fevereiro."),
]
eh = 86 + sum(52 + len(wrap(r[0], "serif", True, 21.5, CW - 44)) * 21.5 * 1.36 + len(wrap(r[1], "serif", False, 20.5, CW - 44)) * 20.5 * 1.36 + 10 for r in errs)
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERROS COMUNS", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36) + 10
wy = 200 + eh + 22
wt = "« o recomeço »: 쉬는 기간 뒤에 다시 시작하기예요. «O recomeço»가 이번 주 단어예요."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("o recomeço = 다시 시작하기; a pausa = 쉬는 시간.", "sans", False, 20, CW - 44)) * 29 + 62
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "A PALAVRA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "o recomeço = 다시 시작하기; a pausa = 쉬는 시간.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 22
lt = "«Voltei às aulas na segunda, com a mochila cheia e um desejo novo. Bom recomeço!» — EXEMPLO DA REDAÇÃO"
lab = "편집실이 쓴 예시이고 실제 편지가 아니에요. 여러분의 편지를 편집실로 보내 주세요 — 다음 주까지요!"
disc_pt = "편집실 알림: 실제 편지와 VOL.10의 가장 좋은 작문은 인쇄 때까지 도착하지 않았어요. 예시는 그대로 두고 약속은 VOL.12로 넘겨요."
lh = 115 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 21.5 * 1.42 + 20 + len(wrap(lab, "sans", False, 20, CW - 44)) * 20 * 1.42 + 10 + len(wrap(disc_pt, "serif", False, 21.5, CW - 44)) * 21.5 * 1.42
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DOS LEITORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, lab, 20, "sans", False, GREY, CW - 44, 1.42)
p.para(bx + 22, yy3 + 10, disc_pt, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

fy = max(1712, ly + lh + 36)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DA SEMANA　(Frases retiradas dos textos desta edição)", 27, "sans", True, OLIVE)
quotes = [
    ("«Segunda de recomeço: aulas e mercado abrem juntos»", "A manchete da primeira página.", "Página 1"),
    ("«o ano começa de verdade agora»", "A primeira segunda-feira do ano.", "Página 1"),
    ("«Saldos não têm data oficial em Portugal»", "A regra das lojas, na página 2.", "Página 2"),
    ("«o Natal acaba, o ano recomeça»", "O Dia de Reis, na página 3.", "Página 3"),
    ("«Leiria decide a Taça — e o mercado abre»", "A semana do esporte.", "Página 4"),
    ("«as Casas de Vidro abrem — e o BBB vem aí»", "Os jovens de janeiro.", "Página 5"),
    ("«A posse mudou de dia»", "Os números de janeiro.", "Página 6"),
    ("«Bom recomeço dos dois lados»", "Duas casas, uma língua.", "Página 7"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 96
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "A PRÓXIMA SEMANA　(VOL.12)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Segunda, 11 de janeiro: o BBB 27 estreia e a Copinha fecha a fase de grupos. Terça, 12: começa o mata-mata dos jovens. Já na semana seguinte (VOL.13): segunda, 18, só as notas do ENEM; de terça, 19, a sábado, 23, as inscrições do Sisu. Resultados de Leiria e das Casas de Vidro. Até segunda!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
