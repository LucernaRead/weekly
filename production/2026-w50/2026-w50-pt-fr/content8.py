# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS", "A Lucerna", "La grande épreuve de la semaine + toutes les réponses")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE AS FRASES", 22, OLIVE, 5)
f.ex("B1", "Complétez la phrase", "A", "Le lundi 7, c'est le deuxième jour de la Fuvest.",
     "Na segunda, 7, é o segundo dia ___ . (A. da Fuvest · B. do Enem)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "Le 13e mois est payé en deux tranches : novembre et décembre.",
     "O 13º salário é pago em ___ parcelas. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "B", "Flamengo est champion avec 81 points.",
     "O Flamengo é o campeão brasileiro de 2026 com ___ pontos. (A. 74 · B. 81)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "Palmeiras est quadruple champion : 4 titres de la Libertadores.",
     "O Palmeiras é o tetracampeão da Libertadores: ___ títulos. (A. 4 · B. 5)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "B", "Le plus grand sapin de São Paulo mesure 57 mètres.",
     "A árvore do Ibirapuera tem ___ metros. (A. 55 · B. 57)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "La troisième bougie, la rose, s'allume le dimanche 13.",
     "A terceira vela do Advento acende-se no dia ___ de dezembro. (A. 13 · B. 20)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "La deuxième phase de la Fuvest commence le dimanche 6.",
     "A segunda fase da Fuvest é no domingo, ___ . (A. 6 · B. 20)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "B", "La finale de la Coupe a lieu le dimanche 6 décembre.",
     "A final da Copa do Brasil é no dia ___ de dezembro. (A. 16 · B. 6)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Choix multiple", "A", "La deuxième tranche est due au plus tard le vendredi 18.",
     "A segunda parcela do 13º vem até... A. a sexta, 18 · B. o dia 20 · C. o dia 30", size=14.5, gap=0)
