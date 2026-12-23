# -*- coding: utf-8 -*-
# W49 ES core (VOL.6) — P3 Teatro Real / P4 LaLiga J15 + Copa R2 + Champions J6 preview.
# Fill round (2026-12-23): J15 results filled (played 4-7 Dec, LaLiga official
# scores; see WEEKLY-KIT.md §6).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　Cultuur", "La Lucerna", "A2 → B1　El Teatro Real y la Navidad　Het operahuis en Kerstmis")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("El Teatro Real, otra vez el mejor teatro de ópera del mundo", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2 → B1")
f.para("El sábado 21 de noviembre, en Viena, el Teatro Real de Madrid ganó otra vez el premio al mejor teatro de ópera del mundo, en los International Opera Awards, los «Óscar de la ópera».")
f.para("Es la segunda vez: la primera fue el 10 de mayo de 2021. Este año el Teatro Real tenía cuatro nominaciones — mejor teatro, mejor producción nueva, mejor estreno mundial y premio a la igualdad de oportunidades — y se llevó el premio grande.")
f.para("El director artístico, Joan Matabosch, recogió el premio. Entre los rivales estaban la Ópera de Lyon, la English National Opera, la Ópera de Hamburgo, la de Atlanta y la de Zagreb. Desde 2013, solo tres teatros han ganado dos veces este premio.")
f.para("Y en Madrid, la Navidad ya está en la calle: el Adviento empezó el domingo 29 y la segunda vela se enciende el domingo 6 de diciembre. El 8 de diciembre, día de la Inmaculada, muchas familias ponen el belén y el árbol.")
f.gloss("la ópera = opera · el premio = prijs · el director artístico = artistiek directeur · el belén = kerststal · la vela = kaars.")
f.head("EL BELÉN, EN CASA", 24)
f.para("En Madrid hay más de 25 belenes abiertos al público. El belén del Palacio de Cibeles lo ha hecho el maestro belenista José Luis Mayo Lebrija. Y el mercado de la Plaza Mayor, abierto desde el 27 de noviembre, vende dulces y regalos hasta el 31 de diciembre.")
f.end_report()

# col 3: Teatro Real 1890 engraving + facts + ¿Y tú? (sequential)
ix = COLX[3]
image(p, "teatro_real1890.jpg", ix, 200, CW, 314)
cy3 = caption(p, ix, 514, CW, "El Teatro Real en 1890: un baile de gala, dibujo de Narciso Méndez Bringa. Hoy, 136 años después, el teatro vuelve a ser el mejor del mundo.",
              "Grabado: Narciso Méndez Bringa, 1890 — dominio público (Wikimedia Commons)")
