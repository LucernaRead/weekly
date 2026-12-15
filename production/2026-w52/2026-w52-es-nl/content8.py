# -*- coding: utf-8 -*-
# W52 ES core (VOL.9) — P8: 38 exercises + registry-generated answers.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　Oefeningen en antwoorden", "La Lucerna", "Pagina 8　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "Gatentekst", "A", "De kerstloterij wordt op dinsdag getrokken",
     "El martes, El Gordo ___ en el Teatro Real. (A. se sortea · B. se duerme)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "B", "Delen geeft ons leven",
     "Compartir nos ___ la vida. (A. quita · B. da)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "Het nieuwe parlement wordt op woensdag geïnstalleerd",
     "Las Cortes ___ el miércoles 23. (A. se constituyen · B. se duermen)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "De Liga rust met Kerst",
     "La Liga ___ en Navidad. (A. descansa · B. canta)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "Kerstproducten worden duurder",
     "La mesa de Navidad ___ un 8,6 %. (A. sube · B. baja)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "Tweedehands cadeaus zijn populair",
     "Mucha gente ___ regalos de segunda mano. (A. prepara · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "Op kerstavond eten we thuis",
     "El jueves ___ en casa con la familia. (A. cenamos · B. cantamos los números)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "B", "Stranger Things keert op 25 december terug",
     "«Stranger Things» ___ el 25 de diciembre. (A. duerme · B. vuelve)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Meerkeuze", "A", "El Gordo wordt op dinsdag 22 december getrokken",
     "El Gordo se sortea el... A. martes 22 · B. lunes 21 · C. viernes 25", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "B", "Nieuw parlement: wo 23 dec., 10.00 uur",
     "Las Cortes se constituyen el... A. martes 22 · B. miércoles 23 · C. jueves 24", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "C", "Kerstavond is op donderdag 24 december",
     "Nochebuena es el... A. martes 22 · B. miércoles 23 · C. jueves 24", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Oudejaarsloop Salamanca: zo 27 december",
     "La San Silvestre Salmantina es el... A. domingo 27 · B. jueves 31 · C. lunes 21", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "C", "De absolute meerderheid is 176 stemmen",
     "La mayoría absoluta son... A. 350 votos · B. 174 votos · C. 176 votos", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Een tiende lot kost 20 euro",
     "El décimo cuesta... A. 20 euros · B. 22 euros · C. 205 euros", size=15.5, gap=1)
f.ex("B2", "Meerkeuze", "B", "Na belasting houdt de hoofdprijs 328.000 euro over",
     "El Gordo deja en mano... A. 400.000 euros · B. 328.000 euros · C. 72.000 euros", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "56% overweegt een tweedehands cadeau te geven",
     "Se plantea regalar de segunda mano el... A. 56 % · B. 24,6 % · C. 7,7 %", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Bilbao: el lunes 21 irá a la feria de Santo Tomás y el jueves 24 cenará en casa. Diego vive en Madrid: el martes 22 escuchará El Gordo y el viernes 25 verá «Stranger Things». Los dos comparten un décimo con su familia.", 16.5, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "A", "Lucía gaat op maandag naar de Santo Tomás-markt",
     "¿Quién va a Santo Tomás el lunes? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "B", "Diego luistert op dinsdag naar de trekking",
     "El martes 22, Diego... A. cena en casa · B. escucha El Gordo · C. duerme", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "Beiden kopen samen met hun gezin een tiende lot",
     "Los dos comparten... A. un décimo · B. una entrada · C. un roscón", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "B", "De titel vat twee steden en één kerstweek samen",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, una Navidad» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Zinnen vormen", "El martes se sortea El Gordo.", "Tijd eerst, werkwoord tweede",
     "el martes / se sortea / El Gordo → ___", instr="Zinnen vormen", size=15.5, gap=1)
f.ex("A2", "Zinnen vormen", "Compartir nos da la vida.", "onderwerp + werkwoord + voorwerp",
     "compartir / nos da / la vida → ___", instr="Zinnen vormen", size=15.5, gap=1)
f.ex("B1", "Zinnen vormen", "El miércoles se constituyen las Cortes.", "Tijd vooraan",
     "el miércoles / se constituyen / las Cortes → ___", instr="Zinnen vormen", size=15.5, gap=1)
f.ex("B1", "Zinnen vormen", "¿A qué hora empieza el sorteo?", "Vraagwoord vooraan",
     "¿ / a qué hora / empieza / el sorteo / ? → ___", instr="Zinnen vormen", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Vertalen", "Delen geeft ons leven.", "Zie de tekst",
     "Compartir nos da la vida. → ___", instr="Vertalen", size=15.5, gap=1)
f.ex("A2", "Vertalen", "Op woensdag wordt het parlement geïnstalleerd.", "Zie de tekst",
     "El miércoles se constituyen las Cortes. → ___", instr="Vertalen", size=15.5, gap=1)
f.ex("B1", "Vertalen", "La mesa de Navidad sube un 8,6 %.", "mesa = kersttafel",
     "De kersttafel wordt gemiddeld 8,6% duurder. → ___", instr="Vertalen", size=15.5, gap=1)
f.ex("B2", "Vertalen", "Sin la mayoría absoluta, hay que pactar.", "hay que = moeten",
     "Zonder absolute meerderheid: onderhandelen. → ___", instr="Vertalen", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "Woorden combineren",
            ["compartir", "la corazonada", "la proclamación", "el parón"],
            ["la pausa de la Liga en Navidad",
             "repartir algo con otros",
             "un presentimiento, con el corazón dentro",
             "la declaración oficial de los electos"],
            ["b", "c", "d", "a"],
            ["compartir = delen b", "corazonada = voorgevoel c", "proclamación = officiële proclamatie d", "parón = winterstop a"])
f.head("G　EN LA ADMINISTRACIÓN", 22, OLIVE, 5)
f.ex("B1", "Gatentekst", "A", "un décimo = een tiende lot",
     "— Buenos días, quiero un ___ de El Gordo. (A. décimo · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "20 euro per tiende lot",
     "— ¿Cuánto ___? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "De trekking is op 22 december",
     "— El sorteo es el martes ___. (A. 22 · B. 23)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "¿dónde está el mercado? = waar is de markt?",
     "— ¿Dónde está el ___ de Navidad? (A. mercado · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "¿a qué hora cierra la administración? = hoe laat sluit het?",
     "— ¿A qué hora ___ la administración? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Schrijfopdracht (geen één juist antwoord); modeltekst hieronder.")
f.ex("B1", "Schrijven", "(Open vraag; modeltekst hieronder)", "Zie de modeltekst in deel H op deze pagina",
     "«Mi Navidad en casa» o una carta a los Reyes. Escribe 80–100 palabras.", instr="Schrijven", size=15.5, gap=1)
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
p.text(MX, 1302, "ANTWOORDEN　Alle antwoorden per pagina", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Korte toelichting in het Nederlands　✓ = modeltekst", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Pagina {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
