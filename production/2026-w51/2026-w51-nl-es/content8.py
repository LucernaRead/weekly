# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TOETS EN ANTWOORDEN =================
CURPAGE[0] = 8
p = BSPage4()
p.band("TOETS EN ANTWOORDEN　PRUEBA Y RESPUESTAS", "De Lucerna", "Página 8　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　VUL DE KRONIEK IN", 21, OLIVE, 5)
f.ex("B1", "Texto con huecos", "B", "Buma no cumple el plazo del 17 de diciembre",
     "Buma haalt de deadline van ___ december niet. (A. 15 · B. 17)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "A", "Su consejo llega hacia el 15 de enero",
     "Zijn advies komt pas rond ___ januari. (A. 15 · B. 17)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "A", "Empiezan el sábado 19 de diciembre",
     "De kerstvakantie begint op zaterdag ___ december. (A. 19 · B. 20)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "A", "Entra en vigor el domingo 13 de diciembre",
     "De nieuwe dienstregeling van NS gaat in op zondag ___ december. (A. 13 · B. 14)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "B", "El PSV lidera con 35 puntos tras 15 jornadas",
     "PSV staat bovenaan met ___ punten. (A. 32 · B. 35)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "B", "La Eerste Kamer vota el martes 15 de diciembre",
     "De Eerste Kamer stemt op dinsdag ___ december. (A. 14 · B. 15)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "A", "Serious Request empieza el viernes 18 de diciembre",
     "Serious Request begint op vrijdag ___ december. (A. 18 · B. 20)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "A", "El Mundial de dardos termina el 3 de enero",
     "Het WK darts eindigt op ___ januari. (A. 3 · B. 11)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Opción única", "B", "La lista completa se anuncia el lunes 14 de diciembre",
     "De hele Top 2000-lijst hoor je op... A. maandag 7 december · B. maandag 14 december · C. donderdag 24 december", size=13.8, gap=0)
f.ex("A2", "Opción única", "B", "El festival de la luz tiene 19 obras de arte luminosas",
     "Het Amsterdam Light Festival heeft... A. 15 kunstwerken · B. 19 kunstwerken · C. 28 kunstwerken", size=13.8, gap=0)
f.ex("A2", "Opción única", "B", "Reportero del Sinterklaasjournaal más de veinte años",
     "Jeroen Kramer stopte na... A. 10 jaar · B. ruim 20 jaar · C. 30 jaar", size=13.8, gap=0)
f.ex("B1", "Opción única", "B", "El Feyenoord perdió 1–0 fuera contra el Willem II",
     "Feyenoord verloor bij Willem II met... A. 0–1 · B. 1–0 · C. 1–1", size=13.8, gap=0)
f.ex("B1", "Opción única", "B", "La final del Mundial de dardos es el 3 de enero",
     "De finale van het WK darts is op... A. 20 december · B. 3 januari · C. 11 december", size=13.8, gap=0)
f.ex("B1", "Opción única", "B", "Lil Kleine es el artista más escuchado de los Países Bajos",
     "De meest gestreamde artiest van Nederland is... A. Frenna · B. Lil Kleine · C. Ronnie Flex", size=13.8, gap=0)
f.ex("B2", "Opción única", "B", "La edad mínima para la fatbike es de 14 años",
     "De minimumleeftijd voor de fatbike is... A. 12 jaar · B. 14 jaar · C. 16 jaar", size=13.8, gap=0)
