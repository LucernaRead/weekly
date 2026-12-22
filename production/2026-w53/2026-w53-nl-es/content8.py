# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TOETS EN ANTWOORDEN =================
CURPAGE[0] = 8
p = BSPage4()
p.band("TOETS EN ANTWOORDEN　Prueba y respuestas", "De Lucerna", "Página 8　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　VUL DE KRONIEK IN", 21, OLIVE, 5)
f.ex("B1", "Texto con huecos", "A", "Finales del NK de patinaje: lunes 28 dic.",
     "De finales van het NK schaatsen zijn op maandag ___ december. (A. 28 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "B", "Nochevieja: jueves 31 dic.",
     "Oudejaarsavond is op donderdag ___ december. (A. 25 · B. 31)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "A", "El baño: viernes 1 ene. a mediodía",
     "De Nieuwjaarsduik is op vrijdag ___ januari om 12:00 uur. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "B", "El Topo empieza el sábado 2 ene.",
     "«Wie is de Mol?» begint op zaterdag ___ januari. (A. 1 · B. 2)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "B", "Final de dardos: domingo 3 ene.",
     "De finale van het WK darts is op zondag ___ januari. (A. 2 · B. 3)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "A", "La escuela vuelve el lunes 4 ene.",
     "De school begint weer op maandag ___ januari. (A. 4 · B. 8)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "B", "Europeo de patinaje desde el 8 ene.",
     "Het EK schaatsen begint op vrijdag ___ januari. (A. 4 · B. 8)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "A", "La prohibición rige desde el 1 ago.",
     "Het vuurwerkverbod geldt sinds ___ augustus 2026. (A. 1 · B. 31)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Opción única", "B", "Solo se permite la pirotecnia F1",
     "Welk vuurwerk mag nog? A. F2 · B. F1, zoals sterretjes · C. F4", size=13.8, gap=0)
f.ex("A2", "Opción única", "A", "El baño es en Scheveningen",
     "De Nieuwjaarsduik is in... A. Scheveningen · B. Rotterdam · C. Leeuwarden", size=13.8, gap=0)
f.ex("A2", "Opción única", "C", "Azúcar glas sobre los oliebollen",
     "Op oliebollen zit... A. kaas · B. zout · C. poedersuiker", size=13.8, gap=0)
f.ex("B1", "Opción única", "B", "Claudia de Breij: su cuarto monólogo",
     "Claudia de Breij doet de conference voor de... A. eerste keer · B. vierde keer · C. twaalfde keer", size=13.8, gap=0)
f.ex("B1", "Opción única", "B", "Final de dardos: 3 de enero, 21:00",
     "De finale van het WK darts is op... A. 28 december · B. 3 januari om 21:00 uur · C. 8 januari", size=13.8, gap=0)
f.ex("B1", "Opción única", "A", "N.º 1 del Top 2000: «Bohemian Rhapsody»",
     "Op nummer 1 van de Top 2000 staat... A. «Bohemian Rhapsody» · B. «Jolene» · C. «Avond»", size=13.8, gap=0)
f.ex("B2", "Opción única", "B", "El Senado aprobó la ley el 1 jul. 2025",
     "De Eerste Kamer nam de wet aan op... A. 1 augustus 2026 · B. 1 juli 2025 · C. 31 december 2026", size=13.8, gap=0)
