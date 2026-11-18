# -*- coding: utf-8 -*-
# W48 ES core (VOL.5) — P3 Advent & Christmas / P4 Champions J5 + LaLiga J14. Fresh text, structure mirrors W47.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　Kultur", "La Lucerna", "A2 → B1　Adviento y Navidad　Advent und Weihnachten")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Se enciende el Adviento: cuatro velas hacia la Navidad", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2 → B1")
f.para("El domingo 29 de noviembre empieza el Adviento: cuatro domingos de espera antes de la Navidad.")
f.para("La corona de Adviento es un círculo de ramas verdes con cuatro velas: tres moradas y una rosada. Cada domingo se enciende una vela más. La primera, morada, es la vela de la esperanza; la rosada, la tercera, se enciende el domingo 13 de diciembre, el domingo de Gaudete, «alégrense».")
f.para("Y las calles ya brillan: en Madrid, las luces de Navidad se encendieron el sábado 21 de noviembre en la plaza de Cibeles, y se apagan el 6 de enero, el día de Reyes. Los mercados de Navidad abren sus puestos de dulces y regalos.")
f.para("Y en casa, otra fecha: el árbol se pone, en muchas casas, el 8 de diciembre, el día de la Inmaculada. Pero otros lo ponen ya, con el Adviento: el 29 de noviembre es la otra gran fecha para decorar la casa.")
f.gloss("la corona der Adventskranz · la vela die Kerze · la esperanza die Hoffnung · el mercado navideño der Weihnachtsmarkt · el árbol de Navidad der Weihnachtsbaum.")
f.head("LO QUE QUEDA DE NOVIEMBRE", 24)
f.para("El otoño termina y llega la Navidad: las tardes cortas, las luces en la calle y, en la agenda, una fecha que ya mira toda España: el domingo 29 de noviembre, las elecciones generales (página 6).")
f.end_report()

# col 3: Advent calendar image + facts + ¿Y tú? (sequential)
ix = COLX[3]
image(p, "adviento_kepler.jpg", ix, 200, CW, 314)
cy3 = caption(p, ix, 514, CW, "«Im Lande des Christkinds» (En la tierra del Niño Jesús): un calendario de Adviento de 1903, con ventanitas que se abrían día a día hasta la Navidad.",
              "Imagen: Richard Ernst Kepler, 1903 — dominio público (Wikimedia Commons)")