f.ex("B2", "Opción única", "B", "Intersolve se cayó el 2 de diciembre",
     "Intersolve ging offline op... A. 1 december · B. 2 december · C. 7 december", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Amsterdam. Op maandag 7 december luistert zij om 17:00 uur naar de top 10 van de Top 2000: haar nummer één is Bohemian Rhapsody. Op zaterdag 19 december gaat zij naar de kerstmarkt in Maastricht. Op zondag 20 december is het de vierde zondag van de advent. 's Avonds kijkt zij naar Expeditie Robinson, aflevering 8.", 15, lh=1.3, split=False)
f.ex("A2", "Opción única", "B", "Lisa vive en Ámsterdam",
     "Waar woont Lisa? A. in Maastricht · B. in Amsterdam · C. in Deventer", size=13.8, gap=0)
f.ex("A2", "Opción única", "B", "Ella escucha el top 10 el 7 de diciembre",
     "Wat doet Lisa op maandag 7 december? A. Zij kijkt naar Robinson · B. Zij luistert naar de top 10 · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "Opción única", "C", "Ella va al mercado navideño el 19 de diciembre",
     "Wanneer gaat Lisa naar de kerstmarkt? A. op 7 december · B. op 13 december · C. op 19 december", size=13.8, gap=0)
f.ex("B1", "Opción única", "B", "Ella mira Robinson el domingo por la noche",
     "Wanneer kijkt Lisa naar Expeditie Robinson? A. op zaterdagavond · B. op zondagavond · C. op maandagavond", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Formar frases", "Buma haalt de deadline niet.", "Sujeto + verbo + objeto",
     "buma / haalt / de deadline niet → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Formar frases", "Wij gaan zaterdag naar de kerstmarkt.", "Sujeto + verbo + tiempo + lugar",
     "wij / gaan / zaterdag / naar de kerstmarkt → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Formar frases", "Ik kijk zondag naar Robinson.", "S + V + tiempo + objeto",
     "ik / kijk / zondag / naar robinson → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Formar frases", "Lisa luistert maandag naar de top 10.", "Sujeto + verbo + tiempo + objeto",
     "lisa / luistert / maandag / naar de top 10 → ___", instr="Forma la frase", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "Traducción", "Buma no cumple el plazo del 17 de diciembre.", "Compara con el artículo de la página 1",
     "Buma haalt de deadline van 17 december niet. → ___", instr="Traducir al español", size=13.8, gap=0)
f.ex("B1", "Traducción", "El PSV lidera con 35 puntos.", "Frase original de la página 4",
     "PSV staat bovenaan met 35 punten. → ___", instr="Traducir al español", size=13.8, gap=0)
f.ex("B1", "Traducción", "De kerstvakantie begint op zaterdag 19 december.", "Fíjate en la posición de zaterdag",
     "Las Navidades empiezan el sábado 19 de diciembre. → ___", instr="Traducir al neerlandés", size=13.8, gap=0)
f.ex("B2", "Traducción", "De Eerste Kamer kan het Belastingplan alleen aannemen of verwerpen, niet wijzigen.", "Los tres verbos aannemen/verwerpen/wijzigen",
     "La Eerste Kamer solo puede aprobar o rechazar el Belastingplan, no modificarlo. → ___", instr="Traducir al neerlandés", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "Relacionar palabras",
            ["de fatbike", "het lijnnummer", "de stembus", "het pepernoten-pensioen"],
            ["het nummer van de treinlijn",
             "een grapje over het afscheid van Jeroen Kramer",
             "een dikke, zware elektrische fiets",
             "de bus die stemmen ophaalt in het land"],
            ["c", "a", "d", "b"],
            ["fatbike=la fatbike c", "lijnnummer=el número de línea a", "stembus=el autobús de votación d", "pepernoten-pensioen = jubilación (en broma) b"],
            instr="Relaciona cada palabra")
f.head("G　DIALOOG IN HET GLAZEN HUIS", 21, OLIVE, 5)
f.ex("B1", "Texto con huecos", "B", "La casa de cristal está este año en Arnhem",
     "— Waar staat het Glazen Huis dit jaar? (A. in Amsterdam · B. in Arnhem)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "A", "Los tres presentadores son Barend, Wijnand y Nellie",
     "— Wie zijn de dj's? (A. Barend, Wijnand en Nellie · B. Jeroen en Merel)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "B", "Serious Request empieza el 18 de diciembre",
     "— Wanneer begint Serious Request? (A. op 14 december · B. op 18 december)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "B", "El dinero va para la Fundación Neerlandesa de Quemados",
     "— Voor wie is het geld? (A. voor de Top 2000 · B. voor de Brandwonden Stichting)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "B", "Radio las 24 horas del día",
     "— Hoe lang maken de dj's radio per dag? (A. 12 uur per dag · B. 24 uur per dag)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 14 december hoor ik de hele Top 2000-lijst: mijn nummer één is Bohemian Rhapsody. "
          "Op dinsdag stemt de Eerste Kamer over het Belastingplan — ik kijk naar het nieuws. "
          "Op vrijdag begint Serious Request: ik vraag mijn favoriete liedje aan. "
          "Zaterdag ga ik naar de kerstmarkt in Maastricht. "
          "Ik neem de trein, lijnnummer IC6. "
          "Zondag is de vierde zondag van de advent. "
          "'s Avonds kijk ik naar Expeditie Robinson, aflevering 8. "
          "Ik heb gestemd op de Top 2000 — en ik heb een kaartje voor het Top 2000 Café gekocht. "
          "Wat een week vol muziek en licht!")
NWORDS = len(MODELO.split())
f.bridge("Sin una única respuesta correcta.")
f.ex("B1", "Escritura", "(ejercicio abierto, texto modelo abajo)", f"Ver el texto modelo en la sección H ({NWORDS} palabras)",
     "«Mijn week met de Top 2000 en de kerstmarkt» Schrijf 80–100 woorden: wat doe jij deze week, stem jij op de Top 2000, en ga jij naar een kerstmarkt?", instr="Escribir", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo (W47: every page carries a public-domain image) ----
if f.ci == 3 and f.y + 16 + 200 + 78 <= 1252:
    _px = COLX[f.ci]
    _py = f.y + 16
    image(p, "pen.jpg", _px, _py, CW, 200)
    _cy = caption(p, _px, _py + 200, CW, "Een vulpen op een schrift. Schrijf je opstel eerst met de hand — dan in het net.",
                  "Foto: Aaron Burden / Unsplash — CC0")
    print("P8 photo placed at", _px, _py, "ends", _cy)
else:
    print("!! P8 photo NOT placed: flow ended col", f.ci, "y", round(f.y, 1))

# ================= ANTWOORDEN =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ANTWOORDEN　RESPUESTAS — ordenadas por página: busca tu número", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Cada respuesta tiene una nota corta en español　✓ marca el ejercicio de escritura", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Escritura":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-toets.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
