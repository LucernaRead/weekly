# -*- coding: utf-8 -*-
# W52 ES core (VOL.9) — P3 Corazonada/mercados/cine + P4 LaLiga parón/San Silvestre.
# FILLED 2026-12-24: J17 results. TO-FILL left: Jumanji opening weekend (opens Fri 25); San Silvestre Salmantina (Sun 27).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　Culture", "La Lucerna", "A2 → B1　«Corazonada» y los mercados　La publicité et les marchés")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1615, tag="P3-main")
f.title("«Corazonada»: compartir, también en el anuncio", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2 → B1")
f.para("El anuncio de la Lotería de Navidad se estrenó el 6 de noviembre y se llama «Corazonada». Su lema, «Compartir nos da la vida», se escucha ya en bares, oficinas y grupos de familia. Una corazonada es un presentimiento: eso que sientes sin saber por qué. Y también lleva dentro la palabra corazón.")
f.para("La historia es ficción, no un caso real. Edu, el protagonista, vive con un corazón trasplantado. Un día tiene una corazonada, compra un décimo y lo comparte con las personas que le rodean. El anuncio, rodado en Santander, dura unos cinco minutos en su versión larga. No dice que un corazón trasplantado herede los presentimientos de nadie: es un cuento de Navidad, y como cuento hay que verlo.")
f.para("También hay debate. De cada euro jugado, 70 céntimos van a premios y 30 no. Hay quien celebra el mensaje de compartir y quien pregunta si un anuncio debe unir la lotería con la amistad y la familia. Las dos miradas conviven esta semana: el martes, a las 9:00, el país escucha los números igual.")
f.para("Fuera de la pantalla, los mercados viven su última semana fuerte. El mercado de la Plaza Mayor, en Madrid, tiene 104 casetas y abre hasta el 31 de diciembre. La Fira de Santa Llúcia de Barcelona, con 211 casetas ante la catedral, cierra el miércoles 23: allí se compran figuras del belén, musgo y el caganer. Y el lunes 21, Bilbao celebra su feria de Santo Tomás, la 77.ª edición, con 232 casetas y talo con chorizo. El miércoles por la noche, Olentzero y Mari Domingi recorren la ciudad; el jueves por la mañana recogen las cartas de los niños en el Teatro Arriaga.")
f.gloss("la corazonada, une intuition (corazón, le cœur, dedans) · el presentimiento, un pressentiment · trasplantado, transplanté · la caseta, un étal · el musgo, la mousse.")
f.head("EN EL CINE, NAVIDAD", 24)
f.para("El viernes 25, día de Navidad, se estrena en España «Jumanji: Mundo abierto». La semana anterior llegaron dos películas grandes, «Vengadores: Doomsday» y «Dune: Parte tres», y siguen en cartelera películas españolas estrenadas a principios de diciembre. Para muchas familias, ir al cine es otro plan de Navidad: palomitas, manta y una película para todos. En su primer fin de semana, del 25 al 27 de diciembre, «Jumanji» recaudó 2.830.332 euros en España y fue la segunda película de la taquilla, detrás de «Vengadores: Doomsday» y por delante de «Dune: Parte tres», según los datos provisionales de Rentrak Spain.")
f.para("En Sevilla, la Feria del Belén cierra estos días, entre el 22 y el 23 de diciembre, y en muchas ciudades los belenes de las iglesias y los ayuntamientos se visitan hasta Reyes. Cada ciudad tiene su figura y su costumbre: el caganer en Cataluña, Olentzero en el País Vasco, el talo en Bilbao. La Navidad española no es una sola fiesta: es un mapa de fiestas pequeñas que comparten semana.")
f.box("MERCADOS　Marchés", [
    ("Plaza Mayor, Madrid — 104 casetas, hasta el 31 dic (104 étals, jusqu’au 31 déc. inclus)", "serif", False, INK, 21, 1.36),
    ("Santa Llúcia, Barcelona — 211 casetas, cierra el 23 dic (211 étals, ferme le 23 déc.)", "serif", False, INK, 21, 1.36),
    ("Santo Tomás, Bilbao — lunes 21, 232 casetas (lundi 21, 232 étals)", "serif", False, INK, 21, 1.36),
])
f.para("Y una última imagen de la semana: el jueves 24 por la mañana, en Bilbao, los niños entregan sus cartas a Olentzero en el Teatro Arriaga, mientras en Madrid las casetas de la Plaza Mayor venden bromas para el Día de los Inocentes, el lunes 28. Cada ciudad despide el año a su manera, pero todas comparten el mismo calendario.")
f.end_report()

ix = COLX[3]
illus_bombo(p, ix + 65, 210, s=1.7)
cy3 = caption(p, ix, 500, CW - 8, "El bombo: el martes 22 giran las 100.000 bolas de los números.",
              "Ilustración de la redacción, no una fotografía")
facts = ["El anuncio «Corazonada» se estrenó el 6 de noviembre: «Compartir nos da la vida».",
         "La Fira de Santa Llúcia cierra el miércoles 23 de diciembre, con 211 casetas.",
         "Santo Tomás, en Bilbao, es el lunes 21: 232 casetas y talo con chorizo.",
         "«Jumanji: Mundo abierto» se estrena el viernes 25 de diciembre."]
sy3 = cy3 + 24
sh = 48 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.53 + 33 for t in facts)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LA CULTURA, EN DATOS", 23, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Compartes tu décimo con alguien? ¿Vas al mercado de Navidad o al cine el día 25? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Avec qui partages-tu un billet ? Le 25, marché ou cinéma ? Deux phrases, envoie-les-nous.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　À toi", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Avec qui partages-tu un billet ? Le 25, marché ou cinéma ? Deux phrases, envoie-les-nous.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