facts = ["El Teatro Real ganó el premio el 21 de noviembre, en Viena.",
         "Es su segunda vez: la primera fue el 10 de mayo de 2021.",
         "Desde 2013, solo tres teatros han ganado dos veces este premio."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "EL TEATRO REAL, EN TRES DATOS", 21, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Te gusta la ópera? ¿En tu país hay un teatro famoso? ¿Cuándo pones el árbol de Navidad? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Houd je van opera? Heeft jouw land een beroemd theater? Wanneer zet je de kerstboom neer? Schrijf twee zinnen.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　En jij?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Houd je van opera? Heeft jouw land een beroemd theater? Wanneer zet je de kerstboom neer? Schrijf twee zinnen.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Oefeningen pagina 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antwoorden op pagina 8　Niveaus staan door elkaar; zoek op nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　¿VERDADERO O FALSO?", 25)
e.bridge("Lees pagina 3: juist of onjuist?")
e.ex("A2", "Juist of onjuist", "Verdadero", "prijs op zaterdag 21 november in Wenen",
     "El Teatro Real ganó el premio el sábado 21 de noviembre. ¿Verdadero o falso?", instr="Juist of onjuist", size=20, gap=8)
e.ex("A2", "Juist of onjuist", "Falso", "tweede keer, niet de eerste",
     "Es la primera vez que gana el premio. ¿Verdadero o falso?", instr="Juist of onjuist", size=20, gap=8)
e.ex("A2", "Juist of onjuist", "Verdadero", "artistiek directeur: Joan Matabosch",
     "El director artístico es Joan Matabosch. ¿Verdadero o falso?", instr="Juist of onjuist", size=20, gap=8)
e.ex("B1", "Juist of onjuist", "Falso", "tweede kaars op 6 dec., niet 25 dec.",
     "La segunda vela se enciende el 25 de diciembre. ¿Verdadero o falso?", instr="Juist of onjuist", size=20, gap=8)
e.ex("A2", "Juist of onjuist", "Verdadero", "veel gezinnen zetten op 8 dec. stal en boom",
     "El 8 de diciembre, muchas familias ponen el belén y el árbol. ¿Verdadero o falso?", instr="Juist of onjuist", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("Vul in met de woorden uit het kader.")
e.para("ópera · premio · teatro · belén · vela", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Maak de zin af", "premio", "premio = prijs",
     "El Teatro Real ganó el ___ al mejor teatro de ópera.", instr="Vul in", size=20, gap=8)
e.ex("A2", "Maak de zin af", "teatro", "teatro = theater",
     "El ___ Real está en Madrid.", instr="Vul in", size=20, gap=8)
e.ex("A2", "Maak de zin af", "ópera", "ópera = opera",
     "Los International Opera Awards son los «Óscar de la ___».", instr="Vul in", size=20, gap=8)
e.ex("A2", "Maak de zin af", "vela", "vela = kaars",
     "La segunda ___ se enciende el domingo 6.", instr="Vul in", size=20, gap=8)
e.ex("B1", "Maak de zin af", "belén", "belén = kerststal",
     "El ___ del Palacio de Cibeles es obra de José Luis Mayo Lebrija.", instr="Vul in", size=20, gap=8)
e.head("C　COMPRENSIÓN", 25)
e.bridge("Kies het juiste antwoord.")
e.ex("A2", "Meerkeuze", "B", "uitreiking in Wenen",
     "¿Dónde se entregó el premio? A. en Madrid · B. en Viena · C. en Lyon", size=20, gap=8)
e.ex("A2", "Meerkeuze", "B", "eerste keer: 10 mei 2021",
     "¿Cuándo ganó por primera vez? A. en 2013 · B. el 10 de mayo de 2021 · C. en 1890", size=20, gap=8)
e.ex("B1", "Meerkeuze", "C", "vier nominaties dit jaar",
     "El Teatro Real tenía... A. dos nominaciones · B. tres nominaciones · C. cuatro nominaciones", size=20, gap=8)
e.ex("B1", "Meerkeuze", "B", "kerstmarkt Madrid tot 31 december",
     "El mercado de la Plaza Mayor vende hasta el... A. 6 de diciembre · B. 31 de diciembre · C. 6 de enero", size=20, gap=8)
e.head("D　CONSTRUIR FRASES", 25)
e.bridge("Maak van de woorden een goede zin.")
e.ex("A2", "Zinnen bouwen", "El Teatro Real ganó el premio en Viena.", "onderwerp + werkwoord + lijdend voorwerp + plaats",
     "el Teatro Real / ganó / el premio / en Viena → ___", instr="Zinnen bouwen", size=20, gap=8)
e.ex("B1", "Zinnen bouwen", "En Madrid hay más de 25 belenes.", "plaats vooraan, werkwoord tweede",
     "en Madrid / hay / más de 25 belenes → ___", instr="Zinnen bouwen", size=20, gap=8)
e.ex("B1", "Zinnen bouwen", "La segunda vela se enciende el domingo 6.", "onderwerp + werkwoord + tijd",
     "la segunda vela / se enciende / el domingo 6 → ___", instr="Zinnen bouwen", size=20, gap=8)
e.ex("B1", "Herschrijven", "Todos preguntan cuándo se enciende la vela.", "indirecte vraag: geen vraagteken",
     "«¿Cuándo se enciende la vela?» (todos preguntan) → ___", instr="Herschrijf", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · DEPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("DEPORTE　Sport", "La Lucerna", "NIVEL B1　La jornada 15 y la Copa　Speelronde 15 en de Copa")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("La jornada 15: San Mamés espera al Real Madrid", 32)
f.byline("De la redacción deportiva de La Lucerna　Nivel de lectura: B1")
f.para("La jornada 15 de Liga se juega del viernes 4 al lunes 7 de diciembre. El partido grande es el domingo 6, a las 16:15: el Athletic recibe al Real Madrid en San Mamés, el mismo día de la Constitución.")
f.para("El sábado 5, el Barça recibe al Celta a las 21:00 en el Camp Nou. Y el lunes 7, la jornada se cierra con un derbi andaluz: Sevilla–Málaga, a las 21:00, en abierto por DAZN.")
f.para("Antes, el miércoles 2, la Liga juega dos partidos aplazados: Real Sociedad–Real Madrid y Barcelona–Atlético. Son partidos de Liga, no de Copa: la Copa del Rey juega su segunda ronda del 1 al 3 de diciembre.")
f.para("En la Copa, 56 equipos y 28 eliminatorias a partido único, en el campo del equipo modesto. El Sestao River, que eliminó al Espanyol en la primera ronda, recibe al Villarreal. Y el martes 8, la Champions vuelve: Barça–Manchester City, a las 21:00 (página 6).")
f.gloss("la jornada = speelronde · el derbi = derby · aplazado = uitgesteld · la eliminatoria = knock-outronde · en abierto = gratis te zien.")
f.end_report()

# col 3: J15 box + ¿Y tú? (sequential)
bx = COLX[3]
p.rect(bx, 200, CW, 376, fill=BOX)
p.text(bx + 22, 240, "LA JORNADA 15, EN CIFRAS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Diez partidos, cuatro días: del viernes 4 al lunes 7 de diciembre. Y 44 goles: Atlético–Betis 5-6, Sevilla–Málaga 6-1 y Athletic–Real Madrid 1-1 en San Mamés. Fuente: LaLiga.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 602
etvous = "¿Y tú? El domingo a las 16:15, ¿lo viste en San Mamés o en la tele de tu casa? ¿Qué resultado de la jornada 15 te sorprendió más? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Zondag om 16:15: keek je in San Mamés of thuis op tv? Welke uitslag van speelronde 15 verraste je het meest? Schrijf twee zinnen in het Spaans.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "¿Y TÚ?　En jij?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Zondag om 16:15: keek je in San Mamés of thuis op tv? Welke uitslag van speelronde 15 verraste je het meest? Schrijf twee zinnen in het Spaans.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- fixture table (full width) ----
ty = 1140
p.text(MX, ty, "LA JORNADA 15　LOS DIEZ PARTIDOS　Speelronde 15: tien duels (programma en uitslagen)", 26, "sans", True, OLIVE)
rows = [
    ("VIE 4 · 21:00", "Alavés 2-2 Espanyol (abre la jornada 15, en Mendizorroza)"),
    ("SÁB 5 · 14:00", "Racing 1-2 Deportivo (el Dépor visita El Sardinero)"),
    ("SÁB 5 · 16:15", "Rayo 2-1 Levante (en Vallecas)"),
    ("SÁB 5 · 18:30", "Villarreal 3-1 Real Sociedad (en La Cerámica)"),
    ("SÁB 5 · 21:00", "Barcelona 4-1 Celta (en el Camp Nou)"),
    ("DOM 6 · 14:00", "Osasuna 2-0 Elche (abre el domingo)"),
    ("DOM 6 · 16:15", "Athletic 1-1 Real Madrid (en San Mamés, día de la Constitución)"),
    ("DOM 6 · 18:30", "Getafe 0-3 Valencia (en el Coliseum)"),
    ("DOM 6 · 21:00", "Atlético 5-6 Betis (en el Metropolitano)"),
    ("LUN 7 · 21:00", "Sevilla 6-1 Málaga (derbi andaluz, en abierto por DAZN)"),
]
yy = ty + 16
for i, (d, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Horarios en hora peninsular. Resultados oficiales de la jornada 15 (fuente: LaLiga): 44 goles en diez partidos; el Betis ganó 5-6 en el Metropolitano y el Sevilla cerró el lunes con un 6-1 al Málaga."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1720
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Oefeningen pagina 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antwoorden op pagina 8　Niveaus staan door elkaar; zoek op nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Lees pagina 4 en kies het juiste antwoord.")
e.ex("B1", "Meerkeuze", "A", "speelronde 15: 4–7 december",
     "La jornada 15 se juega del... A. 4 al 7 de diciembre · B. 1 al 3 de diciembre · C. 8 al 9 de diciembre", size=20, gap=8)
e.ex("B1", "Meerkeuze", "B", "Athletic–Real: zondag 16:15",
     "El Athletic–Real Madrid es el domingo a las... A. 14:00 · B. 16:15 · C. 21:00", size=20, gap=8)
e.ex("B1", "Meerkeuze", "C", "Barça–Celta: zaterdag 21:00",
     "El Barça–Celta es el sábado a las... A. 14:00 · B. 18:30 · C. 21:00", size=20, gap=8)
e.ex("B1", "Meerkeuze", "B", "Sevilla–Málaga: maandag, Andalusische derby",
     "El derbi andaluz es el... A. domingo 6 · B. lunes 7 · C. viernes 4", size=20, gap=8)
e.ex("B1", "Meerkeuze", "A", "tweede ronde Copa: 1–3 december",
     "La segunda ronda de la Copa es del... A. 1 al 3 de diciembre · B. 4 al 7 de diciembre · C. 8 al 9 de diciembre", size=20, gap=8)
e.head("B　LAS PALABRAS", 25)
e.match_set("B1", "Woorden koppelen",
            ["la jornada", "el derbi", "la eliminatoria", "el aplazado"],
            ["un partido entre dos equipos de la misma ciudad o región",
             "una fecha del campeonato, con diez partidos",
             "un partido que se juega más tarde de lo previsto",
             "una ronda a partido único: gana o se va a casa"],
            ["b", "a", "d", "c"],
            ["jornada = speelronde b", "derbi = derby a", "eliminatoria = knock-outronde d", "aplazado = uitgesteld c"],
            instr="Koppel de woorden")
e.head("C　COMPARATIVOS", 25)
e.bridge("Vul in met de vergrotende trap of de -ísimo-vorm van het woord tussen haakjes.")
e.ex("B1", "Maak de zin af", "más importante", "más + importante (belangrijker dan een oefenduel)",
     "El Athletic–Real Madrid es ___ que un amistoso. (importante)", instr="Vul in", size=20, gap=8)
e.ex("B1", "Maak de zin af", "muchísimos", "muchísimos aficionados = heel veel fans",
     "San Mamés espera a ___ aficionados. (muchos)", instr="Vul in", size=20, gap=8)
e.ex("B1", "Maak de zin af", "peor", "malo → peor (slechter)",
     "Perder en San Mamés sería la ___ (malo) noticia de la semana.", instr="Vul in", size=20, gap=8)
e.ex("B1", "Maak de zin af", "mejor", "bueno → mejor (beter)",
     "Ganar la jornada sería la ___ (bueno) noticia del otoño.", instr="Vul in", size=20, gap=8)
e.head("D　EL PRETÉRITO PERFECTO", 25)
e.bridge("Zet de zinnen in de pretérito perfecto (he/has/ha + -ado/-ido).")
e.ex("B1", "Herschrijven", "El Athletic ha jugado en San Mamés.", "jugar → ha jugado",
     "El Athletic juega en San Mamés. → ___", instr="Herschrijf", size=20, gap=8)
e.ex("B1", "Herschrijven", "El Barça ha ganado en el Camp Nou.", "ganar → ha ganado",
     "El Barça gana en el Camp Nou. → ___", instr="Herschrijf", size=20, gap=8)
e.ex("B1", "Herschrijven", "La Copa ha empezado el 1 de diciembre.", "empezar → ha empezado",
     "La Copa empieza el 1 de diciembre. → ___", instr="Herschrijf", size=20, gap=8)
e.ex("B1", "Herschrijven", "El Sestao ha eliminado al Espanyol.", "eliminar → ha eliminado",
     "El Sestao elimina al Espanyol. → ___", instr="Herschrijf", size=20, gap=8)
e.ex("B1", "Herschrijven", "La jornada 15 ha cerrado el lunes 7.", "cerrar → ha cerrado",
     "La jornada 15 cierra el lunes 7. → ___", instr="Herschrijf", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-deporte.svg")
print("P4 saved, exercises so far:", len(REG))
