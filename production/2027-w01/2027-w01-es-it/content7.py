# -*- coding: utf-8 -*-
# 2027-w01 ES core (VOL.11) — P7 language focus. Golden sentences verbatim from P1-P6.
# Readers' letters: no real letters received; editor example + disclosure, promise to VOL.12.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 7
p = BSPage4()
p.band("LENGUA　Lingua", "La Lucerna", "Focus lingua　Tres niveles, tres herramientas　Tre livelli, tre strumenti")

a = Flow(p, [(COLX[0], CW)], 200, 1850, tag="P7-a2")
a.head("A2　IR A + INFINITIVO", 24)
a.para("Para hablar de planes de esta semana, «ir a + infinitivo»: «El martes voy a ver la cabalgata» y «el miércoles vamos a comer roscón». Se conjuga «ir» — voy, vas, va, vamos, vais, van — y el otro verbo queda en infinitivo: «Los niños van a abrir los regalos».", 21.5)
a.para("Ojo: la «a» no se pierde. No decimos «voy ver la cabalgata», sino «voy a ver la cabalgata». Y con fecha suena natural: «El jueves voy a cambiar el regalo».", 21.5)
a.para("También sirve para la vuelta al cole: «El lunes 11 voy a volver a clase» y «el viernes 8 vamos a empezar el trimestre». Si el plan es un propósito de todo el año, el futuro simple también vale: «En 2027 leeré cada domingo».", 21.5)
a.bridge("ir a + infinito = stare per fare (piano vicino); ir: voy/vas/va/vamos/vais/van.")
a.ex("A2", "Completare frasi", "voy", "voy a + infinito (io sto per)",
     "El martes yo ___ a ver la cabalgata. (ir)", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Completare frasi", "vamos", "vamos a + infinito (noi stiamo per)",
     "El miércoles nosotros ___ a comer roscón. (ir)", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Completare frasi", "van", "van a + infinito (loro stanno per)",
     "Los niños ___ a abrir los regalos. (ir)", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Scelta multipla", "B", "ir a + infinito: la a non cade",
     "¿Cuál es correcta? A. Voy ver la cabalgata · B. Voy a ver la cabalgata · C. Voy de ver", size=20.5, gap=10)
a.end_report()

b = Flow(p, [(COLX[1], CW)], 200, 1850, tag="P7-b1")
b.head("B1　CARROZA Y CARTA", 24)
b.para("«Carroza» es el vehículo grande y decorado del desfile: «Cada Rey saluda desde su carroza». «Paje» es el ayudante que lanza caramelos y recoge cartas. Y «roscón» es el bollo en forma de anillo del Día de Reyes, con su haba y su figurita.", 21.5)
b.para("Para pedir a los Reyes, el condicional de cortesía de la carta: «Queridos Reyes: este año me he portado bien. Me gustaría un libro y una bufanda. ¡Gracias!». «Me gustaría» pide sin exigir: es la fórmula de las cartas y de las tiendas.", 21.5)
b.para("Ojo con «gustar»: «Me gusta el roscón» habla de hoy; «me gustaría un roscón de nata» pide para el miércoles. En la carta a los Reyes manda la segunda.", 21.5)
b.bridge("carroza = carro; paje = paggio; me gustaría + nome = vorrei (condizionale cortese).")
b.ex("B1", "Completare frasi", "carroza", "carroza = carro allegorico",
     "Cada Rey saluda desde su ___. (carroza)", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Completare frasi", "gustaría", "me gustaría = vorrei",
     "Queridos Reyes: me ___ un libro. (gustar)", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Completare frasi", "pajes", "pajes = paggi",
     "Los ___ lanzan caramelos a los niños. (paje)", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Scelta multipla", "B", "roscón = dolce dei Re",
     "El roscón es... A. una carroza · B. el bollo de Reyes en forma de anillo · C. una carta", size=20.5, gap=10)
b.end_report()

c = Flow(p, [(COLX[2], CW)], 200, 1850, tag="P7-b2")
c.head("B2　AUNQUE Y PARA QUE", 24)
c.para("Con «aunque» y un hecho futuro o dudoso, el verbo va en subjuntivo: «Aunque llueva el martes, la cabalgata saldrá». Si el hecho es seguro y conocido, indicativo: «Aunque es fiesta el miércoles, hay fútbol de Copa». La diferencia es certeza contra duda.", 21.5)
c.para("Y «para que» pide siempre subjuntivo, porque expresa finalidad: «Guarda el tique para que puedas cambiar el regalo» y «deja los zapatos fuera para que los Reyes los vean». El sujeto cambia: yo guardo, tú puedes.", 21.5)
c.para("La misma lógica vale para «sin que»: «No quites las etiquetas sin que lo pruebes primero». Son conectores que miran a lo que aún no ha pasado y piden subjuntivo.", 21.5)
c.bridge("aunque + incertezza: congiuntivo; para que / sin que + congiuntivo (scopo).")
c.ex("B2", "Completare frasi", "llueva", "aunque + congiuntivo llueva",
     "Aunque ___ el martes, la cabalgata saldrá. (llover)", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Completare frasi", "puedas", "para que + congiuntivo puedas",
     "Guarda el tique para que ___ cambiar el regalo. (poder)", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Completare frasi", "vean", "para que + congiuntivo vean",
     "Deja los zapatos fuera para que los Reyes los ___. (ver)", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Scelta multipla", "B", "para que + congiuntivo",
     "«Guarda el tique para que ___ cambiarlo». A. puedes · B. puedas · C. pudiste", size=20.5, gap=10)
