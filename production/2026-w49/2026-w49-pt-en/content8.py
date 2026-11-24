# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS　Test and answers", "A Lucerna", "PAGE 8　The big test of the week + all the answers")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE A CRÔNICA", 22, OLIVE, 5)
f.ex("B1", "Cloze", "A", "Monday 30 November is Cyber Monday",
     "Segunda, 30 de novembro, é ___ no Brasil. (A. Cyber Monday · B. o Natal)", size=14.5, gap=0)
f.ex("B1", "Cloze", "A", "The 13th-month salary is paid in two instalments",
     "O 13º salário é pago em ___ parcelas. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "Cloze", "B", "Flamengo won the title with 80 points",
     "O Flamengo é o campeão brasileiro de 2026 com ___ pontos. (A. 74 · B. 80)", size=14.5, gap=0)
f.ex("B1", "Cloze", "A", "Boca beat Atlético-MG 2–0",
     "O Boca venceu o Atlético-MG por ___ . (A. 2 a 0 · B. 1 a 1)", size=14.5, gap=0)
f.ex("B1", "Cloze", "B", "Brazil beat Singapore 7–0",
     "O Brasil venceu Singapura por ___ a 0. (A. 3 · B. 7)", size=14.5, gap=0)
f.ex("B1", "Cloze", "A", "Samba Day is on 2 December",
     "O Dia Nacional do Samba é no dia ___ de dezembro. (A. 2 · B. 25)", size=14.5, gap=0)
f.ex("B1", "Cloze", "A", "The second phase of Fuvest is on Sunday 6 December",
     "A segunda fase da Fuvest é no domingo, ___ . (A. 6 · B. 5)", size=14.5, gap=0)
f.ex("B1", "Cloze", "B", "The Copa do Brasil final is on 6 December",
     "A final da Copa do Brasil é no dia ___ de dezembro. (A. 16 · B. 6)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Multiple choice", "A", "Cyber Monday is the Monday after Black Friday",
     "A Cyber Monday é... A. na segunda depois da Black Friday · B. no Natal · C. na Páscoa", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "B", "The first instalment of the 13th-month salary is half a month's pay",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço do salário", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "A", "GTA VI comes 13 years after GTA V",
     "O GTA VI chegou... A. 13 anos depois do GTA V · B. um ano depois do GTA V · C. no mesmo ano do GTA V", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "A", "The Libertadores final: Palmeiras × Estudiantes de La Plata",
     "A final da Libertadores é entre... A. Palmeiras e Estudiantes · B. Flamengo e Boca · C. Grêmio e Vasco", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "A", "The IBGE study was published on 18 November",
     "O estudo do IBGE foi publicado... A. na quarta, 18 · B. no domingo, 6 · C. na sexta, 27", size=14.5, gap=0)
f.ex("A2", "Multiple choice", "A", "The Advent wreath has four candles",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "Multiple choice", "B", "55.1 is the share of Black people among all workers",
     "O número 55,1, na página 6, mede... A. os gerentes pretos e pardos · B. os trabalhadores pretos e pardos · C. os feriados", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "B", "The photo on page 3 shows the composer Ary Barroso",
     "Ary Barroso, na foto da página 3, é... A. um jogador · B. um compositor · C. um técnico", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Rafael mora no Rio de Janeiro. Na segunda, 30, ele acorda cedo: é Cyber Monday — e o 13º cai na conta. De manhã, ele compara os preços na internet e anota três ofertas. No sábado, 5, ele vê a árvore do Ibirapuera acender na televisão. No domingo, 6, ele assiste à final da Copa com a família. Na segunda, ele volta ao trabalho e conta: a semana teve ofertas, 13º e final.", 15.5, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "B", "Rafael lives in Rio de Janeiro",
     "Onde mora Rafael? A. em São Paulo · B. no Rio de Janeiro · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "Multiple choice", "B", "On Monday he compares prices online",
     "Na segunda, 30, Rafael... A. trabalha · B. compara os preços na internet · C. faz a Fuvest", size=14.5, gap=0)
f.ex("A2", "Multiple choice", "A", "On Saturday he watches the Ibirapuera Christmas tree light up",
     "No sábado, 5, Rafael vê... A. a árvore do Ibirapuera acender · B. o gabarito · C. uma aula", size=14.5, gap=0)
f.ex("A2", "Multiple choice", "B", "On Sunday he watches the Copa final with his family",
     "No domingo, 6, Rafael... A. confere a nota final · B. assiste à final da Copa · C. faz o Enem", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Sentence building", "O 13º cai na segunda.", "Subject + verb + time",
     "o 13º / cai / na segunda → ___", instr="Sentence building", size=14.5, gap=0)
