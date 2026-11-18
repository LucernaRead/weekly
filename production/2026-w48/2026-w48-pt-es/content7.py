# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LÍNGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LÍNGUA　Lengua", "A Lucerna", "La lengua en el punto de mira　Três níveis, três ferramentas　Tres niveles, tres herramientas")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　A BLACK FRIDAY", 24)
a.para("Para falar da Black Friday, usamos «em» com a data: «em 27 de novembro». E, para o dia, «na sexta, 27». E o verbo da semana é «comparar»: compare o preço antes de comprar — comparar é o verbo das ofertas.", 21.5)
a.para("E «a oferta» é a palavra da semana: uma oferta é um preço mais baixo por um tempo curto. «O desconto» é quanto o preço cai: 20% de desconto.", 21.5)
a.bridge("Para hablar del Black Friday: em + una fecha (em 27 de novembro), na sexta, 27; la conjugación de comparar; la diferencia entre a oferta y o desconto.")
a.ex("A2", "Completa la frase", "em", "em + fecha: em 27 de novembro",
     "A Black Friday é ___ 27 de novembro.", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Completa la frase", "numa", "cair numa sexta-feira: cae en viernes",
     "A Black Friday cai ___ sexta-feira.", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Completa la frase", "é", "ser, presente, forma de ele: é",
     "Que dia ___ (ser) a Black Friday?", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Opción múltiple", "B", "comparar: forma de nós comparamos",
     "«Nós ___ os preços antes de comprar.» A. compara · B. comparamos · C. comparo", size=20.5, gap=10)
