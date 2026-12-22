# -*- coding: utf-8 -*-
# W53 ES core (VOL.10) — P8: 38 exercises + registry-generated answers.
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
f.ex("B1", "Gatentekst (meerkeuze)", "A", "Maandag: grappendag",
     "El lunes 28, España ___ bromas. (A. gasta · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "B", "twaalf druiven",
     "El jueves comemos doce ___. (A. campanas · B. uvas)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "Deur opent donderdag",
     "La Puerta Santa ___ el jueves. (A. se abre · B. se duerme)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "Liga terug op zaterdag",
     "La Liga ___ el sábado 2. (A. vuelve · B. canta)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "Minimumloon stijgt",
     "El salario mínimo ___ a 1.286 euros. (A. sube · B. baja)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "drie voornemens schrijven",
     "Mucha gente ___ tres propósitos. (A. escribe · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "Donderdagavond met de familie",
     "El jueves ___ en casa con la familia. (A. cenamos · B. cantamos números)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "B", "Optocht op 5 januari",
     "La cabalgata ___ el 5 de enero. (A. duerme · B. sale)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Meerkeuze", "A", "Nochevieja op donderdag 31 december",
     "Nochevieja es el... A. jueves 31 · B. lunes 28 · C. viernes 1", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "B", "Deur opent om 11.30 uur",
     "La Puerta Santa se abre a las... A. 9:00 · B. 11:30 · C. 21:00", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "C", "Inocentes op maandag 28 december",
     "Los Inocentes son el... A. jueves 31 · B. sábado 2 · C. lunes 28", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Vallecana: 10 kilometer",
     "La San Silvestre Vallecana es de... A. 10 kilómetros · B. 42 kilómetros · C. 7 kilómetros", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "C", "Minimumloon 1.286 euro",
     "El salario mínimo es de... A. 1.221 euros · B. 20 euros · C. 1.286 euros", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "El Niño: 20 euro per lot",
     "El décimo del Niño cuesta... A. 20 euros · B. 31 euros · C. 205 euros", size=15.5, gap=1)
f.ex("B2", "Meerkeuze", "B", "Pensioenen +3,5 %",
     "Las pensiones suben un... A. 5,3 % · B. 3,5 % · C. 4,0 %", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Barcelona-derby: zaterdag 21.00 uur",
     "El Espanyol–Barcelona es el sábado a las... A. 21:00 · B. 14:00 · C. 16:15", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Santiago: el jueves 31 verá la Puerta Santa y por la noche comerá doce uvas. Diego vive en Madrid: el jueves correrá la San Silvestre y el sábado verá el derbi de Barcelona en la tele. Los dos brindarán por 2027.", 16.5, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "A", "Lucía ziet donderdag de deur",
     "¿Quién ve la Puerta Santa el jueves? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "B", "Diego loopt donderdag de oudejaarsloop",
     "El jueves 31, Diego... A. cena en Santiago · B. corre la San Silvestre · C. duerme", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "Beiden proosten op 2027",
     "Los dos brindan por... A. 2027 · B. la Liga · C. las rebajas", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "B", "Titel: twee steden, één oudjaar",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un Año Nuevo» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Zinnen bouwen", "El jueves se abre la Puerta Santa.", "Tijd vooraan, werkwoord tweede",
     "el jueves / se abre / la Puerta Santa → ___", instr="Zinnen bouwen", size=15.5, gap=1)
f.ex("A2", "Zinnen bouwen", "Doce uvas, doce meses.", "twee parallelle groepen",
     "doce uvas / doce meses → ___", instr="Zinnen bouwen", size=15.5, gap=1)
f.ex("B1", "Zinnen bouwen", "El sábado vuelve la Liga.", "Tijdaanduiding vooraan",
     "el sábado / vuelve / la Liga → ___", instr="Zinnen bouwen", size=15.5, gap=1)
f.ex("B1", "Zinnen bouwen", "¿A qué hora suenan las campanadas?", "Vraagwoord vooraan",
     "¿ / a qué hora / suenan / las campanadas / ? → ___", instr="Zinnen bouwen", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Vertalen", "Eén druif per klokslag.", "zoals in de tekst",
     "Una uva por cada campanada. → ___", instr="Vertalen", size=15.5, gap=1)
f.ex("A2", "Vertalen", "Op donderdag opent de Heilige Deur.", "zoals in de tekst",
     "El jueves se abre la Puerta Santa. → ___", instr="Vertalen", size=15.5, gap=1)
f.ex("B1", "Vertalen", "El salario mínimo sube a 1.286 euros.", "salario mínimo = minimumloon",
     "Het minimumloon stijgt naar 1.286 euro. → ___", instr="Vertalen", size=15.5, gap=1)
f.ex("B2", "Vertalen", "Adelantado no es definitivo.", "adelantado = geraamd, voorlopig",
     "De raming is niet definitief. → ___", instr="Vertalen", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "Woorden koppelen",
            ["la campanada", "la inocentada", "el propósito", "la rebaja"],
            ["el descuento de enero en las tiendas",
             "cada golpe de la campana del reloj",
             "una broma del 28 de diciembre",
             "lo que quieres hacer en 2027"],
            ["b", "c", "d", "a"],
            ["campanada = klokslag b", "inocentada = grap c", "propósito = voornemen d", "rebaja = korting a"])
f.head("G　EN LA TIENDA", 22, OLIVE, 5)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "uvas = druiven",
     "— Buenos días, quiero doce ___ para el jueves. (A. uvas · B. derbis)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "Hoeveel kost het?",
     "— ¿Cuánto ___ el kilo de Aledo? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "Optocht op 5 januari",
     "— La cabalgata es el martes ___. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "¿dónde está la Puerta del Sol? Waar is de Puerta del Sol?",
     "— ¿Dónde está la ___ del Sol? (A. Puerta · B. Liga)", size=15.5, gap=1)
f.ex("B1", "Gatentekst (meerkeuze)", "A", "Hoe laat sluit het?",
     "— ¿A qué hora ___ la tienda el 31? (A. cierra · B. corre)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Schrijfopdracht (niet één juist antwoord); voorbeeldtekst hieronder.")
f.ex("B1", "Schrijven", "(open opdracht, voorbeeldtekst hieronder)", "Voorbeeldtekst in deel H van deze pagina",
     "«Mi Año Nuevo» o tres propósitos para 2027. Escribe 80–100 palabras.", instr="Schrijven", size=15.5, gap=1)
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
p.text(MX, 1302, "RESPUESTAS　ANTWOORDEN — geordend per pagina, zoek het nummer", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Elk antwoord met korte uitleg　✓ = voorbeeldtekst", 19.5, "sans", False, GREY, anchor="end")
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
