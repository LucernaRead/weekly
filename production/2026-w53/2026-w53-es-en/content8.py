# -*- coding: utf-8 -*-
# W53 ES core (VOL.10) — P8: 38 exercises + registry-generated answers.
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
f.ex("B1", "Cloze choice", "A", "Joke day on Monday",
     "El lunes 28, España ___ bromas. (A. gasta · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "B", "Twelve grapes",
     "El jueves comemos doce ___. (A. campanas · B. uvas)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "Holy Door opens Thursday",
     "La Puerta Santa ___ el jueves. (A. se abre · B. se duerme)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "League returns Saturday",
     "La Liga ___ el sábado 2. (A. vuelve · B. canta)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "Minimum wage rises",
     "El salario mínimo ___ a 1.286 euros. (A. sube · B. baja)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "Write three resolutions",
     "Mucha gente ___ tres propósitos. (A. escribe · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "Thursday dinner with family",
     "El jueves ___ en casa con la familia. (A. cenamos · B. cantamos números)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "B", "Parade on 5 January",
     "La cabalgata ___ el 5 de enero. (A. duerme · B. sale)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Multiple choice", "A", "Nochevieja: Thu 31 Dec",
     "Nochevieja es el... A. jueves 31 · B. lunes 28 · C. viernes 1", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "B", "Holy Door opens at 11:30",
     "La Puerta Santa se abre a las... A. 9:00 · B. 11:30 · C. 21:00", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "C", "Inocentes: Mon 28 Dec",
     "Los Inocentes son el... A. jueves 31 · B. sábado 2 · C. lunes 28", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Vallecana: 10 kilometres",
     "La San Silvestre Vallecana es de... A. 10 kilómetros · B. 42 kilómetros · C. 7 kilómetros", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "C", "Minimum wage: 1,286 euros",
     "El salario mínimo es de... A. 1.221 euros · B. 20 euros · C. 1.286 euros", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "El Niño ticket: 20 euros",
     "El décimo del Niño cuesta... A. 20 euros · B. 31 euros · C. 205 euros", size=15.5, gap=1)
f.ex("B2", "Multiple choice", "B", "Pensions +3.5%",
     "Las pensiones suben un... A. 5,3 % · B. 3,5 % · C. 4,0 %", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Barcelona derby: Sat 21:00",
     "El Espanyol–Barcelona es el sábado a las... A. 21:00 · B. 14:00 · C. 16:15", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Santiago: el jueves 31 verá la Puerta Santa y por la noche comerá doce uvas. Diego vive en Madrid: el jueves correrá la San Silvestre y el sábado verá el derbi de Barcelona en la tele. Los dos brindarán por 2027.", 16.5, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "A", "Lucía sees the Holy Door",
     "¿Quién ve la Puerta Santa el jueves? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "B", "Diego runs the San Silvestre",
     "El jueves 31, Diego... A. cena en Santiago · B. corre la San Silvestre · C. duerme", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "Both toast 2027",
     "Los dos brindan por... A. 2027 · B. la Liga · C. las rebajas", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "B", "Title: two cities, one New Year",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un Año Nuevo» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Sentence building", "El jueves se abre la Puerta Santa.", "Time first, verb second",
     "el jueves / se abre / la Puerta Santa → ___", instr="Build the sentence", size=15.5, gap=1)
f.ex("A2", "Sentence building", "Doce uvas, doce meses.", "Two phrases side by side",
     "doce uvas / doce meses → ___", instr="Build the sentence", size=15.5, gap=1)
f.ex("B1", "Sentence building", "El sábado vuelve la Liga.", "Time first",
     "el sábado / vuelve / la Liga → ___", instr="Build the sentence", size=15.5, gap=1)
f.ex("B1", "Sentence building", "¿A qué hora suenan las campanadas?", "Question word first",
     "¿ / a qué hora / suenan / las campanadas / ? → ___", instr="Build the sentence", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Translation", "One grape for each stroke of the bell.", "As in the text",
     "Una uva por cada campanada. → ___", instr="Translate", size=15.5, gap=1)
f.ex("A2", "Translation", "On Thursday the Holy Door opens.", "As in the text",
     "El jueves se abre la Puerta Santa. → ___", instr="Translate", size=15.5, gap=1)
f.ex("B1", "Translation", "El salario mínimo sube a 1.286 euros.", "salario mínimo = minimum wage",
     "The minimum wage rises to 1,286 euros. → ___", instr="Translate", size=15.5, gap=1)
f.ex("B2", "Translation", "Adelantado no es definitivo.", "adelantado = flash, provisional",
     "The flash figure is not the final one. → ___", instr="Translate", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "Vocabulary matching",
            ["la campanada", "la inocentada", "el propósito", "la rebaja"],
            ["el descuento de enero en las tiendas",
             "cada golpe de la campana del reloj",
             "una broma del 28 de diciembre",
             "lo que quieres hacer en 2027"],
            ["b", "c", "d", "a"],
            ["campanada = bell stroke b", "inocentada = joke c", "propósito = resolution d", "rebaja = discount a"])
f.head("G　EN LA TIENDA", 22, OLIVE, 5)
f.ex("B1", "Cloze choice", "A", "uvas = grapes",
     "— Buenos días, quiero doce ___ para el jueves. (A. uvas · B. derbis)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "How much does it cost?",
     "— ¿Cuánto ___ el kilo de Aledo? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "Parade on 5 January",
     "— La cabalgata es el martes ___. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "Where is the Puerta del Sol?",
     "— ¿Dónde está la ___ del Sol? (A. Puerta · B. Liga)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "What time does it close?",
     "— ¿A qué hora ___ la tienda el 31? (A. cierra · B. corre)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Writing task (no single right answer); model text below.")
f.ex("B1", "Writing", "(open task; model text below)", "Model text in section H",
     "«Mi Año Nuevo» o tres propósitos para 2027. Escribe 80–100 palabras.", instr="Write", size=15.5, gap=1)
MODELO = ("El jueves 31 cenaré en casa con mi familia y prepararé doce uvas para cada "
          "persona. A medianoche escucharé las campanadas, comeré una uva por cada golpe "
          "y brindaré por 2027. El viernes descansaré y el sábado veré el derbi en la "
          "televisión con mis amigos. Mis tres propósitos son pequeños: leeré en español "
          "cada domingo, correré dos días por semana y ahorraré diez euros cada viernes. "
          "También quiero escribir una carta a los Reyes y ver la cabalgata el 5 de enero.")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

iy8 = f.y + 24
ih8 = 100
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú tus propósitos de 2027.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPUESTAS　Answers — by page, find your number", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "One short note per answer　✓ = model text", 19.5, "sans", False, GREY, anchor="end")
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
