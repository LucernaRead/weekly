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
a.head("A2　O NATAL E AS DATAS", 24)
a.para("Para falar do Natal, usamos «em» com a data: «em 25 de dezembro». E, para o dia, «na sexta, 25». A quinta, 24, é a véspera — o dia antes. E quando o feriado cola no fim de semana, é um feriado prolongado: sexta, sábado e domingo.", 21.5)
a.para("E o Natal tem duas casas: no Brasil, é Papai Noel; em Portugal, é Pai Natal. No Brasil, a ceia de Natal, com panetone; em Portugal, a Consoada, a ceia da véspera, com bacalhau. «Feliz Natal» no Brasil, «Bom Natal» em Portugal — a mesma festa, duas palavras.", 21.5)
a.bridge("Pour parler de Noël, utilisez « em » avec la date (« em 25 de dezembro ») et « na sexta, 25 » pour le jour ; et souvenez-vous : Papai Noel au Brésil, Pai Natal au Portugal.")
a.ex("A2", "Complétez la phrase", "em", "« em » avec la date : em 25 de dezembro",
     "O Natal é ___ 25 de dezembro.", instr="Complétez", size=20.5, gap=10)
a.ex("A2", "Complétez la phrase", "na", "« na sexta, 25 » : le jour de la semaine avec « na »",
     "O Natal cai ___ sexta, 25.", instr="Complétez", size=20.5, gap=10)
a.ex("A2", "Complétez la phrase", "véspera", "véspera = la veille de la fête",
     "A quinta, 24, é a ___ de Natal.", instr="Complétez", size=20.5, gap=10)
a.ex("A2", "Choix multiple", "B", "« Pai Natal » est le nom au Portugal ; au Brésil, c'est « Papai Noel »",
     "Em Portugal, o bom velhinho é o... A. Papai Noel · B. Pai Natal · C. Papai do Céu", size=20.5, gap=10)
a.end_report()
a_end = a.y

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　IR + INFINITIVO", 24)
b.para("Para falar dos planos do feriado, usamos «ir» + infinitivo: «vou viajar para a praia», «vai fazer calor», «as aulas vão voltar em janeiro». É o futuro próximo — o futuro de quem já fez a mala.", 21.5)
b.para("E o modelo é simples: eu vou, você vai, ele vai, nós vamos, eles vão — e depois o infinitivo, sem mudar: vou ver, vai começar, vão voltar. Atenção: «vai fazer calor» não tem sujeito — é o tempo que «faz».", 21.5)
b.bridge("Pour les projets des fêtes, utilisez « ir » + infinitif : vou viajar, vai fazer calor, vão voltar. L'infinitif ne change jamais.")
b.ex("B1", "Complétez la phrase", "vou viajar", "eu vou + viajar : vou viajar",
     "No feriado, eu ___ (viajar) para a praia.", instr="Complétez", size=20.5, gap=10)
b.ex("B1", "Complétez la phrase", "vai fazer", "vai + fazer : vai fazer",
     "Amanhã ___ (fazer) calor em Copacabana.", instr="Complétez", size=20.5, gap=10)
b.ex("B1", "Complétez la phrase", "vão voltar", "vão + voltar (elles) : vão voltar",
     "As aulas ___ (voltar) em fevereiro.", instr="Complétez", size=20.5, gap=10)