c.end_report()

bx = COLX[3]
image(p, "book_hours.jpg", bx, 200, CW, 120)
cy3 = caption(p, bx, 320, CW, "Un libro de horas medieval: letras decoradas que abrían la oración.",
              "Manuscrito medieval — dominio público")
errs = [
    ("«Voy ver la cabalgata.»", "→ «Voy a ver la cabalgata.»", "ir a + infinito: la a non cade."),
    ("«Reyes es en enero 6.»", "→ «Reyes es el 6 de enero.»", "Data: el 6 de enero."),
    ("«Guarda el tique para que puedes cambiarlo.»", "→ «Guarda el tique para que puedas cambiarlo.»", "para que + congiuntivo."),
    ("«Me gustaría de un libro.»", "→ «Me gustaría un libro.»", "me gustaría + nome, senza preposizione."),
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
p.text(bx + 22, yy3 + 26, "ERRORES TÍPICOS　Errori tipici", 23, "sans", True, OLIVE)
yy3 += 44
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 17, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 17, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 16, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 4
wy = ey0 + eh + 16
wt = "« carroza » es el vehículo grande y decorado de un desfile. El martes habrá carrozas en cada ciudad: una para cada Rey."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("carroza = carro allegorico: uno per ogni Re.", "sans", False, 20, CW - 44)) * 29 + 42
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "LA PALABRA　La parola", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "carroza = carro allegorico: uno per ogni Re.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 16
lt = "«¡Hola! Soy Marta, estudio español en Pekín. El martes voy a ver una cabalgata en vídeo y el miércoles comeré roscón con mi familia. ¡Feliz Día de Reyes!» — Marta （ejemplo, escrito por la redacción）"
ld = "Nota de la redacción: sin cartas reales al cierre, publicamos este ejemplo; la promesa pasa al VOL.12. ¡Escríbenos!"
ldcn = "Nessuna lettera vera alla chiusura: esempio della redazione, promessa al VOL.12."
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
p.text(MX, fy + 24, "FRASES DE LA SEMANA　Frasi della settimana (parole esatte di questo numero)", 27, "sans", True, OLIVE)
quotes = [
    ("«El martes 5 de enero, los Reyes Magos llegan a Madrid.»", "Martedì 5 gennaio i Re Magi arrivano a Madrid.", "Página 1"),
    ("«El miércoles 6 de enero es el Día de Reyes, fiesta en toda España.»", "Mercoledì 6 gennaio è l'Epifania, festa in tutta la Spagna.", "Página 2"),
    ("«Cada ciudad tiene su cabalgata, pero una se lleva el título de la más antigua.»", "Ogni città ha la sua sfilata, ma la più antica è una sola.", "Página 3"),
    ("«Jugar en Reyes también es tradición: roscón al mediodía y fútbol por la tarde, con los regalos aún sin guardar.»", "Giocare all'Epifania è tradizione: dolce a mezzogiorno, calcio il pomeriggio.", "Página 4"),
    ("«La semana de Reyes empieza con una carta.»", "La settimana dei Re Magi comincia con una lettera.", "Página 5"),
    ("«Un hábito tarda semanas en quedarse; por eso el propósito bueno es el que cabe en un martes cualquiera.»", "Un'abitudine ci mette settimane: il proposito buono sta in un martedì qualunque.", "Página 5"),
    ("«Leer enero es leer qué cifra es ley, cuál es costumbre y cuál aún no existe.»", "Leggere gennaio: distinguere legge, consuetudine e numeri non ancora usciti.", "Página 6"),
    ("«El jueves 7, la otra cifra de enero: las rebajas.»", "Giovedì 7, l'altra cifra di gennaio: i saldi.", "Página 6"),
]
colw = (RIGHT - MX - GUT) // 2
for i, (q, cn, pg) in enumerate(quotes):
    cx = MX + (i // 4) * (colw + GUT)
    cyq = fy + 60 + (i % 4) * 108
    yyq = p.para(cx, cyq + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)

py = fy + 60 + 3 * 108 + 95 + 20
p.rect(MX, py, RIGHT - MX, 96, fill=CLOTH)
p.text(MX + 28, py + 40, "LA PRÓXIMA SEMANA　La prossima settimana (VOL.12)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 76, "El lunes 11, vuelta al cole en Madrid y cierre de la jornada 19; cuartos de la Copa y el IPC definitivo el jueves 14. Y tus cartas. ¡Hasta el lunes!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-lengua.svg")
print("P7 saved, exercises so far:", len(REG))
