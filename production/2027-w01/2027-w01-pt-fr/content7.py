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
a.bridge("Pour la reprise, utilisez «em» avec la date («em 4 de janeiro») et «na segunda, 4» pour le jour ; et retenez les verbes : voltar, abrir, ser.")
a.ex("A2", "Compléter des phrases", "em", "«em» avec la date : em 4 de janeiro",
     "As aulas voltam ___ 4 de janeiro.", instr="Complétez", size=20.5, gap=10)
a.ex("A2", "Compléter des phrases", "na", "«na segunda, 4» : le jour de la semaine avec «na»",
     "O mercado abre ___ segunda, 4.", instr="Complétez", size=20.5, gap=10)
a.ex("A2", "Compléter des phrases", "recomeço", "recomeço = recommencer après la pause",
     "Começar outra vez, depois da pausa, é o ___.", instr="Complétez", size=20.5, gap=10)
a.ex("A2", "Choix multiple", "B", "«A posse» : le début officiel d'un mandat",
     "O início oficial de um cargo é a... A. pausa · B. posse · C. fava", size=20.5, gap=10)
a.end_report()
a_end = a.y

b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　O PRETÉRITO PERFEITO", 24)
b.para("Para contar o que já aconteceu, usamos o pretérito perfeito: «o Famalicão eliminou o Braga», «a edição fechou em 28 de dezembro», «o TSE diplomou o presidente em 10 de dezembro». É o passado com data marcada.", 21.5)
b.para("E o modelo é simples: -ar vira -ou (eliminou, fechou, diplomou); -er vira -eu (venceu); -ir vira -iu (abriu). Atenção aos irregulares da semana: ser → foi, trazer → trouxe, ter → teve.", 21.5)
b.bridge("Pour le passé daté, utilisez le pretérito perfeito : eliminou, fechou, diplomou, foi, trouxe. La date vient toujours avec.")
b.ex("B1", "Compléter des phrases", "eliminou", "eliminar au passé (ele) : eliminou",
     "O Famalicão ___ (eliminar) o Braga nos penáltis.", instr="Complétez", size=20.5, gap=10)
b.ex("B1", "Compléter des phrases", "fechou", "fechar au passé (ela) : fechou",
     "Esta edição ___ (fechar) em 28 de dezembro.", instr="Complétez", size=20.5, gap=10)
b.ex("B1", "Compléter des phrases", "diplomou", "diplomar au passé (ele) : diplomou",
     "O TSE ___ (diplomar) o presidente em 10 de dezembro.", instr="Complétez", size=20.5, gap=10)
b.ex("B1", "Choix multiple", "B", "«foi» est le pretérito perfeito de «ser»",
     "«A festa ___ na quarta, 6.» A. é ontem · B. foi · C. vai ser ontem", instr="Complétez", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　O FUTURO DO SUBJUNTIVO", 24)
c.para("Depois de «quando», «se» e «quem», o futuro pede o subjuntivo: «Quando abrir a janela, os clubes contratam.» «Se o Famalicão vencer, chega à final.»", 21.5)
c.para("E a crase marca a hora: os jogos são «às 20h15»; a posse é «na terça, 5»; o prazo nacional vai «até 1º de fevereiro». Abrir → abrir; vencer → vencer; ser → for; ter → tiver. É a gramática das hipóteses da semana.", 21.5)
c.bridge("Après «quando», «se» et «quem», utilisez le futur du subjonctif : abrir, vencer, for, tiver. Et la crase marque l'heure : «às 20h15».")
c.ex("B2", "Compléter des phrases", "abrir", "«quando» + futur du subjonctif : abrir",
     "Quando ___ (abrir) a janela, os clubes contratam.", instr="Complétez", size=20.5, gap=10)
c.ex("B2", "Compléter des phrases", "vencer", "«se» + futur du subjonctif : vencer",
     "Se o Famalicão ___ (vencer), chega à final.", instr="Complétez", size=20.5, gap=10)
c.ex("B2", "Compléter des phrases", "tiver", "«quem» + futur du subjonctif : tiver",
     "Quem ___ (ter) bilhete entra no estádio de Leiria.", instr="Complétez", size=20.5, gap=10)
c.ex("B2", "Choix multiple", "B", "«quando» + futur demande le subjonctif «abrir»",
     "«Quando ___ a janela, os clubes contratam.» A. abre · B. abrir · C. abra", instr="Complétez", size=20.5, gap=10)
c.end_report()

iy7 = a_end + 30
image(p, "copacabana-noite.jpg", COLX[0] + 81, iy7, 260, 220)
caption(p, COLX[0], iy7 + 220, CW,
        "Copacabana la nuit, à Rio : pendant que le Portugal reprend l'école, le Brésil vit ses vacances d'été.",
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
wt = "« o recomeço » : recommencer après la pause. «O recomeço» est le mot de la semaine."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("o recomeço = recommencer ; a pausa = le temps de repos.", "sans", False, 20, CW - 44)) * 29 + 62
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "A PALAVRA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "o recomeço = recommencer ; a pausa = le temps de repos.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 22
lt = "«Voltei às aulas na segunda, com a mochila cheia e um desejo novo. Bom recomeço!» — EXEMPLO DA REDAÇÃO"
lab = "Exemple de la rédaction, pas une vraie lettre. Envoyez votre lettre à la rédaction — avant la semaine prochaine !"
disc_pt = "Note de la rédaction : les vraies lettres et les meilleurs textes du VOL.10 n'étaient pas arrivés au bouclage — l'exemple reste, et la promesse passe au VOL.12."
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