b.ex("B1", "Choix multiple", "B", "« vai começar » est le futur proche de « começar »",
     "«O verão ___ na segunda, 21.» A. começou · B. vai começar · C. começa ontem", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　O FUTURO DO SUBJUNTIVO", 24)
c.para("Depois de «quando», «se» e «quem», o futuro pede o subjuntivo: «Quando chegar o verão, a praia enche.» «Se alguém ganhar a Mega, o prêmio não acumula.»", 21.5)
c.para("E a crase marca a hora: as apostas vão «até as 22h» do dia 31; o sorteio é «às 11h» do dia 1º; os fogos são «à meia-noite». Chegar → chegar; ganhar → ganhar; ser → for; ter → tiver. É a gramática das hipóteses da virada.", 21.5)
c.bridge("Après « quando », « se » et « quem », utilisez le futur du subjonctif : chegar, ganhar, for, tiver. Et la crase marque l'heure : « às 11h ».")
c.ex("B2", "Complétez la phrase", "chegar", "« quando » + futur du subjonctif : chegar",
     "Quando ___ (chegar) o verão, a praia enche.", instr="Complétez", size=20.5, gap=10)
c.ex("B2", "Complétez la phrase", "ganhar", "« se » + futur du subjonctif : ganhar",
     "Se alguém ___ (ganhar) a Mega, o prêmio não acumula.", instr="Complétez", size=20.5, gap=10)
c.ex("B2", "Complétez la phrase", "tiver", "« quem » + futur du subjonctif : tiver",
     "Quem ___ (ter) um bolão divide o custo — e o prêmio.", instr="Complétez", size=20.5, gap=10)
c.ex("B2", "Choix multiple", "B", "« quando » + futur demande le subjonctif « começar »",
     "«Quando ___ o verão, a praia enche.» A. começa · B. começar · C. comece", size=20.5, gap=10)
c.end_report()

iy7 = a_end + 30
image(p, "natal.jpg", COLX[0] + 81, iy7, 260, 220)
caption(p, COLX[0], iy7 + 220, CW,
        "« Merry Old Santa Claus », de Thomas Nast, 1881 : le Père Noël que le monde connaît — au Brésil, en tongs.",
        "Domínio público / Wikimedia Commons")
print("P7 image ends ~", iy7 + 220 + 110)

bx = COLX[3]
errs = [
    ("«O Natal é na quinta, 24.»", "→ «É na sexta, 25.» A quinta, 24, é a véspera — o dia da ceia."),
    ("«O sorteio da Mega é à meia-noite do dia 31.»", "→ «É às 11h do dia 1º de janeiro.» As apostas é que vão até as 22h do dia 31."),
    ("«O verão começa no Natal.»", "→ «Começa na segunda, 21.» O Natal, sexta, 25, já é verão."),
    ("«Em Portugal, é Papai Noel.»", "→ «É Pai Natal.» No Brasil é Papai Noel; em Portugal, Pai Natal."),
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
wt = "« o chinelo » : la chaussure légère de plage. « O chinelo » est le mot de la semaine."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("o chinelo = la chaussure de plage ; a bota = la chaussure d'hiver.", "sans", False, 20, CW - 44)) * 29 + 62
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "A PALAVRA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "o chinelo = la chaussure de plage ; a bota = la chaussure d'hiver.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 22
lt = "«Passei o Natal de chinelo, com panetone e um mergulho no mar. Feliz Natal!» — EXEMPLO DA REDAÇÃO"
lab = "Exemple de la rédaction, ce n'est pas une vraie lettre. Envoyez votre lettre à la rédaction — à la semaine prochaine !"
disc_pt = "Note de la rédaction : les vraies lettres et les meilleurs textes du VOL.8 ne sont pas arrivés avant le bouclage — l'exemple reste, et la promesse passe au VOL.10."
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
    ("«Natal de chinelo: o verão chega na segunda, o Natal cai na sexta»", "A manchete da primeira página.", "Página 1"),
    ("«O verão chega na segunda, 21, e o Natal cai na sexta, 25»", "O começo do verão e o Natal.", "Página 1"),
    ("«Nove em cada dez buscas são para dentro do país»", "As viagens do feriado.", "Página 2"),
    ("«Três cidades, uma língua, três Natais»", "Gramado, Lisboa e Copacabana.", "Página 3"),
    ("«No Brasil, férias; em Portugal, a bola continua»", "O futebol dos dois países.", "Página 4"),
    ("«férias boas não são férias cheias»", "O conselho das férias.", "Página 5"),
    ("«a matemática não tem Papai Noel»", "A probabilidade da Mega.", "Página 6"),
    ("«no Brasil, é Papai Noel; em Portugal, é Pai Natal»", "Duas casas, uma língua.", "Página 7"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 96
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "A PRÓXIMA SEMANA　(VOL.10)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Terça, 29 de dezembro: o dérbi Benfica × Sporting, em Lisboa. Quinta, 31: a São Silvestre de manhã, o Réveillon à noite e as apostas da Mega até as 22h. Sexta, 1º de janeiro, às 11h: o sorteio da Mega da Virada. E na segunda, 4: as aulas voltam em Portugal e abre a janela de transferências. Até segunda!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
