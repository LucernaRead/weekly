# -*- coding: utf-8 -*-
# 2027-w01 ES core (VOL.11) — P3 Alcoy/cultura + P4 Copa/Liga.
# TO-FILL: Copa octavos scores (5-7 Jan); LaLiga J19 scores (8-10 Jan).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　Kultur", "La Lucerna", "A2 → B1　Alcoy, la más antigua　Der älteste Dreikönigsumzug")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Alcoy: la cabalgata más antigua de España", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2 → B1")
f.para("Cada ciudad tiene su cabalgata, pero una se lleva el título de la más antigua. En Alcoy, en la provincia de Alicante, la cabalgata de Reyes se documenta por primera vez en 1866, en el Diario de Alcoy, y se celebra de forma continuada desde 1885. La recuperó una sociedad recreativa, El Panerot, y desde entonces la ciudad la ha hecho suya: es Fiesta de Interés Turístico Nacional y Bien de Interés Cultural inmaterial.")
f.para("La fiesta de Alcoy no es un solo desfile, es una trilogía. Primero, les Pastoretes: niños vestidos de pastores desfilan con sus rebaños. Después, el Bando Real, la tarde del 4 de enero: un embajador recorre la ciudad y anuncia en verso la llegada de los Reyes, mientras los pajes recogen las cartas de los niños en buzones. Y el martes 5, al anochecer, la cabalgata: sale a las 18:00 de la zona alta, baja por El Camí y Sant Nicolau y llega a la plaza de España hacia las 20:00, donde los Reyes adoran al Niño en un belén viviente, con fuegos artificiales. Termina hacia las 22:00.")
f.para("Lo que no se ve en otras ciudades son las escaleras: los pajes suben con largas escaleras de mano hasta los balcones y entregan los regalos en mano, casa a casa. Participan más de mil alcoyanos: pajes, antorcheros, bandas de música y grupos de danza. El ambiente de la noche del 5 se rellena tras la fiesta: [TO-FILL — ALCOY, ambiente y asistencia, martes 5].")
f.para("La tradición tiene también su papel: la carta. Antes de la cabalgata, los niños escriben a Melchor, Gaspar y Baltasar: cuentan cómo se han portado y piden sus regalos con la fórmula cortés «me gustaría». La noche del 5 dejan los zapatos en el balcón o junto al árbol, con agua y algo de comer para los camellos. Y el miércoles 6 por la mañana, los regalos están allí, junto a los zapatos.")
f.gloss("el bando, die Verkündung · el paje, der Begleiter · el belén, die Krippenszene · la escalera, die Leiter · el balcón, der Balkon.")
f.head("TRES REYES, TRES NOMBRES", 24)
f.para("Melchor, Gaspar y Baltasar son los tres nombres de la tradición. En la cabalgata cada uno va en su carroza y saluda a los niños; los pajes lanzan caramelos y recogen las últimas cartas. En muchas casas se deja un zapato por persona: así los Reyes saben cuántos regalos dejar en cada casa.")
f.para("Tres noches y un solo enero: el lunes 4 se anuncia, el martes 5 desfilan y el miércoles 6 se abren los regalos. Alcoy lo hace desde 1885; el resto de España, cada año, a su manera.")
f.para("La cultura de esta semana no es un museo: es una escalera apoyada en un balcón y un niño que espera despierto.")
f.para("Otras ciudades tienen su fecha propia: Igualada documenta su cabalgata desde 1895 y Granada celebra la suya desde 1912. Pero el título de la más antigua, con papeles de 1866 y continuidad desde 1885, sigue en Alcoy. La lección para el lector es de fechas: documentar no es lo mismo que celebrar sin parar, y esta página distingue las dos cosas.")
f.para("Y si no hay cabalgata cerca, queda la carta: escribirla en español, con saludo, balance y petición, es el ejercicio de Reyes que cabe en cualquier casa.")
f.box("LA TRILOGÍA DE ALCOY　× 3", [
    ("Pastoretes — niños pastores con sus rebaños (kleine Hirten im Umzug)", "serif", False, INK, 21, 1.36),
    ("4 ene — el Bando Real anuncia a los Reyes (Verkündung der Ankunft)", "serif", False, INK, 21, 1.36),
    ("5 ene 18:00 — la cabalgata; 20:00, la Adoración (Umzug und Anbetung)", "serif", False, INK, 21, 1.36),
])
f.end_report()

