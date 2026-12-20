# -*- coding: utf-8 -*-
# W51 ES core (VOL.8) — P3 cine/Goya/Forqué/Granada + P4 LaLiga J16/J17 + Copa + Champions.
# Forqué winners filled 2026-12-20. Goya/J16/Champions filled 2026-12-15.
# W50 promises honoured: year-end cinema (P3), Champions continues (P4), J16 (P4).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　Cultura", "La Lucerna", "A2 → B1　El cine cierra el año　O cinema fecha o ano")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("El cine cierra el año: Goya, Forqué y dos estrenos", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2 → B1")
f.para("El martes 15 de diciembre, a las 11:00, la Academia de Cine anunció las nominaciones a la 41.ª edición de los Goya. La lectura corre a cargo de Irene Escolar y Ricardo Gómez y se retransmite por el canal de YouTube de la Academia. Compiten 232 largometrajes españoles.")
f.para("Las favoritas que repite la prensa especializada: «La bola negra», de Javier Calvo y Javier Ambrossi, con 10 nominaciones a los Feroz y candidata española al Óscar; «El ser querido», de Rodrigo Sorogoyen, con Javier Bardem y Victoria Luengo; «Amarga Navidad», de Pedro Almodóvar; «Yo no moriré de amor» y «Tres adioses». La gala será el sábado 6 de febrero de 2027 en el Navarra Arena de Pamplona.")
f.para("Antes, el sábado 19, la 32.ª edición de los Premios José María Forqué abrió la temporada en el Palacio Municipal IFEMA de Madrid, presentada por Gorka Otxoa y Rocío Muñoz. Por mejor largometraje de ficción compitieron «El ser querido», «La bola negra», «Tres adioses» y «Yo no moriré de amor»; por mejor serie, «Celeste T2», «El castillo», «Ravalear» y «Se tiene que morir mucha gente». «La bola negra» ganó el premio principal y César Benítez recibió la Medalla de Oro.")
f.para("Y en las salas, dos estrenos grandes: «Vengadores: Doomsday», el jueves 17 de diciembre, y «Dune: Parte tres», el viernes 18. Desde el 4 de diciembre siguen en cartelera los reestrenos de «Dune» y «Dune: Parte dos». El 25 de diciembre llega «Puedes verlo todo».")
f.gloss("la nominación = nomeação · la gala = gala de prémios · el largometraje = longa-metragem · la cartelera = cartaz · el estreno = estreia.")
f.head("GRANADA, CAPITAL EN 2031", 24)
f.para("Granada será Capital Europea de la Cultura en 2031. El anuncio llegó el jueves 3 de diciembre, en el Museo Arqueológico Nacional de Madrid: la presidenta del Comité de Expertos, Tanja Mlaker, comunicó la elección. Granada ganó a Cáceres, Las Palmas de Gran Canaria y Oviedo, las otras tres finalistas de un proceso que empezó con nueve ciudades.")
f.para("La ciudad de la Alhambra, del Albaicín y del Sacromonte —y de Lorca— compartirá el título con Victoria, en la isla maltesa de Gozo. Su lema: «Una llave para Europa».")
f.end_report()

# col 3: cine illustration + facts + ¿Y tú? (sequential)
ix = COLX[3]
illus_cine(p, ix + 65, 210, s=1.7)
cy3 = caption(p, ix, 500, CW - 8, "La cámara: el cine español cierra el año con los Goya y los Forqué.",
              "Ilustración de la redacción, no una fotografía")
facts = ["232 largometrajes españoles compiten por los Goya 2027.",
         "«La bola negra» llega a los Forqué con cinco nominaciones.",
         "La gala de los Goya será el sábado 6 de febrero de 2027, en Pamplona.",
         "Nominaciones a los Goya (15 dic.): «La bola negra», 20 — iguala el récord histórico —; «El ser querido», 14; «Amarga Navidad», 9.",
         "Ganadores de los Forqué (19 dic.): «La bola negra», mejor largometraje; «El castillo», mejor serie; Luengo y Bardem, interpretación."]
sy3 = cy3 + 24
sh = 48 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.53 + 33 for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "EL CINE, EN TRES DATOS", 23, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Qué película vas a ver esta semana: «Vengadores: Doomsday» o «Dune: Parte tres»? ¿Cuál es tu favorita para los Goya? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Que filme vais ver esta semana: «Vengadores: Doomsday» ou «Dune: Parte tres»? Qual é o teu favorito aos Goya? Escreve duas frases e envia-as.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Que filme vais ver esta semana: «Vengadores: Doomsday» ou «Dune: Parte tres»? Qual é o teu favorito aos Goya? Escreve duas frases e envia-as.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Exercícios da página 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　As questões podem misturar níveis; procure pelo número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Leia o texto da página 3 e escolha a resposta certa.")
e.ex("A2", "Múltipla escolha", "B", "As nomeações aos Goya saem na terça-feira, 15 de dezembro, às 11:00",
     "Las nominaciones a los Goya se anuncian el... A. lunes 14 · B. martes 15 · C. sábado 19", size=20, gap=8)
