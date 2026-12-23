# -*- coding: utf-8 -*-
# W49 ES core (VOL.6) — P8: 38 exercises + registry-generated answers. Dash style, as W48.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · EJERCICIOS Y RESPUESTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("EJERCICIOS Y RESPUESTAS　Übungen + Antworten", "La Lucerna", "Seite 8　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "Lückentext (Auswahl)", "A", "las luces brillan = die Lichter leuchten",
     "El lunes, las luces de Navidad ___ en Madrid. (A. brillan · B. duermen)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "B", "Amtliche Auszählung 4.–7. Dezember",
     "El escrutinio general ___ del 4 al 7 de diciembre. (A. termina · B. es)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "Pokal, 2. Runde: Start 1. Dezember",
     "La Copa del Rey ___ el 1 de diciembre. (A. empieza · B. termina)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "B", "Cyber Monday ist am Montag",
     "El Cyber Monday es el ___. (A. domingo · B. lunes)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "Champions League zurück am 8. Dez.",
     "La Champions ___ el martes 8. (A. vuelve · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "B", "Verfassungstag: Sonntag, 6. Dezember",
     "El Día de la Constitución es el ___. (A. lunes · B. domingo)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "2. Adventskerze am 6. Dezember",
     "La segunda vela se ___. (A. enciende · B. apaga)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "Sonntag 29.: Spanien hat gewählt",
     "El domingo 29, España ___. (A. votó · B. durmió)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Multiple Choice", "A", "Neues Parlament: 23. Dezember",
     "Las nuevas Cortes se constituyen el... A. 23 de diciembre · B. 6 de diciembre · C. 29 de noviembre", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "B", "Verfassungstag: Sonntag, 6. Dezember",
     "El Día de la Constitución es el... A. viernes 4 · B. domingo 6 · C. lunes 30", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "A", "Pokal, 2. Runde: 1.–3. Dezember",
     "La segunda ronda de la Copa es del... A. 1 al 3 de diciembre · B. 4 al 7 de diciembre · C. 8 al 9 de diciembre", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "C", "Athletic–Real: Sonntag 16:15 Uhr",
     "El Athletic–Real Madrid es el domingo a las... A. 14:00 · B. 18:30 · C. 16:15", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "B", "Cyber Monday: Montag, 30. November",
     "El Cyber Monday es el... A. domingo 6 · B. lunes 30 · C. viernes 4", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "C", "Absolute Mehrheit: 176 Sitze",
     "La mayoría absoluta son... A. 350 escaños · B. 174 escaños · C. 176 escaños", size=15.5, gap=1)
f.ex("B2", "Multiple Choice", "B", "24.–28. Nov.: Umfragen verboten",
     "No se publican encuestas del... A. 13 al 15 · B. 24 al 28 · C. 29 al 30", size=15.5, gap=1)
