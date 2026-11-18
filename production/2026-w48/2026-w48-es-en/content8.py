# -*- coding: utf-8 -*-
# W48 ES core (VOL.5) — P8: 38 exercises + registry-generated answers. Dash style, as W47.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · EJERCICIOS Y RESPUESTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　Exercises and answers", "La Lucerna", "Page 8　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "Cloze choice", "A", "las luces brillan = the lights shine",
     "El lunes, las luces de Navidad ___ en Madrid. (A. brillan · B. duermen)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "B", "termina la campaña = the campaign ends",
     "La campaña ___ el viernes 27. (A. empieza · B. termina)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "RTVE debate at 22:00",
     "El debate de RTVE es a las ___. (A. 22:00 · B. 9:00)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "B", "el voto por correo se envía hasta el miércoles 25",
     "El voto por correo se envía hasta el ___. (A. lunes 23 · B. miércoles 25)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "la Champions empieza = the Champions League kicks off",
     "La Champions ___ el martes 24. (A. empieza · B. termina)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "B", "Black Friday is on Friday",
     "El Black Friday es el ___. (A. domingo · B. viernes)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "el Adviento es tiempo de espera = Advent is a time of waiting",
     "El Adviento es el tiempo de ___. (A. la espera · B. el verano)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "Spain votes on Sunday 29",
     "El domingo 29, España ___. (A. vota · B. duerme)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Multiple choice", "A", "The campaign ends on Friday 27 November",
     "La campaña electoral termina el... A. viernes 27 · B. lunes 23 · C. domingo 29", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "B", "Advent starts on Sunday 29 November",
     "El Adviento empieza el... A. viernes 27 · B. domingo 29 · C. lunes 23", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "Postal votes must be sent by the 25th at the latest",
     "El voto por correo se envía hasta... A. miércoles 25 · B. viernes 27 · C. sábado 28", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "C", "Real Madrid–PSV, Tuesday 21:00",
     "El Real Madrid–PSV es el martes a las... A. 14:00 · B. 18:45 · C. 21:00", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "B", "Black Friday, Friday 27 November",
     "El Black Friday es el... A. domingo 29 · B. viernes 27 · C. lunes 23", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "C", "The absolute majority is 176 seats",
     "La mayoría absoluta son... A. 350 escaños · B. 174 escaños · C. 176 escaños", size=15.5, gap=1)
f.ex("B2", "Multiple choice", "B", "No polls published 24–28 November",
     "No se publican encuestas del... A. 23 al 25 · B. 24 al 28 · C. 13 al 15", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "C", "Champions League matchday 5, 24–25 November",
     "La jornada 5 de la Champions es el... A. 20–21 · B. 29–30 · C. 24–25", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Sevilla: el domingo 29 vota por la mañana y por la tarde enciende la primera vela de Adviento. Diego vive en Madrid: el viernes 27 compra un libro en el Black Friday y el martes 24 ve el Real Madrid–PSV en el Bernabéu. Los dos leen los programas antes de votar el 29.", 16.5, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "A", "Lucía votes on Sunday morning",
     "¿Quién vota el domingo por la mañana? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "B", "Diego buys a book on Friday",
     "El viernes 27, Diego... A. vota · B. compra un libro · C. duerme", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "Both read the manifestos before voting",
     "Antes de votar, los dos... A. leen los programas · B. ven «Infamia» · C. viajan a Praga", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "B", "The title covers two cities and one Sunday",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un domingo» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Sentence building", "El domingo votamos en España.", "Time first, verb second",
     "el domingo / votamos / en España → ___", instr="Build the sentence", size=15.5, gap=1)
f.ex("A2", "Sentence building", "El martes vemos la Champions.", "Time first",
     "el martes / vemos / la Champions → ___", instr="Build the sentence", size=15.5, gap=1)
f.ex("B1", "Sentence building", "El viernes compramos con cabeza.", "Subject + verb + manner",
     "el viernes / compramos / con cabeza → ___", instr="Build the sentence", size=15.5, gap=1)
f.ex("B1", "Sentence building", "¿A qué hora empieza el escrutinio?", "Question word first",
     "¿ / a qué hora / empieza / el escrutinio / ? → ___", instr="Build the sentence", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Translation", "Sunday is voting day.", "Compare with the original.",
     "El domingo es el día de votar. → ___", instr="Translate", size=15.5, gap=1)
f.ex("A2", "Translation", "On Friday we buy a book.", "Compare with the original.",
     "El viernes compramos un libro. → ___", instr="Translate", size=15.5, gap=1)
f.ex("B1", "Translation", "El voto por correo se envía hasta el miércoles 25.", "enviar hasta el miércoles 25",
     "The postal vote must be sent by Wednesday 25. → ___", instr="Translate", size=15.5, gap=1)
f.ex("B2", "Translation", "Cada escaño tiene que contar.", "tener que = must",
     "Every seat has to count. → ___", instr="Translate", size=15.5, gap=1)
f.head("F　LAS PALABRAS DEL 29N", 22, OLIVE, 5)
f.match_set("B2", "Vocabulary matching",
            ["el escrutinio", "el escaño", "la mayoría", "el pacto"],
            ["un acuerdo entre partidos",
             "el recuento de los votos",
             "un asiento en el Congreso",
             "más de la mitad de los votos"],
            ["b", "c", "d", "a"],
            ["escrutinio = vote count b", "escaño = seat c", "mayoría = majority d", "pacto = pact a"],
            instr="Match word to definition")
f.head("G　DIÁLOGO EN EL COLEGIO", 22, OLIVE, 5)
f.ex("B1", "Cloze choice", "A", "vengo a votar = I have come to vote",
     "— Buenos días, vengo a ___. (A. votar · B. cantar)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "documento de identidad = identity card",
     "— ¿Tiene su documento de ___? (A. identidad · B. puente)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "¿dónde está la urna? Where is the ballot box?",
     "— ¿Dónde está la ___? (A. urna · B. guitarra)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "la papeleta va en el sobre = the ballot goes in the envelope",
     "— La papeleta va en el ___. (A. sobre · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "¿a qué hora cierra el colegio? What time does it close?",
     "— ¿A qué hora ___ el colegio? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Writing task; model text (99 words) below.")
f.ex("B1", "Writing", "(open question — the model text follows)", "See the model text in section H on this page (99 words)",
     "«¿Qué harías tú en la última semana de campaña?» Escribe 80–100 palabras: tu lunes 23, tu viernes 27 y tu voto del 29.", instr="Write", size=15.5, gap=1)
MODELO = ("Vivo en Madrid, y el domingo 29 voto por primera vez: envío el voto por correo hasta el miércoles 25. "
          "El lunes 23 veo el debate de los ocho portavoces en RTVE, a las 22:00. "
          "El martes 24, Champions: el Real Madrid recibe al PSV en el Bernabéu. "
          "El viernes 27 es el Black Friday: compro un libro, con cabeza, y comparo precios. "
          "El sábado 28, silencio: jornada de reflexión. "
          "El domingo 29, además de votar, enciendo la primera vela de Adviento, la morada de la esperanza. "
          "Yo leo los programas con calma y preparo mi voto. "
          "¡Qué semana!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

# ---- P8 image: swan pen, in the free space of the last exercise column ----
iy8 = f.y + 24
ih8 = 240
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: esta página es para escribir. El texto modelo de arriba tiene 99 palabras: tu texto, entre 80 y 100.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

# ================= RESPUESTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPUESTAS　Answer key — arranged by page; just find the number", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "One short English note per item　✓ marks the writing task", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Writing":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-ejercicios.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("MODELO words:", len(MODELO.split()))
