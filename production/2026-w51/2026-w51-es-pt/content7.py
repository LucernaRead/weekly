# -*- coding: utf-8 -*-
# W51 ES core (VOL.8) — P7 language focus. Fresh text; golden sentences verbatim from P1–P6.
# Readers' letters: no real letters received at close; Marta example continues
# with disclosure (W50 promise), collection continues; preview is VOL.9.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LENGUA (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LENGUA　Língua", "La Lucerna", "Foco na língua　Tres niveles, tres herramientas　Três níveis, três ferramentas")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　EL FUTURO SIMPLE", 24)
a.para("Para hablar del martes 22, el futuro simple: «El Gordo se sorteará el martes 22». Se forma con el infinitivo + terminaciones: -é, -ás, -á, -emos, -éis, -án. «Yo compraré un décimo», «tú verás el sorteo», «nosotros iremos al mercado».", 21.5)
a.para("Ojo: algunos verbos cambian la raíz: «tendré» (tener), «podré» (poder), «habrá» (haber). «Habrá 2.870 millones en premios».", 21.5)
a.bridge("Futuro simples: infinitivo + -é/-ás/-á/-emos/-éis/-án; tener → tendré, haber → habrá.")
a.ex("A2", "Completar frases", "sorteará", "sortear → sorteará (vai ser sorteado)",
     "El Gordo se ___ el martes 22. (sortear)", instr="Complete", size=20.5, gap=10)
a.ex("A2", "Completar frases", "compraré", "comprar → compraré (vou comprar)",
     "Yo ___ un décimo esta semana. (comprar)", instr="Complete", size=20.5, gap=10)
a.ex("A2", "Completar frases", "escucharemos", "escuchar → escucharemos (vamos ouvir)",
     "Nosotros ___ las canciones el jueves 17. (escuchar)", instr="Complete", size=20.5, gap=10)
