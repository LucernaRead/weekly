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
a.head("A2　A VIRADA E AS DATAS", 24)
a.para("Para falar da virada, usamos «em» com a data: «em 31 de dezembro». E, para o dia, «na quinta, 31». A meia-noite é a hora da passagem do ano: «à meia-noite». E quando o feriado cola no fim de semana, é um feriado prolongado: sexta, sábado e domingo.", 21.5)
a.para("E a virada tem duas casas: no Brasil, é o Réveillon, a virada do ano, de branco na praia; em Portugal, é a passagem de ano, de casaco junto ao rio. «Feliz Ano Novo» dos dois lados — a mesma festa, duas roupas.", 21.5)
a.bridge("새해맞이를 말할 때는 날짜에 «em»을 쓰고(«em 31 de dezembro»), 요일에는 «na quinta, 31»처럼 써요. 그리고 기억하세요: 브라질에서는 Réveillon, 포르투갈에서는 passagem de ano예요.")
a.ex("A2", "문장 완성", "em", "날짜에는 «em»: em 31 de dezembro",
     "O Réveillon é ___ 31 de dezembro.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "문장 완성", "na", "«na quinta, 31»: 요일에는 «na»를 써요",
     "O Réveillon cai ___ quinta, 31.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "문장 완성", "virada", "virada = 자정에 해가 바뀌는 순간",
     "A passagem do ano, à meia-noite, é a ___.", instr="빈칸 채우기", size=20.5, gap=10)
a.ex("A2", "선택", "B", "«Passagem de ano»는 포르투갈의 이름이에요; 브라질에서는 «Réveillon»이에요",
     "Em Portugal, a festa da meia-noite é a... A. virada · B. passagem de ano · C. ceia", size=20.5, gap=10)
a.end_report()
a_end = a.y

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IR + INFINITIVO", 24)
b.para("Para falar dos planos da virada, usamos «ir» + infinitivo: «vou viajar para a praia», «vai fazer calor», «as aulas vão voltar no dia 4». É o futuro próximo — o futuro de quem já fez a mala.", 21.5)
b.para("E o modelo é simples: eu vou, você vai, ele vai, nós vamos, eles vão — e depois o infinitivo, sem mudar: vou ver, vai começar, vão voltar. Atenção: «vai fazer calor» não tem sujeito — é o tempo que «faz».", 21.5)
b.bridge("새해 계획에는 «ir» + 부정사를 써요: vou viajar, vai fazer calor, vão voltar. 부정사는 절대 바뀌지 않아요.")
b.ex("B1", "문장 완성", "vou viajar", "eu vou + viajar: vou viajar",
     "Na virada, eu ___ (viajar) para a praia.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "문장 완성", "vai fazer", "vai + fazer: vai fazer",
     "Amanhã ___ (fazer) calor em Copacabana.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "문장 완성", "vão voltar", "vão + voltar (elas): vão voltar",
     "As aulas ___ (voltar) no dia 4 de janeiro em Portugal.", instr="빈칸 채우기", size=20.5, gap=10)
