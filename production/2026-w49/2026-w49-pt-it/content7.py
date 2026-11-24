# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LÍNGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LÍNGUA　Lingua", "A Lucerna", "La lingua al centro　Três níveis, três ferramentas　Tre livelli, tre strumenti")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　A CYBER MONDAY", 24)
a.para("Para falar da Cyber Monday e do 13º, usamos «em» com a data: «em 30 de novembro». E, para o dia, «na segunda, 30». E o verbo da semana é «cair»: o 13º cai na conta na segunda, 30.", 21.5)
a.para("E «o 13º salário» é a palavra da semana: é o salário extra de dezembro, pago em duas parcelas. «A parcela» é uma parte do pagamento: a primeira parcela é metade do salário.", 21.5)
a.bridge("Come si parla del Cyber Monday e della tredicesima con em + data (em 30 de novembro) e na segunda, 30; la coniugazione di cair; e che cosa significano o 13º salário e a parcela.")
a.ex("A2", "Completa la frase", "em", "em + la data: em 30 de novembro",
     "A Cyber Monday é ___ 30 de novembro.", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Completa la frase", "na", "cair na conta: arrivare sul conto",
     "O 13º cai ___ conta na segunda, 30.", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Completa la frase", "é", "ser, presente, forma di ele: é",
     "Que dia ___ (ser) a Cyber Monday?", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Scelta multipla", "B", "comparar: forma di nós comparamos",
     "«Nós ___ os preços antes de comprar.» A. compara · B. comparamos · C. comparo", size=20.5, gap=10)