ix = COLX[3]
image(p, "alcoy_vista.jpg", ix, 200, CW, 300)
cy3 = caption(p, ix, 500, CW - 8, "Alcoy, en Alicante: su cabalgata se celebra desde 1885 y es la más antigua de España.",
              "Zarateman, CC0 (Wikimedia Commons)")
shb = ["El Bando Real se pronuncia en verso la tarde del 4 de enero, desde 1924.",
       "Los pajes de Alcoy suben con escaleras hasta los balcones para entregar los regalos.",
       "En 1914 la cabalgata no pudo salir por una fuerte nevada."]
sy3 = cy3 + 24
sh = 48 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.53 + 33 for t in shb)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "ALCOY EN TRES DATOS", 24, "sans", True, OLIVE)
yy3 += 52
for t in shb:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Has visto una cabalgata de Reyes? ¿Qué pedirías en tu carta este año? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Hast du einen Dreikönigsumzug gesehen? Was wünschst du dir im Brief? Schreib zwei Sätze.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　Und du?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Hast du einen Dreikönigsumzug gesehen? Was wünschst du dir im Brief? Schreib zwei Sätze.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Übungen zu Seite 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Aufgaben gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Lies Seite 3 und wähle die richtige Antwort.")
e.ex("A2", "Multiple Choice", "B", "Alcoy-Umzug seit 1885 ohne Pause",
     "La cabalgata de Alcoy se celebra de forma continuada desde... A. 1866 · B. 1885 · C. 1924", size=20, gap=8)
e.ex("A2", "Multiple Choice", "C", "1866 erste Nachricht belegt",
     "La primera noticia documentada es de... A. 1885 · B. 1914 · C. 1866", size=20, gap=8)
e.ex("B1", "Multiple Choice", "A", "Bando Real am 4. Januar",
     "El Bando Real anuncia a los Reyes el... A. 4 de enero · B. 6 de enero · C. 25 de diciembre", size=20, gap=8)
e.ex("B1", "Multiple Choice", "B", "Begleiter steigen per Leiter zum Balkon",
     "Los pajes de Alcoy entregan los regalos... A. por correo · B. subiendo con escaleras a los balcones · C. en la plaza", size=20, gap=8)