a.ex("A2", "Múltipla escolha", "B", "O futuro de tener é irregular: tendré",
     "¿Cuál es el futuro de «tener»? A. Tenaré · B. Tendré · C. Tengo", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　HABLAR DE LA LOTERÍA", 24)
b.para("Cinco palabras para hablar de El Gordo: «el décimo», la décima parte de un billete; «el bombo», donde giran las bolas; «el número», el que cantan los niños; «el premio», lo que toca; y «la suerte», la que todos buscan.", 21.5)
b.para("Y tres verbos: «comprar un décimo», «compartir un décimo» y «tocar»: «Nos ha tocado el Gordo» es lo que todos quieren decir el martes 22. «Tocar» también es sonar: «las campanas tocan».", 21.5)
b.bridge("Vocabulário da lotaria: décimo = bilhete · bombo = bombo · tocar = calhar (também: tocar).")
b.ex("B1", "Completar frases", "décimo", "décimo = bilhete",
     "Comparto un ___ con mis compañeros.", instr="Complete", size=20.5, gap=10)
b.ex("B1", "Completar frases", "bombo", "bombo = bombo",
     "Las bolas giran en el ___.", instr="Complete", size=20.5, gap=10)
b.ex("B1", "Completar frases", "toca", "tocar = calhar (nos toca)",
     "El martes 22 nos ___ el Gordo. (tocar)", instr="Complete", size=20.5, gap=10)
b.ex("B1", "Múltipla escolha", "B", "corazonada = pressentimento",
     "«Tengo la corazonada de que nos toca» significa... A. Tengo miedo · B. Tengo un presentimiento · C. Tengo un décimo", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　LAS PALABRAS DEL AÑO", 24)
c.para("Cada diciembre, los diccionarios eligen su palabra del año. Oxford anunció la suya el 1 de diciembre: «slopaganda», propaganda de baja calidad fabricada con IA generativa; su uso creció un 1.300 % en doce meses.", 21.5)
c.para("Cambridge ya eligió «human» el 18 de noviembre; Collins, «mogging» el 3 de noviembre; y Dictionary.com, «maxxing» el 25 de octubre. En español, la FundéuRAE elige su palabra en diciembre; en 2025 fue «arancel», anunciada el 17 de diciembre. La de 2026 aún no se conoce. Y la votación gallega de la Real Academia Galega cierra el miércoles 16 de diciembre.", 21.5)
c.bridge("Palavras do ano: slopaganda = propaganda de IA de baixa qualidade · human = humano · mogging / maxxing são neologismos da internet; a palavra do ano da FundéuRAE sai em dezembro.")
c.ex("B2", "Completar frases", "slopaganda", "A palavra do ano da Oxford: slopaganda",
     "Oxford eligió «___» como palabra de 2026.", instr="Complete", size=20.5, gap=10)
c.ex("B2", "Completar frases", "human", "A palavra do ano da Cambridge: human",
     "Cambridge eligió «___» el 18 de noviembre.", instr="Complete", size=20.5, gap=10)
c.ex("B2", "Completar frases", "arancel", "A palavra de 2025 da FundéuRAE: arancel",
     "En 2025, la FundéuRAE eligió «___».", instr="Complete", size=20.5, gap=10)
c.ex("B2", "Múltipla escolha", "B", "A Oxford anuncia a sua palavra a 1 de dezembro",
     "Oxford anuncia su palabra... A. el 25 de octubre · B. el 1 de diciembre · C. el 17 de diciembre", size=20.5, gap=10)
c.end_report()

# ---- col 3: manuscript image + errores + palabra + lectores ----
bx = COLX[3]
image(p, "book_hours.jpg", bx, 200, CW, 120)
cy3 = caption(p, bx, 320, CW, "Un libro de horas medieval: letras decoradas que abrían la oración.",
              "Manuscrito medieval — dominio público")
errs = [
    ("«He comprar un décimo.»", "→ «He comprado un décimo.»", "Depois de he vem o particípio."),
    ("«El sorteo es en diciembre 22.»", "→ «El sorteo es el 22 de diciembre.»", "A data: el 22 de diciembre."),
    ("«Cuando se sorteará El Gordo.»", "→ «Cuando se sortee El Gordo.»", "cuando + futuro = subjuntivo."),
    ("«La investidura es el 15 y 20.»", "→ «La investidura es entre el 15 y el 20.»", "entre el 15 y el 20."),
]
ey0 = cy3 + 24
_sim = 216 + 44
for _w, _r, _n in errs:
    _sim += 17 + len(wrap(_w, "serif", True, 21.5, CW - 44)) * 21.5 * 1.36 \
          + 17 + len(wrap(_r, "serif", False, 20.5, CW - 44)) * 20.5 * 1.36 \
          + 16 + len(wrap(_n, "sans", False, 19.5, CW - 44)) * 19.5 * 1.36 + 4
eh = _sim - 200 + 12
p.rect(bx, ey0, CW, eh, fill=BOX)
yy3 = ey0 + 16
p.text(bx + 22, yy3 + 26, "ERRORES TÍPICOS　Erros", 23, "sans", True, OLIVE)
yy3 += 44
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 17, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 17, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 16, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 4
wy = ey0 + eh + 16
wt = "« la corazonada » es eso que sientes sin saber por qué: «Tengo la corazonada de que este año nos toca». La campaña de El Gordo de este año se llama «Corazonada» y rinde homenaje a los donantes de órganos."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("corazonada = pressentimento: a campanha chama-se Corazonada, uma homenagem aos dadores de órgãos.", "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PALABRA　A palavra", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "corazonada = pressentimento: a campanha chama-se Corazonada, uma homenagem aos dadores de órgãos.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 16
lt = "«¡Hola! Soy Marta, estudio español en Pekín. He comprado un décimo de El Gordo y el martes 22 veré el sorteo por internet. ¡Gracias por el periódico!» — Marta (exemplo, escrito pela redação)"
ld = "Nota de la redacción: sin cartas reales al cierre, publicamos este ejemplo; la promesa pasa al VOL.9. ¡Escríbenos!"
ldcn = "Sem cartas reais: este é um exemplo. A promessa passa para o VOL.9."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(ld, "serif", False, 20, CW - 44)) * 29 + 10 + len(wrap(ldcn, "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DE LOS LECTORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, ld, 20, "serif", False, GREY, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, ldcn, 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- frases de la semana (verbatim from this issue) ----
fy = ly + lh + 20
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DE LA SEMANA　Frases da semana (palavra por palavra, deste número)", 27, "sans", True, OLIVE)
quotes = [
    ("«El Gordo deja 400.000 euros por décimo.»", "O Gordo deixa 400.000 euros por décimo.", "Página 1"),
    ("«Los niños de San Ildefonso cantan los números y los premios, uno a uno, en directo por televisión y por radio.»", "Crianças de San Ildefonso cantam números e prémios um a um em direto na TV e rádio.", "Página 1", 19.0),
    ("«El mercado de la Plaza Mayor abre del 27 de noviembre al 31 de diciembre.»", "O mercado da Plaza Mayor abre de 27 de novembro a 31 de dezembro.", "Página 2"),
    ("«La Fira de Santa Llúcia se celebra desde 1786.»", "A Fira de Santa Llúcia realiza-se desde 1786.", "Página 2"),
    ("«La gala será el sábado 6 de febrero de 2027 en el Navarra Arena de Pamplona.»", "A gala dos Goya é no sábado, 6 de fevereiro de 2027, no Navarra Arena de Pamplona.", "Página 3"),
    ("«La jornada 17, la última antes del parón de Navidad, se juega el fin de semana del 19 y el 20 de diciembre.»", "Jornada 17, última antes da pausa de Natal, joga-se no fim de semana de 19-20 de dezembro.", "Página 4", 18.0),
    ("«El jueves 17 de diciembre se dan a conocer las 18 canciones candidatas del Benidorm Fest 2027.»", "Quinta, 17 de dezembro, revelam-se as 18 canções candidatas do Benidorm Fest 2027.", "Página 5"),
    ("«En la primera votación, el candidato necesita la mayoría absoluta: 176 escaños de 350.»", "Na primeira votação, o candidato precisa da maioria absoluta: 176 lugares em 350.", "Página 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg, *sz) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 60 + (i % 4) * 108
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    # Per-line size overrides (build 7/8 fix, D3 one-line constraint; true
    # colw is 873, NOT 884 -- bslib4 RIGHT is 1862, its "# 1885" comment is
    # stale): San Ildefonso (index 1) at 19.0pt keeps "em direto"; Jornada 17
    # (index 5) at 18.0pt keeps "fim de semana". Both verified 1 line by
    # svglib wrap() at max_w=873.
    p.para(cx, yyq + 20, cn + " (" + pg + ")", sz[0] if sz else 19.5, "sans", False, GREY, colw, 1.35)

# ---- próxima semana ----
py = fy + 60 + 3 * 108 + 95 + 20
p.rect(MX, py, RIGHT - MX, 96, fill=CLOTH)
p.text(MX + 28, py + 40, "LA PRÓXIMA SEMANA　Na próxima semana (VOL.9)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 76, "El resultado de El Gordo, la Navidad en casa y tus cartas. Además: las Cortes se constituyen y el año se despide con series. ¡Hasta el lunes!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lengua.svg")
print("P7 saved, exercises so far:", len(REG))
