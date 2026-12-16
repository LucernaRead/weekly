# -*- coding: utf-8 -*-
# W50 ES core (VOL.7) — P5 GTA VI youth / P6 read the official scrutiny.
# TO-FILL: P6 result table is a marked placeholder; exercises use system facts
# and verified participation figures only, never seat numbers (see WEEKLY-KIT.md §6).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JUVENTUD (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JUVENTUD　Jeunesse", "La Lucerna", "NIVEL B1　GTA VI y los exámenes　GTA VI et la saison des examens")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("GTA VI no se apaga: tres semanas después, sigue mandando", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B1")
f.para("GTA VI salió el 19 de noviembre de 2026. Tres semanas después, en el TikTok español, sigue mandando: en la semana del 16 de noviembre, #gta6 fue el hashtag número uno en España, con 103,8 millones de visualizaciones, por delante de #huelga y de #mercadona.")
f.para("Y manda también su música: la emisora Cocoteo FM, presentada por Bad Bunny y RaiNao, incluye voces españolas. Rosalía canta «Candy», Judeline canta «Besito» y Bb trickz canta «Malvada». En Vice City, la ciudad del juego, suena España.")
f.para("En TikTok circula el formato «sobrevivir para jugar a GTA VI» y la tendencia de vídeos de lavado de coches con estética del juego, «GTA 6 Car Wash», con plantilla desde el 14 de noviembre. El juego no se apaga porque la gente no deja de jugar con él.")
f.para("Y entre juego y música, la vida real: puente para unos, exámenes para otros. Diciembre es mes de exámenes y los estudiantes ya están en modo estudio. Mientras unos viajan, otros repasan: #universidad y #examen siguen entre los hashtags más vistos en el TikTok español.")
f.box("TIKTOK EN CIFRAS　En chiffres", [
    ("103,8 M — visualizaciones de #gta6 en una semana en España (#gta6 : 103,8 millions de vues en une semaine)", "serif", False, INK, 21, 1.36),
    ("19 — de noviembre, lanzamiento de GTA VI (GTA VI sorti le 19 novembre)", "serif", False, INK, 21, 1.36),
    ("3 — voces españolas en Cocoteo FM: Rosalía, Judeline, Bb trickz (3 voix espagnoles à la radio du jeu)", "serif", False, INK, 21, 1.36),
    ("14 — de noviembre, primera plantilla de «GTA 6 Car Wash» (premier modèle de vidéo de lavage, 14 novembre)", "serif", False, INK, 21, 1.36),
])
f.gloss("la emisora, une radio · la plantilla, un modèle · el lavado de coches, le lavage de voitures · repasar, réviser · el modo estudio, le mode révision.")
f.end_report()

# col 3: puente vs exámenes box + ¿Y tú?
ix = COLX[3]
shb = ["Puente para unos, exámenes para otros: mientras unos viajan del sábado 5 al martes 8, otros se quedan a estudiar.",
       "Los hashtags de estudio siguen entre los más vistos en TikTok España: #universidad y #examen, en la estela de #gta6.",
       "Consejo de la redacción: estudia por la mañana y juega por la tarde; el puente tiene cuatro días."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in shb) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "PUENTE O EXÁMENES", 24, "sans", True, OLIVE)
yy3 += 52
for t in shb:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Qué canción pondrías tú en Vice City? ¿Estudias en el puente o viajas? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Quelle chanson mettrais-tu à Vice City ? Pendant le pont, étudies-tu ou voyages-tu ? Écris deux phrases et envoie-les-nous.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　ET TOI ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Quelle chanson mettrais-tu à Vice City ? Pendant le pont, étudies-tu ou voyages-tu ? Écris deux phrases et envoie-les-nous.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　EXERCICES", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Exercices mélangés par niveau, cherchez par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Lis l'article de la page 5 et choisis la bonne réponse.")
e.ex("B1", "Choix multiple", "A", "#gta6 : 103,8 M de vues, nº 1 sur TikTok Espagne",
     "#gta6 suma en una semana... A. 103,8 millones · B. 96,6 millones · C. 85,3 millones", size=20, gap=8)
e.ex("B1", "Choix multiple", "C", "GTA VI sorti le 19 novembre",
     "GTA VI salió el... A. 14 de noviembre · B. 16 de noviembre · C. 19 de noviembre", size=20, gap=8)
e.ex("B1", "Choix multiple", "B", "Rosalía chante « Candy »",
     "Rosalía canta... A. «Besito» · B. «Candy» · C. «Malvada»", size=20, gap=8)
e.ex("B1", "Choix multiple", "C", "Cocoteo FM est présentée par Bad Bunny et RaiNao",
     "Cocoteo FM la presentan... A. Rosalía y Judeline · B. Bb trickz y RaiNao · C. Bad Bunny y RaiNao", size=20, gap=8)