e.ex("B1", "Multiple Choice", "C", "1914 wegen starkem Schneefall ausgefallen",
     "En 1914 la cabalgata no salió por... A. la lluvia · B. el viento · C. una fuerte nevada", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("Mit den Wörtern aus dem Kasten ausfüllen.")
e.para("cabalgata · paje · escalera · carta · balcón", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Sätze vervollständigen", "cabalgata", "cabalgata = Dreikönigsumzug",
     "La ___ de Alcoy sale a las 18:00.", instr="Ausfüllen", size=20, gap=8)
e.ex("A2", "Sätze vervollständigen", "carta", "carta = Brief",
     "Los niños escriben una ___ a los Reyes.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "paje", "paje = Begleiter der Könige",
     "Cada ___ recoge cartas y lanza caramelos.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "escalera", "escalera = Leiter",
     "El paje sube con una ___ hasta el balcón.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "balcón", "balcón = Balkon",
     "La noche del 5 dejo los zapatos en el ___.", instr="Ausfüllen", size=20, gap=8)
e.head("C　EL FUTURO", 25)
e.bridge("Mit dem Futur vervollständigen.")
e.ex("B1", "Sätze vervollständigen", "saldrá", "salir → saldrá (wird losziehen)",
     "La cabalgata ___ a las 18:00. (salir)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "veremos", "ver → veremos (wir werden sehen)",
     "Nosotros ___ las carrozas en Cibeles. (ver)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "llegarán", "llegar → llegarán (werden ankommen)",
     "Los Reyes ___ el martes por la tarde. (llegar)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "habrá", "haber → habrá (es wird geben)",
     "___ caramelos para todos los niños. (haber)", instr="Ausfüllen", size=20, gap=8)
e.head("D　REESCRIBE", 25)
e.bridge("Schreibe die Sätze wie angegeben um.")
e.ex("B1", "Sätze umformen", "La cabalgata sale a las 18:00.", "Subjekt zuerst, Zeit am Ende",
     "Sale la cabalgata a las 18:00. → ___ (empieza por «La cabalgata»)", instr="Umschreiben", size=20, gap=8)
e.ex("B1", "Sätze umformen", "¿A qué hora sale la cabalgata?", "Fragewort am Anfang",
     "Sale a las 18:00. Pregunta la hora → ___", instr="Umschreiben", size=20, gap=8)
e.ex("B1", "Sätze umformen", "Los regalos están junto a los zapatos.", "estar für den Ort",
     "Los regalos / están / junto a los zapatos → ___", instr="Umschreiben", size=20, gap=8)
e.ex("B1", "Sätze umformen", "El martes hay cabalgata en Alcoy.", "hay = es gibt",
     "El martes / hay / cabalgata / en Alcoy → ___", instr="Umschreiben", size=20, gap=8)
e.end_report()
if e.ci < 3:
    sx = COLX[3]
    p.rect(sx, ey + 56, CW, 760, fill="#f0eee5")
    p.text(sx + 22, ey + 104, "PARA SEGUIR", 24, "sans", True, OLIVE)
    p.para(sx + 22, ey + 140, "Tres planes para esta semana: aprende tres palabras de Reyes (carroza, paje, roscón); el martes, sigue una cabalgata; y el miércoles, escribe tu carta con «me gustaría». Envía tus tres palabras a la redacción.", 21.5, "serif", False, INK, CW - 44, 1.42)
    p.para(sx + 22, ey + 470, "Weiter: Lerne drei Dreikönigswörter, sieh Di. den Umzug, schreib Mi. mit me gustaría.", 20, "sans", False, GREY, CW - 44, 1.42)
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · DEPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("DEPORTE　Sport", "La Lucerna", "NIVEL B1　Copa de Reyes y Liga　Königspokal und Liga")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("La Copa se juega en Reyes: ocho cruces, tres días", 32)
f.byline("De la redacción deportiva de La Lucerna　Nivel de lectura: B1")
f.para("Esta semana el fútbol no descansa en Reyes: se juega. Los octavos de final de la Copa del Rey se reparten en tres días, del martes 5 al jueves 7 de enero, a partido único y en el campo del equipo de menor categoría. Quedan dieciséis equipos: diez de Primera, tres de Segunda y tres de Primera Federación. El sorteo fue el 18 de diciembre en Las Rozas.")
f.para("Abre el Atlético el martes 5 a las 21:00 en Majadahonda, que juega por primera vez unos octavos. El miércoles 6, día de Reyes, hay tres partidos: Antequera–Real Sociedad a las 16:30, Athletic–Deportivo a las 18:45 y, a las 21:00, el CE Europa–Real Madrid en el Nou Sardenya de Barcelona, el único en abierto, por La 1 y TV3. El jueves 7 cierran Castellón–Betis a las 19:00, Tenerife–Sevilla a las 20:00 (19:00 en Canarias) y, a las 21:00, Sporting–Barcelona en El Molinón y Valencia–Alavés. Los resultados se rellenan tras cada partido: [TO-FILL — COPA, resultados del 5-7 de enero].")
f.para("Y el fin de semana, la Liga: la jornada 19, la última de la primera vuelta, va del viernes 8 al lunes 11. Abre el Elche–Getafe el viernes a las 21:00; el sábado, Atlético–Racing y Real Madrid–Levante; el domingo, Athletic–Villarreal y Osasuna–Barcelona en El Sadar. Cierra el lunes 11 el Sevilla–Celta, ya fuera de esta semana. Los resultados del 8 al 10 se rellenan tras la jornada: [TO-FILL — JORNADA 19, resultados del 8-10 de enero].")
f.para("Jugar en Reyes también es tradición: roscón al mediodía y fútbol por la tarde, con los regalos aún sin guardar.")
f.para("A partido único y en casa, el pequeño puede soñar noventa minutos: campos pequeños y la grada cerca.")
f.box("LA COPA　Der Königspokal", [
    ("5–7 ene — octavos, a partido único (Achtelfinale, ein Spiel)", "serif", False, INK, 21, 1.36),
    ("6 ene 21:00 — Europa–Real Madrid, en abierto (live im Free-TV)", "serif", False, INK, 21, 1.36),
    ("7 ene 21:00 — Sporting–Barcelona en El Molinón (in Gijón)", "serif", False, INK, 21, 1.36),
])
f.gloss("los octavos, das Achtelfinale · a partido único, ein Spiel entscheidet · el sorteo, die Auslosung · en abierto, im Free-TV · la jornada, der Spieltag.")
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 290, fill=BOX)
p.text(bx + 22, 240, "RESULTADOS: LA COPA", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Ganadores de los ocho cruces de octavos: [TO-FILL — tras los partidos del 5-7 de enero, fuente oficial].", 21.5, "serif", False, INK, CW - 44, 1.42)
p.rect(bx, 516, CW, 260, fill=BOX)
p.text(bx + 22, 556, "LA LIGA, JORNADA 19", 23, "sans", True, OLIVE)
p.para(bx + 22, 598, "Del viernes 8 al lunes 11. Domingo: Osasuna–Barcelona en El Sadar. Resultados: [TO-FILL].", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 802
etvous = "¿Y tú? ¿Verás el Europa–Real Madrid el día de Reyes? ¿Qué equipo pequeño puede dar la sorpresa? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Schaust du am Dreikönigstag Europa–Real Madrid? Welcher Kleine überrascht? Schreib zwei Sätze.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "¿Y TÚ?　Und du?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Schaust du am Dreikönigstag Europa–Real Madrid? Welcher Kleine überrascht? Schreib zwei Sätze.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

ty = 1140
p.text(MX, ty, "LA SEMANA DEL DEPORTE　Sporttermine der Woche", 26, "sans", True, OLIVE)
rows = [
    ("MAR 5 · 21:00", "Copa: Rayo Majadahonda – Atlético de Madrid"),
    ("MIÉ 6 · 16:30", "Copa: Antequera – Real Sociedad; 18:45 Athletic – Deportivo"),
    ("MIÉ 6 · 21:00", "Copa: CE Europa – Real Madrid, en La 1 y TV3"),
    ("JUE 7 · 19:00", "Copa: Castellón – Betis; 20:00 Tenerife – Sevilla"),
    ("JUE 7 · 21:00", "Copa: Sporting – Barcelona y Valencia – Alavés"),
    ("VIE 8 · 21:00", "Liga J19: Elche – Getafe"),
    ("SÁB 9 – DOM 10", "Liga J19: Atlético–Racing, Madrid–Levante, Athletic–Villarreal, Osasuna–Barça"),
    ("RESULTADOS", "[TO-FILL — Copa y jornada 19, fuente oficial]"),
]
yy = ty + 16
for i, (d, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Horarios en hora peninsular, salvo Tenerife–Sevilla (19:00 en Canarias). La jornada 19 se cierra el lunes 11 con el Sevilla–Celta. Resultados: [TO-FILL]."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1720
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Übungen zu Seite 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Aufgaben gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Lies Seite 4 und wähle die richtige Antwort.")
e.ex("B1", "Multiple Choice", "B", "Copa-Achtelfinale 5.–7. Jan.",
     "Los octavos de la Copa se juegan del... A. 2 al 4 de enero · B. 5 al 7 de enero · C. 8 al 11 de enero", size=20, gap=8)
e.ex("B1", "Multiple Choice", "A", "Ein Spiel, Heimrecht für den Kleineren",
     "Cada cruce es... A. a partido único, en campo del menor · B. a ida y vuelta · C. en campo neutral", size=20, gap=8)
e.ex("B1", "Multiple Choice", "C", "Europa–Real Madrid Mi. 21:00 Free-TV",
     "El Europa–Real Madrid es el miércoles a las... A. 16:30 · B. 18:45 · C. 21:00, en abierto", size=20, gap=8)
e.ex("B1", "Multiple Choice", "B", "Sporting–Barcelona Do. 21:00",
     "El Sporting–Barcelona es el jueves a las... A. 19:00 · B. 21:00 · C. 16:30", size=20, gap=8)
e.ex("B1", "Multiple Choice", "A", "Liga 19. Spieltag: Ende der Hinrunde",
     "La jornada 19 es... A. la última de la primera vuelta · B. la primera del año · C. la final", size=20, gap=8)
e.head("B　LAS PALABRAS", 25)
e.match_set("B1", "Wörter zuordnen",
            ["los octavos", "el sorteo", "en abierto", "la jornada"],
            ["una fecha del campeonato, con sus partidos",
             "en un canal gratuito, sin pagar",
             "el acto que decide los cruces",
             "la ronda de dieciséis equipos"],
            ["d", "c", "b", "a"],
            ["octavos=Achtelfinale d", "sorteo=Auslosung c", "en abierto=Free-TV b", "jornada=Spieltag a"],
            instr="Zuordnen")
e.head("C　COMPARATIVOS", 25)
e.bridge("Mit Komparativ oder -ísimo des Wortes in Klammern ausfüllen.")
e.ex("B1", "Sätze vervollständigen", "más antigua", "más + antigua (ältester Umzug)",
     "La de Alcoy es la cabalgata ___ de España. (antigua)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "muchísimos", "muchísimos caramelos, sehr viele Bonbons",
     "Los pajes lanzan ___ caramelos. (muchos)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "peor", "Komparativ von malo: peor",
     "Perder en casa sería el ___ (malo) regalo de Reyes.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "mejor", "Komparativ von bueno: mejor",
     "Ganar en Reyes sería el ___ (bueno) comienzo del año.", instr="Ausfüllen", size=20, gap=8)
e.head("D　EL PRETÉRITO PERFECTO", 25)
e.bridge("Schreibe im pretérito perfecto (Perfekt) um.")
e.ex("B1", "Sätze umformen", "El sorteo se ha celebrado el 18 de diciembre.", "celebrarse → se ha celebrado",
     "El sorteo se celebra el 18 de diciembre. → ___", instr="Umschreiben", size=20, gap=8)
e.ex("B1", "Sätze umformen", "Los niños han escrito la carta a los Reyes.", "escribir → han escrito",
     "Los niños escriben la carta a los Reyes. → ___", instr="Umschreiben", size=20, gap=8)
e.ex("B1", "Sätze umformen", "Madrid ha preparado las carrozas.", "preparar → ha preparado",
     "Madrid prepara las carrozas. → ___", instr="Umschreiben", size=20, gap=8)
e.ex("B1", "Sätze umformen", "La 1 ha elegido el Europa–Real Madrid.", "elegir → ha elegido",
     "La 1 elige el Europa–Real Madrid. → ___", instr="Umschreiben", size=20, gap=8)
e.ex("B1", "Sätze umformen", "Las tiendas han anunciado las rebajas.", "anunciar → han anunciado",
     "Las tiendas anuncian las rebajas. → ___", instr="Umschreiben", size=20, gap=8)
e.end_report()
p.rect(COLX[3], ey + 56, CW, 430, fill="#f0eee5")
p.text(COLX[3] + 22, ey + 104, "PARA SEGUIR", 24, "sans", True, OLIVE)
p.para(COLX[3] + 22, ey + 140, "Del martes 5 al jueves 7, sigue los octavos de la Copa y anota los ganadores. El fin de semana, la jornada 19: compara los resultados con la tabla de esta página.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.foot(4)
p.save(f"{OUT}/p4-deporte.svg")
print("P4 saved, exercises so far:", len(REG))
