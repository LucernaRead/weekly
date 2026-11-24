# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LÍNGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LÍNGUA　Langue", "A Lucerna", "La langue en vedette　Três níveis, três ferramentas　Trois niveaux, trois outils")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　A CYBER MONDAY", 24)
a.para("Para falar da Cyber Monday e do 13º, usamos «em» com a data: «em 30 de novembro». E, para o dia, «na segunda, 30». E o verbo da semana é «cair»: o 13º cai na conta na segunda, 30.", 21.5)
a.para("E «o 13º salário» é a palavra da semana: é o salário extra de dezembro, pago em duas parcelas. «A parcela» é uma parte do pagamento: a primeira parcela é metade do salário.", 21.5)
a.bridge("Comment parler du Cyber Monday et du treizième mois avec em + une date (em 30 de novembro) et na segunda, 30 ; la conjugaison de cair ; et ce que signifient o 13º salário et a parcela.")
a.ex("A2", "Complétez la phrase", "em", "em + la date: em 30 de novembro",
     "A Cyber Monday é ___ 30 de novembro.", instr="Complétez", size=20.5, gap=10)
a.ex("A2", "Complétez la phrase", "na", "cair na conta : arriver sur le compte",
     "O 13º cai ___ conta na segunda, 30.", instr="Complétez", size=20.5, gap=10)
a.ex("A2", "Complétez la phrase", "é", "ser, présent, forme ele : é",
     "Que dia ___ (ser) a Cyber Monday?", instr="Complétez", size=20.5, gap=10)
a.ex("A2", "Choix multiple", "B", "comparar : forme nós comparamos",
     "«Nós ___ os preços antes de comprar.» A. compara · B. comparamos · C. comparo", size=20.5, gap=10)
a.end_report()
a_end = a.y

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　O PRETÉRITO PERFEITO", 24)
b.para("Para contar a final em Barranquilla, usamos o pretérito perfeito: o Boca venceu, Ascacíbar abriu, Merentiel fechou. Vencer é regular no perfeito: eu venci, ele venceu.", 21.5)
b.para("E o modelo é simples: vencer → venceu; abrir → abriu; fechar → fechou. Atenção às formas do plural: venceram, abriram, fecharam.", 21.5)
b.bridge("Comment raconter la finale de Barranquilla au passé (pretérito perfeito) ; le passé et le pluriel de vencer, abrir et fechar.")
b.ex("B1", "Complétez la phrase", "venceu", "vencer passé : venceu",
     "O Boca ___ (vencer) por 2 a 0.", instr="Complétez", size=20.5, gap=10)
b.ex("B1", "Complétez la phrase", "abriu", "abrir passé : abriu",
     "Ascacíbar ___ (abrir) o placar aos 16 minutos.", instr="Complétez", size=20.5, gap=10)
b.ex("B1", "Complétez la phrase", "fechou", "fechar passé : fechou",
     "Merentiel ___ (fechar) o jogo no segundo tempo.", instr="Complétez", size=20.5, gap=10)
