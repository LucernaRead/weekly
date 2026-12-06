# -*- coding: utf-8 -*-
# W50 ES core (VOL.7) — P7 language focus. Fresh text; golden sentences verbatim from P1–P6.
# Readers' letters: no real letters received at close; Marta example continues
# with disclosure (W49 promise), collection continues; preview is VOL.8.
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
a.head("A2　EL PRETÉRITO PERFECTO", 24)
a.para("Para hablar del puente, el pretérito perfecto: «he + participio». «He votado el 29 de noviembre» — ya pasó, pero es esta semana. «He viajado a Madrid» y «he visto las luces».", 21.5)
a.para("El participio: votar → votado, viajar → viajado, ver → visto, encender → encendido. Y ojo: «he» nunca va con infinitivo: «he votar» está mal.", 21.5)
a.bridge("Pretérito perfeito: he + particípio (he votado); depois de he nunca vem o infinitivo.")
a.ex("A2", "Completar frases", "He votado", "he + votado (já votei)",
     "___ el 29 de noviembre. (votar)", instr="Complete", size=20.5, gap=10)
a.ex("A2", "Completar frases", "has viajado", "has + viajado (já viajaste)",
     "¿Tú ___ en el puente? (viajar)", instr="Complete", size=20.5, gap=10)
a.ex("A2", "Completar frases", "hemos visto", "hemos + visto (já vimos)",
     "Nosotros ___ las luces de Madrid. (ver)", instr="Complete", size=20.5, gap=10)
a.ex("A2", "Múltipla escolha", "B", "O particípio de ver é irregular: visto",
     "¿Cuál es el participio de «ver»? A. Verado · B. Visto · C. Vido", size=20.5, gap=10)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　LA NAVIDAD, EN PALABRAS", 24)
b.para("Para hablar de la Navidad, cinco palabras: «el belén», la escena del Nacimiento; «el villancico», la canción de Navidad; «el alumbrado», las luces de la calle; «la caseta», el puesto del mercado; y «la pista de hielo», para patinar en Cibeles.", 21.5)
b.para("Y tres verbos: «encender las luces», «poner el belén» y «cantar un villancico». «El mercado abre hasta el 31» y «la pista abre el 13 de diciembre».", 21.5)
b.bridge("Vocabulário de Natal: belén = presépio · villancico = canção de Natal · alumbrado = iluminação · caseta = barraca · pista de hielo = pista de gelo.")
b.ex("B1", "Completar frases", "belén", "belén = presépio",
     "El ___ del Palacio Real abre el 4 de diciembre.", instr="Complete", size=20.5, gap=10)
b.ex("B1", "Completar frases", "villancico", "villancico = canção de Natal",
     "Los niños cantan un ___ en el mercado.", instr="Complete", size=20.5, gap=10)
b.ex("B1", "Completar frases", "alumbrado", "alumbrado = iluminação",
     "El ___ de Madrid tiene más de 14 millones de bombillas.", instr="Complete", size=20.5, gap=10)