a.end_report()
a_end = a.y

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　O PRETÉRITO PERFEITO", 24)
b.para("Para contar o jogo em Singapura, usamos o pretérito perfeito: o Japão venceu, Vini Jr. marcou, Sakamoto decidiu. Marcar é regular: eu marquei, ele marcou.", 21.5)
b.para("E o modelo é simples: vencer → venceu; decidir → decidiu; empatar → empatou. Atenção às formas do plural: marcaram, venceram, decidiram.", 21.5)
b.bridge("Para contar el partido de Singapur, usa el pretérito perfecto; la regla de marcar (marcou); el pretérito y las formas plurales de vencer, decidir y empatar.")
b.ex("B1", "Completa la frase", "marcou", "marcar pasado: marcou",
     "Vini Jr. ___ (marcar) duas vezes.", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Completa la frase", "venceu", "vencer pasado: venceu",
     "O Japão ___ (vencer) por 3 a 2.", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Completa la frase", "decidiu", "decidir pasado: decidiu",
     "Sakamoto ___ (decidir) no fim do jogo.", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Opción múltiple", "B", "venceram es el pretérito plural de vencer",
     "«Os japoneses ___ por 3 a 2.» A. vencem · B. venceram · C. vencerão", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　O FUTURO DO SUBJUNTIVO", 24)
c.para("Depois de «quando», «se» e «quem», o futuro pede o subjuntivo: «Quando chegar a Black Friday, compare os preços.» «Se o preço cair, compre.»", 21.5)
c.para("É o tempo da página 6: regras e condições. Chegar → chegar; cair → cair; ser → for; ter → tiver. Não confunda com o presente: é a gramática das hipóteses sobre as ofertas.", 21.5)
c.bridge("Después de quando, se y quem, se usa el futuro de subjuntivo: chegar, cair, for, tiver (una hipótesis de compra del Black Friday).")
c.ex("B2", "Completa la frase", "chegar", "quando + futuro de subjuntivo: chegar",
     "Quando ___ (chegar) a Black Friday, compare os preços.", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Completa la frase", "cair", "se + futuro de subjuntivo: cair",
     "Se o preço ___ (cair), compre.", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Completa la frase", "tiver", "quem + futuro de subjuntivo: tiver",
     "Quem ___ (ter) paciência encontra a oferta.", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Opción múltiple", "B", "quando + el futuro → futuro de subjuntivo sair",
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
    ("«O gabarito sai no dia 30.»", "→ «Saiu no dia 18.» O gabarito oficial saiu na quarta, 18 de novembro.", "La clave oficial salió el 18 de noviembre, no el 30."),
    ("«O Brasil venceu o Japão.»", "→ «Perdeu por 3 a 2.» O Japão venceu em Singapura, no sábado, 14.", "Brasil perdió; Japón ganó 3–2."),
    ("«A Black Friday é no dia 20.»", "→ «É no dia 27.» A Black Friday é na sexta, 27 de novembro.", "El Black Friday es el viernes 27 de noviembre, no el 20."),
    ("«A final da Copa é no dia 6 de novembro.»", "→ «É no dia 6 de dezembro.» A final é no domingo, 6 de dezembro.", "La final es el domingo 6 de diciembre, no el 6 de noviembre."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 198
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "ERROS COMUNS　Errores", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 22
wt = "« a oferta »: um preço mais baixo por um tempo curto. «Black Friday» é o dia das ofertas."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("a oferta = los artículos en oferta, ofertas; Black Friday: el mayor día de descuentos del año.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "A PALAVRA　La palabra", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "a oferta = los artículos en oferta, ofertas; Black Friday: el mayor día de descuentos del año.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 22
lt = "«Vou comparar os preços antes da Black Friday. Boas compras!» — EXEMPLO DA REDAÇÃO"
# W48 disclosure: VOL.4 promised real letters + best P8 texts for VOL.5; none had
# arrived by press time, so the labeled editor's example stands and the promise
# carries to VOL.6. No letters/texts fabricated; labeling kept verbatim in form.
disc_pt = "Nota da redação: as cartas reais e os melhores textos do VOL.4 não chegaram até o fechamento — fica o exemplo, e a promessa passa para o VOL.6."
disc_es = "Nota de la redacción: sin cartas reales ni mejores textos del VOL.4 — queda el ejemplo y la promesa pasa al VOL.6."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Ejemplo de la redacción — no es una carta real. Enviad vuestras cartas a la redacción!", "sans", False, 20, CW - 44)) * 29 + 10 + len(wrap(disc_pt, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(disc_es, "sans", False, 19.5, CW - 44)) * 29 + 22
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DOS LEITORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, "Ejemplo de la redacción — no es una carta real. Enviad vuestras cartas a la redacción!", 20, "sans", False, GREY, CW - 44, 1.42)
yy3 = p.para(bx + 22, yy3 + 10, disc_pt, 21.5, "serif", False, INK, CW - 44, 1.42)
p.para(bx + 22, yy3 + 10, disc_es, 19.5, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frases da semana (verbatim from this issue) ----
fy = max(1712, ly + lh + 16)
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DA SEMANA　Las frases de la semana (citadas palabra por palabra de este número)", 27, "sans", True, OLIVE)
quotes = [
    ("«Black Friday: sexta, 27, é o dia das ofertas»", "Black Friday: viernes 27, el día de las ofertas.", "Página 1"),
    ("«o gabarito oficial saiu na quarta, 18»", "La clave oficial sale el miércoles 18.", "Página 1"),
    ("«O Japão venceu por 3 a 2»", "Japón ganó 3–2.", "Página 4"),
    ("«o Natal chega com a luz»", "La Navidad llega con la luz.", "Página 3"),
    ("«a luz vai crescendo até o Natal»", "La luz crece poco a poco, hasta Navidad.", "Página 3"),
    ("«A espera acabou»", "La espera ha terminado.", "Página 5"),
    ("«o gabarito diz as respostas, não a nota»", "La clave da las respuestas, no la nota.", "Página 6"),
    ("«Compare o preço antes, guarde o anúncio e compre com calma»", "Compara los precios, guarda el anuncio y compra con calma.", "Página 2"),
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
p.text(MX + 28, py + 44, "A PRÓXIMA SEMANA　La próxima semana (VOL.6)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Domingo, 6 de dezembro: a final da Copa do Brasil, no Mané Garrincha. E o campeão do Brasileirão, os resultados de 17 a 22 de novembro — e o Natal que chega. Até segunda!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lingua.svg")
print("P7 saved, exercises so far:", len(REG))