f.ex("B2", "Opción única", "C", "Premio mayor, billete entero: 30 millones",
     "De hoofdprijs van de Oudejaarstrekking is... A. 15 miljoen euro · B. 25 miljoen euro · C. 30 miljoen euro", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Lisa woont in Utrecht. Op donderdag 31 december koopt zij oliebollen bij de bakker en kijkt zij 's avonds naar de oudejaarsconference. Om 23:00 uur zet zij de radio aan voor het laatste uur van de Top 2000. Op vrijdag 1 januari om 12:00 uur doet zij mee aan de Nieuwjaarsduik in Scheveningen. Daarna eet zij erwtensoep.", 15, lh=1.3, split=False)
f.ex("A2", "Opción única", "B", "Lisa vive en Utrecht",
     "Waar woont Lisa? A. in Scheveningen · B. in Utrecht · C. in Rotterdam", size=13.8, gap=0)
f.ex("A2", "Opción única", "B", "En Nochevieja ve el monólogo",
     "Wat doet Lisa op oudejaarsavond? A. Zij duikt de zee in · B. Zij kijkt naar de conference · C. Zij schaatst in Thialf", size=13.8, gap=0)
f.ex("A2", "Opción única", "C", "El 1 de enero se suma al baño",
     "Wanneer doet Lisa mee aan de Nieuwjaarsduik? A. op 31 december · B. op 2 januari · C. op 1 januari", size=13.8, gap=0)
f.ex("B1", "Opción única", "B", "Radio a las 23:00 para la última hora",
     "Hoe laat zet Lisa de radio aan? A. om 20:30 uur · B. om 23:00 uur · C. om 12:00 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Formar frases", "Nederland steekt zelf geen vuurwerk af.", "Sujeto + verbo + complemento",
     "nederland / steekt / zelf geen vuurwerk af → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Formar frases", "Wij eten op 31 december oliebollen.", "Sujeto + verbo + tiempo + complemento",
     "wij / eten / op 31 december / oliebollen → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Formar frases", "Ik kijk zaterdag naar Wie is de Mol?", "Sujeto + verbo + tiempo + complemento",
     "ik / kijk / zaterdag / naar wie is de mol → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Formar frases", "Lisa duikt op 1 januari de zee in.", "Sujeto + verbo + tiempo + complemento",
     "lisa / duikt / op 1 januari / de zee in → ___", instr="Forma la frase", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "Traducción", "Este año los Países Bajos no lanzan petardos propios.", "Compáralo con el artículo de la página 1",
     "Dit jaar steekt Nederland zelf geen vuurwerk af. → ___", instr="Traducir", size=13.8, gap=0)
f.ex("B1", "Traducción", "Bengalas sí, cohetes no.", "Frase de la página 2",
     "Sterretjes mogen, pijlen niet. → ___", instr="Traducir", size=13.8, gap=0)
f.ex("B1", "Traducción", "De Nieuwjaarsduik is op vrijdag 1 januari om 12:00 uur in Scheveningen.", "Ojo con om 12:00 uur (a mediodía)",
     "El baño de Año Nuevo es el viernes 1 de enero a las 12:00 en Scheveningen.→ ___", instr="Traducir", size=13.8, gap=0)
f.ex("B2", "Traducción", "De burgemeester kan een vereniging een ontheffing geven.", "kan + infinitivo al final",
     "El alcalde puede dar un permiso de exención a una asociación.→ ___", instr="Traducir", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "Relacionar palabras",
            ["de oliebol", "sterretjes", "de Nieuwjaarsduik", "de ontheffing"],
            ["klein F1-vuurwerk dat vonken geeft",
             "toestemming van de burgemeester om iets toch te mogen",
             "een ronde bol van deeg met poedersuiker",
             "op 1 januari om 12:00 uur de koude zee in"],
            ["c", "a", "d", "b"],
            ["oliebol = buñuelo c", "sterretjes = bengalas a", "Nieuwjaarsduik = baño de Año Nuevo d", "ontheffing = permiso de exención b"],
            instr="Relaciona cada palabra")
f.head("G　DIALOOG BIJ DE KRAAM", 21, OLIVE, 5)
f.ex("B1", "Texto con huecos", "B", "Más actividad el 30 y el 31 de diciembre",
     "— Wanneer is het hier het drukst? (A. op 25 december · B. op 30 en 31 december)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "A", "Naturales, y con pasas de Corinto y sultanas",
     "— Welke oliebollen zijn er? (A. zonder vulling en met krenten en rozijnen · B. met kaas en met vis)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "B", "Azúcar glas sobre los oliebollen",
     "— Wat zit er bovenop? (A. zout · B. poedersuiker)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "A", "A menudo agotados por la tarde; mejor encargar",
     "— Moet ik bestellen? (A. Ja, in de middag is alles vaak op · B. Nee, er is altijd genoeg)", size=13.8, gap=0)
f.ex("B1", "Texto con huecos", "B", "Oliebollen y el espectáculo, no cohetes",
     "— Wat doe jij op oudejaarsavond? (A. Ik steek pijlen af · B. Ik eet oliebollen en kijk naar de show)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Donderdag 31 december is oudejaarsavond. "
          "Overdag sta ik in de rij bij de oliebollenkraam. "
          "Ik koop tien oliebollen met poedersuiker voor mijn familie. "
          "'s Avonds kijken wij naar de oudejaarsconference op tv. "
          "Om 23:00 uur zetten wij de radio aan voor het laatste uur van de Top 2000. "
          "Wij steken alleen sterretjes aan, want pijlen mogen niet meer. "
          "Om middernacht tellen wij af: tien, negen, acht … gelukkig nieuwjaar! "
          "Op 1 januari kijk ik naar de Nieuwjaarsduik in Scheveningen. "
          "Zelf duik ik niet, maar de erwtensoep eet ik graag mee.")
NWORDS = len(MODELO.split())
f.bridge("Tarea de escritura (sin una única respuesta); modelo abajo.")
f.ex("B1", "Escritura", "(tarea abierta; modelo abajo)", f"Modelo en la sección H ({NWORDS} palabras)",
     "«Mijn oudejaarsavond» Schrijf 80–100 woorden: wat eet jij op oudejaarsavond, kijk jij naar de conference of de Top 2000, en wat is jouw voornemen voor januari?", instr="Escribir", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo ----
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
p.text(MX, 1302, "ANTWOORDEN　Respuestas — por páginas; busca tu número", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Una nota breve con cada respuesta　✓ marca la tarea con modelo", 19.5, "sans", False, GREY, anchor="end")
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
