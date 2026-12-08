# -*- coding: utf-8 -*-
# W51 ES core (VOL.8) — P8: 38 exercises + registry-generated answers. Dash style, as W50.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · EJERCICIOS Y RESPUESTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　Oefeningen en antwoorden", "La Lucerna", "Pagina 8　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "Gatentekst", "A", "El Gordo wordt getrokken op dinsdag",
     "El martes, El Gordo ___ en el Teatro Real. (A. se sortea · B. se duerme)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "B", "De kerstlichten schitteren",
     "Las luces de Navidad ___ en la calle Larios. (A. duermen · B. brillan)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "De investituur is tussen 15 en 20 januari",
     "La investidura ___ entre el 15 y el 20 de enero. (A. será · B. fue)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "De Copa wordt in één wedstrijd beslist",
     "La Copa ___ a partido único. (A. se juega · B. se canta)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "De Benidorm-liedjes klinken op donderdag",
     "Las canciones del Benidorm Fest ___ el jueves 17. (A. suenan · B. duermen)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "Granada wordt Culturele Hoofdstad in 2031",
     "Granada ___ Capital Europea de la Cultura en 2031. (A. será · B. fue)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "De kerstboodschappen worden duurder",
     "La cesta de Navidad ___ un 8,6 %. (A. sube · B. baja)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "B", "«Stranger Things» keert terug op 25 december",
     "«Stranger Things» ___ el 25 de diciembre. (A. duerme · B. vuelve)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Meerkeuze", "A", "El Gordo wordt getrokken op dinsdag 22 december",
     "El Gordo se sortea el... A. martes 22 · B. lunes 14 · C. domingo 20", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "B", "De Santa Llúcia-markt sluit op 23 december",
     "La Fira de Santa Llúcia cierra el... A. 31 de diciembre · B. 23 de diciembre · C. 7 de enero", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "C", "De Forqué-prijzen zijn op zaterdag 19 december",
     "Los Forqué se celebran el... A. martes 15 · B. viernes 18 · C. sábado 19", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "De Benidorm-finale is op 30 januari",
     "La final del Benidorm Fest es el... A. 30 de enero · B. 19 de diciembre · C. 17 de diciembre", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "C", "De absolute meerderheid is 176 zetels",
     "La mayoría absoluta son... A. 350 escaños · B. 174 escaños · C. 176 escaños", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Een lot kost 20 euro",
     "El décimo cuesta... A. 20 euros · B. 22 euros · C. 205 euros", size=15.5, gap=1)
f.ex("B2", "Meerkeuze", "B", "De investituur wordt verwacht tussen 15 en 20 januari",
     "La investidura será... A. en diciembre · B. del 15 al 20 de enero · C. el 23 de diciembre", size=15.5, gap=1)
f.ex("B1", "Meerkeuze", "A", "Granada versloeg Cáceres, Las Palmas en Oviedo",
     "Granada ganó a... A. Cáceres, Las Palmas y Oviedo · B. Madrid y Sevilla · C. Barcelona y Valencia", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Granada: el jueves 3 celebró la capitalidad en la Plaza del Carmen y el martes 15 verá los Goya por YouTube. Diego vive en Madrid: el lunes 14 verá el Espanyol–Celta y el jueves 17 escuchará el Benidorm Fest. Los dos han comprado un décimo de El Gordo.", 16.5, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "A", "Lucía vierde de hoofdstadstatus in Granada",
     "¿Quién celebró la capitalidad en Granada? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "B", "Diego luistert donderdag naar het Benidorm Fest",
     "El jueves 17, Diego... A. ve los Forqué · B. escucha el Benidorm Fest · C. duerme", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "A", "Beiden kochten een lot van El Gordo",
     "Los dos han comprado... A. un décimo · B. una entrada · C. un belén", size=15.5, gap=1)
f.ex("A2", "Meerkeuze", "B", "De titel vat twee steden en één week samen",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, una semana» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Zinnen vormen", "El martes se sortea El Gordo.", "Tijd vooraan, werkwoord op plaats 2",
     "el martes / se sortea / El Gordo → ___", instr="Zinnen vormen", size=15.5, gap=1)
