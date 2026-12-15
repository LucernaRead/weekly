# -*- coding: utf-8 -*-
# W52 ES core (VOL.9) — P7 language focus. Golden sentences verbatim from P1-P6.
# Readers' letters: no real letters received; editor example + disclosure, promise to VOL.10.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("LENGUA　Langue", "La Lucerna", "Point langue　Tres niveles, tres herramientas　Trois niveaux, trois outils")

a = Flow(p, [(COLX[0], CW)], 200, 1850, tag="P7-a2")
a.head("A2　EL FUTURO SIMPLE", 24)
a.para("Para hablar de esta semana, el futuro simple: «El martes se sorteará El Gordo» y «el miércoles se constituirán las Cortes». Se forma con el infinitivo + terminaciones: -é, -ás, -á, -emos, -éis, -án. «Yo cenaré en casa el jueves», «tú verás el sorteo», «nosotros escribiremos a los Reyes».", 21.5)
a.para("Ojo: algunos verbos cambian la raíz: «tendré» (tener), «podré» (poder), «habrá» (haber). «Habrá 2.870 millones en premios».", 21.5)
a.para("También sirve para planes con fecha: «El domingo correré la San Silvestre» y «el 5 de enero veré la cabalgata». Si el plan es seguro y cercano, también vale «voy a + infinitivo»: «Voy a cenar en casa».", 21.5)
a.bridge("Futur : infinitif + -é/-ás/-á/-emos/-éis/-án ; tener → tendré, haber → habrá.")
a.ex("A2", "Compléter des phrases", "sorteará", "sortear → sorteará (sera tiré au sort)",
     "El Gordo se ___ el martes 22. (sortear)", instr="Compléter", size=20.5, gap=10)
a.ex("A2", "Compléter des phrases", "cenaré", "cenar → cenaré (je dînerai)",
     "Yo ___ en casa el jueves 24. (cenar)", instr="Compléter", size=20.5, gap=10)
a.ex("A2", "Compléter des phrases", "escribiremos", "escribir → escribiremos (nous écrirons)",
     "Nosotros ___ a los Reyes esta semana. (escribir)", instr="Compléter", size=20.5, gap=10)
a.ex("A2", "Choix multiple", "B", "Le futur de tener est irrégulier : tendré",
     "¿Cuál es el futuro de «tener»? A. Tenaré · B. Tendré · C. Tengo", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1850, tag="P7-b1")
b.head("B1　COMPARTIR Y PEDIR", 24)
b.para("«Compartir» es repartir con otros: «Comparto un décimo con mi hermana», «compartimos la mesa el jueves», «comparten los gastos». Con «con» decimos con quién; sin «con», compartimos la alegría. Y «tocar» es ganar: «Nos ha tocado la pedrea».", 21.5)
b.para("Para pedir a los Reyes, el condicional de cortesía de la carta: «Queridos Reyes: este año he sido bueno. Me gustaría un libro y una bufanda. ¡Gracias!». «Me gustaría» pide sin exigir: es la fórmula de las cartas y de las tiendas.", 21.5)
b.para("Ojo con «gustar»: «Me gusta el roscón» habla de hoy; «me gustaría un libro» pide para el futuro. En la carta a los Reyes manda la segunda.", 21.5)
b.bridge("compartir con + personne = partager avec quelqu’un ; me gustaría + nom = je voudrais (conditionnel de politesse).")
b.ex("B1", "Compléter des phrases", "comparto", "compartir → comparto (je partage)",
     "Yo ___ un décimo con mi hermana. (compartir)", instr="Compléter", size=20.5, gap=10)
b.ex("B1", "Compléter des phrases", "gustaría", "me gustaría = je voudrais",
     "Queridos Reyes: me ___ un libro. (gustar)", instr="Compléter", size=20.5, gap=10)
b.ex("B1", "Compléter des phrases", "toca", "tocar = gagner (nos toca)",
     "El martes 22 nos ___ el Gordo. (tocar)", instr="Compléter", size=20.5, gap=10)
b.ex("B1", "Choix multiple", "B", "corazonada = une intuition",
     "«Tengo la corazonada de que nos toca» significa... A. Tengo miedo · B. Tengo un presentimiento · C. Tengo un décimo", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1850, tag="P7-b2")
c.head("B2　CUANDO + SUBJUNTIVO", 24)
c.para("Con «cuando» y futuro, el verbo va en subjuntivo: «Cuando se sortee El Gordo, llamaré a mi hermana». No decimos «cuando se sorteará». Lo mismo con el Parlamento: «Cuando se constituyan las Cortes, empezará otra etapa». El futuro está en la segunda parte; «cuando» pide subjuntivo.", 21.5)
c.para("Y para hablar de probabilidad sin prometer: «Es probable que toque la pedrea» es posible, pero «es seguro que toca el Gordo» no lo puede decir nadie: la probabilidad es de 1 entre 100.000. «Quizá» también pide subjuntivo: «Quizá nos toque algo».", 21.5)
c.para("La misma lógica vale para «hasta que» y «en cuanto»: «En cuanto se constituyan las Cortes, empezará la ronda de consultas». Son conectores de tiempo que miran al futuro y piden subjuntivo.", 21.5)
c.bridge("cuando + futur prend le subjonctif ; es probable que et quizá aussi, pour l’incertitude.")
c.ex("B2", "Compléter des phrases", "sortee", "cuando + subjonctif : sortee",
     "Cuando se ___ El Gordo, llamaré a mi hermana. (sortear)", instr="Compléter", size=20.5, gap=10)
