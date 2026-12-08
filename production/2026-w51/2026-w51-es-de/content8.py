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
p.band("EJERCICIOS Y RESPUESTAS　ÜBUNGEN UND ANTWORTEN", "La Lucerna", "Seite 8　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "Lückentext (Auswahl)", "A", "El Gordo wird am Dienstag gezogen",
     "El martes, El Gordo ___ en el Teatro Real. (A. se sortea · B. se duerme)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "B", "Die Weihnachtslichter leuchten",
     "Las luces de Navidad ___ en la calle Larios. (A. duermen · B. brillan)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "Investitur: 15.–20. Januar",
     "La investidura ___ entre el 15 y el 20 de enero. (A. será · B. fue)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "Die Copa entscheidet ein einziges Spiel",
     "La Copa ___ a partido único. (A. se juega · B. se canta)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "Die Benidorm-Songs erklingen am Donnerstag",
     "Las canciones del Benidorm Fest ___ el jueves 17. (A. suenan · B. duermen)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "Granada wird 2031 Kulturhauptstadt",
     "Granada ___ Capital Europea de la Cultura en 2031. (A. será · B. fue)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "Die Weihnachtslebensmittel steigen",
     "La cesta de Navidad ___ un 8,6 %. (A. sube · B. baja)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "B", "„Stranger Things“ kehrt am 25. Dezember zurück",
     "«Stranger Things» ___ el 25 de diciembre. (A. duerme · B. vuelve)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Multiple Choice", "A", "El Gordo gezogen am Dienstag, 22. Dezember",
     "El Gordo se sortea el... A. martes 22 · B. lunes 14 · C. domingo 20", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "B", "Die Fira de Santa Llúcia endet am 23. Dezember",
     "La Fira de Santa Llúcia cierra el... A. 31 de diciembre · B. 23 de diciembre · C. 7 de enero", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "C", "Forqué-Gala: Samstag, 19. Dezember",
     "Los Forqué se celebran el... A. martes 15 · B. viernes 18 · C. sábado 19", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Benidorm-Finale am 30. Januar",
     "La final del Benidorm Fest es el... A. 30 de enero · B. 19 de diciembre · C. 17 de diciembre", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "C", "Die absolute Mehrheit liegt bei 176 Sitzen",
     "La mayoría absoluta son... A. 350 escaños · B. 174 escaños · C. 176 escaños", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Ein Los kostet 20 Euro",
     "El décimo cuesta... A. 20 euros · B. 22 euros · C. 205 euros", size=15.5, gap=1)
f.ex("B2", "Multiple Choice", "B", "Investitur voraussichtlich 15.–20. Januar",
     "La investidura será... A. en diciembre · B. del 15 al 20 de enero · C. el 23 de diciembre", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "A", "Granada schlug Cáceres, Las Palmas und Oviedo",
     "Granada ganó a... A. Cáceres, Las Palmas y Oviedo · B. Madrid y Sevilla · C. Barcelona y Valencia", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Granada: el jueves 3 celebró la capitalidad en la Plaza del Carmen y el martes 15 verá los Goya por YouTube. Diego vive en Madrid: el lunes 14 verá el Espanyol–Celta y el jueves 17 escuchará el Benidorm Fest. Los dos han comprado un décimo de El Gordo.", 16.5, lh=1.3, split=False)
f.ex("A2", "Multiple Choice", "A", "Lucía feiert in Granada die Kulturhauptstadt",
     "¿Quién celebró la capitalidad en Granada? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "B", "Diego hört am Donnerstag die Benidorm-Songs",
     "El jueves 17, Diego... A. ve los Forqué · B. escucha el Benidorm Fest · C. duerme", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "A", "Beide haben ein El-Gordo-Los gekauft",
     "Los dos han comprado... A. un décimo · B. una entrada · C. un belén", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "B", "Titel: zwei Städte, eine Weihnachtswoche",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, una semana» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Sätze bilden", "El martes se sortea El Gordo.", "Zeit zuerst, Verb an zweiter Stelle",
     "el martes / se sortea / El Gordo → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("A2", "Sätze bilden", "El jueves suenan las canciones.", "Zeit zuerst",
     "el jueves / suenan / las canciones → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("B1", "Sätze bilden", "El sábado es la gala de los Forqué.", "Zeitangabe voran, Verb, dann Subjekt",
     "el sábado / es / la gala de los Forqué → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("B1", "Sätze bilden", "¿A qué hora empieza el sorteo?", "Fragewort am Satzanfang",
     "¿ / a qué hora / empieza / el sorteo / ? → ___", instr="Sätze bilden", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Übersetzen", "Dienstag ist der Tag der El-Gordo-Ziehung.", "Vgl. Original.",
     "El martes es El Gordo. → ___", instr="Übersetzen", size=15.5, gap=1)
f.ex("A2", "Übersetzen", "Am Donnerstag erklingen die Lieder.", "Vgl. Original.",
     "El jueves suenan las canciones. → ___", instr="Übersetzen", size=15.5, gap=1)
f.ex("B1", "Übersetzen", "La cesta de Navidad sube un 8,6 %.", "cesta de Navidad = Weihnachtslebensmittelkorb",
     "Die Weihnachtslebensmittel steigen im Schnitt um 8,6 %. → ___", instr="Übersetzen", size=15.5, gap=1)
f.ex("B2", "Übersetzen", "Sin la mayoría absoluta, hay que pactar.", "hay que = man muss",
     "Ohne absolute Mehrheit muss man verhandeln. → ___", instr="Übersetzen", size=15.5, gap=1)
f.head("F　PALABRAS CLAVE", 22, OLIVE, 5)
f.match_set("B2", "Wörter zuordnen",
            ["la investidura", "el escaño", "la mayoría", "la gestora"],
            ["un asiento en el Congreso",
             "más de la mitad de los votos",
             "la votación que elige presidente",
             "dirige un partido sin líder"],
            ["c", "a", "b", "d"],
            ["investidura = Investitur c", "escaño = Sitz a", "mayoría = Mehrheit b", "gestora = Übergangskommission d"],
            instr="Zuordnen")
f.head("G　EN LA ADMINISTRACIÓN", 22, OLIVE, 5)
f.ex("B1", "Lückentext (Auswahl)", "A", "un décimo = ein Lotterielos",
     "— Buenos días, quiero un ___ de El Gordo. (A. décimo · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "20 Euro pro Los",
     "— ¿Cuánto ___? (A. cuesta · B. canta)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "Ziehung am 22. Dezember",
     "— El sorteo es el martes ___. (A. 22 · B. 15)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "¿dónde está el mercado? Wo ist der Markt?",
     "— ¿Dónde está el ___ de Navidad? (A. mercado · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "¿a qué hora cierra la administración? Wann schließt die Verwaltung?",
     "— ¿A qué hora ___ la administración? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Schreibaufgabe; Mustertext (99 Wörter).")
f.ex("B1", "Schreiben", "Offene Aufgabe — Mustertext unten auf dieser Seite", "Siehe den Mustertext in Abschnitt H (99 Wörter)",
     "«Mi semana de Navidad» Escribe 80–100 palabras: tu mercado, tu décimo y tu película.", instr="Schreiben", size=15.5, gap=1)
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
p.text(MX, 1302, "RESPUESTAS　ANTWORTEN — nach Seiten geordnet", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Zu jeder Aufgabe ein deutscher Kurzhinweis　✓ = Schreibaufgabe", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schreiben":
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