e.ex("A2", "Múltipla escolha", "C", "232 longas-metragens espanholas concorrem aos Goya",
     "Compiten por los Goya... A. 205 largometrajes · B. 18 largometrajes · C. 232 largometrajes", size=20, gap=8)
e.ex("B1", "Múltipla escolha", "A", "A gala dos Forqué é no sábado, 19 de dezembro, no IFEMA",
     "Los Forqué se celebran el... A. sábado 19 · B. martes 15 · C. viernes 18", size=20, gap=8)
e.ex("B1", "Múltipla escolha", "B", "«Vengadores: Doomsday» estreia na quinta-feira, 17 de dezembro",
     "«Vengadores: Doomsday» llega el... A. viernes 18 · B. jueves 17 · C. sábado 19", size=20, gap=8)
e.ex("B1", "Múltipla escolha", "C", "A gala dos Goya é a 6 de fevereiro de 2027, em Pamplona",
     "La gala de los Goya será el... A. 19 de diciembre · B. 30 de enero · C. 6 de febrero de 2027", size=20, gap=8)
e.head("B　LAS PALABRAS", 25)
e.match_set("A2", "Emparelhamento",
            ["la nominación", "la gala", "el largometraje", "la cartelera"],
            ["una película larga, de ficción",
             "la lista de películas en los cines",
             "la ceremonia de entrega de premios",
             "la propuesta de un nombre para un premio"],
            ["d", "c", "a", "b"],
            ["nominación = nomeação d", "gala = gala de prémios c", "largometraje = longa-metragem a", "cartelera = cartaz b"],
            instr="Emparelhe as palavras")
e.head("C　COMPLETA", 25)
e.bridge("Complete as frases com o número ou a data certa.")
e.ex("A2", "Completar frases", "15", "As nomeações aos Goya saem a 15 de dezembro",
     "Las nominaciones a los Goya se anuncian el martes ___.", instr="Complete", size=20, gap=8)
e.ex("A2", "Completar frases", "232", "232 longas-metragens concorrem",
     "Compiten ___ largometrajes españoles.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completar frases", "19", "A gala dos Forqué é a 19 de dezembro",
     "Los Forqué se celebran el sábado ___.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completar frases", "6", "A gala dos Goya é a 6 de fevereiro",
     "La gala de los Goya será el sábado ___ de febrero de 2027.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completar frases", "2031", "Granada é Capital Europeia da Cultura em 2031",
     "Granada será Capital Europea de la Cultura en ___.", instr="Complete", size=20, gap=8)
e.head("D　CONSTRUIR FRASES", 25)
e.bridge("Forme frases corretas com as palavras.")
e.ex("A2", "Construir frases", "Las nominaciones se anuncian el martes 15.", "sujeito + verbo + tempo",
     "las nominaciones / se anuncian / el martes 15 → ___", instr="Construir frases", size=20, gap=8)
e.ex("B1", "Construir frases", "«Dune: Parte tres» llega el viernes 18.", "sujeito + verbo + tempo",
     "«Dune: Parte tres» / llega / el viernes 18 → ___", instr="Construir frases", size=20, gap=8)
e.ex("B1", "Construir frases", "Granada será Capital Europea de la Cultura en 2031.", "sujeito + verbo + predicativo + tempo",
     "Granada / será / Capital Europea de la Cultura / en 2031 → ___", instr="Construir frases", size=20, gap=8)
