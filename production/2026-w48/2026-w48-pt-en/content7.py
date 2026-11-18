# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LÍNGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LÍNGUA　Language", "A Lucerna", "Focus on language　Três níveis, três ferramentas　Three levels, three tools")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　A BLACK FRIDAY", 24)
a.para("Para falar da Black Friday, usamos «em» com a data: «em 27 de novembro». E, para o dia, «na sexta, 27». E o verbo da semana é «comparar»: compare o preço antes de comprar — comparar é o verbo das ofertas.", 21.5)
a.para("E «a oferta» é a palavra da semana: uma oferta é um preço mais baixo por um tempo curto. «O desconto» é quanto o preço cai: 20% de desconto.", 21.5)
a.bridge("Talking about Black Friday: em + a date (em 27 de novembro), na sexta, 27; the conjugation of comparar; the difference between a oferta and o desconto.")
a.ex("A2", "Complete the sentence", "em", "em + date: em 27 de novembro",
     "A Black Friday é ___ 27 de novembro.", instr="Fill in", size=20.5, gap=10)
a.ex("A2", "Complete the sentence", "numa", "cair numa sexta-feira: falls on a Friday",
     "A Black Friday cai ___ sexta-feira.", instr="Fill in", size=20.5, gap=10)
a.ex("A2", "Complete the sentence", "é", "ser, present tense, ele form: é",
     "Que dia ___ (ser) a Black Friday?", instr="Fill in", size=20.5, gap=10)
a.ex("A2", "Multiple choice", "B", "comparar: nós form comparamos",
     "«Nós ___ os preços antes de comprar.» A. compara · B. comparamos · C. comparo", size=20.5, gap=10)
a.end_report()
a_end = a.y

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　O PRETÉRITO PERFEITO", 24)
b.para("Para contar o jogo em Singapura, usamos o pretérito perfeito: o Japão venceu, Vini Jr. marcou, Sakamoto decidiu. Marcar é regular: eu marquei, ele marcou.", 21.5)
b.para("E o modelo é simples: vencer → venceu; decidir → decidiu; empatar → empatou. Atenção às formas do plural: marcaram, venceram, decidiram.", 21.5)
b.bridge("Talking about the Singapore match in the past tense (pretérito perfeito); the marcar rule (marcou); the past tense and plural forms of vencer, decidir and empatar.")
b.ex("B1", "Complete the sentence", "marcou", "marcar past tense: marcou",
     "Vini Jr. ___ (marcar) duas vezes.", instr="Fill in", size=20.5, gap=10)
b.ex("B1", "Complete the sentence", "venceu", "vencer past tense: venceu",
     "O Japão ___ (vencer) por 3 a 2.", instr="Fill in", size=20.5, gap=10)
b.ex("B1", "Complete the sentence", "decidiu", "decidir past tense: decidiu",
     "Sakamoto ___ (decidir) no fim do jogo.", instr="Fill in", size=20.5, gap=10)
