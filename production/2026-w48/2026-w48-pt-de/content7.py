# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LÍNGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LÍNGUA　Sprache", "A Lucerna", "Sprache im Fokus　Três níveis, três ferramentas　Drei Niveaus, drei Werkzeuge")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　A BLACK FRIDAY", 24)
a.para("Para falar da Black Friday, usamos «em» com a data: «em 27 de novembro». E, para o dia, «na sexta, 27». E o verbo da semana é «comparar»: compare o preço antes de comprar — comparar é o verbo das ofertas.", 21.5)
a.para("E «a oferta» é a palavra da semana: uma oferta é um preço mais baixo por um tempo curto. «O desconto» é quanto o preço cai: 20% de desconto.", 21.5)
a.bridge("Über den Black Friday sprechen: em + Datum (em 27 de novembro), na sexta, 27; die Konjugation von comparar; der Unterschied zwischen a oferta und o desconto.")
a.ex("A2", "Sätze vervollständigen", "em", "em + Datum: em 27 de novembro",
     "A Black Friday é ___ 27 de novembro.", instr="Ergänzen Sie", size=20.5, gap=10)
a.ex("A2", "Sätze vervollständigen", "numa", "cair numa sexta-feira: fällt auf einen Freitag",
     "A Black Friday cai ___ sexta-feira.", instr="Ergänzen Sie", size=20.5, gap=10)
a.ex("A2", "Sätze vervollständigen", "é", "ser, Gegenwart, ele-Form: é",
     "Que dia ___ (ser) a Black Friday?", instr="Ergänzen Sie", size=20.5, gap=10)
a.ex("A2", "Multiple Choice", "B", "comparar: nós-Form comparamos",
     "«Nós ___ os preços antes de comprar.» A. compara · B. comparamos · C. comparo", size=20.5, gap=10)
a.end_report()
a_end = a.y

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　O PRETÉRITO PERFEITO", 24)
b.para("Para contar o jogo em Singapura, usamos o pretérito perfeito: o Japão venceu, Vini Jr. marcou, Sakamoto decidiu. Marcar é regular: eu marquei, ele marcou.", 21.5)
b.para("E o modelo é simples: vencer → venceu; decidir → decidiu; empatar → empatou. Atenção às formas do plural: marcaram, venceram, decidiram.", 21.5)
b.bridge("Über das Spiel in Singapur in der Vergangenheit (pretérito perfeito) sprechen; die marcar-Regel (marcou); die Vergangenheits- und Pluralformen von vencer, decidir und empatar.")
b.ex("B1", "Sätze vervollständigen", "marcou", "marcar Vergangenheit: marcou",
     "Vini Jr. ___ (marcar) duas vezes.", instr="Ergänzen Sie", size=20.5, gap=10)
b.ex("B1", "Sätze vervollständigen", "venceu", "vencer Vergangenheit: venceu",
     "O Japão ___ (vencer) por 3 a 2.", instr="Ergänzen Sie", size=20.5, gap=10)
b.ex("B1", "Sätze vervollständigen", "decidiu", "decidir Vergangenheit: decidiu",
     "Sakamoto ___ (decidir) no fim do jogo.", instr="Ergänzen Sie", size=20.5, gap=10)