b.ex("B1", "Choix multiple", "B", "venceram est le passé, pluriel, de vencer",
     "«Os jogadores ___ por 2 a 0.» A. vencem · B. venceram · C. vencerão", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　O FUTURO DO SUBJUNTIVO", 24)
c.para("Depois de «quando», «se» e «quem», o futuro pede o subjuntivo: «Quando chegar a final, o país para.» «Se o Palmeiras vencer, é o quarto título.»", 21.5)
c.para("É o tempo da página 4: regras e condições. Chegar → chegar; vencer → vencer; ser → for; ter → tiver. Não confunda com o presente: é a gramática das hipóteses sobre as finais.", 21.5)
c.bridge("Après quando, se et quem, le futur du subjonctif : chegar, vencer, for, tiver (des hypothèses sur la finale).")
c.ex("B2", "Complétez la phrase", "chegar", "quando + futur du subjonctif : chegar",
     "Quando ___ (chegar) a final, o país para.", instr="Complétez", size=20.5, gap=10)
c.ex("B2", "Complétez la phrase", "vencer", "se + futur du subjonctif : vencer",
     "Se o Palmeiras ___ (vencer), é o quarto título.", instr="Complétez", size=20.5, gap=10)
c.ex("B2", "Complétez la phrase", "tiver", "quem + futur du subjonctif : tiver",
     "Quem ___ (ter) ingresso vai ao estádio.", instr="Complétez", size=20.5, gap=10)
c.ex("B2", "Choix multiple", "B", "quando + l'avenir → futur du subjonctif levantar",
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
    ("«O Flamengo é o campeão de 2025.»", "→ «É o campeão de 2026.» O décimo título veio no sábado, 21.", "Flamengo est le champion de 2026 — son 10ᵉ titre."),
    ("«Singapura venceu o Brasil.»", "→ «O Brasil venceu por 7 a 0.» Foi na terça, 17.", "Le Brésil a gagné ; Singapour a perdu 0–7."),
    ("«A final da Copa é no dia 6 de novembro.»", "→ «É no dia 6 de dezembro.» A final é no domingo, 6 de dezembro.", "La finale, c'est le dimanche 6 décembre, pas le 6 novembre."),
    ("«A Fuvest é no sábado, 5.»", "→ «É no domingo, 6.» A Fuvest é no domingo, 6, e na segunda, 7.", "La Fuvest, c'est le dimanche 6 et le lundi 7 décembre."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 198
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERROS COMUNS　Erreurs", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 22
wt = "« o título »: o prêmio de quem vence o campeonato. «O campeão» é quem ganha o título."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("o título = titre ; o campeão = champion.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "A PALAVRA　Le mot de la semaine", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "o título = titre ; o campeão = champion.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 22
lt = "«Vou comparar os preços na Cyber Monday. Boas compras!» — EXEMPLO DA REDAÇÃO"
# W49 disclosure: VOL.5 promised real letters + best P8 texts for VOL.6; none had
# arrived by press time, so the labeled editor's example stands and the promise
# carries to VOL.7. No letters/texts fabricated; labeling kept verbatim in form.
disc_pt = "Nota da redação: as cartas reais e os melhores textos do VOL.5 não chegaram até o fechamento — fica o exemplo, e a promessa passa para o VOL.7."
disc_fr = "Note de la rédaction : ni lettres ni meilleurs textes du VOL.5 avant le bouclage — l'exemple reste, la promesse passe au VOL.7."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Exemple de la rédaction — pas une vraie lettre. Envoyez vos lettres à la rédaction !", "sans", False, 20, CW - 44)) * 29 + 10 + len(wrap(disc_pt, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(disc_fr, "sans", False, 19.5, CW - 44)) * 29 + 22
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DOS LEITORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, "Exemple de la rédaction — pas une vraie lettre. Envoyez vos lettres à la rédaction !", 20, "sans", False, GREY, CW - 44, 1.42)
yy3 = p.para(bx + 22, yy3 + 10, disc_pt, 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(bx + 22, yy3 + 10, disc_fr, 19.5, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frases da semana (verbatim from this issue) ----
fy = max(1712, ly + lh + 16)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DA SEMANA　Les phrases de la semaine (extraites mot pour mot de ce numéro)", 27, "sans", True, OLIVE)
quotes = [
    ("«Flamengo é campeão brasileiro: o décimo título»", "Flamengo est le champion brésilien : son dixième titre.", "Página 1"),
    ("«o Brasil venceu Singapura por 7 a 0»", "Le Brésil a battu Singapour 7–0.", "Página 1"),
    ("«Na segunda, 30, o 13º cai na conta»", "Le lundi 30, le treizième mois arrive.", "Página 2"),
    ("«no domingo, 6, acende-se a segunda vela»", "Le dimanche 6, on allume la deuxième bougie.", "Página 3"),
    ("«O Boca venceu por 2 a 0 e é o campeão»", "Boca a gagné 2–0 et est champion.", "Página 4"),
    ("«no domingo, 6, duas finais no mesmo dia»", "Le dimanche 6, deux finales le même jour.", "Página 5"),
    ("«o salário por hora não é igual para todos»", "Le salaire horaire n'est pas le même pour tout le monde.", "Página 6"),
    ("«a final da Copa é no domingo, 6 de dezembro»", "La finale de la Coupe, c'est le dimanche 6 décembre.", "Página 1"),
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
p.text(MX + 28, py + 44, "A PRÓXIMA SEMANA　La semaine prochaine (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Domingo, 6 de dezembro: a final da Copa do Brasil, no Mané Garrincha — o resultado sai no VOL.7. E o Natal que chega, com a terceira vela no dia 13. Até segunda!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
