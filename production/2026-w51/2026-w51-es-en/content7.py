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
p.band("LENGUA　Language focus", "La Lucerna", "Language focus　Tres niveles, tres herramientas　Three levels, three tools")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　EL FUTURO SIMPLE", 24)
a.para("Para hablar del martes 22, el futuro simple: «El Gordo se sorteará el martes 22». Se forma con el infinitivo + terminaciones: -é, -ás, -á, -emos, -éis, -án. «Yo compraré un décimo», «tú verás el sorteo», «nosotros iremos al mercado».", 21.5)
a.para("Ojo: algunos verbos cambian la raíz: «tendré» (tener), «podré» (poder), «habrá» (haber). «Habrá 2.870 millones en premios».", 21.5)
a.bridge("Future: infinitive + -é/-ás/-á/-emos/-éis/-án; tener → tendré, haber → habrá.")
a.ex("A2", "Sentence completion", "sorteará", "sortear → sorteará (will be drawn)",
     "El Gordo se ___ el martes 22. (sortear)", instr="Fill in", size=20.5, gap=10)
a.ex("A2", "Sentence completion", "compraré", "comprar → compraré (I will buy)",
     "Yo ___ un décimo esta semana. (comprar)", instr="Fill in", size=20.5, gap=10)
a.ex("A2", "Sentence completion", "escucharemos", "escuchar → escucharemos (we will listen)",
     "Nosotros ___ las canciones el jueves 17. (escuchar)", instr="Fill in", size=20.5, gap=10)