ey = 1655
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Exercices page 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Niveaux mélangés — cherche ton numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Lis l’article page 3 et choisis.")
e.ex("A2", "Choix multiple", "B", "La publicité a été lancée le 6 novembre",
     "El anuncio «Corazonada» se estrenó el... A. 22 de diciembre · B. 6 de noviembre · C. 25 de diciembre", size=20, gap=8)
e.ex("A2", "Choix multiple", "C", "corazonada = une intuition",
     "Una corazonada es... A. un décimo · B. un mercado · C. un presentimiento", size=20, gap=8)
e.ex("B1", "Choix multiple", "A", "L’histoire d’Edu est fictive",
     "La historia de Edu es... A. ficción · B. un caso real · C. una noticia", size=20, gap=8)
e.ex("B1", "Choix multiple", "B", "Le marché Santa Llúcia ferme le mercredi 23",
     "La Fira de Santa Llúcia cierra el... A. lunes 21 · B. miércoles 23 · C. viernes 25", size=20, gap=8)
e.ex("B1", "Choix multiple", "C", "Jumanji sort le 25 décembre",
     "«Jumanji: Mundo abierto» se estrena el... A. 21 de diciembre · B. 23 de diciembre · C. 25 de diciembre", size=20, gap=8)
e.head("B　LAS PALABRAS", 25)
e.match_set("A2", "Associer les mots",
            ["la corazonada", "la caseta", "el belén", "el estreno"],
            ["la primera vez que se ve una película o un anuncio",
             "un puesto del mercado de Navidad",
             "un presentimiento, con el corazón dentro",
             "la escena del Nacimiento, con sus figuras"],
            ["c", "b", "d", "a"],
            ["corazonada = une intuition, c", "caseta = un étal, b", "belén = la crèche, d", "estreno = une première, a"],
            instr="Associer")
e.head("C　COMPLETA", 25)
e.bridge("Complète avec le bon nombre ou la bonne date.")
e.ex("A2", "Compléter des phrases", "104", "La Plaza Mayor compte 104 étals",
     "El mercado de la Plaza Mayor tiene ___ casetas.", instr="Compléter", size=20, gap=8)
e.ex("A2", "Compléter des phrases", "211", "Santa Llúcia compte 211 étals",
     "La Fira de Santa Llúcia tiene ___ casetas.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "21", "Santo Tomás (Bilbao) : lundi 21 décembre",
     "Santo Tomás, en Bilbao, es el lunes ___.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "70", "70 centimes de chaque euro vont aux prix",
     "De cada euro jugado, ___ céntimos van a premios.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "25", "Jumanji sort le 25 décembre",
     "«Jumanji» se estrena el viernes ___ de diciembre.", instr="Compléter", size=20, gap=8)