e.ex("B1", "Choix multiple", "B", "Décembre, c'est la saison des examens",
     "Diciembre es mes de... A. vacaciones · B. exámenes · C. elecciones", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("Complète avec les mots de l'encadré ; conjugue si nécessaire.")
e.para("emisora · plantilla · examen · canción · puente", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Compléter des phrases", "emisora", "emisora = radio",
     "Cocoteo FM es una ___ del juego.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "canción", "canción = chanson",
     "Rosalía canta la ___ «Candy».", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "plantilla", "plantilla = modèle",
     "«GTA 6 Car Wash» tiene una ___ desde el 14 de noviembre.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "exámenes", "pluriel d'examen ; saison des examens",
     "Diciembre es mes de ___.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "puente", "puente = pont",
     "Unos viajan en el ___ y otros estudian.", instr="Compléter", size=20, gap=8)
e.head("C　EL GERUNDIO", 25)
e.bridge("Complète les phrases avec le gérondif (-ando / -iendo). Attention : après dejar de, on emploie l'infinitif.")
e.ex("B1", "Compléter des phrases", "jugar", "dejar de + infinitivo",
     "La gente no deja de ___ a GTA VI. (jugar)", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "estudiando", "estudiar → estudiando",
     "Los estudiantes ya están ___ para diciembre. (estudiar)", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "cantando", "cantar → cantando",
     "Rosalía está ___ «Candy» en Vice City. (cantar)", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "viajando", "viajar → viajando",
     "Unos están ___ en el puente y otros repasando. (viajar)", instr="Compléter", size=20, gap=8)
e.head("D　¿VERDADERO O FALSO?", 25)
e.ex("B1", "Vrai ou faux", "Verdadero", "#gta6 nº 1 sur TikTok Espagne (16 nov.)",
     "#gta6 fue el hashtag número uno en España. ¿Verdadero o falso?", instr="Vrai ou faux", size=20, gap=8)
e.ex("B1", "Vrai ou faux", "Falso", "Judeline chante « Besito » ; « Candy », c'est Rosalía",
     "Judeline canta «Candy». ¿Verdadero o falso?", instr="Vrai ou faux", size=20, gap=8)
e.ex("B1", "Vrai ou faux", "Verdadero", "Décembre, examens ; étudiants en mode révision",
     "Diciembre es mes de exámenes. ¿Verdadero o falso?", instr="Vrai ou faux", size=20, gap=8)
e.ex("B1", "Vrai ou faux", "Falso", "« GTA 6 Car Wash » : vidéos de lavage, pas un jeu",
     "«GTA 6 Car Wash» es un juego de carreras. ¿Verdadero o falso?", instr="Vrai ou faux", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-juventud.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · A FONDO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("A FONDO　EN PROFONDEUR", "La Lucerna", "NIVEL B2　Cómo se lee un escrutinio　Comment lire un dépouillement")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P6-main")
f.title("Cómo se lee un escrutinio: del 29-N al 23 de diciembre", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B2　La política nacional española")
f.para("El domingo 29, a las 20:00, cerraron los colegios electorales. Entonces empezó el escrutinio en cada mesa: se abren las urnas, se cuentan las papeletas y se publica el resultado, provincia a provincia. En La Lucerna solo publicamos datos oficiales, con su fuente.")
f.para("El resultado de aquella noche es provisional. El recuento oficial dura cuatro días: del 4 al 7 de diciembre. Las juntas electorales provinciales cuentan de nuevo todos los votos e incorporan el voto exterior, el CERA, que no estaba en el provisional. Después, las reclamaciones se pueden presentar del 4 al 8 de diciembre y las juntas resuelven hasta el día 9. La proclamación de electos será entre el 8 y el 16 de diciembre.")
f.para("España no suma los votos en una sola lista nacional: cada provincia reparte sus escaños por separado, con el método D'Hondt. Un partido necesita, en cada provincia, al menos el 3% de los votos para entrar en el reparto. El Congreso tiene 350 diputados. La mayoría absoluta son 176 escaños: quien los tiene, gobierna solo; quien no los tiene, tiene que pactar.")
f.para("La participación fue histórica: a las 18:00 ya había votado el 68,2% del censo, unos 15 puntos más que a la misma hora en 2023. Y la noche electoral terminó con un gesto: el presidente Sánchez llamó a Feijóo para felicitarle por la victoria. Leer un resultado es leer también su fecha.")
f.para("Y mientras se cuenta, el tiempo: diciembre empieza estable y algo más cálido de lo normal, según AEMET, con nieblas matinales densas en el interior y pocas lluvias. Para la semana del 7 al 13, las temperaturas bajarían a valores propios de la época.")
f.box("EL RESULTADO — PP, 132 escaños", [
    ("Resultado oficial del 29-N: escrutinio general, del 4 al 7 de diciembre, con el voto exterior, y proclamación de electos; fuente: Junta Electoral Central / Ministerio del Interior.", "serif", False, INK, 20.5, 1.35),
    ("Participación: 79,52 % · PP: 9.203.551 votos / 132 escaños · PSOE: 8.168.941 / 117", "serif", False, INK, 20.5, 1.35),
    ("Vox: 4.555.225 / 52 · Frente Amplio: 1.434.767 / 10 · ¿Mayoría absoluta (176)? No: PP + Vox + UPN-PP = 186", "serif", False, INK, 20.5, 1.35),
])
f.end_report()

# col 3: timeline + result-reading box (sequential, measured)
bx = COLX[3]
steps = [
    "29 NOV. — España vota, de 9:00 a 20:00; en Canarias, hasta las 19:00.",
    "29 NOV. — Por la noche, resultados provisionales, provincia a provincia.",
    "4–7 DIC. — Escrutinio general: el resultado oficial, con el voto exterior.",
    "4–8 DIC. — Reclamaciones ante las juntas electorales.",
    "9 DIC. — Las juntas resuelven las reclamaciones.",
    "8–16 DIC. — Proclamación de electos.",
    "23 DIC. — Se constituyen las nuevas Cortes, a las 10:00.",
    "ENERO — El Rey abre la ronda de consultas y propone candidato.",
]
tl_h = 68 + sum(len(wrap(t, "serif", False, 19, CW - 44)) * 19 * 1.35 + 29 for t in steps) + 20
p.rect(bx, 200, CW, tl_h, fill=BOX)
yy3 = 200 + 16
p.text(bx + 22, yy3 + 26, "DEL 29N AL 23D", 24, "sans", True, OLIVE)
yy3 += 52
for t in steps:
    yy3 = p.para(bx + 22, yy3 + 19, t, 19, "serif", False, INK, CW - 44, 1.35) + 10
tl_end = 200 + tl_h
by3 = tl_end + 26
bb = ("Tres preguntas para leer el resultado: ¿cuántos votos? ¿Cuántos escaños? ¿Con quién suma? "
      "El que gana en votos no siempre gana en escaños: cada provincia reparte por separado.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill="#f0eee5")
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "LEER UN RESULTADO", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh, "timeline box height", tl_h)

# ---- bar charts (Congress seats + result calendar) ----
gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "EL CONGRESO: 350 ESCAÑOS　la mayoría absoluta es 176", 26, "sans", True, OLIVE)
congreso = [("Mayoría absoluta", 176), ("Resto de la Cámara", 174)]
bx1, bw_, bhh = MX, 2 * CW + GUT, 322
p.rect(bx1, gy + 28, bw_, bhh, fill=BOX)
p.text(bx1 + 22, gy + 68, "EL CONGRESO　escaños", 21, "sans", True, INK)
yy = gy + 96
for lab, v in congreso:
    p.text(bx1 + 22, yy + 24, lab, 21, "serif", True, INK)
    p.rect(bx1 + 310, yy + 6, v * 2.4, 22, fill=OLIVE)
    p.text(bx1 + 328 + v * 2.4, yy + 24, f"{v}", 20.5, "serif", False, INK)
    yy += 31
p.para(bx1 + 22, gy + bhh - 30, "El Congreso tiene 350 diputados. La mayoría absoluta son 176 escaños: quien los tiene, gobierna solo. Cada provincia reparte sus escaños por separado, con el método D'Hondt y un mínimo del 3%.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
# right column: the result calendar
rx = COLX[2]
p.rect(rx, gy + 28, 2 * CW + GUT, bhh, fill="#f0eee5")
p.text(rx + 22, gy + 68, "¿CUÁNDO SE SABE EL RESULTADO?", 21, "sans", True, INK)
yy = gy + 96
for lab, v, unit in [("La votación", 1, "día"), ("Escrutinio general", 4, "días"), ("Hasta las nuevas Cortes", 24, "días")]:
    p.text(rx + 22, yy + 24, lab, 21, "serif", True, INK)
    p.rect(rx + 430, yy + 6, v * 6.4, 22, fill=OLIVE)
    p.text(rx + 448 + v * 6.4, yy + 24, f"{v} {unit}", 20.5, "serif", False, INK)
    yy += 31
p.para(rx + 22, gy + bhh - 30, "Del 29 de noviembre al 23 de diciembre hay 24 días. El recuento oficial es del 4 al 7 de diciembre: cuatro días. El resultado de la noche del 29 es provisional.", 17.5, "sans", False, GREY, 2 * CW + GUT - 44, 1.3)

# ---- P6 exercises ----
ey = 1940
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　EXERCICES", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Exercices mélangés par niveau, cherchez par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEER LOS GRÁFICOS", 24)
e.bridge("Regarde les deux graphiques ci-dessus et choisis la bonne réponse.")
e.ex("B2", "Choix multiple", "B", "La majorité absolue est de 176 sièges",
     "La mayoría absoluta son... A. 350 escaños · B. 176 escaños · C. 174 escaños", size=17, gap=1)
e.ex("B2", "Choix multiple", "A", "Le Congrès compte 350 députés au total",
     "El Congreso tiene... A. 350 diputados · B. 176 diputados · C. 24 diputados", size=17, gap=1)
e.ex("B2", "Choix multiple", "C", "Sans majorité absolue, il faut négocier une alliance",
     "Sin la mayoría, un partido tiene que... A. votar otra vez · B. gobernar solo · C. pactar con otros", size=17, gap=1)
e.ex("B2", "Choix multiple", "B", "Le dépouillement officiel dure 4 jours (4–7 décembre)",
     "El escrutinio general dura... A. 1 día · B. 4 días · C. 24 días", size=17, gap=1)
e.ex("B2", "Choix multiple", "C", "Du 29 novembre au 23 décembre, cela fait 24 jours",
     "Del 29 de noviembre al 23 de diciembre hay... A. 4 días · B. 16 días · C. 24 días", size=17, gap=1)
e.ex("B2", "Choix multiple", "B", "Ce journal ne publie que des données officielles, avec source",
     "La Lucerna publica aquí... A. una media mezclada · B. solo datos oficiales, con fuente · C. todos los sondeos", size=17, gap=1)
e.head("B　COMPRENSIÓN", 24)
e.ex("B2", "Choix multiple", "B", "Dépouillement après la fermeture à 20 h le 29",
     "El escrutinio en las mesas empieza... A. el lunes 23 · B. el domingo 29, a las 20:00 · C. el 23 de diciembre", size=17, gap=1)
e.ex("B2", "Choix multiple", "A", "Sièges répartis province par province, méthode D'Hondt",
     "Los escaños se reparten... A. provincia a provincia · B. en una sola lista nacional · C. por sorteo", size=17, gap=1)
e.ex("B2", "Choix multiple", "C", "Pour la répartition, 3 % des voix dans la province au moins",
     "Para entrar en el reparto, un partido necesita al menos el... A. 10% · B. 5% · C. 3%", size=17, gap=1)
e.ex("B2", "Choix multiple", "B", "Les résultats de la soirée du 29 sont provisoires",
     "El resultado de la noche del 29 es... A. oficial · B. provisional · C. secreto", size=17, gap=1)
e.head("C　PARTICIPACIÓN Y TIEMPO", 24)
e.ex("B2", "Choix multiple", "B", "À 18 h, 68,2 % des électeurs avaient déjà voté",
     "A las 18:00 ya había votado el... A. 53,2% · B. 68,2% · C. 38,2%", size=17, gap=1)
e.ex("B2", "Choix multiple", "A", "Environ 15 points de plus qu'à la même heure en 2023",
     "Esa cifra era... A. unos 15 puntos más que en 2023 · B. igual que en 2023 · C. 15 puntos menos que en 2023", size=17, gap=1)
e.ex("B2", "Choix multiple", "C", "Début décembre : stable, plus doux, brumeux",
     "Según AEMET, diciembre empieza... A. con frío intenso · B. con lluvias fuertes · C. estable, con nieblas", size=17, gap=1)
e.ex("B2", "Choix multiple", "B", "La proclamation des élus a lieu entre le 8 et le 16 décembre",
     "La proclamación de electos será... A. del 4 al 7 · B. entre el 8 y el 16 · C. el 23", size=17, gap=1)
e.head("D　PALABRAS DEL RESULTADO", 24)
e.bridge("Complète avec un mot de l'encadré : escrutinio · escaño · mayoría · pacto")
e.ex("B2", "Compléter des phrases", "escrutinio", "escrutinio = dépouillement (au bureau de vote)",
     "El ___ en las mesas empieza a las 20:00.", instr="Compléter", size=17, gap=1)
e.ex("B2", "Compléter des phrases", "escaños", "escaño = siège (pluriel)",
     "Cada provincia reparte sus ___.", instr="Compléter", size=17, gap=1)
e.ex("B2", "Compléter des phrases", "mayoría", "mayoría = majorité",
     "La ___ absoluta son 176 escaños.", instr="Compléter", size=17, gap=1)
e.ex("B2", "Compléter des phrases", "pacto", "pacto = pacte / alliance",
     "Sin mayoría, hay que buscar un ___.", instr="Compléter", size=17, gap=1)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-afondo.svg")
print("P6 saved, exercises so far:", len(REG))