a.ex("A2", "Multiple choice", "B", "The future of tener is irregular: tendré",
     "¿Cuál es el futuro de «tener»? A. Tenaré · B. Tendré · C. Tengo", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　HABLAR DE LA LOTERÍA", 24)
b.para("Cinco palabras para hablar de El Gordo: «el décimo», la décima parte de un billete; «el bombo», donde giran las bolas; «el número», el que cantan los niños; «el premio», lo que toca; y «la suerte», la que todos buscan.", 21.5)
b.para("Y tres verbos: «comprar un décimo», «compartir un décimo» y «tocar»: «Nos ha tocado el Gordo» es lo que todos quieren decir el martes 22. «Tocar» también es sonar: «las campanas tocan».", 21.5)
b.bridge("Lottery words: décimo, a ticket · bombo, the drum · tocar, to win (also: to ring).")
b.ex("B1", "Sentence completion", "décimo", "décimo = lottery ticket",
     "Comparto un ___ con mis compañeros.", instr="Fill in", size=20.5, gap=10)
b.ex("B1", "Sentence completion", "bombo", "bombo = lottery drum",
     "Las bolas giran en el ___.", instr="Fill in", size=20.5, gap=10)
b.ex("B1", "Sentence completion", "toca", "tocar = to win (nos toca)",
     "El martes 22 nos ___ el Gordo. (tocar)", instr="Fill in", size=20.5, gap=10)
b.ex("B1", "Multiple choice", "B", "corazonada = a hunch",
     "«Tengo la corazonada de que nos toca» significa... A. Tengo miedo · B. Tengo un presentimiento · C. Tengo un décimo", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　LAS PALABRAS DEL AÑO", 24)
c.para("Cada diciembre, los diccionarios eligen su palabra del año. Oxford anunció la suya el 1 de diciembre: «slopaganda», propaganda de baja calidad fabricada con IA generativa; su uso creció un 1.300 % en doce meses.", 21.5)
c.para("Cambridge ya eligió «human» el 18 de noviembre; Collins, «mogging» el 3 de noviembre; y Dictionary.com, «maxxing» el 25 de octubre. En español, la FundéuRAE elige su palabra en diciembre; en 2025 fue «arancel», anunciada el 17 de diciembre. La de 2026 aún no se conoce. Y la votación gallega de la Real Academia Galega cierra el miércoles 16 de diciembre.", 21.5)
c.bridge("Words of the year: slopaganda, low-quality AI propaganda · human · mogging/maxxing are all online coinages; FundéuRAE picks Spain's word in December.")
c.ex("B2", "Sentence completion", "slopaganda", "Oxford’s word of the year, “slopaganda”",
     "Oxford eligió «___» como palabra de 2026.", instr="Fill in", size=20.5, gap=10)
c.ex("B2", "Sentence completion", "human", "Cambridge’s word of the year, “human”",
     "Cambridge eligió «___» el 18 de noviembre.", instr="Fill in", size=20.5, gap=10)
c.ex("B2", "Sentence completion", "arancel", "FundéuRAE’s 2025 word of the year, “arancel”",
     "En 2025, la FundéuRAE eligió «___».", instr="Fill in", size=20.5, gap=10)
c.ex("B2", "Multiple choice", "B", "Oxford announces its word on 1 December",
     "Oxford anuncia su palabra... A. el 25 de octubre · B. el 1 de diciembre · C. el 17 de diciembre", size=20.5, gap=10)
c.end_report()

# ---- col 3: manuscript image + errores + palabra + lectores ----
bx = COLX[3]
image(p, "book_hours.jpg", bx, 200, CW, 120)
cy3 = caption(p, bx, 320, CW, "Un libro de horas medieval: letras decoradas que abrían la oración.",
              "Manuscrito medieval — dominio público")
errs = [
    ("«He comprar un décimo.»", "→ «He comprado un décimo.»", "“he” takes a past participle."),
    ("«El sorteo es en diciembre 22.»", "→ «El sorteo es el 22 de diciembre.»", "Dates: “el 22 de diciembre”."),
    ("«Cuando se sorteará El Gordo.»", "→ «Cuando se sortee El Gordo.»", "“cuando” + future takes the subjunctive."),
    ("«La investidura es el 15 y 20.»", "→ «La investidura es entre el 15 y el 20.»", "“entre” = between, for a range."),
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
p.text(bx + 22, yy3 + 26, "ERRORES TÍPICOS　Mistakes", 23, "sans", True, OLIVE)
yy3 += 44
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 17, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 17, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 16, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 4
wy = ey0 + eh + 16
wt = "« la corazonada » es eso que sientes sin saber por qué: «Tengo la corazonada de que este año nos toca». La campaña de El Gordo de este año se llama «Corazonada» y rinde homenaje a los donantes de órganos."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("corazonada = a hunch, a gut feeling: this year’s El Gordo campaign is called Corazonada, a tribute to organ donors.", "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PALABRA　Word of the week", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "corazonada = a hunch, a gut feeling: this year’s El Gordo campaign is called Corazonada, a tribute to organ donors.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 16
lt = "«¡Hola! Soy Marta, estudio español en Pekín. He comprado un décimo de El Gordo y el martes 22 veré el sorteo por internet. ¡Gracias por el periódico!» — Marta （ejemplo, escrito por la redacción）"
ld = "Nota de la redacción: sin cartas reales al cierre, publicamos este ejemplo; la promesa pasa al VOL.9. ¡Escríbenos!"
ldcn = "No real letters arrived by press time; this sample stands in. See VOL.9."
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
p.text(MX, fy + 24, "FRASES DE LA SEMANA　Sentences of the week (quoted word for word from this issue)", 27, "sans", True, OLIVE)
quotes = [
    ("«El Gordo deja 400.000 euros por décimo.»", "El Gordo pays 400,000 euros per ticket.", "Página 1"),
    ("«Los niños de San Ildefonso cantan los números y los premios, uno a uno, en directo por televisión y por radio.»", "The San Ildefonso children sing the numbers and prizes live on TV and radio.", "Página 1"),
    ("«El mercado de la Plaza Mayor abre del 27 de noviembre al 31 de diciembre.»", "The Plaza Mayor market runs 27 November to 31 December.", "Página 2"),
    ("«La Fira de Santa Llúcia se celebra desde 1786.»", "The Santa Llúcia fair has run since 1786.", "Página 2"),
    ("«La gala será el sábado 6 de febrero de 2027 en el Navarra Arena de Pamplona.»", "The Goya gala is on Saturday 6 February 2027 in Pamplona.", "Página 3"),
    ("«La jornada 17, la última antes del parón de Navidad, se juega el fin de semana del 19 y el 20 de diciembre.»", "Matchday 17, the last before the Christmas break, is played on 19–20 December.", "Página 4"),
    ("«El jueves 17 de diciembre se dan a conocer las 18 canciones candidatas del Benidorm Fest 2027.»", "The 18 Benidorm Fest 2027 songs are announced on Thursday 17 December.", "Página 5"),
    ("«En la primera votación, el candidato necesita la mayoría absoluta: 176 escaños de 350.»", "In the first vote a candidate needs an absolute majority: 176 of 350 seats.", "Página 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 60 + (i % 4) * 108
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

# ---- próxima semana ----
py = fy + 60 + 3 * 108 + 95 + 20
p.rect(MX, py, RIGHT - MX, 96, fill=CLOTH)
p.text(MX + 28, py + 40, "LA PRÓXIMA SEMANA　Next week (VOL.9)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 76, "El resultado de El Gordo, la Navidad en casa y tus cartas. Además: las Cortes se constituyen y el año se despide con series. ¡Hasta el lunes!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lengua.svg")
print("P7 saved, exercises so far:", len(REG))