b.ex("B1", "Multiple Choice", "B", "venceram ist die Vergangenheitsform, Plural, von vencer",
     "«Os japoneses ___ por 3 a 2.» A. vencem · B. venceram · C. vencerão", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　O FUTURO DO SUBJUNTIVO", 24)
c.para("Depois de «quando», «se» e «quem», o futuro pede o subjuntivo: «Quando chegar a Black Friday, compare os preços.» «Se o preço cair, compre.»", 21.5)
c.para("É o tempo da página 6: regras e condições. Chegar → chegar; cair → cair; ser → for; ter → tiver. Não confunda com o presente: é a gramática das hipóteses sobre as ofertas.", 21.5)
c.bridge("Nach quando, se und quem steht der Futur des Subjunktivs: chegar, cair, for, tiver (eine Black-Friday-Einkaufshypothese).")
c.ex("B2", "Sätze vervollständigen", "chegar", "quando + Futur des Subjunktivs: chegar",
     "Quando ___ (chegar) a Black Friday, compare os preços.", instr="Ergänzen Sie", size=20.5, gap=10)
c.ex("B2", "Sätze vervollständigen", "cair", "se + Futur des Subjunktivs: cair",
     "Se o preço ___ (cair), compre.", instr="Ergänzen Sie", size=20.5, gap=10)
c.ex("B2", "Sätze vervollständigen", "tiver", "quem + Futur des Subjunktivs: tiver",
     "Quem ___ (ter) paciência encontra a oferta.", instr="Ergänzen Sie", size=20.5, gap=10)
c.ex("B2", "Multiple Choice", "B", "quando + die Zukunft → Futur des Subjunktivs sair",
     "«Quando ___ a nota, o país respira.» A. sai · B. sair · C. saia", size=20.5, gap=10)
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
    ("«O gabarito sai no dia 30.»", "→ «Saiu no dia 18.» O gabarito oficial saiu na quarta, 18 de novembro.", "Die offiziellen Lösungen kamen am 18. November heraus, nicht am 30."),
    ("«O Brasil venceu o Japão.»", "→ «Perdeu por 3 a 2.» O Japão venceu em Singapura, no sábado, 14.", "Brasilien hat verloren; Japan hat mit 3:2 gewonnen."),
    ("«A Black Friday é no dia 20.»", "→ «É no dia 27.» A Black Friday é na sexta, 27 de novembro.", "Der Black Friday ist am Freitag, 27. November, nicht am 20."),
    ("«A final da Copa é no dia 6 de novembro.»", "→ «É no dia 6 de dezembro.» A final é no domingo, 6 de dezembro.", "Das Finale ist am Sonntag, 6. Dezember, nicht am 6. November."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 198
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERROS COMUNS　Häufige Fehler", 22, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 22
wt = "« a oferta »: um preço mais baixo por um tempo curto. «Black Friday» é o dia das ofertas."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("a oferta = Aktionsware, Sonderangebote; Black Friday: der Tag mit den größten Rabatten des Jahres.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "A PALAVRA　Wort der Woche", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "a oferta = Aktionsware, Sonderangebote; Black Friday: der Tag mit den größten Rabatten des Jahres.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 22
lt = "«Vou comparar os preços antes da Black Friday. Boas compras!» — EXEMPLO DA REDAÇÃO"
# W48 disclosure: VOL.4 promised real letters + best P8 texts for VOL.5; none had
# arrived by press time, so the labeled editor's example stands and the promise
# carries to VOL.6. No letters/texts fabricated; labeling kept verbatim in form.
disc_pt = "Nota da redação: as cartas reais e os melhores textos do VOL.4 não chegaram até o fechamento — fica o exemplo, e a promessa passa para o VOL.6."
disc_de = "Anmerkung der Redaktion: Bis zum Redaktionsschluss keine echten Briefe und besten Texte für VOL.4 — das Beispiel bleibt; das Versprechen gilt für VOL.6."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Beispiel der Redaktion — kein echter Leserbrief. Schicken Sie Ihre Briefe ein!", "sans", False, 20, CW - 44)) * 29 + 10 + len(wrap(disc_pt, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(disc_de, "sans", False, 19.5, CW - 44)) * 29 + 22
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DOS LEITORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, "Beispiel der Redaktion — kein echter Leserbrief. Schicken Sie Ihre Briefe ein!", 20, "sans", False, GREY, CW - 44, 1.42)
yy3 = p.para(bx + 22, yy3 + 10, disc_pt, 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(bx + 22, yy3 + 10, disc_de, 19.5, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frases da semana (verbatim from this issue) ----
fy = max(1712, ly + lh + 16)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DA SEMANA　Sätze der Woche (wörtlich aus dieser Ausgabe)", 27, "sans", True, OLIVE)
quotes = [
    ("«Black Friday: sexta, 27, é o dia das ofertas»", "Black Friday: Freitag, der 27., der Tag der Rabatte.", "Página 1"),
    ("«o gabarito oficial saiu na quarta, 18»", "Die offiziellen Lösungen sind am Mittwoch, dem 18., herausgekommen.", "Página 1"),
    ("«O Japão venceu por 3 a 2»", "Japan hat mit 3:2 gewonnen.", "Página 4"),
    ("«o Natal chega com a luz»", "Weihnachten kommt mit dem Licht.", "Página 3"),
    ("«a luz vai crescendo até o Natal»", "Das Licht wächst, nach und nach, bis Weihnachten.", "Página 3"),
    ("«A espera acabou»", "Das Warten ist vorbei.", "Página 5"),
    ("«o gabarito diz as respostas, não a nota»", "Die Lösungen geben die Antworten, nicht die Note.", "Página 6"),
    ("«Compare o preço antes, guarde o anúncio e compre com calma»", "Vergleichen Sie Preise, bewahren Sie Werbung auf, kaufen Sie in Ruhe.", "Página 2"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 66 + (i % 4) * 76
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- próxima semana ----
py = 2404
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "A PRÓXIMA SEMANA　Nächste Woche (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Domingo, 6 de dezembro: a final da Copa do Brasil, no Mané Garrincha. E o campeão do Brasileirão, os resultados de 17 a 22 de novembro — e o Natal que chega. Até segunda!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