b.ex("B1", "선택", "B", "«vai começar»는 «começar»의 가까운 미래예요",
     "«A Copinha ___ no sábado, 2.» A. começou · B. vai começar · C. começa ontem", instr="빈칸 채우기", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　O FUTURO DO SUBJUNTIVO", 24)
c.para("Depois de «quando», «se» e «quem», o futuro pede o subjuntivo: «Quando chegar a virada, a praia enche.» «Se alguém ganhar a Mega, o prêmio não acumula.»", 21.5)
c.para("E a crase marca a hora: as apostas vão «até às 22h» do dia 31; o sorteio é «às 11h» do dia 1º; os fogos são «à meia-noite». Chegar → chegar; ganhar → ganhar; ser → for; ter → tiver. É a gramática das hipóteses da virada.", 21.5)
c.bridge("«quando», «se», «quem» 뒤에는 futuro do subjuntivo를 써요: chegar, ganhar, for, tiver. 그리고 crase는 시각을 나타내요: «às 11h».")
c.ex("B2", "문장 완성", "chegar", "«quando» + futuro do subjuntivo: chegar",
     "Quando ___ (chegar) a virada, a praia enche.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "문장 완성", "ganhar", "«se» + futuro do subjuntivo: ganhar",
     "Se alguém ___ (ganhar) a Mega, o prêmio não acumula.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "문장 완성", "tiver", "«quem» + futuro do subjuntivo: tiver",
     "Quem ___ (ter) um bolão divide o custo — e o prêmio.", instr="빈칸 채우기", size=20.5, gap=10)
c.ex("B2", "선택", "B", "«quando» + 미래에는 접속법 «chegar»를 써요",
     "«Quando ___ a virada, a praia enche.» A. chega · B. chegar · C. chegue", instr="빈칸 채우기", size=20.5, gap=10)
c.end_report()

iy7 = a_end + 30
image(p, "copacabana-noite.jpg", COLX[0] + 81, iy7, 260, 220)
caption(p, COLX[0], iy7 + 220, CW,
        "밤의 코파카바나예요: 31일 목요일, 해변은 카운트다운과 자정 불꽃을 기다려요.",
        "Foto: Wilfredor / Wikimedia Commons — CC0")
print("P7 image ends ~", iy7 + 220 + 110)

bx = COLX[3]
errs = [
    ("«O sorteio da Mega é à meia-noite do dia 31.»", "→ «É às 11h do dia 1º de janeiro.» As apostas é que vão até às 22h do dia 31."),
    ("«A quinta, 31, é feriado.»", "→ «Não é feriado.» A tarde é ponto facultativo só para os servidores federais."),
    ("«O salário novo já vale em dezembro.»", "→ «Vale a partir de 1º de janeiro.» O salário de janeiro é pago em fevereiro."),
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
wt = "« a virada »: 자정에 해가 바뀌는 순간이에요. «A virada»는 이번 주의 단어예요."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("a virada = 해가 바뀌는 순간; a véspera = 축제 전날.", "sans", False, 20, CW - 44)) * 29 + 62
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "A PALAVRA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "a virada = 해가 바뀌는 순간; a véspera = 축제 전날.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 22
lt = "«Passei a virada de branco, pulei sete ondas e fiz um desejo. Feliz Ano Novo!» — EXEMPLO DA REDAÇÃO"
lab = "편집부의 예시이지 실제 편지가 아니에요. 여러분의 편지를 편집부에 보내세요 — 다음 주에 만나요!"
disc_pt = "편집부 알림: 실제 편지와 VOL.9의 좋은 글은 마감까지 도착하지 않았어요 — 예시를 그대로 두고, 약속은 VOL.11로 넘어갑니다."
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
    ("«De branco na areia: o Brasil vira o ano na praia»", "A manchete da primeira página.", "Página 1"),
    ("«A novidade são os fogos silenciosos»", "Fortaleza e São Paulo na virada.", "Página 1"),
    ("«Feriado é lei; ponto facultativo é só para o governo»", "A diferença da página 2.", "Página 2"),
    ("«Cinco cidades, uma língua, cinco viradas»", "Rio, Salvador, Fortaleza, São Paulo e Lisboa.", "Página 3"),
    ("«De manhã, a corrida; à noite, a festa»", "A São Silvestre e o Réveillon.", "Página 4"),
    ("«janeiro já está na porta»", "O cinema e os programas de janeiro.", "Página 5"),
    ("«Salário novo, semana nova»", "As regras novas de janeiro.", "Página 6"),
    ("«Réveillon no Brasil, passagem de ano em Portugal»", "Duas casas, uma língua.", "Página 7"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 96
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "A PRÓXIMA SEMANA　(VOL.11)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Segunda, 4 de janeiro: as aulas voltam em Portugal e abre a janela de transferências. Terça, 5: a posse do presidente. Quarta, 6: a posse dos governadores. Quinta, 7: «Jumanji: Mundo Real» no cinema. E na segunda, 11: o BBB 27 estreia. Até segunda!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