b.ex("B1", "Múltipla escolha", "B", "Uma caseta é uma barraca do mercado",
     "Una «caseta» del mercado es... A. una canción · B. un puesto · C. una vela", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　LAS PALABRAS DEL AÑO", 24)
c.para("Cada diciembre, los diccionarios eligen su palabra del año. Cambridge ya eligió «human», «humano», el 18 de noviembre. Collins eligió «mogging» el 3 de noviembre y Dictionary.com, «maxxing» el 25 de octubre. Oxford anuncia la suya el 1 de diciembre, entre cuatro finalistas: «doomerism», «microdrama», «post-literate» y «slopaganda».", 21.5)
c.para("En español, la FundéuRAE elige la palabra del año en diciembre; en 2025 fue «arancel», anunciada el 17 de diciembre. La de 2026 aún no se conoce. Y el nuevo diccionario ya trae «turistificación», «basuraleza» e «influencer».", 21.5)
c.bridge("Palavras do ano: human = humano · mogging / maxxing são neologismos da internet; a palavra do ano da FundéuRAE sai em dezembro, em data por confirmar.")
c.ex("B2", "Completar frases", "human", "A palavra do ano da Cambridge: human",
     "Cambridge eligió «___» como palabra de 2026.", instr="Complete", size=20.5, gap=10)
c.ex("B2", "Completar frases", "mogging", "A palavra do ano da Collins: mogging",
     "Collins eligió «___» el 3 de noviembre.", instr="Complete", size=20.5, gap=10)
c.ex("B2", "Completar frases", "arancel", "A palavra de 2025 da FundéuRAE: arancel",
     "En 2025, la FundéuRAE eligió «___».", instr="Complete", size=20.5, gap=10)
c.ex("B2", "Múltipla escolha", "B", "Oxford anuncia a sua palavra a 1 de dezembro",
     "Oxford anuncia su palabra... A. el 25 de octubre · B. el 1 de diciembre · C. el 17 de diciembre", size=20.5, gap=10)
c.end_report()

# ---- col 3: manuscript image + errores + palabra + lectores ----
bx = COLX[3]
image(p, "book_hours.jpg", bx, 200, CW, 120)
cy3 = caption(p, bx, 320, CW, "Un libro de horas medieval: letras decoradas que abrían la oración.",
              "Manuscrito medieval — dominio público")
errs = [
    ("«He votar el 29.»", "→ «He votado el 29.»", "Depois de he vem o particípio."),
    ("«La puente es larga.»", "→ «El puente es largo.»", "Puente é masculino."),
    ("«En diciembre 7 es festivo.»", "→ «El 7 de diciembre es festivo.»", "A data: el 7 de diciembre."),
    ("«Cuando se sabrá el resultado.»", "→ «Cuando se sepa el resultado.»", "Depois de cuando, o futuro vai para o subjuntivo."),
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
wt = "« el décimo » es la décima parte de un billete de lotería: cuesta 20 euros y con él se gana El Gordo, 400.000 euros."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("décimo = bilhete (um décimo): 20 euros; com ele ganha-se El Gordo, 400.000 euros.", "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PALABRA　A palavra", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "décimo = bilhete (um décimo): 20 euros; com ele ganha-se El Gordo, 400.000 euros.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 16
lt = "«¡Hola! Soy Marta, estudio español en Pekín. He comprado un décimo de El Gordo y he visto las luces de Madrid por internet. El domingo 13 veré la tercera vela. ¡Gracias por el periódico!» — Marta （ejemplo, escrito por la redacción）"
ld = "Nota de la redacción: sin cartas reales al cierre, publicamos este ejemplo; la promesa pasa al VOL.8. ¡Escríbenos!"
ldcn = "Nota da redação: sem cartas reais até ao fecho, publicamos este exemplo; a promessa passa para o VOL.8. Escreva-nos!"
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
    ("«El escrutinio general es del 4 al 7 de diciembre.»", "A contagem oficial é de 4 a 7 de dezembro.", "Página 1"),
    ("«Las nuevas Cortes se constituyen el 23 de diciembre.»", "O novo parlamento toma posse a 23 de dezembro.", "Página 1"),
    ("«El martes 8 es festivo en toda España.»", "Na terça-feira, 8 de dezembro, é feriado em toda a Espanha.", "Página 2"),
    ("«El mercado de la Plaza Mayor abre hasta el 31 de diciembre.»", "O mercado de Natal da Plaza Mayor abre até 31 de dezembro.", "Página 2"),
    ("«La tercera vela se enciende el domingo 13 de diciembre.»", "A terceira vela do Advento acende-se no domingo, 13 de dezembro.", "Página 3"),
    ("«La jornada 16 se juega del viernes 11 al lunes 14 de diciembre.»", "A jornada 16 joga-se de sexta-feira, 11, a segunda-feira, 14 de dezembro.", "Página 4"),
    ("«GTA VI salió el 19 de noviembre de 2026.»", "GTA VI saiu a 19 de novembro de 2026.", "Página 5"),
    ("«Leer un resultado es leer también su fecha.»", "Ler um resultado é ler também a sua data.", "Página 6"),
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
p.text(MX + 28, py + 40, "LA PRÓXIMA SEMANA　Na próxima semana (VOL.8)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 76, "El Gordo, la Navidad en las calles y tus cartas. Además: la Champions sigue y el año se cierra con cine. ¡Hasta el lunes!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lengua.svg")
print("P7 saved, exercises so far:", len(REG))
