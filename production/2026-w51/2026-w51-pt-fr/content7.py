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

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　O NATAL E AS DATAS", 24)
a.para("Para falar do Natal, usamos «em» com a data: «em 18 de dezembro». E, para o dia, «na sexta, 18». E o verbo da semana é «chegar»: o 13º chega na sexta, 18.", 21.5)
a.para("E o Natal tem duas casas: no Brasil, é Papai Noel; em Portugal, é Pai Natal. No Brasil, a ceia de Natal; em Portugal, a Consoada, a ceia da véspera. No Brasil, panetone; em Portugal, bacalhau. «Feliz Natal» no Brasil, «Bom Natal» em Portugal — a mesma festa, duas palavras.", 21.5)
a.bridge("Pour parler de Noël, utilisez « em » avec la date (« em 18 de dezembro ») et « na sexta, 18 » pour le jour ; et souvenez-vous : Papai Noel au Brésil, Pai Natal au Portugal.")
a.ex("A2", "Complétez la phrase", "em", "« em » avec la date : em 18 de dezembro",
     "A segunda parcela é ___ 18 de dezembro.", instr="Complétez", size=20.5, gap=10)
a.ex("A2", "Complétez la phrase", "na", "« chegar na conta » : l'argent arrive sur le compte",
     "O 13º chega ___ conta na sexta, 18.", instr="Complétez", size=20.5, gap=10)
a.ex("A2", "Complétez la phrase", "é", "« ser », présent (il) : é",
     "Que dia ___ (ser) o Natal?", instr="Complétez", size=20.5, gap=10)
a.ex("A2", "Choix multiple", "B", "« Pai Natal » au Portugal ; au Brésil « Papai Noel »",
     "Em Portugal, o bom velhinho é o... A. Papai Noel · B. Pai Natal · C. Papai do Céu", size=20.5, gap=10)
a.end_report()
a_end = a.y

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　O PRETÉRITO PERFEITO", 24)
b.para("Para contar a final no Mané Garrincha, usamos o pretérito perfeito: o Palmeiras venceu, Flaco López marcou, Wallace descontou. Vencer é regular no perfeito: eu venci, ele venceu.", 21.5)
b.para("E o modelo é simples: vencer → venceu; marcar → marcou; descontar → descontou. Atenção às formas do plural: venceram, marcaram, descontaram.", 21.5)
b.bridge("Pour raconter la finale au Mané Garrincha, utilisez le pretérito perfeito : vencer, marcar et descontar au passé, au singulier et au pluriel.")
b.ex("B1", "Complétez la phrase", "venceu", "« vencer », passé : venceu",
     "O Palmeiras ___ (vencer) por 2 a 1.", instr="Complétez", size=20.5, gap=10)
b.ex("B1", "Complétez la phrase", "marcaram", "« marcar », passé (ils) : marcaram",
     "Flaco López e Jhon Arias ___ (marcar) no primeiro tempo.", instr="Complétez", size=20.5, gap=10)
b.ex("B1", "Complétez la phrase", "descontou", "« descontar », passé (il) : descontou",
     "Wallace ___ (descontar) no segundo tempo.", instr="Complétez", size=20.5, gap=10)
