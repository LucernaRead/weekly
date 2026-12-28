# -*- coding: utf-8 -*-
# 2027-w01 ES core (VOL.11) — P8: 38 exercises + registry-generated answers.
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
f.ex("B1", "Cloze choice", "A", "Parade on Tuesday",
     "El martes 5, España ___ la cabalgata. (A. celebra · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "B", "Roscón on Wednesday",
     "El miércoles comemos ___. (A. uvas · B. roscón)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "Alcoy, the oldest",
     "La cabalgata de Alcoy ___ la más antigua. (A. es · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "Copa, Tuesday to Thursday",
     "La Copa ___ del martes al jueves. (A. se juega · B. canta)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "El Niño draw on Wednesday",
     "El Niño ___ el miércoles a las 12:00. (A. se sortea · B. baja)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "Write to the Reyes",
     "Mucha gente ___ la carta a los Reyes. (A. escribe · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "Thursday: to the sales",
     "El jueves ___ a las rebajas con la lista. (A. vamos · B. cantamos números)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "B", "Back to school 11 Jan",
     "La vuelta al cole en Madrid ___ el lunes 11. (A. duerme · B. es)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Multiple choice", "A", "Cabalgata: Tue 5 Jan",
     "La cabalgata central es el... A. martes 5 · B. lunes 4 · C. jueves 7", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "B", "Leaves at 18:00",
     "La cabalgata sale a las... A. 12:00 · B. 18:00 · C. 21:00", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "C", "Reyes: Wed 6 Jan",
     "El Día de Reyes es el... A. martes 5 · B. jueves 7 · C. miércoles 6", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Alcoy, unbroken since 1885",
     "La cabalgata de Alcoy se celebra desde... A. 1885 · B. 1866 sin parar · C. 1924", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "C", "El Niño first prize: 200,000",
     "El primer premio del Niño es de... A. 75.000 euros · B. 20 euros · C. 200.000 euros", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "A décimo costs 20 euros",
     "El décimo del Niño cuesta... A. 20 euros · B. 31 euros · C. 200 euros", size=15.5, gap=1)
f.ex("B2", "Multiple choice", "B", "Previous price: lowest in 30 days",
     "El precio anterior es el más bajo de... A. 7 días · B. 30 días · C. 3 meses", size=15.5, gap=1)
f.ex("B1", "Multiple choice", "A", "Europa–Madrid, Wed 21:00",
     "El Europa–Real Madrid es el miércoles a las... A. 21:00 · B. 16:30 · C. 19:00", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Alcoy: el martes 5 verá la cabalgata más antigua y el miércoles comerá roscón. Diego vive en Madrid: el martes verá las carrozas en la Castellana y el jueves irá a las rebajas con su lista. Los dos escribirán la carta a los Reyes.", 16.5, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "A", "Lucía sees Alcoy on Tuesday",
     "¿Quién ve la cabalgata más antigua? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "B", "Diego goes to the sales Thu",
     "El jueves 7, Diego... A. come roscón en Alcoy · B. va a las rebajas · C. duerme", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "A", "Both write to the Reyes",
     "Los dos escriben... A. la carta a los Reyes · B. la lista de la compra · C. un derbi", size=15.5, gap=1)
f.ex("A2", "Multiple choice", "B", "Two cities, one Reyes Day",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un Día de Reyes» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Sentence building", "El martes sale la cabalgata.", "Time first, verb second",
     "el martes / sale / la cabalgata → ___", instr="Build the sentence", size=15.5, gap=1)
f.ex("A2", "Sentence building", "Tres Reyes, tres carrozas.", "Two phrases side by side",
     "tres Reyes / tres carrozas → ___", instr="Build the sentence", size=15.5, gap=1)
f.ex("B1", "Sentence building", "El jueves empiezan las rebajas.", "Time first",
     "el jueves / empiezan / las rebajas → ___", instr="Build the sentence", size=15.5, gap=1)
f.ex("B1", "Sentence building", "¿A qué hora sale la cabalgata?", "Question word first",
     "¿ / a qué hora / sale / la cabalgata / ? → ___", instr="Build the sentence", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Translation", "Each King waves from his float.", "As in the text",
     "Cada Rey saluda desde su carroza. → ___", instr="Translate", size=15.5, gap=1)
f.ex("A2", "Translation", "Reyes week begins with a letter.", "As in the text",
     "La semana de Reyes empieza con una carta. → ___", instr="Translate", size=15.5, gap=1)
f.ex("B1", "Translation", "El primer premio es de 200.000 euros.", "primer premio = first prize",
     "The first prize is 200,000 euros.→ ___", instr="Translate", size=15.5, gap=1)
f.ex("B2", "Translation", "Leer enero es leer qué cifra es ley.", "cifra = figure",
     "Reading January is telling which figure is law.→ ___", instr="Translate", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "Vocabulary matching",
            ["la carroza", "el roscón", "el décimo", "la rebaja"],
            ["el descuento de enero en las tiendas",
             "el vehículo decorado del desfile",
             "el bollo en forma de anillo de Reyes",
             "la décima parte de un billete de lotería"],
            ["b", "c", "d", "a"],
            ["carroza = float b", "roscón = Reyes cake c", "décimo = tenth of a ticket d", "rebaja = discount a"])
f.head("G　EN LA TIENDA", 22, OLIVE, 5)
f.ex("B1", "Cloze choice", "A", "roscón = Reyes cake",
     "— Buenos días, quiero un ___ de nata. (A. roscón · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "How much does it cost?",
     "— ¿Cuánto ___ el roscón mediano? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "Parade on 5 January",
     "— La cabalgata es el martes ___. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "Where is the plaza de Cibeles?",
     "— ¿Dónde está la ___ de Cibeles? (A. plaza · B. Liga)", size=15.5, gap=1)
f.ex("B1", "Cloze choice", "A", "What time does it open?",
     "— ¿A qué hora ___ la tienda el jueves? (A. abre · B. corre)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Writing task (no single right answer); model text below.")
f.ex("B1", "Writing", "(open task; model text below)", "Model text in section H",
     "«Mi carta a los Reyes» o una tarde de cabalgata. Escribe 80–100 palabras.", instr="Write", size=15.5, gap=1)
MODELO = ("Queridos Reyes Magos: este año he leído en español cada domingo y he "
          "aprendido muchas palabras nuevas. Me gustaría un libro de cuentos, una "
          "bufanda y tiempo para leer con mi familia. El martes voy a ver la cabalgata "
          "con mis amigos y voy a llevar una bolsa para los caramelos. El miércoles "
          "comeré roscón y buscaré la figurita con cuidado. Si encuentro el haba, "
          "pagaré el roscón del año que viene. ¡Gracias por venir cada enero con carrozas y caramelos para todos!")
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
p.text(MX, 1302, "RESPUESTAS　Answers — by page, find your number", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "A short note on every answer　✓ = writing task", 19.5, "sans", False, GREY, anchor="end")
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