f.ex("B1", "Choix multiple", "B", "La première tranche est la moitié du salaire, sans retenue.",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço do salário", size=14.5, gap=0)
f.ex("B1", "Choix multiple", "B", "Le projet de loi prévoit R$ 1 741 ; le chiffre officiel viendra par décret.",
     "O salário mínimo previsto para 2027 é de... A. R$ 1.621 · B. R$ 1.741 · C. R$ 1.861", size=14.5, gap=0)
f.ex("B1", "Choix multiple", "A", "La finale était Palmeiras × Estudiantes, à Montevideo.",
     "A final da Libertadores foi entre... A. Palmeiras e Estudiantes · B. Flamengo e Boca · C. Grêmio e Palmeiras", size=14.5, gap=0)
f.ex("B1", "Choix multiple", "B", "Spotify n'a pas encore annoncé la date du Wrapped 2026.",
     "O Spotify Wrapped 2026... A. já tem data oficial · B. ainda não tem data oficial · C. saiu em novembro", size=14.5, gap=0)
f.ex("A2", "Choix multiple", "A", "La couronne de l'Avent a quatre bougies : trois violettes et une rose.",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "Choix multiple", "B", "1 741 est le salaire minimum prévu pour 2027, selon le projet de loi.",
     "O número 1.741, na página 6, mede... A. o mínimo de 2026 · B. o mínimo previsto para 2027 · C. o 13º salário", size=14.5, gap=0)
f.ex("B1", "Choix multiple", "C", "Honthorst est le peintre de « A Adoração do Menino » (1619–1620).",
     "Gerard van Honthorst, na pintura da página 3, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Beatriz mora em Belo Horizonte. No sábado, 5, ela vê a árvore do Ibirapuera acender na televisão. No domingo, 6, ela assiste à final da Copa com a família. Na segunda, 7, ela confere o resultado da Unesp na internet. Na terça, 8, é feriado na cidade dela: ela descansa e estuda para a segunda fase da Unesp. No domingo, 13, ela faz a segunda fase da Unesp — e acende a terceira vela do Advento com a família.", 15.5, lh=1.3, split=False)
f.ex("A2", "Choix multiple", "B", "Beatriz habite à Belo Horizonte.",
     "Onde mora Beatriz? A. em São Paulo · B. em Belo Horizonte · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "Choix multiple", "B", "Le lundi 7, elle vérifie le résultat de l'Unesp.",
     "Na segunda, 7, Beatriz... A. trabalha · B. confere o resultado da Unesp · C. faz a Fuvest", size=14.5, gap=0)
f.ex("A2", "Choix multiple", "A", "Le 8 est férié à Belo Horizonte, l'une des 13 capitales.",
     "Na terça, 8, é feriado... A. em Belo Horizonte · B. em São Paulo · C. em todo o Brasil", size=14.5, gap=0)
f.ex("A2", "Choix multiple", "A", "Le dimanche 13, elle passe la deuxième phase de l'Unesp.",
     "No domingo, 13, Beatriz... A. faz a segunda fase da Unesp · B. faz o Enem · C. viaja", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Construction de phrases", "O 13º cai na sexta.", "sujet + verbe + temps",
     "o 13º / cai / na sexta → ___", instr="Construction de phrases", size=14.5, gap=0)
f.ex("B1", "Construction de phrases", "O Palmeiras venceu por 1 a 0.", "sujet + verbe + résultat",
     "o palmeiras / venceu / por 1 a 0 → ___", instr="Construction de phrases", size=14.5, gap=0)
f.ex("B1", "Construction de phrases", "A árvore tem 57 metros.", "sujet + verbe + mesure",
     "a árvore / tem / 57 metros → ___", instr="Construction de phrases", size=14.5, gap=0)
f.ex("B1", "Construction de phrases", "A final é no domingo, 6.", "sujet + verbe + temps",
     "a final / é / no domingo, 6 → ___", instr="Construction de phrases", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Réécrivez", "O Flamengo foi o campeão brasileiro de 2026.", "Au passé, « é » devient « foi ».",
     "O Flamengo é o campeão brasileiro de 2026. → No passado: ___", instr="Réécrivez", size=14.5, gap=0)
f.ex("B1", "Réécrivez", "A árvore vai acender no sábado.", "Au futur, utilisez « vai + infinitif ».",
     "A árvore acendeu no sábado. → No futuro: ___", instr="Réécrivez", size=14.5, gap=0)
f.ex("B1", "Réécrivez", "Os jogadores do Palmeiras venceram o Estudiantes.", "Au pluriel, « venceu » devient « venceram ».",
     "O Palmeiras venceu o Estudiantes. → Os jogadores do Palmeiras ___", instr="Réécrivez", size=14.5, gap=0)
f.ex("B2", "Réécrivez", "Em 2027, o mínimo será R$ 1.741.", "Pour 2027, le projet de loi prévoit R$ 1 741.",
     "O mínimo é R$ 1.621. → Em 2027: ___", instr="Réécrivez", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Vocabulaire",
            ["a taça", "o 13º salário", "a vela", "o rebaixamento"],
            ["o salário extra de dezembro",
             "o troféu do campeão",
             "a luz que se acende no Advento",
             "a queda para a Série B"],
            ["b", "a", "c", "d"],
            ["taça = le trophée du champion (b)", "13º = le salaire supplémentaire de décembre (a)", "vela = la bougie (c)", "rebaixamento = la descente en Série B (d)"],
            instr="Reliez chaque mot à sa définition")
f.head("G　NA BILHETERIA", 22, OLIVE, 5)
f.ex("B1", "Complétez la phrase", "A", "Le stade de la finale est le Mané Garrincha.",
     "— O jogo é no ___ Garrincha. (A. Mané · B. Maracanã)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "La finale a lieu le 6 décembre.",
     "— A final é no dia ___ de dezembro. (A. 6 · B. 15)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "Grêmio vise un sixième titre de la Coupe.",
     "— O Grêmio busca o ___ título. (A. sexto · B. primeiro)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "Les billets coûtent de R$ 189 à R$ 798.",
     "— Os ingressos custam de R$ 189 a R$ ___ . (A. 798 · B. 100)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "« Obrigado » = merci.",
     "— Boa final! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querido amigo, o fim de ano chegou no Brasil. "
          "No domingo, 6, assisti à final da Copa com a família: Grêmio × Palmeiras, no Mané Garrincha. "
          "Foi uma festa. "
          "Na segunda, 7, conferi o resultado da Unesp na internet. "
          "No sábado, 5, vi a árvore do Ibirapuera acender na televisão: 57 metros de luz. "
          "No domingo, 13, acendo a terceira vela do Advento com a família. "
          "O Natal está chegando — e eu te desejo um Feliz Natal, com luz, música e boas notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])  # strict word count: the standalone em dash is not a word
f.bridge(f"Question ouverte (pas de réponse unique) ; le texte modèle compte {NWORDS} mots, voir ci-dessous.")
f.ex("B1", "Écriture", "Texte modèle ci-dessous", f"Texte modèle ci-dessous ({NWORDS} mots)",
     "«O fim de ano no Brasil» Escreva 80–100 palavras: um cartão de Natal para um amigo, contando o que aconteceu nesta semana (a final, a árvore do Ibirapuera, o vestibular).", instr="Écriture", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: Rua 25 de Março (col 3, below the exercises flow) ----
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1150 - iy8)
assert img_h >= 150, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "rua25.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "A Rua 25 de Março, em São Paulo, em pintura de Antonio Ferrigno (1894).",
        "Pintura: Antonio Ferrigno / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

# ================= RESPOSTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　Corrigé — classé par page ; trouvez votre numéro", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Une courte note par réponse　✓ marque le texte modèle", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Página {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Écriture":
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