a.end_report()
a_end = a.y

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　O PRETÉRITO PERFEITO", 24)
b.para("Para contar a final em Barranquilla, usamos o pretérito perfeito: o Boca venceu, Ascacíbar abriu, Merentiel fechou. Vencer é regular no perfeito: eu venci, ele venceu.", 21.5)
b.para("E o modelo é simples: vencer → venceu; abrir → abriu; fechar → fechou. Atenção às formas do plural: venceram, abriram, fecharam.", 21.5)
b.bridge("Come si racconta la finale di Barranquilla al passato (pretérito perfeito); il passato e il plurale di vencer, abrir e fechar.")
b.ex("B1", "Completa la frase", "venceu", "vencer passato: venceu",
     "O Boca ___ (vencer) por 2 a 0.", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Completa la frase", "abriu", "abrir passato: abriu",
     "Ascacíbar ___ (abrir) o placar aos 16 minutos.", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Completa la frase", "fechou", "fechar passato: fechou",
     "Merentiel ___ (fechar) o jogo no segundo tempo.", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Scelta multipla", "B", "venceram è il passato plurale di vencer",
     "«Os jogadores ___ por 2 a 0.» A. vencem · B. venceram · C. vencerão", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　O FUTURO DO SUBJUNTIVO", 24)
c.para("Depois de «quando», «se» e «quem», o futuro pede o subjuntivo: «Quando chegar a final, o país para.» «Se o Palmeiras vencer, é o quarto título.»", 21.5)
c.para("É o tempo da página 4: regras e condições. Chegar → chegar; vencer → vencer; ser → for; ter → tiver. Não confunda com o presente: é a gramática das hipóteses sobre as finais.", 21.5)
c.bridge("Dopo quando, se e quem viene il futuro del congiuntivo: chegar, vencer, for, tiver (ipotesi sulla finale).")
c.ex("B2", "Completa la frase", "chegar", "quando + futuro del congiuntivo: chegar",
     "Quando ___ (chegar) a final, o país para.", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Completa la frase", "vencer", "se + futuro del congiuntivo: vencer",
     "Se o Palmeiras ___ (vencer), é o quarto título.", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Completa la frase", "tiver", "quem + futuro del congiuntivo: tiver",
     "Quem ___ (ter) ingresso vai ao estádio.", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Scelta multipla", "B", "quando + il futuro → futuro del congiuntivo levantar",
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
    ("«O Flamengo é o campeão de 2025.»", "→ «É o campeão de 2026.» O décimo título veio no sábado, 21.", "Il Flamengo è il campione del 2026 — il suo 10º titolo."),
    ("«Singapura venceu o Brasil.»", "→ «O Brasil venceu por 7 a 0.» Foi na terça, 17.", "Il Brasile ha vinto; Singapore ha perso 0–7."),
    ("«A final da Copa é no dia 6 de novembro.»", "→ «É no dia 6 de dezembro.» A final é no domingo, 6 de dezembro.", "La finale è domenica 6 dicembre, non il 6 novembre."),
    ("«A Fuvest é no sábado, 5.»", "→ «É no domingo, 6.» A Fuvest é no domingo, 6, e na segunda, 7.", "La Fuvest è domenica 6 e lunedì 7 dicembre."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 198
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERROS COMUNS　Errori frequenti", 21, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 22
wt = "« o título »: o prêmio de quem vence o campeonato. «O campeão» é quem ganha o título."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("o título = titolo; o campeão = campione.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "A PALAVRA　La parola", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "o título = titolo; o campeão = campione.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 22
lt = "«Vou comparar os preços na Cyber Monday. Boas compras!» — EXEMPLO DA REDAÇÃO"
# W49 disclosure: VOL.5 promised real letters + best P8 texts for VOL.6; none had
# arrived by press time, so the labeled editor's example stands and the promise
# carries to VOL.7. No letters/texts fabricated; labeling kept verbatim in form.
disc_pt = "Nota da redação: as cartas reais e os melhores textos do VOL.5 não chegaram até o fechamento — fica o exemplo, e a promessa passa para o VOL.7."
disc_it = "Nota della redazione: né lettere vere né migliori testi del VOL.5 — resta l'esempio e la promessa passa al VOL.7."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Esempio della redazione — non una vera lettera. Manda le tue lettere alla redazione!", "sans", False, 20, CW - 44)) * 29 + 10 + len(wrap(disc_pt, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(disc_it, "sans", False, 19.5, CW - 44)) * 29 + 22
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DOS LEITORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, "Esempio della redazione — non una vera lettera. Manda le tue lettere alla redazione!", 20, "sans", False, GREY, CW - 44, 1.42)
yy3 = p.para(bx + 22, yy3 + 10, disc_pt, 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(bx + 22, yy3 + 10, disc_it, 19.5, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frases da semana (verbatim from this issue) ----
fy = max(1712, ly + lh + 16)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DA SEMANA　Le frasi della settimana (citate parola per parola da questo numero)", 27, "sans", True, OLIVE)
quotes = [
    ("«Flamengo é campeão brasileiro: o décimo título»", "Il Flamengo è il campione brasiliano: il suo decimo titolo.", "Página 1"),
    ("«o Brasil venceu Singapura por 7 a 0»", "Il Brasile ha battuto Singapore 7–0.", "Página 1"),
    ("«Na segunda, 30, o 13º cai na conta»", "Lunedì 30 arriva la tredicesima.", "Página 2"),
    ("«no domingo, 6, acende-se a segunda vela»", "Domenica 6 accendiamo la seconda candela.", "Página 3"),
    ("«O Boca venceu por 2 a 0 e é o campeão»", "Il Boca ha vinto 2–0 ed è campione.", "Página 4"),
    ("«no domingo, 6, duas finais no mesmo dia»", "Domenica 6, due finali lo stesso giorno.", "Página 5"),
    ("«o salário por hora não é igual para todos»", "La paga oraria non è uguale per tutti.", "Página 6"),
    ("«a final da Copa é no domingo, 6 de dezembro»", "La finale di Coppa è domenica 6 dicembre.", "Página 1"),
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
p.text(MX + 28, py + 44, "A PRÓXIMA SEMANA　La prossima settimana (VOL.7)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Domingo, 6 de dezembro: a final da Copa do Brasil, no Mané Garrincha — o resultado sai no VOL.7. E o Natal que chega, com a terceira vela no dia 13. Até segunda!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
