# -*- coding: utf-8 -*-
# W52 ES core (VOL.9) — P8: 38 exercises + registry-generated answers.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　Exercises and answers", "La Lucerna", "Page 8　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "Cloze choice", "A", "The Christmas lottery is drawn on Tuesday",
     "El martes, El Gordo ___ en el Teatro Real. (A. se sortea · B. se duerme)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "B", "Sharing gives us life",
     "Compartir nos ___ la vida. (A. quita · B. da)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "The new Cortes sit on Wednesday",
     "Las Cortes ___ el miércoles 23. (A. se constituyen · B. se duermen)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "The league rests at Christmas",
     "La Liga ___ en Navidad. (A. descansa · B. canta)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "Christmas food prices are rising",
     "La mesa de Navidad ___ un 8,6 %. (A. sube · B. baja)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "Second-hand presents are popular",
     "Mucha gente ___ regalos de segunda mano. (A. prepara · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "Christmas Eve dinner at home",
     "El jueves ___ en casa con la familia. (A. cenamos · B. cantamos los números)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "B", "Stranger Things returns on 25 December",
     "«Stranger Things» ___ el 25 de diciembre. (A. duerme · B. vuelve)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Multiple choice", "A", "El Gordo is drawn on Tuesday 22 December",
     "El Gordo se sortea el... A. martes 22 · B. lunes 21 · C. viernes 25", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "B", "The new Cortes sit on Wednesday 23 at 10:00",
     "Las Cortes se constituyen el... A. martes 22 · B. miércoles 23 · C. jueves 24", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "C", "Christmas Eve is Thursday 24",
     "Nochebuena es el... A. martes 22 · B. miércoles 23 · C. jueves 24", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Salamanca run on Sunday 27",
     "La San Silvestre Salmantina es el... A. domingo 27 · B. jueves 31 · C. lunes 21", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "C", "An absolute majority is 176 votes",
     "La mayoría absoluta son... A. 350 votos · B. 174 votos · C. 176 votos", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "One ticket costs 20 euros",
     "El décimo cuesta... A. 20 euros · B. 22 euros · C. 205 euros", size=15.5, gap=1)
f.ex("B2", "Multiple choice", "B", "El Gordo leaves 328,000 euros after tax",
     "El Gordo deja en mano... A. 400.000 euros · B. 328.000 euros · C. 72.000 euros", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "56% are considering giving second-hand presents",
     "Se plantea regalar de segunda mano el... A. 56 % · B. 24,6 % · C. 7,7 %", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Bilbao: el lunes 21 irá a la feria de Santo Tomás y el jueves 24 cenará en casa. Diego vive en Madrid: el martes 22 escuchará El Gordo y el viernes 25 verá «Stranger Things». Los dos comparten un décimo con su familia.", 16.5, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "A", "Lucía goes to Santo Tomás on Monday",
     "¿Quién va a Santo Tomás el lunes? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "B", "Diego listens to the draw on Tuesday",
     "El martes 22, Diego... A. cena en casa · B. escucha El Gordo · C. duerme", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "Both share a ticket with their family",
     "Los dos comparten... A. un décimo · B. una entrada · C. un roscón", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "B", "The title sums up two cities, one Christmas week",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, una Navidad» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Sentence building", "El martes se sortea El Gordo.", "Time first, verb second",
     "el martes / se sortea / El Gordo → ___", instr="Build the sentence", size=15.5, gap=1)
f.ex("A2", "Sentence building", "Compartir nos da la vida.", "Subject + verb + object",
     "compartir / nos da / la vida → ___", instr="Build the sentence", size=15.5, gap=1)
f.ex("B1", "Sentence building", "El miércoles se constituyen las Cortes.", "Time first",
     "el miércoles / se constituyen / las Cortes → ___", instr="Build the sentence", size=15.5, gap=1)
f.ex("B1", "Sentence building", "¿A qué hora empieza el sorteo?", "The question word comes first",
     "¿ / a qué hora / empieza / el sorteo / ? → ___", instr="Build the sentence", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Translation", "Sharing gives us life.", "As in the article",
     "Compartir nos da la vida. → ___", instr="Translate", size=15.5, gap=1)
f.ex("A2", "Translation", "On Wednesday the new Cortes are constituted.", "As in the article",
     "El miércoles se constituyen las Cortes. → ___", instr="Translate", size=15.5, gap=1)
f.ex("B1", "Translation", "La mesa de Navidad sube un 8,6 %.", "mesa de Navidad = the Christmas table",
     "The Christmas table is up 8.6% on average. → ___", instr="Translate", size=15.5, gap=1)
f.ex("B2", "Translation", "Sin la mayoría absoluta, hay que pactar.", "hay que = one must",
     "Without an absolute majority, you have to negotiate. → ___", instr="Translate", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "Vocabulary matching",
            ["compartir", "la corazonada", "la proclamación", "el parón"],
            ["la pausa de la Liga en Navidad",
             "repartir algo con otros",
             "un presentimiento, con el corazón dentro",
             "la declaración oficial de los electos"],
            ["b", "c", "d", "a"],
            ["compartir = to share, b", "corazonada = a hunch, c", "proclamación = proclamation, d", "parón = the break, a"])
f.head("G　EN LA ADMINISTRACIÓN", 22, OLIVE, 5)
f.ex("B1", "Cloze choice", "A", "un décimo = one lottery ticket",
     "— Buenos días, quiero un ___ de El Gordo. (A. décimo · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "20 euros a ticket",
     "— ¿Cuánto ___? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "The draw is on 22 December",
     "— El sorteo es el martes ___. (A. 22 · B. 23)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "¿dónde está el mercado? = where is the market?",
     "— ¿Dónde está el ___ de Navidad? (A. mercado · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "¿a qué hora cierra la administración? = when does it close?",
     "— ¿A qué hora ___ la administración? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Writing task (no single right answer); model text below.")
f.ex("B1", "Writing", "(open task; model text below)", "See the model text in section H on this page (89 words)",
     "«Mi Navidad en casa» o una carta a los Reyes. Escribe 80–100 palabras.", instr="Write", size=15.5, gap=1)
MODELO = ("Queridos Reyes: este año he estudiado mucho español y he compartido un décimo "
          "con mi hermana. El martes escucharé El Gordo con la familia y el jueves cenaré "
          "en casa, en Nochebuena. El viernes veré una película y el domingo correré una "
          "carrera pequeña con mis amigos. Me gustaría un libro de segunda mano, una "
          "bufanda roja y tiempo para leer en enero. También pido salud para mi familia "
          "y una mesa grande para compartir con toda mi familia en enero. ¡Gracias, queridos Reyes, y feliz Navidad para todos!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

iy8 = f.y + 24
ih8 = 100
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú tu carta a los Reyes.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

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