e.ex("B1", "Transformar frases", "Todos preguntan cuándo es la gala de los Goya.", "Na pergunta indireta não há ponto de interrogação",
     "«¿Cuándo es la gala de los Goya?» (todos preguntan) → ___", instr="Reescreva", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · DEPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("DEPORTE　Desporto", "La Lucerna", "NIVEL B1　La jornada 16, la Copa y la Champions　A jornada 16, a Taça e a Champions")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("La Liga cierra el año y la Copa visita los campos modestos", 32)
f.byline("De la redacción deportiva de La Lucerna　Nivel de lectura: B1")
f.para("La jornada 16 se jugó del viernes 11 al lunes 14 de diciembre y se cerró el lunes 14, a las 21:00, con el Espanyol–Celta (1-1). Seis empates en diez partidos; las goleadas, el Málaga 0-6 Barcelona y el Real Madrid 5-0 Osasuna. Todos los resultados, en el cuadro de la derecha.")
f.para("La jornada 17, la última antes del parón de Navidad, se juega el fin de semana del 19 y el 20 de diciembre. El sábado 19, a las 21:00, el Barcelona recibe a la Real Sociedad en el Camp Nou. El domingo 20, a las 16:15, el Celta recibe al Atlético; y a las 21:00, el Deportivo recibe al Real Madrid en Riazor. También el sábado: Valencia–Espanyol, Sevilla–Racing y Osasuna–Villarreal. El domingo: Rayo–Málaga, Alavés–Elche y Getafe–Levante. El Athletic–Betis, el lunes 21, queda fuera de la semana.")
f.para("Y entre medias, la Copa del Rey: los dieciseisavos se juegan a partido único, en el campo del equipo modesto, del martes 15 al jueves 17. Entran los cuatro equipos de la Supercopa: el Barcelona visita al Real Zaragoza el martes 15, a las 21:00; la Real Sociedad visita al Reus el miércoles 16, a las 19:00; el Atlético visita al Arosa el miércoles 16, a las 21:00; y el Real Madrid visita al Real Ávila el jueves 17, a las 21:00. También: Zamora–Betis y Cartagena–Sevilla (martes 15), Sant Andreu–Valencia (miércoles 16) y Granada–Athletic (jueves 17).")
f.para("Antes, la Champions: la jornada 6 se jugó el martes 8 y el miércoles 9, con cinco equipos españoles en dos noches. El martes, el Villarreal recibió al Sabah a las 18:45 y el Barcelona al Manchester City a las 21:00, en el Camp Nou. El miércoles, el Betis recibió al Como a las 18:45, y a las 21:00, el Arsenal–Real Madrid y el PSV–Atlético. Los resultados, en el cuadro de la derecha. El Real Madrid ganó 2-4 en Londres y sigue con pleno de victorias: 18 puntos. El Barcelona, que ganó 2-1 al City, suma 15 puntos. La jornada 7 no llega hasta el 19 y el 20 de enero de 2027.")
f.gloss("el parón = pausa (do campeonato) · a partido único = a uma só mão · el modesto = equipa modesta · el pleno de victorias = pleno de vitórias · la fase liga = fase de liga.")
f.end_report()

# col 3: J16 box + Champions box + ¿Y tú? (sequential)
bx = COLX[3]
p.rect(bx, 200, CW, 290, fill=BOX)
p.text(bx + 22, 240, "LA JORNADA 16: RESULTADOS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Elche 0-0 Sevilla · Levante 3-3 Alavés · Villarreal 2-0 Rayo · Málaga 0-6 Barça · Betis 1-1 Racing · Atlético 2-2 Valencia · Deportivo 1-1 Athletic · R. Sociedad 2-0 Getafe · R. Madrid 5-0 Osasuna · Espanyol 1-1 Celta.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.rect(bx, 516, CW, 260, fill=BOX)
p.text(bx + 22, 556, "LA CHAMPIONS: JORNADA 6", 23, "sans", True, OLIVE)
p.para(bx + 22, 598, "Villarreal 4-2 Sabah · Barça 2-1 Manchester City · Betis 0-0 Como · Arsenal 2-4 Real Madrid · PSV 1-1 Atlético. El Madrid, pleno de victorias: 18 puntos.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 802
etvous = "¿Y tú? ¿Ves la Copa en el campo del modesto o en la tele? ¿Quién gana la jornada 17? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Vês a Taça no campo do modesto ou na televisão em casa? Quem ganha a jornada 17? Escreve duas frases em espanhol e envia-as.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "¿Y TÚ?　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Vês a Taça no campo do modesto ou na televisão em casa? Quem ganha a jornada 17? Escreve duas frases em espanhol e envia-as.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- fixture table (full width) ----
ty = 1140
p.text(MX, ty, "LA COPA　DIECISEISAVOS　Os 16-avos da Taça (calendário)", 26, "sans", True, OLIVE)
rows = [
    ("MAR 15 · 21:00", "Real Zaragoza – Barcelona (el Barça visita Zaragoza)"),
    ("MAR 15", "Zamora – Betis"),
    ("MAR 15", "Cartagena – Sevilla"),
    ("MIÉ 16 · 19:00", "Reus – Real Sociedad (la Real visita Reus)"),
    ("MIÉ 16 · 21:00", "Arosa – Atlético (el Atlético visita Arosa)"),
    ("MIÉ 16", "Sant Andreu – Valencia"),
    ("JUE 17 · 21:00", "Real Ávila – Real Madrid (el Madrid visita Ávila)"),
    ("JUE 17", "Granada – Athletic"),
]
yy = ty + 16
for i, (d, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Horarios en hora peninsular; los partidos sin hora se juegan el día indicado. Los cuatro equipos de la Supercopa entran en esta ronda: Real Madrid, Barcelona, Atlético y Real Sociedad. Jornada 16: seis empates; Málaga 0-6 Barça y Real Madrid 5-0 Osasuna. Champions, jornada 6: Arsenal 2-4 Real Madrid y Barça 2-1 City."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1720
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Exercícios da página 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　As questões podem misturar níveis; procure pelo número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Leia o texto da página 4 e escolha a resposta certa.")
e.ex("B1", "Múltipla escolha", "B", "A jornada 16 é de 11 a 14 de dezembro",
     "La jornada 16 se juega del... A. 8 al 9 de diciembre · B. 11 al 14 de diciembre · C. 15 al 17 de diciembre", size=20, gap=8)
e.ex("B1", "Múltipla escolha", "A", "O Barça–Real Sociedad é no sábado, às 21:00",
     "El Barcelona–Real Sociedad es el sábado a las... A. 21:00 · B. 18:30 · C. 16:15", size=20, gap=8)
e.ex("B1", "Múltipla escolha", "C", "O Depor–Real Madrid é no domingo, às 21:00, em Riazor",
     "El Deportivo–Real Madrid es el domingo a las... A. 14:00 · B. 16:15 · C. 21:00", size=20, gap=8)
e.ex("B1", "Múltipla escolha", "B", "Os 16-avos da Taça são de 15 a 17 de dezembro",
     "Los dieciseisavos de Copa son del... A. 11 al 14 · B. 15 al 17 · C. 19 al 20 de diciembre", size=20, gap=8)
e.ex("B1", "Múltipla escolha", "A", "A jornada 6 da Champions é de 8 a 9 de dezembro",
     "La jornada 6 de la Champions es el... A. 8 y 9 · B. 15 y 16 · C. 19 y 20", size=20, gap=8)
e.head("B　LAS PALABRAS", 25)
e.match_set("B1", "Emparelhamento",
            ["la jornada", "la fase liga", "la eliminatoria", "el pleno"],
            ["una ronda a partido único: gana o se va a casa",
             "una fecha del campeonato, con diez partidos",
             "ganar todos los partidos jugados",
             "la primera parte de la Champions, con una tabla única"],
            ["b", "d", "a", "c"],
            ["jornada = jornada b", "fase liga = fase de liga d", "eliminatoria = eliminatória a", "pleno = pleno de vitórias c"],
            instr="Emparelhe as palavras")
e.head("C　COMPARATIVOS", 25)
e.bridge("Complete as frases com o comparativo ou a forma em -ísimo da palavra entre parênteses.")
e.ex("B1", "Completar frases", "más importante", "más + importante (mais importante do que um amigável)",
     "El Barça–City es ___ que un amistoso. (importante)", instr="Complete", size=20, gap=8)
e.ex("B1", "Completar frases", "muchísimos", "muchísimos aficionados (muitíssimos adeptos)",
     "El Camp Nou espera a ___ aficionados. (muchos)", instr="Complete", size=20, gap=8)
e.ex("B1", "Completar frases", "peor", "O comparativo de malo é peor",
     "Perder en el Camp Nou sería la ___ (malo) noticia de la semana.", instr="Complete", size=20, gap=8)
e.ex("B1", "Completar frases", "mejor", "O comparativo de bueno é mejor",
     "Ganar la jornada sería la ___ (bueno) noticia del otoño.", instr="Complete", size=20, gap=8)
e.head("D　EL PRETÉRITO PERFECTO", 25)
e.bridge("Reescreva as frases no pretérito perfecto (he/has/ha + -ado/-ido).")
e.ex("B1", "Transformar frases", "El Barcelona ha sumado 15 puntos en la Champions.", "sumar → ha sumado",
     "El Barcelona suma 15 puntos en la Champions. → ___", instr="Reescreva", size=20, gap=8)
e.ex("B1", "Transformar frases", "El Madrid ha ganado cinco partidos.", "ganar → ha ganado",
     "El Madrid gana cinco partidos. → ___", instr="Reescreva", size=20, gap=8)
e.ex("B1", "Transformar frases", "La jornada 16 ha empezado el 11 de diciembre.", "empezar → ha empezado",
     "La jornada 16 empieza el 11 de diciembre. → ___", instr="Reescreva", size=20, gap=8)
e.ex("B1", "Transformar frases", "El sorteo ha enfrentado al Zaragoza con el Barcelona.", "enfrentar → ha enfrentado",
     "El sorteo enfrenta al Zaragoza con el Barcelona. → ___", instr="Reescreva", size=20, gap=8)
e.ex("B1", "Transformar frases", "El Real Madrid ha terminado primero la jornada 5.", "terminar → ha terminado",
     "El Real Madrid termina primero la jornada 5. → ___", instr="Reescreva", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-deporte.svg")
print("P4 saved, exercises so far:", len(REG))