b.ex("B1", "Multiple choice", "B", "venceram is the past tense plural of vencer",
     "«Os japoneses ___ por 3 a 2.» A. vencem · B. venceram · C. vencerão", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　O FUTURO DO SUBJUNTIVO", 24)
c.para("Depois de «quando», «se» e «quem», o futuro pede o subjuntivo: «Quando chegar a Black Friday, compare os preços.» «Se o preço cair, compre.»", 21.5)
c.para("É o tempo da página 6: regras e condições. Chegar → chegar; cair → cair; ser → for; ter → tiver. Não confunda com o presente: é a gramática das hipóteses sobre as ofertas.", 21.5)
c.bridge("After quando, se and quem, use the future subjunctive: chegar, cair, for, tiver (a Black Friday shopping hypothesis).")
c.ex("B2", "Complete the sentence", "chegar", "quando + future subjunctive: chegar",
     "Quando ___ (chegar) a Black Friday, compare os preços.", instr="Fill in", size=20.5, gap=10)
c.ex("B2", "Complete the sentence", "cair", "se + future subjunctive: cair",
     "Se o preço ___ (cair), compre.", instr="Fill in", size=20.5, gap=10)
c.ex("B2", "Complete the sentence", "tiver", "quem + future subjunctive: tiver",
     "Quem ___ (ter) paciência encontra a oferta.", instr="Fill in", size=20.5, gap=10)
c.ex("B2", "Multiple choice", "B", "quando + the future → future subjunctive sair",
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
    ("«O gabarito sai no dia 30.»", "→ «Saiu no dia 18.» O gabarito oficial saiu na quarta, 18 de novembro.", "The official answer key came out on 18 November, not the 30th."),
    ("«O Brasil venceu o Japão.»", "→ «Perdeu por 3 a 2.» O Japão venceu em Singapura, no sábado, 14.", "Brazil lost; Japan won 3–2."),
    ("«A Black Friday é no dia 20.»", "→ «É no dia 27.» A Black Friday é na sexta, 27 de novembro.", "Black Friday is on Friday 27 November, not the 20th."),
    ("«A final da Copa é no dia 6 de novembro.»", "→ «É no dia 6 de dezembro.» A final é no domingo, 6 de dezembro.", "The final is on Sunday 6 December, not 6 November."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 198
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERROS COMUNS　Common mistakes", 20, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 22
wt = "« a oferta »: um preço mais baixo por um tempo curto. «Black Friday» é o dia das ofertas."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("a oferta = discount goods, special offers; Black Friday: the biggest discount day of the year.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "A PALAVRA　Word of the week", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "a oferta = discount goods, special offers; Black Friday: the biggest discount day of the year.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 22
lt = "«Vou comparar os preços antes da Black Friday. Boas compras!» — EXEMPLO DA REDAÇÃO"
# W48 disclosure: VOL.4 promised real letters + best P8 texts for VOL.5; none had
# arrived by press time, so the labeled editor's example stands and the promise
# carries to VOL.6. No letters/texts fabricated; labeling kept verbatim in form.
disc_pt = "Nota da redação: as cartas reais e os melhores textos do VOL.4 não chegaram até o fechamento — fica o exemplo, e a promessa passa para o VOL.6."
disc_en = "Editor's note: no real letters or best texts for VOL.4 had arrived — the example stands; the promise carries to VOL.6."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Editor's example — not a real letter. Send your letters to the editors, and see them next issue!", "sans", False, 20, CW - 44)) * 29 + 10 + len(wrap(disc_pt, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(disc_en, "sans", False, 19.5, CW - 44)) * 29 + 22
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DOS LEITORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, "Editor's example — not a real letter. Send your letters to the editors, and see them next issue!", 20, "sans", False, GREY, CW - 44, 1.42)
yy3 = p.para(bx + 22, yy3 + 10, disc_pt, 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(bx + 22, yy3 + 10, disc_en, 19.5, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frases da semana (verbatim from this issue) ----
fy = max(1712, ly + lh + 30)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DA SEMANA　Phrases of the week (verbatim from this issue)", 27, "sans", True, OLIVE)
quotes = [
    ("«Black Friday: sexta, 27, é o dia das ofertas»", "Black Friday: Friday the 27th, the day of discounts.", "Página 1"),
    ("«o gabarito oficial saiu na quarta, 18»", "The official answer key came out on Wednesday the 18th.", "Página 1"),
    ("«O Japão venceu por 3 a 2»", "Japan won 3–2.", "Página 4"),
    ("«o Natal chega com a luz»", "Christmas comes with the light.", "Página 3"),
    ("«a luz vai crescendo até o Natal»", "The light grows, little by little, until Christmas.", "Página 3"),
    ("«A espera acabou»", "The wait is over.", "Página 5"),
    ("«o gabarito diz as respostas, não a nota»", "The answer key gives the answers, not the score.", "Página 6"),
    ("«Compare o preço antes, guarde o anúncio e compre com calma»", "Compare prices first, keep the advert, then buy calmly.", "Página 2"),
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
p.text(MX + 28, py + 44, "A PRÓXIMA SEMANA　Next week (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Domingo, 6 de dezembro: a final da Copa do Brasil, no Mané Garrincha. E o campeão do Brasileirão, os resultados de 17 a 22 de novembro — e o Natal que chega. Até segunda!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
