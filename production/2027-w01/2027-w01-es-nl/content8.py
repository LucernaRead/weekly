# -*- coding: utf-8 -*-
# 2027-w01 ES core (VOL.11) — P8: 38 exercises + registry-generated answers.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　Oefeningen + antwoorden", "La Lucerna", "Pagina 8　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "dinsdag: de optocht",
     "El martes 5, España ___ la cabalgata. (A. celebra · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "B", "woensdag eten we roscón",
     "El miércoles comemos ___. (A. uvas · B. roscón)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "Alcoy is de oudste",
     "La cabalgata de Alcoy ___ la más antigua. (A. es · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "beker van dinsdag tot donderdag",
     "La Copa ___ del martes al jueves. (A. se juega · B. canta)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "El Niño: trekking op woensdag",
     "El Niño ___ el miércoles a las 12:00. (A. se sortea · B. baja)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "brief aan de Drie Koningen",
     "Mucha gente ___ la carta a los Reyes. (A. escribe · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "donderdag naar de uitverkoop",
     "El jueves ___ a las rebajas con la lista. (A. vamos · B. cantamos números)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "B", "weer naar school op 11 januari",
     "La vuelta al cole en Madrid ___ el lunes 11. (A. duerme · B. es)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Meerkeuze", "A", "cabalgata op dinsdag 5 januari",
     "La cabalgata central es el... A. martes 5 · B. lunes 4 · C. jueves 7", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "B", "vertrek om 18:00",
     "La cabalgata sale a las... A. 12:00 · B. 18:00 · C. 21:00", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "C", "Driekoningen op woensdag 6 januari",
     "El Día de Reyes es el... A. martes 5 · B. jueves 7 · C. miércoles 6", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Alcoy onafgebroken sinds 1885",
     "La cabalgata de Alcoy se celebra desde... A. 1885 · B. 1866 sin parar · C. 1924", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "C", "hoofdprijs El Niño: 200.000 euro",
     "El primer premio del Niño es de... A. 75.000 euros · B. 20 euros · C. 200.000 euros", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "El Niño: 20 euro per lot",
     "El décimo del Niño cuesta... A. 20 euros · B. 31 euros · C. 200 euros", size=15.5, gap=1)
f.ex("B2", "Meerkeuze", "B", "vorige prijs = laagste van 30 dagen",
     "El precio anterior es el más bajo de... A. 7 días · B. 30 días · C. 3 meses", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Europa–Real Madrid wo. 21:00",
     "El Europa–Real Madrid es el miércoles a las... A. 21:00 · B. 16:30 · C. 19:00", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Alcoy: el martes 5 verá la cabalgata más antigua y el miércoles comerá roscón. Diego vive en Madrid: el martes verá las carrozas en la Castellana y el jueves irá a las rebajas con su lista. Los dos escribirán la carta a los Reyes.", 16.5, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "A", "Lucía ziet dinsdag de optocht in Alcoy",
     "¿Quién ve la cabalgata más antigua? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "B", "Diego gaat donderdag naar de uitverkoop",
     "El jueves 7, Diego... A. come roscón en Alcoy · B. va a las rebajas · C. duerme", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "allebei schrijven ze aan de Koningen",
     "Los dos escriben... A. la carta a los Reyes · B. la lista de la compra · C. un derbi", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "B", "titel: twee steden, één Driekoningen",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un Día de Reyes» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Zinnen bouwen", "El martes sale la cabalgata.", "tijd vooraan, werkwoord tweede",
     "el martes / sale / la cabalgata → ___", instr="Zinnen bouwen", size=15.5, gap=1)
f.ex("A2", "Zinnen bouwen", "Tres Reyes, tres carrozas.", "twee delen naast elkaar",
     "tres Reyes / tres carrozas → ___", instr="Zinnen bouwen", size=15.5, gap=1)
f.ex("B1", "Zinnen bouwen", "El jueves empiezan las rebajas.", "tijd vooraan",
     "el jueves / empiezan / las rebajas → ___", instr="Zinnen bouwen", size=15.5, gap=1)
f.ex("B1", "Zinnen bouwen", "¿A qué hora sale la cabalgata?", "vraagwoord vooraan",
     "¿ / a qué hora / sale / la cabalgata / ? → ___", instr="Zinnen bouwen", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Vertalen", "Elke koning zwaait vanuit zijn eigen praalwagen.", "vergelijk met de tekst",
     "Cada Rey saluda desde su carroza. → ___", instr="Vertalen", size=15.5, gap=1)
f.ex("A2", "Vertalen", "De Driekoningenweek begint met een brief.", "vergelijk met de tekst",
     "La semana de Reyes empieza con una carta. → ___", instr="Vertalen", size=15.5, gap=1)
f.ex("B1", "Vertalen", "El primer premio es de 200.000 euros.", "primer premio = hoofdprijs",
     "De hoofdprijs is 200.000 euro. → ___", instr="Vertalen", size=15.5, gap=1)
f.ex("B2", "Vertalen", "Leer enero es leer qué cifra es ley.", "cifra = cijfer",
     "Januari lezen is zien welk cijfer wet is. → ___", instr="Vertalen", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "Woorden koppelen",
            ["la carroza", "el roscón", "el décimo", "la rebaja"],
            ["el descuento de enero en las tiendas",
             "el vehículo decorado del desfile",
             "el bollo en forma de anillo de Reyes",
             "la décima parte de un billete de lotería"],
            ["b", "c", "d", "a"],
            ["carroza = praalwagen b", "roscón = koningstaart c", "décimo = een tiende lot d", "rebaja = korting a"])
f.head("G　EN LA TIENDA", 22, OLIVE, 5)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "roscón = koningstaart",
     "— Buenos días, quiero un ___ de nata. (A. roscón · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "hoeveel kost het?",
     "— ¿Cuánto ___ el roscón mediano? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "optocht op 5 januari",
     "— La cabalgata es el martes ___. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "¿dónde está la plaza? = waar is het plein?",
     "— ¿Dónde está la ___ de Cibeles? (A. plaza · B. Liga)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "hoe laat gaat de winkel open?",
     "— ¿A qué hora ___ la tienda el jueves? (A. abre · B. corre)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Schrijfopdracht (niet één juist antwoord); voorbeeldtekst hieronder.")
f.ex("B1", "Schrijven", "(open opdracht, voorbeeld hieronder)", "voorbeeld in deel H van deze pagina",
     "«Mi carta a los Reyes» o una tarde de cabalgata. Escribe 80–100 palabras.", instr="Schrijven", size=15.5, gap=1)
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
p.text(MX, 1302, "RESPUESTAS　ANTWOORDEN — geordend per pagina, zoek het nummer", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Bij elk antwoord één zin uitleg　✓ = voorbeeldopdracht", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schrijven":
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