f.ex("A2", "Zinnen vormen", "El jueves suenan las canciones.", "De tijd staat vooraan",
     "el jueves / suenan / las canciones → ___", instr="Zinnen vormen", size=15.5, gap=1)
f.ex("B1", "Zinnen vormen", "El sábado es la gala de los Forqué.", "Tijd vooraan, werkwoord, dan onderwerp",
     "el sábado / es / la gala de los Forqué → ___", instr="Zinnen vormen", size=15.5, gap=1)
f.ex("B1", "Zinnen vormen", "¿A qué hora empieza el sorteo?", "Vraagwoord vooraan",
     "¿ / a qué hora / empieza / el sorteo / ? → ___", instr="Zinnen vormen", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Vertalen", "Dinsdag is het El Gordo.", "Vergelijk met het origineel",
     "El martes es El Gordo. → ___", instr="Vertalen", size=15.5, gap=1)
f.ex("A2", "Vertalen", "Donderdag klinken de liedjes.", "Vergelijk met het origineel",
     "El jueves suenan las canciones. → ___", instr="Vertalen", size=15.5, gap=1)
f.ex("B1", "Vertalen", "La cesta de Navidad sube un 8,6 %.", "kerstboodschappen",
     "De kerstboodschappen zijn gemiddeld 8,6 % duurder. → ___", instr="Vertalen", size=15.5, gap=1)
f.ex("B2", "Vertalen", "Sin la mayoría absoluta, hay que pactar.", "hay que = moeten",
     "Zonder absolute meerderheid moet je onderhandelen. → ___", instr="Vertalen", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "Woorden combineren",
            ["la investidura", "el escaño", "la mayoría", "la gestora"],
            ["un asiento en el Congreso",
             "más de la mitad de los votos",
             "la votación que elige presidente",
             "dirige un partido sin líder"],
            ["c", "a", "b", "d"],
            ["investidura=investituur c", "escaño=zetel a", "mayoría=meerderheid b", "gestora=interim-bestuur d"],
            instr="Combineer de woorden")
f.head("G　EN LA ADMINISTRACIÓN", 22, OLIVE, 5)
f.ex("B1", "Gatentekst", "A", "un décimo = een lot",
     "— Buenos días, quiero un ___ de El Gordo. (A. décimo · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "20 euro per lot",
     "— ¿Cuánto ___? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "De trekking is op 22 december",
     "— El sorteo es el martes ___. (A. 22 · B. 15)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "¿dónde está el mercado? waar is de markt?",
     "— ¿Dónde está el ___ de Navidad? (A. mercado · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Gatentekst", "A", "¿a qué hora cierra la administración? hoe laat sluit het?",
     "— ¿A qué hora ___ la administración? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Schrijfopdracht (geen eenduidig antwoord); de modeltekst (99 woorden) staat hieronder.")
f.ex("B1", "Schrijven", "(Open vraag; modeltekst hieronder)", "Zie de modeltekst in deel H op deze pagina (99 woorden)",
     "«Mi semana de Navidad» Escribe 80–100 palabras: tu mercado, tu décimo y tu película.", instr="Schrijven", size=15.5, gap=1)
MODELO = ("Vivo en Madrid, y esta semana es Navidad en la calle: el lunes 14 veo el Espanyol–Celta "
          "y el martes 15, las nominaciones a los Goya. El miércoles 16, la Copa; el jueves 17, "
          "las canciones del Benidorm Fest. El viernes 18 voy al cine: «Dune: Parte tres». "
          "El sábado 19, los Forqué y el Barça–Real Sociedad. El domingo 20, el Deportivo–Real Madrid. "
          "El martes 22, El Gordo: he comprado un décimo por veinte euros y lo guardo en el bolsillo "
          "para la suerte. La investidura se negocia en diciembre y las Cortes se constituyen el 23. "
          "¡Qué semana!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

# ---- P8 image: swan pen, in the free space of the last exercise column ----
iy8 = f.y + 24
ih8 = 100
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú. El texto modelo tiene 99 palabras.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

# ================= RESPUESTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ANTWOORDEN　Alle antwoorden met toelichting — per pagina, zoek het nummer", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Eén toelichting per vraag　✓ = de schrijfopdracht", 19.5, "sans", False, GREY, anchor="end")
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