c.ex("B2", "Compléter des phrases", "constituyan", "cuando + subjonctif : constituyan",
     "Cuando se ___ las Cortes, empezará otra etapa. (constituir)", instr="Compléter", size=20.5, gap=10)
c.ex("B2", "Compléter des phrases", "toque", "es probable que + subjonctif : toque",
     "Es probable que nos ___ la pedrea. (tocar)", instr="Compléter", size=20.5, gap=10)
c.ex("B2", "Choix multiple", "B", "Probabilité de 1 sur 100 000 : jamais es seguro",
     "La probabilidad de El Gordo es de... A. 1 entre 205 · B. 1 entre 100.000 · C. 1 entre 1.807", size=20.5, gap=10)
c.end_report()

bx = COLX[3]
image(p, "book_hours.jpg", bx, 200, CW, 120)
cy3 = caption(p, bx, 320, CW, "Un libro de horas medieval: letras decoradas que abrían la oración.",
              "Manuscrito medieval — dominio público")
errs = [
    ("«He compartir un décimo.»", "→ «He compartido un décimo.»", "Après he vient le participe passé."),
    ("«El sorteo es en diciembre 22.»", "→ «El sorteo es el 22 de diciembre.»", "Dates : el 22 de diciembre."),
    ("«Cuando se sorteará El Gordo.»", "→ «Cuando se sortee El Gordo.»", "cuando + futur : subjonctif."),
    ("«Comparto el décimo a mi hermana.»", "→ «Comparto el décimo con mi hermana.»", "compartir con + personne."),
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
p.text(bx + 22, yy3 + 26, "ERRORES TÍPICOS　Erreurs", 23, "sans", True, OLIVE)
yy3 += 44
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 17, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 17, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 16, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 4
wy = ey0 + eh + 16
wt = "« compartir » es repartir con otros: un décimo, una mesa, una alegría. El lema de este año lo dice todo: «Compartir nos da la vida»."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("compartir = partager : un billet acheté ensemble, un repas, une joie.", "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PALABRA　Mot de la semaine", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "compartir = partager : un billet acheté ensemble, un repas, une joie.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 16
lt = "«¡Hola! Soy Marta, estudio español en Pekín. Comparto un décimo con mi hermana y el martes veré el sorteo por internet. ¡Feliz Navidad!» — Marta （ejemplo, escrito por la redacción）"
ld = "Nota de la redacción: sin cartas reales al cierre, publicamos este ejemplo; la promesa pasa al VOL.10. ¡Escríbenos!"
ldcn = "Aucune vraie lettre reçue avant le bouclage : ce numéro publie un exemple, et la promesse passe au VOL.10."
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(ld, "serif", False, 20, CW - 44)) * 29 + 10 + len(wrap(ldcn, "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "CARTAS DE LOS LECTORES", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, ld, 20, "serif", False, GREY, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, ldcn, 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

fy = ly + lh + 20
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "FRASES DE LA SEMANA　Phrases de la semaine (citées de ce numéro)", 27, "sans", True, OLIVE)
quotes = [
    ("«El Gordo deja 400.000 euros por décimo.»", "El Gordo rapporte 400 000 euros par billet.", "Página 1"),
    ("«Compartir nos da la vida: es el lema del anuncio de este año.»", "Partager nous donne la vie : c’est le slogan de la publicité de cette année.", "Página 1"),
    ("«El viernes 25, Navidad, es fiesta en toda España.»", "Le vendredi 25 décembre, Noël, est férié dans toute l’Espagne.", "Página 2"),
    ("«El anuncio de la Lotería de Navidad se estrenó el 6 de noviembre y se llama «Corazonada».»", "La publicité de la loterie de Noël a été lancée le 6 novembre ; elle s’appelle Corazonada.", "Página 3"),
    ("«La jornada 17 es la última del año.»", "La 17e journée est la dernière de l’année.", "Página 4"),
    ("«El volumen 1 se estrenó el 26 de noviembre y llegó a colapsar temporalmente la plataforma.»", "Le volume 1 est sorti le 26 novembre ; la plateforme a brièvement planté.", "Página 5"),
    ("«Para presidir en la primera votación hacen falta 176 votos, la mayoría absoluta de 350.»", "Pour présider au premier tour, il faut 176 voix, la majorité absolue de 350.", "Página 6"),
    ("«El Gordo, 400.000 euros, deja 328.000 en mano.»", "El Gordo, 400 000 euros, laisse 328 000 euros en main.", "Página 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 60 + (i % 4) * 108
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = fy + 60 + 3 * 108 + 95 + 20
p.rect(MX, py, RIGHT - MX, 96, fill=CLOTH)
p.text(MX + 28, py + 40, "LA PRÓXIMA SEMANA　La semaine prochaine (VOL.10)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 76, "El lunes 28, los Inocentes; el jueves 31, Nochevieja y la San Silvestre Vallecana; el 2 de enero vuelve la Liga y el 5, la cabalgata de Reyes. Y tus cartas. ¡Hasta el lunes!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lengua.svg")
print("P7 saved, exercises so far:", len(REG))
