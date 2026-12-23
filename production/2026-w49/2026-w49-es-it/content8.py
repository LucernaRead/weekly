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
p.band("EJERCICIOS Y RESPUESTAS　Esercizi e risposte", "La Lucerna", "Pagina 8　La gran prueba de la semana + todas las respuestas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETA LA CRÓNICA", 22, OLIVE, 5)
f.ex("B1", "Cloze (scelta)", "A", "las luces brillan = le luci brillano",
     "El lunes, las luces de Navidad ___ en Madrid. (A. brillan · B. duermen)", size=15.5, gap=1)
f.ex("B1", "Cloze (scelta)", "B", "Scrutinio ufficiale 4–7 dicembre",
     "El escrutinio general ___ del 4 al 7 de diciembre. (A. termina · B. es)", size=15.5, gap=1)
f.ex("B1", "Cloze (scelta)", "A", "Copa dal 1° dicembre",
     "La Copa del Rey ___ el 1 de diciembre. (A. empieza · B. termina)", size=15.5, gap=1)
f.ex("B1", "Cloze (scelta)", "B", "Cyber Monday di lunedì",
     "El Cyber Monday es el ___. (A. domingo · B. lunes)", size=15.5, gap=1)
f.ex("B1", "Cloze (scelta)", "A", "Champions di nuovo l'8 dicembre",
     "La Champions ___ el martes 8. (A. vuelve · B. duerme)", size=15.5, gap=1)
f.ex("B1", "Cloze (scelta)", "B", "Costituzione domenica 6",
     "El Día de la Constitución es el ___. (A. lunes · B. domingo)", size=15.5, gap=1)
f.ex("B1", "Cloze (scelta)", "A", "Seconda candela d'Avvento il 6",
     "La segunda vela se ___. (A. enciende · B. apaga)", size=15.5, gap=1)
f.ex("B1", "Cloze (scelta)", "A", "Domenica 29 la Spagna ha votato",
     "El domingo 29, España ___. (A. votó · B. durmió)", size=15.5, gap=1)
f.head("B　PREGUNTAS GENERALES", 22, OLIVE, 5)
f.ex("A2", "Scelta multipla", "A", "Nuove Cortes il 23 dicembre",
     "Las nuevas Cortes se constituyen el... A. 23 de diciembre · B. 6 de diciembre · C. 29 de noviembre", size=15.5, gap=1)
f.ex("A2", "Scelta multipla", "B", "Costituzione domenica 6",
     "El Día de la Constitución es el... A. viernes 4 · B. domingo 6 · C. lunes 30", size=15.5, gap=1)
f.ex("A2", "Scelta multipla", "A", "Copa: 1–3 dicembre",
     "La segunda ronda de la Copa es del... A. 1 al 3 de diciembre · B. 4 al 7 de diciembre · C. 8 al 9 de diciembre", size=15.5, gap=1)
f.ex("B1", "Scelta multipla", "C", "Athletic–Real domenica 16:15",
     "El Athletic–Real Madrid es el domingo a las... A. 14:00 · B. 18:30 · C. 16:15", size=15.5, gap=1)
f.ex("B1", "Scelta multipla", "B", "Cyber Monday lunedì 30",
     "El Cyber Monday es el... A. domingo 6 · B. lunes 30 · C. viernes 4", size=15.5, gap=1)
f.ex("B1", "Scelta multipla", "C", "Maggioranza assoluta: 176 seggi",
     "La mayoría absoluta son... A. 350 escaños · B. 174 escaños · C. 176 escaños", size=15.5, gap=1)
f.ex("B2", "Scelta multipla", "B", "Sondaggi vietati 24–28 novembre",
     "No se publican encuestas del... A. 13 al 15 · B. 24 al 28 · C. 29 al 30", size=15.5, gap=1)
f.ex("B1", "Scelta multipla", "C", "Teatro Real: secondo premio",
     "El Teatro Real ha ganado el premio... A. una vez · B. tres veces · C. dos veces", size=15.5, gap=1)
f.head("C　LEE Y RESPONDE", 22, OLIVE, 5)
f.para("Lucía vive en Sevilla: el domingo 29 votó por la mañana y por la tarde encendió la primera vela de Adviento. Diego vive en Madrid: el lunes 30 compró un libro en el Cyber Monday y el martes 1 siguió la segunda ronda de la Copa del Rey. Los dos leen el resultado con su fecha.", 16.5, lh=1.3, split=False)
f.ex("A2", "Scelta multipla", "A", "Lucía ha votato domenica mattina",
     "¿Quién votó el domingo por la mañana? A. Lucía · B. Diego · C. los dos", size=15.5, gap=1)
f.ex("A2", "Scelta multipla", "B", "Diego lunedì ha comprato un libro",
     "El lunes 30, Diego... A. votó · B. compró un libro · C. durmió", size=15.5, gap=1)
f.ex("A2", "Scelta multipla", "A", "Entrambi leggono il risultato con la data",
     "Los dos leen el resultado... A. con su fecha · B. sin fecha · C. en inglés", size=15.5, gap=1)