facts = ["El Adviento empieza el domingo 29 de noviembre: se enciende la primera vela morada.",
         "La corona tiene cuatro velas: tres moradas y una rosada, la de Gaudete.",
         "En Madrid, las luces se encendieron el 21 de noviembre y se apagan el 6 de enero."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "EL ADVIENTO, EN TRES DATOS", 23, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿En tu país hay una fiesta de luces en diciembre? ¿Cuándo pones el árbol de Navidad? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Gibt es in deinem Land im Dezember ein Lichterfest? Wann stellst du den Weihnachtsbaum auf? Schreib zwei Sätze und schick sie ein.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　UND DU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Gibt es in deinem Land im Dezember ein Lichterfest? Wann stellst du den Weihnachtsbaum auf? Schreib zwei Sätze und schick sie ein.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Übungen zu Seite 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Aufgaben gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　¿VERDADERO O FALSO?", 25)
e.bridge("Lies den Text auf Seite 3: richtig oder falsch?")
e.ex("A2", "Richtig oder falsch", "Verdadero", "Der Advent beginnt am Sonntag, 29. November",
     "El Adviento empieza el domingo 29 de noviembre. ¿Verdadero o falso?", instr="Richtig oder falsch", size=20, gap=8)
e.ex("A2", "Richtig oder falsch", "Falso", "Der Kranz hat vier Kerzen, nicht fünf",
     "La corona de Adviento tiene cinco velas. ¿Verdadero o falso?", instr="Richtig oder falsch", size=20, gap=8)
e.ex("A2", "Richtig oder falsch", "Verdadero", "Die erste Kerze ist die lila Kerze der Hoffnung",
     "La primera vela es morada, la vela de la esperanza. ¿Verdadero o falso?", instr="Richtig oder falsch", size=20, gap=8)
e.ex("B1", "Richtig oder falsch", "Falso", "Madrids Lichter aus am 6. Januar, nicht 25. Dezember",
     "Las luces de Madrid se apagan el 25 de diciembre. ¿Verdadero o falso?", instr="Richtig oder falsch", size=20, gap=8)
e.ex("A2", "Richtig oder falsch", "Verdadero", "Viele Familien: Baum am 8. Dezember aufstellen",
     "En muchas casas, el árbol se pone el 8 de diciembre. ¿Verdadero o falso?", instr="Richtig oder falsch", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("Fülle die Lücken mit den Wörtern aus dem Kasten.")
e.para("corona · vela · esperanza · mercado · árbol", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Sätze vervollständigen", "corona", "corona = Adventskranz",
     "La ___ de Adviento tiene cuatro velas.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "vela", "vela = Kerze",
     "Cada domingo se enciende una ___.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "esperanza", "esperanza = Hoffnung",
     "La primera vela es la de la ___.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "mercado", "mercado = Markt",
     "En el ___ de Navidad venden dulces.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "árbol", "árbol = Baum",
     "El ___ se pone el 8 de diciembre.", instr="Ausfüllen", size=20, gap=8)
e.head("C　COMPRENSIÓN", 25)
e.bridge("Wähle die richtige Antwort.")
e.ex("A2", "Multiple Choice", "B", "Die rosa Kerze wird am dritten Sonntag angezündet",
     "¿Cuándo se enciende la vela rosada? A. el primer domingo · B. el tercer domingo · C. el segundo domingo", size=20, gap=8)
e.ex("A2", "Multiple Choice", "B", "Lichter an der Plaza de Cibeles eingeschaltet",
     "¿Dónde se encendieron las luces de Madrid? A. en el Retiro · B. en la plaza de Cibeles · C. en Sevilla", size=20, gap=8)
e.ex("B1", "Multiple Choice", "C", "Der Advent hat vier Sonntage",
     "El Adviento tiene... A. dos domingos · B. tres domingos · C. cuatro domingos", size=20, gap=8)
e.ex("B1", "Multiple Choice", "B", "Der Advent beginnt am 29. November",
     "¿Qué se enciende el domingo 29? A. la segunda vela · B. la primera vela · C. el árbol", size=20, gap=8)
e.head("D　CONSTRUIR FRASES", 25)
e.bridge("Bilde aus den Wörtern richtige Sätze.")
e.ex("A2", "Sätze bilden", "El Adviento empieza el domingo 29 de noviembre.", "S + V + Zeit",
     "el Adviento / empieza / el domingo 29 de noviembre → ___", instr="Sätze bilden", size=20, gap=8)
e.ex("B1", "Sätze bilden", "En Madrid brillan las luces de Navidad.", "Ort + Verb",
     "en Madrid / brillan / las luces de Navidad → ___", instr="Sätze bilden", size=20, gap=8)
e.ex("B1", "Sätze bilden", "La corona tiene cuatro velas.", "Subjekt + Verb + Objekt",
     "la corona / tiene / cuatro velas → ___", instr="Sätze bilden", size=20, gap=8)
e.ex("B1", "Sätze umformen", "Todos preguntan cuándo se enciende la vela.", "indirekt.",
     "«¿Cuándo se enciende la vela?» (todos preguntan) → ___", instr="Umformen", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · DEPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("DEPORTE　SPORT", "La Lucerna", "NIVEL B1　La Champions decide y la Liga no para　Die Champions League entscheidet, die Liga läuft weiter")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("La Champions decide y la Liga no para", 32)
f.byline("De la redacción deportiva de La Lucerna　Nivel de lectura: B1")
f.para("La jornada 5 de la Champions se juega el martes 24 y el miércoles 25 de noviembre. Cinco equipos españoles buscan su sitio: los ocho primeros pasan directos a octavos; del 9 al 24, a la repesca.")
f.para("El Real Madrid llega con 12 puntos y recibe al PSV el martes a las 21:00 en el Bernabéu. El Barça, con 9, viaja a Bakú: el miércoles, a las 18:45, juega contra el Sabah, un debutante. Y el Atlético, con 4, recibe al Viking el miércoles a las 21:00 en el Metropolitano.")
f.para("También juegan el Betis y el Villarreal: el Betis visita al Slovan de Bratislava el martes a las 21:00, y el Villarreal visita al Slavia de Praga el miércoles a las 18:45. En la jornada 4, el Barça ganó 3–0 al Aston Villa, el Madrid 3–2 al AEK y el Atlético perdió 0–2 con el Bayern.")
f.para("Y la Liga no para: la jornada 14 se juega del viernes 27 al lunes 30. El sábado, el Madrid recibe al Alavés a las 21:00; el domingo, el Barça visita al Deportivo a las 16:15 — el mismo día de las elecciones. Y en Cheste, el Gran Premio de motociclismo de la Comunitat Valenciana se corre el domingo a las 14:00.")
f.gloss("la repesca die Play-offs · el debutante der Neuling · la jornada der Spieltag · el Gran Premio der Grand Prix.")
f.end_report()

# col 3: champions box + ¿Y tú? (sequential)
bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "LA CHAMPIONS, JORNADA 5", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Martes 24: Real Madrid–PSV, 21:00; Slovan–Betis, 21:00. Miércoles 25: Sabah–Barça, 18:45; Atlético–Viking, 21:00; Slavia–Villarreal, 18:45. Cinco equipos españoles, dos noches europeas.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "¿Y tú? El martes a las 21:00, ¿qué miras: el Madrid–PSV o el Betis en Bratislava? ¿Quién gana la Champions: el Madrid o el Barça? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Welches Spiel schaust du dir am Dienstag um 21:00 Uhr an: Real Madrid–PSV oder Betis auswärts? Wer gewinnt die Champions League: Real Madrid oder Barça? Schreib zwei Sätze auf Spanisch und schick sie ein.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "¿Y TÚ?　UND DU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Welches Spiel schaust du dir am Dienstag um 21:00 Uhr an: Real Madrid–PSV oder Betis auswärts? Wer gewinnt die Champions League: Real Madrid oder Barça? Schreib zwei Sätze auf Spanisch und schick sie ein.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- fixture table (full width) ----
ty = 1140
p.text(MX, ty, "LA JORNADA 14　LOS SEIS PARTIDOS DE LA SEMANA　Spieltag 14: sechs Schlüsselspiele", 26, "sans", True, OLIVE)
rows = [
    ("VIE 27 · 21:00", "Levante – Racing (abre la jornada 14, en el Ciutat de València)"),
    ("SÁB 28 · 18:30", "Elche – Atlético (el Atlético visita el Martínez Valero)"),
    ("SÁB 28 · 21:00", "Real Madrid – Alavés (en el Bernabéu)"),
    ("DOM 29 · 16:15", "Deportivo – Barcelona (el Barça visita Riazor, día de elecciones)"),
    ("DOM 29 · 21:00", "Real Sociedad – Sevilla (cierra el domingo)"),
    ("LUN 30 · 21:00", "Espanyol – Getafe (cierra la jornada 14)"),
]
yy = ty + 16
for i, (d, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Horarios en hora peninsular. La jornada 14 se juega del viernes 27 al lunes 30: estos son sus seis partidos clave; el resto de la jornada, en la web de LaLiga."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Übungen zu Seite 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Aufgaben gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Lies den Text auf Seite 4 und wähle die richtige Antwort.")
e.ex("B1", "Multiple Choice", "A", "Real Madrid empfängt PSV mit 12 Punkten",
     "El Real Madrid llega a la jornada 5 con... A. 12 puntos · B. 9 puntos · C. 4 puntos", size=20, gap=8)
e.ex("B1", "Multiple Choice", "B", "Champions-League-Spieltag 5, 24.–25. November",
     "La jornada 5 de la Champions es... A. el 20–21 · B. el 24–25 · C. el 29–30", size=20, gap=8)
e.ex("B1", "Multiple Choice", "C", "Barça auswärts bei Sabah, Mittwoch 18:45 Uhr",
     "El Barça juega contra el Sabah el miércoles a las... A. 21:00 · B. 14:00 · C. 18:45", size=20, gap=8)
e.ex("B1", "Multiple Choice", "B", "Barça auswärts bei Deportivo, Sonntag 16:15 Uhr",
     "El Deportivo–Barça se juega el domingo a las... A. 14:00 · B. 16:15 · C. 21:00", size=20, gap=8)
e.ex("B1", "Multiple Choice", "A", "Motorrad-Grand-Prix in Cheste, Sonntag 14:00 Uhr",
     "El Gran Premio de motociclismo es en... A. Cheste · B. Madrid · C. Sevilla", size=20, gap=8)
e.head("B　LAS PALABRAS", 25)
e.match_set("B1", "Wörter zuordnen",
            ["la jornada", "la repesca", "el debutante", "el Gran Premio"],
            ["un equipo que juega por primera vez",
             "una fecha del campeonato, con diez partidos",
             "la carrera grande de motos del domingo",
             "la ronda para los puestos 9 al 24"],
            ["b", "d", "a", "c"],
            ["jornada = Spieltag b", "repesca = Play-offs d", "debutante = Neuling a", "Gran Premio = Grand Prix c"],
            instr="Zuordnen")
e.head("C　COMPARATIVOS", 25)
e.bridge("Ergänze den Komparativ oder die -ísimo-Form des Wortes in Klammern.")
e.ex("B1", "Sätze vervollständigen", "más importante", "más + importante (wichtiger als ein Spiel)",
     "El Madrid–PSV es ___ que un amistoso. (importante)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "muchísimos", "muchísimos aficionados = sehr viele Fans",
     "El Bernabéu espera a ___ aficionados. (muchos)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "peor", "Der Komparativ von malo ist peor",
     "Perder en Bakú sería la ___ (malo) noticia de la semana.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "mejor", "Der Komparativ von bueno ist mejor",
     "Ganar la jornada sería la ___ (bueno) noticia del otoño.", instr="Ausfüllen", size=20, gap=8)
e.head("D　EL PRETÉRITO INDEFINIDO", 25)
e.bridge("Setze die Sätze ins pretérito indefinido (Vergangenheit).")
e.ex("B1", "Sätze umformen", "El Barça ganó 3–0 al Aston Villa.", "ganar → ganó",
     "El Barça gana 3–0 al Aston Villa. → ___", instr="Umformen", size=20, gap=8)
e.ex("B1", "Sätze umformen", "El Madrid ganó 3–2 al AEK.", "ganar → ganó",
     "El Madrid gana 3–2 al AEK. → ___", instr="Umformen", size=20, gap=8)
e.ex("B1", "Sätze umformen", "El Atlético perdió 0–2 con el Bayern.", "perder → perdió",
     "El Atlético pierde 0–2 con el Bayern. → ___", instr="Umformen", size=20, gap=8)
e.ex("B1", "Sätze umformen", "La Liga volvió el viernes 20.", "volver → volvió",
     "La Liga vuelve el viernes 20. → ___", instr="Umformen", size=20, gap=8)
e.ex("B1", "Sätze umformen", "La jornada 13 cerró el lunes 23.", "cerrar → cerró",
     "La jornada 13 cierra el lunes 23. → ___", instr="Umformen", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-deporte.svg")
print("P4 saved, exercises so far:", len(REG))