e.head("D　CONSTRUIR FRASES", 25)
e.bridge("Remets les mots dans l’ordre.")
e.ex("A2", "Former des phrases", "Compartir nos da la vida.", "Sujet + verbe + complément",
     "compartir / nos da / la vida → ___.", instr="Former la phrase", size=20, gap=8)
e.ex("B1", "Former des phrases", "El anuncio se estrenó el 6 de noviembre.", "Sujet + verbe + temps",
     "el anuncio / se estrenó / el 6 de noviembre → ___.", instr="Former la phrase", size=20, gap=8)
e.ex("B1", "Former des phrases", "Olentzero recoge las cartas el jueves.", "Sujet + verbe + complément + temps",
     "Olentzero / recoge / las cartas / el jueves → ___.", instr="Former la phrase", size=20, gap=8)
e.ex("B1", "Transformer des phrases", "Todos preguntan cuándo cierra la Fira.", "Question indirecte : pas de point d’interrogation",
     "«¿Cuándo cierra la Fira?» (todos preguntan) → ___", instr="Réécrire", size=20, gap=8)
e.end_report()
if e.ci < 3:
    sx = COLX[3]
    p.rect(sx, ey + 56, CW, 760, fill="#f0eee5")
    p.text(sx + 22, ey + 104, "PARA SEGUIR", 24, "sans", True, OLIVE)
    p.para(sx + 22, ey + 140, "Tres planes para esta semana: escucha el anuncio «Corazonada» y busca la palabra corazón dentro de corazonada; visita un mercado y aprende tres palabras nuevas; y el viernes 25, elige una película en español. Escribe tus tres palabras y envíalas a la redacción.", 21.5, "serif", False, INK, CW - 44, 1.42)
    p.para(sx + 22, ey + 470, "Pour aller plus loin : écoute corazón dans corazonada, apprends trois mots du marché, un film en espagnol le 25.", 20, "sans", False, GREY, CW - 44, 1.42)
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · DEPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("DEPORTE　Sport", "La Lucerna", "NIVEL B1　La Liga descansa y se corre　La Liga se repose, on court")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("La Liga descansa en Navidad y las calles se llenan de corredores", 32)
f.byline("De la redacción deportiva de La Lucerna　Nivel de lectura: B1")
f.para("La jornada 17 es la última del año. Se jugó del sábado 19 al lunes 21 de diciembre: el Barcelona ganó 3–0 a la Real Sociedad, el Real Madrid 0–3 en Riazor y el Atlético 0–2 en Vigo. Y el lunes 21, en San Mamés, el Athletic remontó con diez y ganó 2–1 al Betis.")
f.para("Después, silencio: del 22 de diciembre al 1 de enero no hay Liga. Los jugadores vuelven a casa, cenan en familia y descansan. La jornada 18 llega del sábado 2 al lunes 4 de enero, con el Real Madrid–Getafe, el Espanyol–Barcelona y el Rayo–Atlético. En Inglaterra, en cambio, el fútbol no para ni el 26 de diciembre; en España, la Navidad es para la familia.")
f.para("Sin fútbol, corren las calles. La San Silvestre Salmantina se corre el domingo 27, a las 12:00, con 7.227 dorsales ya agotados. Y la más famosa, la San Silvestre Vallecana de Madrid, de 10 kilómetros, es el jueves 31 de diciembre: 42.000 corredores como máximo, con inscripción hasta el miércoles 23 a las 23:00. Mucha gente corre disfrazada: es deporte y es fiesta a la vez. En Salamanca ganaron Javier Guerra y Ángela Viciosa, los dos en menos de media hora; Pablo Sánchez y Diego Bravo completaron el podio masculino, y Rocío Garrido y Gema Martín, el femenino.")
f.para("Correr el 31 tiene su precio: la Vallecana cuesta 27, 29 o 31 euros según el momento de la inscripción, más gastos, y cierra el miércoles 23 a las 23:00. La de Salamanca ya no vende dorsales: sus 7.227 plazas se agotaron en noviembre. Y la gente corre con gorros, luces y disfraces: despedir el año corriendo ya es una tradición.")
f.box("CORRER EN NAVIDAD　Courses", [
    ("27 dic — San Silvestre Salmantina, 12:00 (Salamanque, midi le 27)", "serif", False, INK, 21, 1.36),
    ("31 dic — San Silvestre Vallecana, 10 km (Madrid, 10 km le 31)", "serif", False, INK, 21, 1.36),
    ("42.000 — corredores como máximo en Madrid (jusqu’à 42 000 coureurs à Madrid)", "serif", False, INK, 21, 1.36),
])
f.gloss("el parón, la trêve du championnat · la jornada, une journée de matchs · el dorsal, un dossard · agotado, complet · disfrazado, déguisé.")
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 290, fill=BOX)
p.text(bx + 22, 240, "LA JORNADA 17: RESULTADOS", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Sáb. 19–lun. 21: Sevilla 4–0 Racing · Valencia 0–2 Espanyol · Osasuna 1–3 Villarreal · Barça 3–0 R. Sociedad · Rayo 3–2 Málaga · Celta 0–2 Atlético · Alavés 2–0 Elche · Getafe 1–0 Levante · Dépor 0–3 Madrid · Athletic 2–1 Betis.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.rect(bx, 516, CW, 260, fill=BOX)
p.text(bx + 22, 556, "EL PARÓN DE NAVIDAD", 23, "sans", True, OLIVE)
p.para(bx + 22, 598, "Del 22 de diciembre al 1 de enero no hay Liga. La jornada 18 llega del 2 al 4 de enero: Real Madrid–Getafe, Espanyol–Barcelona y Rayo–Atlético.", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 802
etvous = "¿Y tú? ¿Corres una San Silvestre o la ves desde la acera? ¿Qué equipo gana la jornada 18? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Cours-tu une San Silvestre ou regardes-tu du trottoir ? Qui gagnera la 18e journée ? Écris deux phrases en espagnol.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "¿Y TÚ?　À toi", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Cours-tu une San Silvestre ou regardes-tu du trottoir ? Qui gagnera la 18e journée ? Écris deux phrases en espagnol.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

ty = 1140
p.text(MX, ty, "LA SEMANA DEL DEPORTE　Le sport cette semaine", 26, "sans", True, OLIVE)
rows = [
    ("SÁB 19 – LUN 21", "Jornada 17 de LaLiga, la última del año"),
    ("LUN 21 · 21:00", "Athletic – Betis, en San Mamés (cierre de la jornada)"),
    ("22 DIC – 1 ENE", "Parón de Navidad: no hay Liga"),
    ("MIÉ 23 · 23:00", "Cierra la inscripción de la San Silvestre Vallecana"),
    ("DOM 27 · 12:00", "San Silvestre Salmantina: 7.227 dorsales agotados"),
    ("JUE 31", "San Silvestre Vallecana, Madrid: 10 kilómetros"),
    ("SÁB 2 – LUN 4 ENE", "Jornada 18: vuelve LaLiga"),
    ("J18", "Real Madrid–Getafe · Espanyol–Barcelona · Rayo–Atlético"),
]
yy = ty + 16
for i, (d, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Horarios en hora peninsular. La jornada 17 se cerró el lunes 21 en San Mamés: Athletic 2–1 Betis. El Barcelona manda con 51 puntos, por 43 del Real Madrid y 38 del Atlético."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1720
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Exercices page 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Niveaux mélangés — cherche ton numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Lis l’article page 4 et choisis la bonne réponse.")
e.ex("B1", "Choix multiple", "B", "La 17e journée se joue du 19 au 21 décembre",
     "La jornada 17 se juega del... A. 22 al 27 de diciembre · B. 19 al 21 de diciembre · C. 2 al 4 de enero", size=20, gap=8)
e.ex("B1", "Choix multiple", "A", "Athletic–Betis clôt la journée le lundi à 21 h",
     "El Athletic–Betis es el lunes a las... A. 21:00 · B. 12:00 · C. 23:00", size=20, gap=8)
e.ex("B1", "Choix multiple", "C", "Pas de championnat du 22 décembre au 1er janvier",
     "No hay Liga del... A. 19 al 21 · B. 27 al 31 · C. 22 de diciembre al 1 de enero", size=20, gap=8)
e.ex("B1", "Choix multiple", "B", "Course de Salamanque : dimanche 27 à 12 h",
     "La San Silvestre Salmantina es el domingo a las... A. 21:00 · B. 12:00 · C. 9:00", size=20, gap=8)
e.ex("B1", "Choix multiple", "A", "La Vallecana fait 10 km, le 31 décembre",
     "La San Silvestre Vallecana es de... A. 10 kilómetros · B. 42 kilómetros · C. 7 kilómetros", size=20, gap=8)
e.head("B　LAS PALABRAS", 25)
e.match_set("B1", "Associer les mots",
            ["la jornada", "el parón", "el dorsal", "agotado"],
            ["el número que lleva en el pecho",
             "una fecha del campeonato, con sus partidos",
             "no quedan entradas ni dorsales",
             "la pausa de la Liga en Navidad"],
            ["b", "d", "a", "c"],
            ["jornada = une journée de matchs, b", "parón = la trêve, d", "dorsal = un dossard, a", "agotado = complet / épuisé, c"],
            instr="Associer")
e.head("C　COMPARATIVOS", 25)
e.bridge("Complète avec le comparatif ou la forme en -ísimo du mot entre parenthèses.")
e.ex("B1", "Compléter des phrases", "más famosa", "más + famosa (la course de fin d’année la plus célèbre)",
     "La Vallecana es la San Silvestre ___ de España. (famosa)", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "muchísimos", "muchísimos corredores = énormément de coureurs",
     "Madrid espera a ___ corredores el 31. (muchos)", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "peor", "Le comparatif de malo est peor",
     "Perder el lunes sería la ___ (malo) noticia del año.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "mejor", "Le comparatif de bueno est mejor",
     "Ganar en San Mamés sería la ___ (bueno) noticia de Navidad.", instr="Compléter", size=20, gap=8)
e.head("D　EL PRETÉRITO PERFECTO", 25)
e.bridge("Réécris les phrases au pretérito perfecto (he/has/ha + -ado/-ido).")
e.ex("B1", "Transformer des phrases", "Los dorsales se han agotado en Salamanca.", "agotarse → se han agotado",
     "Los dorsales se agotan en Salamanca. → ___", instr="Réécrire", size=20, gap=8)
e.ex("B1", "Transformer des phrases", "La Liga ha parado por Navidad.", "parar → ha parado",
     "La Liga para por Navidad. → ___", instr="Réécrire", size=20, gap=8)
e.ex("B1", "Transformer des phrases", "El Athletic ha cerrado la jornada el lunes.", "cerrar → ha cerrado",
     "El Athletic cierra la jornada el lunes. → ___", instr="Réécrire", size=20, gap=8)
e.ex("B1", "Transformer des phrases", "Madrid ha preparado 42.000 dorsales.", "preparar → ha preparado",
     "Madrid prepara 42.000 dorsales. → ___", instr="Réécrire", size=20, gap=8)
e.ex("B1", "Transformer des phrases", "Los jugadores han vuelto a casa.", "volver → han vuelto",
     "Los jugadores vuelven a casa. → ___", instr="Réécrire", size=20, gap=8)
e.end_report()
p.rect(COLX[3], e.y + 24, CW, 430, fill="#f0eee5")
p.text(COLX[3] + 22, e.y + 72, "PARA SEGUIR", 24, "sans", True, OLIVE)
p.para(COLX[3] + 22, e.y + 108, "El domingo 27, sigue la San Silvestre de Salamanca y escribe el tiempo del ganador. El jueves 31, la Vallecana cierra el año en Madrid. Y el 2 de enero vuelve la Liga: ¿quién gana la jornada 18?", 21.5, "serif", False, INK, CW - 44, 1.42)
p.foot(4)
p.save(f"{OUT}/p4-deporte.svg")
print("P4 saved, exercises so far:", len(REG))