f.ex("A2", "Scelta multipla", "B", "Titolo: due città, una domenica",
     "El mejor título es... A. «Una tormenta» · B. «Dos ciudades, un domingo» · C. «El Clásico»", size=15.5, gap=1)
f.head("D　CONSTRUYE FRASES", 22, OLIVE, 5)
f.ex("A2", "Formare frasi", "El domingo votamos en España.", "Tempo all'inizio, verbo secondo",
     "el domingo / votamos / en España → ___", instr="Formare frasi", size=15.5, gap=1)
f.ex("A2", "Formare frasi", "El lunes compramos por internet.", "Tempo all'inizio",
     "el lunes / compramos / por internet → ___", instr="Formare frasi", size=15.5, gap=1)
f.ex("B1", "Formare frasi", "El viernes empieza la jornada 15.", "Tempo all'inizio, verbo secondo, soggetto dopo",
     "el viernes / empieza / la jornada 15 → ___", instr="Formare frasi", size=15.5, gap=1)
f.ex("B1", "Formare frasi", "¿A qué hora empieza el escrutinio?", "Parola interrogativa all'inizio",
     "¿ / a qué hora / empieza / el escrutinio / ? → ___", instr="Formare frasi", size=15.5, gap=1)
f.head("E　TRADUCE", 22, OLIVE, 5)
f.ex("A2", "Traduci", "La domenica è il giorno del voto.", "Confronta con il testo",
     "El domingo es el día de votar. → ___", instr="Traduci", size=15.5, gap=1)
f.ex("A2", "Traduci", "Il lunedì compriamo un libro su internet.", "Confronta con il testo",
     "El lunes compramos un libro por internet. → ___", instr="Traduci", size=15.5, gap=1)
f.ex("B1", "Traduci", "El escrutinio general es del 4 al 7 de diciembre.", "escrutinio general = scrutinio ufficiale",
     "Lo scrutinio ufficiale: 4–7 dicembre. → ___", instr="Traduci", size=15.5, gap=1)
f.ex("B2", "Traduci", "Cada escaño tiene que contar.", "tener que = dovere",
     "Ogni seggio deve contare. → ___", instr="Traduci", size=15.5, gap=1)
f.head("F　LAS PALABRAS DEL 29N", 22, OLIVE, 5)
f.match_set("B2", "Abbinare parole",
            ["el escrutinio", "el escaño", "la mayoría", "el pacto"],
            ["un acuerdo entre partidos",
             "el recuento de los votos",
             "un asiento en el Congreso",
             "más de la mitad de los votos"],
            ["b", "c", "d", "a"],
            ["escrutinio = scrutinio, b", "escaño = seggio, c", "mayoría = maggioranza, d", "pacto = accordo, a"],
            instr="Abbina le parole")
f.head("G　DIÁLOGO EN EL COLEGIO", 22, OLIVE, 5)
f.ex("B1", "Cloze (scelta)", "A", "vengo a votar = vengo a votare",
     "— Buenos días, vengo a ___. (A. votar · B. cantar)", size=15.5, gap=1)
f.ex("B1", "Cloze (scelta)", "A", "documento de identidad = documento d'identità",
     "— ¿Tiene su documento de ___? (A. identidad · B. puente)", size=15.5, gap=1)
f.ex("B1", "Cloze (scelta)", "A", "¿dónde está la urna? dov'è l'urna?",
     "— ¿Dónde está la ___? (A. urna · B. guitarra)", size=15.5, gap=1)
f.ex("B1", "Cloze (scelta)", "A", "la papeleta va en el sobre = la scheda va nella busta",
     "— La papeleta va en el ___. (A. sobre · B. derbi)", size=15.5, gap=1)
f.ex("B1", "Cloze (scelta)", "A", "¿a qué hora cierra el colegio? a che ora chiude il seggio?",
     "— ¿A qué hora ___ el colegio? (A. cierra · B. canta)", size=15.5, gap=1)
f.head("H　ESCRIBE TÚ", 22, OLIVE, 5)
f.bridge("Tema libero; modello (99 parole) sotto.")
f.ex("B1", "Scrivi", "(tema libero; modello sotto)", "Modello in questa pagina, sezione H (99 parole)",
     "«¿Qué harías tú en la semana del puente?» Escribe 80–100 palabras: tu lunes 30, tu viernes 4 y tu domingo 6.", instr="Scrivi", size=15.5, gap=1)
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
ih8 = 130
image(p, "swan_pen.jpg", COLX[3], iy8, CW, ih8)
caption(p, COLX[3], iy8 + ih8, CW,
        "La pluma del escritor: escribe tú. El texto modelo tiene 99 palabras.",
        "Pluma de cisne — dominio público (Wikimedia Commons)")
print("P8 image bottom approx", iy8 + ih8 + 90)

# ================= RESPUESTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPUESTAS　Risposte per pagina", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Una nota in italiano per esercizio　✓ = tema con modello", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Scrivi":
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