b.ex("B1", "Choix multiple", "B", "« venceram » = passé de « vencer », pluriel",
     "«Os jogadores ___ por 2 a 1.» A. vencem · B. venceram · C. vencerão", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　O FUTURO DO SUBJUNTIVO", 24)
c.para("Depois de «quando», «se» e «quem», o futuro pede o subjuntivo: «Quando chegar a final, o país para.» «Se o Palmeiras ganhar a Copa, é o quinto título.»", 21.5)
c.para("E a crase marca a hora: «às 21h30», «às 16h», «à meia-noite». Chegar → chegar; ganhar → ganhar; ser → for; ter → tiver. Não confunda com o presente: é a gramática das hipóteses sobre o cinema e o Natal.", 21.5)
c.bridge("Après « quando », « se » et « quem », utilisez le futur du subjonctif : chegar, ganhar, for, tiver. Et la crase marque l'heure : « às 16h ».")
c.ex("B2", "Complétez la phrase", "chegar", "« quando » + futur du subjonctif : chegar",
     "Quando ___ (chegar) o Natal, a família se reúne.", instr="Complétez", size=20.5, gap=10)
c.ex("B2", "Complétez la phrase", "ganhar", "« se » + futur du subjonctif : ganhar",
     "Se o Flamengo ___ (ganhar) a Supercopa, é o primeiro título de 2027.", instr="Complétez", size=20.5, gap=10)
c.ex("B2", "Complétez la phrase", "tiver", "« quem » + futur du subjonctif : tiver",
     "Quem ___ (ter) ingresso vai ao cinema.", instr="Complétez", size=20.5, gap=10)
c.ex("B2", "Choix multiple", "B", "« quando » + futur demande « estrear »",
     "«Quando ___ «Duna», o cinema lota.» A. estreia · B. estrear · C. estreie", size=20.5, gap=10)
c.end_report()

# ---- image under the A2 column: Merry Old Santa Claus, 1881 ----
iy7 = a_end + 30
image(p, "natal.jpg", COLX[0] + 81, iy7, 260, 300)
caption(p, COLX[0], iy7 + 300, CW,
        "« Merry Old Santa Claus », de Thomas Nast, 1881 : le Père Noël que le monde connaît est né dans ce dessin.",
        "Domínio público / Wikimedia Commons")
print("P7 image ends ~", iy7 + 300 + 110)

# ---- col 3: erros comuns + a palavra + cartas ----
bx = COLX[3]
errs = [
    ("«O Palmeiras é o campeão de 2025.»", "→ «É o campeão de 2026.» O título veio em 21 de novembro de 2026."),
    ("«A final da Copa foi Grêmio 2 × 1 Palmeiras.»", "→ «Foi Palmeiras 2 × 1 Grêmio.» O Palmeiras venceu por 2 a 1."),
    ("«A segunda parcela é no dia 20.»", "→ «É até a sexta, 18.» O dia 20 cai num domingo."),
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
wt = "« a estreia » : la première projection d'un film. « A estreia » est le mot de la semaine."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("a estreia = la première projection ; a pré-estreia = la séance avant.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "A PALAVRA", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "a estreia = la première projection ; a pré-estreia = la séance avant.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 22
lt = "«Vou guardar a segunda parcela do 13º para a ceia de Natal. Boas festas!» — EXEMPLO DA REDAÇÃO"
lab = "Exemple de la rédaction, ce n'est pas une vraie lettre. Envoyez votre lettre à la rédaction — à la semaine prochaine !"
disc_pt = "Note de la rédaction : les vraies lettres et les meilleurs textes du VOL.7 ne sont pas arrivés avant la clôture — l'exemple reste, et la promesse passe au VOL.9."
lh = 115 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 21.5 * 1.42 + 20 + len(wrap(lab, "sans", False, 20, CW - 44)) * 20 * 1.42 + 10 + len(wrap(disc_pt, "serif", False, 21.5, CW - 44)) * 21.5 * 1.42
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DOS LEITORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, lab, 20, "sans", False, GREY, CW - 44, 1.42)
p.para(bx + 22, yy3 + 10, disc_pt, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frases da semana (verbatim from this issue) ----
fy = max(1712, ly + lh + 36)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DA SEMANA　(Frases retiradas dos textos desta edição)", 27, "sans", True, OLIVE)
quotes = [
    ("«Dois gigantes do cinema em dois dias»", "A manchete da primeira página.", "Página 1"),
    ("«O prêmio estimado passa de R$ 1 bilhão»", "A Mega da Virada.", "Página 1"),
    ("«a segunda parcela do 13º chega até a sexta, 18»", "O dinheiro de dezembro.", "Página 2"),
    ("«Sandy & Junior voltam — e o Natal acende»", "O reencontro nos palcos.", "Página 3"),
    ("«Pedro, do Flamengo, foi o artilheiro»", "O artilheiro da temporada.", "Página 4"),
    ("«a redação foi sobre a mortalidade»", "A Fuvest e a espera.", "Página 5"),
    ("«a covid volta a subir»", "O alerta da Fiocruz.", "Página 6"),
    ("«no Brasil, é Papai Noel; em Portugal, é Pai Natal»", "Duas casas, uma língua.", "Página 7"),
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
p.text(MX + 28, py + 44, "A PRÓXIMA SEMANA　(VOL.9)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Segunda, 21 de dezembro: o verão começa às 17h50. Sexta, 25: o Natal. Sábado, 26: o Encontro de Natal no Palco Rio, em Copacabana. Quinta, 31: o Réveillon. E na sexta, 1º de janeiro, às 11h: o sorteio da Mega da Virada. Até segunda!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