f.ex("B1", "Multiple Choice", "C", "Teatro Real: zweiter Preis als bestes Opernhaus",
     "El Teatro Real ha ganado el premio... A. una vez · B. tres veces · C. dos veces", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Sevilla: el domingo 29 votó por la mañana y por la tarde encendió la primera vela de Adviento. Diego vive en Madrid: el lunes 30 compró un libro en el Cyber Monday y el martes 1 siguió la segunda ronda de la Copa del Rey. Los dos leen el resultado con su fecha.", 16.5, lh=1.3, split=False)
f.ex("A2", "Multiple Choice", "A", "Lucía wählte am Sonntagmorgen",
     "¿Quién votó el domingo por la mañana? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "B", "Diego kaufte am Montag ein Buch",
     "El lunes 30, Diego... A. votó · B. compró un libro · C. durmió", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "A", "Beide lesen das Ergebnis mit Datum",
     "Los dos leen el resultado... A. con su fecha · B. sin fecha · C. en inglés", size=15.5, gap=1)
f.ex("A2", "Multiple Choice", "B", "Titel: zwei Städte, ein Wahlsonntag",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un domingo» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Sätze bilden", "El domingo votamos en España.", "Zeit zuerst, Verb an 2. Stelle",
     "el domingo / votamos / en España → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("A2", "Sätze bilden", "El lunes compramos por internet.", "Zeitangabe zuerst",
     "el lunes / compramos / por internet → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("B1", "Sätze bilden", "El viernes empieza la jornada 15.", "Zeitangabe zuerst, Verb an 2. Stelle, Subjekt danach",
     "el viernes / empieza / la jornada 15 → ___", instr="Sätze bilden", size=15.5, gap=1)
f.ex("B1", "Sätze bilden", "¿A qué hora empieza el escrutinio?", "Fragewort am Satzanfang",
     "¿ / a qué hora / empieza / el escrutinio / ? → ___", instr="Sätze bilden", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Übersetzen", "Sonntag ist Wahltag.", "wie im Text",
     "El domingo es el día de votar. → ___", instr="Übersetzen", size=15.5, gap=1)
f.ex("A2", "Übersetzen", "Am Montag kaufen wir online ein Buch.", "wie im Text",
     "El lunes compramos un libro por internet. → ___", instr="Übersetzen", size=15.5, gap=1)
f.ex("B1", "Übersetzen", "El escrutinio general es del 4 al 7 de diciembre.", "escrutinio general = amtliche Auszählung",
     "Die amtliche Auszählung läuft vom 4. bis 7. Dezember. → ___", instr="Übersetzen", size=15.5, gap=1)
f.ex("B2", "Übersetzen", "Cada escaño tiene que contar.", "tener que = müssen",
     "Jeder Sitz muss zählen. → ___", instr="Übersetzen", size=15.5, gap=1)
f.head("F　LAS PALABRAS DEL 29N", 22, OLIVE, 5)
f.match_set("B2", "Wörter zuordnen",
            ["el escrutinio", "el escaño", "la mayoría", "el pacto"],
            ["un acuerdo entre partidos",
             "el recuento de los votos",
             "un asiento en el Congreso",
             "más de la mitad de los votos"],
            ["b", "c", "d", "a"],
            ["escrutinio = Auszählung b", "escaño = Sitz c", "mayoría = Mehrheit d", "pacto = Pakt a"],
            instr="Zuordnen")
f.head("G　DIÁLOGO EN EL COLEGIO", 22, OLIVE, 5)
f.ex("B1", "Lückentext (Auswahl)", "A", "vengo a votar = ich komme zum Wählen",
     "— Buenos días, vengo a ___. (A. votar · B. cantar)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "documento de identidad = Ausweis",
     "— ¿Tiene su documento de ___? (A. identidad · B. puente)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "¿dónde está la urna? = Wo ist die Urne?",
     "— ¿Dónde está la ___? (A. urna · B. guitarra)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "la papeleta va en el sobre = Stimmzettel in den Umschlag",
     "— La papeleta va en el ___. (A. sobre · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Lückentext (Auswahl)", "A", "¿a qué hora cierra el colegio? = Wann schließt das Wahllokal?",
     "— ¿A qué hora ___ el colegio? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Schreibaufgabe; Mustertext (99 Wörter) unten.")
f.ex("B1", "Schreiben", "(offene Aufgabe, Mustertext unten)", "Mustertext in Abschnitt H (99 Wörter)",
     "«¿Qué harías tú en la semana del puente?» Escribe 80–100 palabras: tu lunes 30, tu viernes 4 y tu domingo 6.", instr="Schreiben", size=15.5, gap=1)
MODELO = ("Vivo en Madrid, y el domingo 29 voté por primera vez: en persona, en mi colegio, a las diez. "
          "El lunes 30 compré un libro por internet, en el Cyber Monday, comparando precios. "
          "El viernes 4 empieza la jornada 15: el domingo 6, Athletic–Real Madrid en San Mamés, a las 16:15. "
          "Y el escrutinio general, del 4 al 7 de diciembre: leeré el resultado con su fecha, provincia a provincia. "
          "El domingo 6 también es el Día de la Constitución: cuatro días de puente, del sábado 5 al martes 8. "
          "Por la noche, encenderé la segunda vela. "
          "¡Qué semana!")
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended y=", f.y)

# ---- P8 image: swan pen, in the free space of the last exercise column ----
iy8 = f.y + 24
ih8 = 100  # de instr/bridge run ~30px taller than core; keep caption above the RESPUESTAS rule
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú. El texto modelo tiene 99 palabras.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

# ================= RESPUESTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPUESTAS　Antworten — nach Seiten geordnet, Nummer suchen", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Jede Antwort mit kurzer Erklärung　✓ = Mustertext", 19.5, "sans", False, GREY, anchor="end")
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