f.ex("B1", "Sentence building", "O Boca venceu por 2 a 0.", "Subject + verb + manner",
     "o boca / venceu / por 2 a 0 → ___", instr="Sentence building", size=14.5, gap=0)
f.ex("B1", "Sentence building", "O samba é a cara do Brasil.", "Subject + verb + complement",
     "o samba / é / a cara do Brasil → ___", instr="Sentence building", size=14.5, gap=0)
f.ex("B1", "Sentence building", "A final é no domingo, 6.", "Subject + verb + time",
     "a final / é / no domingo, 6 → ___", instr="Sentence building", size=14.5, gap=0)
f.head("E　TRADUZA", 22, OLIVE, 5)
f.ex("A2", "Translation", "Monday 30 November is Cyber Monday.", "See the page 1 headline",
     "Segunda, 30 de novembro, é Cyber Monday. → ___", instr="Translation", size=14.5, gap=0)
f.ex("B1", "Translation", "Flamengo are the 2026 Brazilian champions.", "é o campeão = to be the champion",
     "O Flamengo é o campeão brasileiro de 2026. → ___", instr="Translation", size=14.5, gap=0)
f.ex("B1", "Translation", "O Boca venceu o Atlético-MG por 2 a 0.", "vencer = to win",
     "“Boca beat Atlético-MG 2–0.” → ___", instr="Translation", size=14.5, gap=0)
f.ex("B2", "Translation", "O Advento tem quatro domingos.", "tem = to have",
     "“Advent has four Sundays.” → ___", instr="Translation", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Vocabulary matching",
            ["o título", "o 13º salário", "a vela", "o vice"],
            ["o salário extra de dezembro",
             "o prêmio de quem vence o campeonato",
             "a luz que se acende no Advento",
             "o segundo lugar de um campeonato"],
            ["b", "a", "c", "d"],
            ["título=title b", "13º=extra pay for December a", "vela=the light lit at Advent c", "vice=second in the tournament d"],
            instr="Match the pairs")
f.head("G　DIÁLOGO NA BILHETERIA", 22, OLIVE, 5)
f.ex("B1", "Cloze", "A", "The Mané Garrincha stadium",
     "— O jogo é no ___ Garrincha. (A. Mané · B. Maracanã)", size=14.5, gap=0)
f.ex("B1", "Cloze", "A", "The final is on 6 December",
     "— A final é no dia ___ de dezembro. (A. 6 · B. 15)", size=14.5, gap=0)
f.ex("B1", "Cloze", "A", "Grêmio chase a sixth title",
     "— O Grêmio busca o ___ título. (A. sexto · B. primeiro)", size=14.5, gap=0)
f.ex("B1", "Cloze", "A", "Tickets cost from R$189 to R$798",
     "— Os ingressos custam de R$ 189 a R$ ___ . (A. 798 · B. 100)", size=14.5, gap=0)
f.ex("B1", "Cloze", "A", "obrigado = thank you",
     "— Boa final! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Na segunda, 30 de novembro, começo a semana com uma lista: o que eu quero comprar na Cyber Monday. "
          "O 13º cai na conta — metade do salário, sem desconto. "
          "De manhã, comparo os preços na internet e anoto três ofertas. "
          "Na sexta, acordo cedo e compro um livro com desconto. "
          "No sábado, 5, vejo a árvore do Ibirapuera acender na televisão. "
          "No domingo, 6, assisto à final da Copa com a família: Grêmio × Palmeiras, no Mané Garrincha. "
          "Na segunda, volto ao trabalho: a semana teve ofertas, 13º e final.")
NWORDS = len([w for w in MODELO.split() if w != "—"])  # strict word count: the standalone em dash is not a word
f.bridge(f"Writing task (no single correct answer); the model text ({NWORDS} words) is below.")
f.ex("B1", "Writing", "(open task — model text below)", f"See the model text in section H of this page ({NWORDS} words)",
     "«A sua semana de 30 de novembro a 6 de dezembro» Escreva 80–100 palavras: o que você faz na segunda, no sábado e no domingo, e o que a Cyber Monday e a final da Copa significam para você.", instr="Writing", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: Rua 25 de Março (col 3, below the exercises flow) ----
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(250, 1150 - iy8)
assert img_h >= 150, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "rua25.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "A Rua 25 de Março, em São Paulo, em pintura de Antonio Ferrigno (1894).",
        "Pintura: Antonio Ferrigno / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

# ================= RESPOSTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　Answer key — grouped by page; find your number", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "One short note per answer　✓ marks the writing model", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Writing":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13, lh=1.12, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-avaliacao.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
