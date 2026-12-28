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
p.band("CULTURA　Culture", "La Lucerna", "A2 → B1　Alcoy, la más antigua　The oldest parade")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Alcoy: la cabalgata más antigua de España", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2 → B1")
f.para("Cada ciudad tiene su cabalgata, pero una se lleva el título de la más antigua. En Alcoy, en la provincia de Alicante, la cabalgata de Reyes se documenta por primera vez en 1866, en el Diario de Alcoy, y se celebra de forma continuada desde 1885. La recuperó una sociedad recreativa, El Panerot, y desde entonces la ciudad la ha hecho suya: es Fiesta de Interés Turístico Nacional y Bien de Interés Cultural inmaterial.")
f.para("La fiesta de Alcoy no es un solo desfile, es una trilogía. Primero, les Pastoretes: niños vestidos de pastores desfilan con sus rebaños. Después, el Bando Real, la tarde del 4 de enero: un embajador recorre la ciudad y anuncia en verso la llegada de los Reyes, mientras los pajes recogen las cartas de los niños en buzones. Y el martes 5, al anochecer, la cabalgata: sale a las 18:00 de la zona alta, baja por El Camí y Sant Nicolau y llega a la plaza de España hacia las 20:00, donde los Reyes adoran al Niño en un belén viviente, con fuegos artificiales. Termina hacia las 22:00.")
f.para("Lo que no se ve en otras ciudades son las escaleras: los pajes suben con largas escaleras de mano hasta los balcones y entregan los regalos en mano, casa a casa. Participan más de mil alcoyanos: pajes, antorcheros, bandas de música y grupos de danza. El ambiente de la noche del 5 se rellena tras la fiesta: [TO-FILL — ALCOY, ambiente y asistencia, martes 5].")
f.para("La tradición tiene también su papel: la carta. Antes de la cabalgata, los niños escriben a Melchor, Gaspar y Baltasar: cuentan cómo se han portado y piden sus regalos con la fórmula cortés «me gustaría». La noche del 5 dejan los zapatos en el balcón o junto al árbol, con agua y algo de comer para los camellos. Y el miércoles 6 por la mañana, los regalos están allí, junto a los zapatos.")
f.gloss("el bando, proclamation · el paje, attendant · el belén, nativity scene · la escalera, ladder · el balcón, balcony.")
f.head("TRES REYES, TRES NOMBRES", 24)
f.para("Melchor, Gaspar y Baltasar son los tres nombres de la tradición. En la cabalgata cada uno va en su carroza y saluda a los niños; los pajes lanzan caramelos y recogen las últimas cartas. En muchas casas se deja un zapato por persona: así los Reyes saben cuántos regalos dejar en cada casa.")
f.para("Tres noches y un solo enero: el lunes 4 se anuncia, el martes 5 desfilan y el miércoles 6 se abren los regalos. Alcoy lo hace desde 1885; el resto de España, cada año, a su manera.")
f.para("La cultura de esta semana no es un museo: es una escalera apoyada en un balcón y un niño que espera despierto.")
f.para("Otras ciudades tienen su fecha propia: Igualada documenta su cabalgata desde 1895 y Granada celebra la suya desde 1912. Pero el título de la más antigua, con papeles de 1866 y continuidad desde 1885, sigue en Alcoy. La lección para el lector es de fechas: documentar no es lo mismo que celebrar sin parar, y esta página distingue las dos cosas.")
f.para("Y si no hay cabalgata cerca, queda la carta: escribirla en español, con saludo, balance y petición, es el ejercicio de Reyes que cabe en cualquier casa.")
f.box("LA TRILOGÍA DE ALCOY　Trilogy", [
    ("Pastoretes — niños pastores con sus rebaños (child shepherds)", "serif", False, INK, 21, 1.36),
    ("4 ene — el Bando Real anuncia a los Reyes (the proclamation)", "serif", False, INK, 21, 1.36),
    ("5 ene 18:00 — la cabalgata; 20:00, la Adoración (parade, Adoration)", "serif", False, INK, 21, 1.36),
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
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Have you seen a Reyes parade? What would you ask for this year? Send two sentences.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　And you?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Have you seen a Reyes parade? What would you ask for this year? Send two sentences.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Page 3 exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed; find your number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Read the page 3 article and choose.")
e.ex("A2", "Multiple choice", "B", "Alcoy parade since 1885, unbroken",
     "La cabalgata de Alcoy se celebra de forma continuada desde... A. 1866 · B. 1885 · C. 1924", size=20, gap=8)
e.ex("A2", "Multiple choice", "C", "First documented in 1866",
     "La primera noticia documentada es de... A. 1885 · B. 1914 · C. 1866", size=20, gap=8)
e.ex("B1", "Multiple choice", "A", "Bando Real: 4 Jan",
     "El Bando Real anuncia a los Reyes el... A. 4 de enero · B. 6 de enero · C. 25 de diciembre", size=20, gap=8)
e.ex("B1", "Multiple choice", "B", "Attendants climb ladders to balconies",
     "Los pajes de Alcoy entregan los regalos... A. por correo · B. subiendo con escaleras a los balcones · C. en la plaza", size=20, gap=8)
e.ex("B1", "Multiple choice", "C", "1914: cancelled by heavy snow",
     "En 1914 la cabalgata no salió por... A. la lluvia · B. el viento · C. una fuerte nevada", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("Fill in with words from the box.")
e.para("cabalgata · paje · escalera · carta · balcón", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Sentence completion", "cabalgata", "cabalgata = the parade",
     "La ___ de Alcoy sale a las 18:00.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "carta", "carta = letter",
     "Los niños escriben una ___ a los Reyes.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "paje", "paje = attendant",
     "Cada ___ recoge cartas y lanza caramelos.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "escalera", "escalera = ladder",
     "El paje sube con una ___ hasta el balcón.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "balcón", "balcón = balcony",
     "La noche del 5 dejo los zapatos en el ___.", instr="Fill in", size=20, gap=8)
e.head("C　EL FUTURO", 25)
e.bridge("Complete with the future tense.")
e.ex("B1", "Sentence completion", "saldrá", "salir → saldrá (will leave)",
     "La cabalgata ___ a las 18:00. (salir)", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "veremos", "ver → veremos (we will see)",
     "Nosotros ___ las carrozas en Cibeles. (ver)", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "llegarán", "llegar → llegarán (will arrive)",
     "Los Reyes ___ el martes por la tarde. (llegar)", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "habrá", "haber → habrá (there will be)",
     "___ caramelos para todos los niños. (haber)", instr="Fill in", size=20, gap=8)
e.head("D　REESCRIBE", 25)
e.bridge("Rewrite as asked.")
e.ex("B1", "Sentence transformation", "La cabalgata sale a las 18:00.", "Subject first, time at the end",
     "Sale la cabalgata a las 18:00. → ___ (empieza por «La cabalgata»)", instr="Rewrite", size=20, gap=8)
e.ex("B1", "Sentence transformation", "¿A qué hora sale la cabalgata?", "Question word first",
     "Sale a las 18:00. Pregunta la hora → ___", instr="Rewrite", size=20, gap=8)
e.ex("B1", "Sentence transformation", "Los regalos están junto a los zapatos.", "estar for location",
     "Los regalos / están / junto a los zapatos → ___", instr="Rewrite", size=20, gap=8)
e.ex("B1", "Sentence transformation", "El martes hay cabalgata en Alcoy.", "hay = there is / there are",
     "El martes / hay / cabalgata / en Alcoy → ___", instr="Rewrite", size=20, gap=8)
e.end_report()
if e.ci < 3:
    sx = COLX[3]
    p.rect(sx, ey + 56, CW, 760, fill="#f0eee5")
    p.text(sx + 22, ey + 104, "PARA SEGUIR", 24, "sans", True, OLIVE)
    p.para(sx + 22, ey + 140, "Tres planes para esta semana: aprende tres palabras de Reyes (carroza, paje, roscón); el martes, sigue una cabalgata; y el miércoles, escribe tu carta con «me gustaría». Envía tus tres palabras a la redacción.", 21.5, "serif", False, INK, CW - 44, 1.42)
    p.para(sx + 22, ey + 470, "Keep going: learn three Reyes words, watch a parade on Tuesday, write with me gustaría on Wednesday.", 20, "sans", False, GREY, CW - 44, 1.42)
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · DEPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("DEPORTE　Sport", "La Lucerna", "NIVEL B1　Copa de Reyes y Liga　Cup and league")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("La Copa se juega en Reyes: ocho cruces, tres días", 32)
f.byline("De la redacción deportiva de La Lucerna　Nivel de lectura: B1")
f.para("Esta semana el fútbol no descansa en Reyes: se juega. Los octavos de final de la Copa del Rey se reparten en tres días, del martes 5 al jueves 7 de enero, a partido único y en el campo del equipo de menor categoría. Quedan dieciséis equipos: diez de Primera, tres de Segunda y tres de Primera Federación. El sorteo fue el 18 de diciembre en Las Rozas.")
f.para("Abre el Atlético el martes 5 a las 21:00 en Majadahonda, que juega por primera vez unos octavos. El miércoles 6, día de Reyes, hay tres partidos: Antequera–Real Sociedad a las 16:30, Athletic–Deportivo a las 18:45 y, a las 21:00, el CE Europa–Real Madrid en el Nou Sardenya de Barcelona, el único en abierto, por La 1 y TV3. El jueves 7 cierran Castellón–Betis a las 19:00, Tenerife–Sevilla a las 20:00 (19:00 en Canarias) y, a las 21:00, Sporting–Barcelona en El Molinón y Valencia–Alavés. Los resultados se rellenan tras cada partido: [TO-FILL — COPA, resultados del 5-7 de enero].")
f.para("Y el fin de semana, la Liga: la jornada 19, la última de la primera vuelta, va del viernes 8 al lunes 11. Abre el Elche–Getafe el viernes a las 21:00; el sábado, Atlético–Racing y Real Madrid–Levante; el domingo, Athletic–Villarreal y Osasuna–Barcelona en El Sadar. Cierra el lunes 11 el Sevilla–Celta, ya fuera de esta semana. Los resultados del 8 al 10 se rellenan tras la jornada: [TO-FILL — JORNADA 19, resultados del 8-10 de enero].")
f.para("Jugar en Reyes también es tradición: roscón al mediodía y fútbol por la tarde, con los regalos aún sin guardar.")
f.para("A partido único y en casa, el pequeño puede soñar noventa minutos: campos pequeños y la grada cerca.")
f.box("LA COPA　The Cup", [
    ("5–7 ene — octavos, a partido único (one match only)", "serif", False, INK, 21, 1.36),
    ("6 ene 21:00 — Europa–Real Madrid, en abierto (free to air)", "serif", False, INK, 21, 1.36),
    ("7 ene 21:00 — Sporting–Barcelona en El Molinón (in Gijón)", "serif", False, INK, 21, 1.36),
])
f.gloss("los octavos, round of 16 · a partido único, one match · el sorteo, the draw · en abierto, free to air · la jornada, matchday.")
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
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Watching Europa–Real Madrid on Reyes Day? Which small team can shock? Send two sentences.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "¿Y TÚ?　And you?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Watching Europa–Real Madrid on Reyes Day? Which small team can shock? Send two sentences.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

ty = 1140
p.text(MX, ty, "LA SEMANA DEL DEPORTE　Sport this week", 26, "sans", True, OLIVE)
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
p.text(MX, ey + 28, "EJERCICIOS　Page 4 exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed; find your number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Read the page 4 article and choose.")
e.ex("B1", "Multiple choice", "B", "Copa round of 16: 5–7 Jan",
     "Los octavos de la Copa se juegan del... A. 2 al 4 de enero · B. 5 al 7 de enero · C. 8 al 11 de enero", size=20, gap=8)
e.ex("B1", "Multiple choice", "A", "One match, at the smaller club",
     "Cada cruce es... A. a partido único, en campo del menor · B. a ida y vuelta · C. en campo neutral", size=20, gap=8)
e.ex("B1", "Multiple choice", "C", "Europa–Madrid: Wed 21:00, free",
     "El Europa–Real Madrid es el miércoles a las... A. 16:30 · B. 18:45 · C. 21:00, en abierto", size=20, gap=8)
e.ex("B1", "Multiple choice", "B", "Sporting–Barça: Thu 21:00",
     "El Sporting–Barcelona es el jueves a las... A. 19:00 · B. 21:00 · C. 16:30", size=20, gap=8)
e.ex("B1", "Multiple choice", "A", "Matchday 19 ends the first half",
     "La jornada 19 es... A. la última de la primera vuelta · B. la primera del año · C. la final", size=20, gap=8)
e.head("B　LAS PALABRAS", 25)
e.match_set("B1", "Vocabulary matching",
            ["los octavos", "el sorteo", "en abierto", "la jornada"],
            ["una fecha del campeonato, con sus partidos",
             "en un canal gratuito, sin pagar",
             "el acto que decide los cruces",
             "la ronda de dieciséis equipos"],
            ["d", "c", "b", "a"],
            ["octavos = round of 16 d", "sorteo = draw c", "en abierto = free to air b", "jornada = matchday a"],
            instr="Match the words")
e.head("C　COMPARATIVOS", 25)
e.bridge("Use the comparative or -ísimo form.")
e.ex("B1", "Sentence completion", "más antigua", "más + antigua (the oldest parade)",
     "La de Alcoy es la cabalgata ___ de España. (antigua)", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "muchísimos", "muchísimos = lots of",
     "Los pajes lanzan ___ caramelos. (muchos)", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "peor", "malo → peor (worse)",
     "Perder en casa sería el ___ (malo) regalo de Reyes.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "mejor", "bueno → mejor (better)",
     "Ganar en Reyes sería el ___ (bueno) comienzo del año.", instr="Fill in", size=20, gap=8)
e.head("D　EL PRETÉRITO PERFECTO", 25)
e.bridge("Rewrite each sentence in the present perfect (pretérito perfecto).")
e.ex("B1", "Sentence transformation", "El sorteo se ha celebrado el 18 de diciembre.", "celebrarse → se ha celebrado",
     "El sorteo se celebra el 18 de diciembre. → ___", instr="Rewrite", size=20, gap=8)
e.ex("B1", "Sentence transformation", "Los niños han escrito la carta a los Reyes.", "escribir → han escrito",
     "Los niños escriben la carta a los Reyes. → ___", instr="Rewrite", size=20, gap=8)
e.ex("B1", "Sentence transformation", "Madrid ha preparado las carrozas.", "preparar → ha preparado",
     "Madrid prepara las carrozas. → ___", instr="Rewrite", size=20, gap=8)
e.ex("B1", "Sentence transformation", "La 1 ha elegido el Europa–Real Madrid.", "elegir → ha elegido",
     "La 1 elige el Europa–Real Madrid. → ___", instr="Rewrite", size=20, gap=8)
e.ex("B1", "Sentence transformation", "Las tiendas han anunciado las rebajas.", "anunciar → han anunciado",
     "Las tiendas anuncian las rebajas. → ___", instr="Rewrite", size=20, gap=8)
e.end_report()
p.rect(COLX[3], e.y + 24, CW, 430, fill="#f0eee5")
p.text(COLX[3] + 22, e.y + 72, "PARA SEGUIR", 24, "sans", True, OLIVE)
p.para(COLX[3] + 22, e.y + 108, "Del martes 5 al jueves 7, sigue los octavos de la Copa y anota los ganadores. El fin de semana, la jornada 19: compara los resultados con la tabla de esta página.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.foot(4)
p.save(f"{OUT}/p4-deporte.svg")
print("P4 saved, exercises so far:", len(REG))
