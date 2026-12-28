# -*- coding: utf-8 -*-
# W52 ES core (VOL.9) — P5 regalos/series + P6 las nuevas Cortes y la lotería en cifras.
# FILLED 2026-12-24: Congreso/Senado presidents (Wed 23); proclamación 29-N status.
# No party seat numbers are printed as official results.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JUVENTUD (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JUVENTUD　Jeunesse", "La Lucerna", "NIVEL B1　Regalos y series　Cadeaux et séries")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Regalos de segunda mano y series de Navidad", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B1")
f.para("Esta Navidad, regalar no siempre es comprar nuevo. Según una encuesta de Milanuncios y Appinio, el 56 % de los encuestados se plantea regalar algo de segunda mano, frente al 54 % de 2025. Y casi una cuarta parte, el 24,6 %, dice que recibir un regalo de segunda mano le hace incluso más ilusión. La ropa manda: el 70,4 % regalará ropa o complementos; después vienen la tecnología, los libros y los juguetes.")
f.para("¿Dónde nacen las ideas? Según un estudio de Shopfully y YouGov, el 42,7 % de los jóvenes de 18 a 24 años busca inspiración en las redes sociales; entre los mayores de 65, solo el 7,7 %. El presupuesto medio de los jóvenes es de 177 euros. Y la inteligencia artificial entra en la lista: OBS Business School calcula que el 31 % usa la IA en algún paso de la compra, aunque el 73 % sigue yendo a la tienda física.")
f.para("Cada encuesta pregunta a gente distinta, así que los números no se mezclan: son fotos diferentes de la misma Navidad. Lo que se repite en todas es el gesto de compartir: un libro usado con una nota dentro, un décimo entre amigos, una tarde de series en el sofá.")
f.para("Y en casa, en el sofá: el viernes 25 de diciembre llega a Netflix el volumen 2 de la temporada final de «Stranger Things»: tres episodios, «Shock Jock», «Escape from Camazotz» y «The Bridge». El volumen 1 se estrenó el 26 de noviembre y llegó a colapsar temporalmente la plataforma. El capítulo final es el jueves 31 de diciembre. La pregunta de la semana: ¿qué pasará con Once y con Vecna?")
f.box("LOS REGALOS　Chiffres", [
    ("56 % — se plantea regalar de segunda mano (Milanuncios/Appinio ; envisage l’occasion)", "serif", False, INK, 21, 1.36),
    ("42,7 % — de 18 a 24 años busca ideas en redes (Shopfully/YouGov ; les 18-24 ans cherchent sur les réseaux)", "serif", False, INK, 21, 1.36),
    ("31 % — usa la IA en algún paso de la compra (OBS ; utilise l’IA à une étape de l’achat)", "serif", False, INK, 21, 1.36),
    ("25 — de diciembre: «Stranger Things», volumen 2 (25 décembre : volume 2)", "serif", False, INK, 21, 1.36),
])
f.para("El año se despide también con pantallas grandes: el 25 se estrena «Jumanji: Mundo abierto» en los cines y el 31 termina «Stranger Things». Entre la serie, el cine y el décimo compartido, la semana joven tiene tres citas: el martes, los números; el viernes, la pantalla; y el domingo, la San Silvestre. Compartir, otra vez, es el verbo de la semana.")
f.box("OTRAS CIFRAS　Autres chiffres", [
    ("73 % — sigue yendo a la tienda física (OBS ; va toujours en magasin)", "serif", False, INK, 21, 1.36),
    ("177 — euros, presupuesto medio joven (Shopfully/YouGov ; budget moyen des jeunes)", "serif", False, INK, 21, 1.36),
    ("70,4 % — regalará ropa o complementos (Milanuncios/Appinio ; vêtements ou accessoires)", "serif", False, INK, 21, 1.36),
])
f.head("COMPARTIR ES REGALAR", 25)
f.para("El lema de El Gordo sirve también para los regalos: compartir nos da la vida. Un décimo entre cuatro amigos cuesta cinco euros por persona; un libro de segunda mano con una dedicatoria cuesta poco y dura años; una tarde de series compartida no cuesta nada. La encuesta de Milanuncios lo resume sin querer: lo que ilusiona no es que el regalo sea nuevo, es que alguien ha pensado en ti.")
f.gloss("de segunda mano, d’occasion · la encuesta, un sondage · el presupuesto, un budget · la ilusión, l’enthousiasme · colapsar, planter.")
f.end_report()

ix = COLX[3]
illus_cine(p, ix + 65, 210, s=1.7)
cy3 = caption(p, ix, 500, CW - 8, "La pantalla: el viernes 25 vuelve «Stranger Things» a casa.",
              "Ilustración de la redacción, no una fotografía")
shb = ["Regalo nuevo o de segunda mano: lo importante es pensar en la persona, no en el precio.",
       "Las redes dan ideas, pero la tienda física sigue llena: el 73 % compra también en persona (OBS).",
       "Consejo de la redacción: un libro de segunda mano con una nota tuya vale más que un paquete sin nota."]
sy3 = cy3 + 24
sh = 48 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.53 + 33 for t in shb)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "¿NUEVO O USADO?", 24, "sans", True, OLIVE)
yy3 += 52
for t in shb:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Regalas algo de segunda mano esta Navidad? ¿Ves «Stranger Things» el 25 o esperas al final? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Offres-tu un cadeau d’occasion ce Noël ? Stranger Things le 25, ou le final ? Deux phrases.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　À toi", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Offres-tu un cadeau d’occasion ce Noël ? Stranger Things le 25, ou le final ? Deux phrases.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Exercices page 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Niveaux mélangés — cherche ton numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Lis l’article page 5 et choisis. Attention à la source de chaque chiffre.")
e.ex("B1", "Choix multiple", "B", "56 % envisagent l’occasion (Milanuncios/Appinio)",
     "Se plantea regalar de segunda mano el... A. 24,6 % · B. 56 % · C. 70,4 %", size=20, gap=8)
e.ex("B1", "Choix multiple", "C", "42,7 % des 18-24 ans cherchent sur les réseaux",
     "Busca ideas en las redes el... A. 7,7 % de los jóvenes · B. 31 % · C. 42,7 % de 18 a 24 años", size=20, gap=8)
e.ex("B1", "Choix multiple", "A", "Budget cadeaux moyen des jeunes : 177 euros",
     "El presupuesto medio de los jóvenes es de... A. 177 euros · B. 483 euros · C. 70 euros", size=20, gap=8)
e.ex("B1", "Choix multiple", "B", "Le volume 2 de Stranger Things arrive le 25 décembre",
     "El volumen 2 de «Stranger Things» llega el... A. 26 de noviembre · B. 25 de diciembre · C. 31 de diciembre", size=20, gap=8)
e.ex("B1", "Choix multiple", "C", "Le final a lieu le jeudi 31 décembre",
     "El capítulo final es el... A. 25 de diciembre · B. 27 de diciembre · C. 31 de diciembre", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("Complète avec un mot de l’encadré. Attention : certains mots changent de forme.")
e.para("encuesta · presupuesto · ilusión · capítulo · regalo", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Compléter des phrases", "encuesta", "encuesta = un sondage",
     "La ___ de Milanuncios pregunta por los regalos.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "presupuesto", "presupuesto = un budget",
     "Mi ___ para regalos es de 177 euros.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "ilusión", "hacer ilusión = enthousiasmer quelqu’un",
     "Un libro usado me hace mucha ___.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "capítulo", "capítulo final = l’épisode final",
     "El ___ final es el 31 de diciembre.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "regalos", "regalo = un cadeau (au pluriel ici)",
     "Los ___ de segunda mano también ilusionan.", instr="Compléter", size=20, gap=8)
e.head("C　EL GERUNDIO", 25)
e.bridge("Complète les phrases avec le gérondif (-ando / -iendo).")
e.ex("B1", "Compléter des phrases", "buscando", "buscar → buscando",
     "Estoy ___ ideas en las redes. (buscar)", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "viendo", "ver → viendo",
     "El 25 estaremos ___ «Stranger Things». (ver)", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "comprando", "comprar → comprando",
     "Ella está ___ un libro de segunda mano. (comprar)", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter des phrases", "esperando", "esperar → esperando",
     "Todos están ___ el capítulo final. (esperar)", instr="Compléter", size=20, gap=8)
e.head("D　¿VERDADERO O FALSO?", 25)
e.ex("B1", "Vrai ou faux", "Verdadero", "56 % envisagent l’occasion, contre 54 % en 2025",
     "El 56 % se plantea regalar de segunda mano. ¿Verdadero o falso?", instr="Vrai ou faux", size=20, gap=8)
e.ex("B1", "Vrai ou faux", "Falso", "Échantillons différents : pas de moyenne commune",
     "Todas las encuestas preguntan a la misma gente. ¿Verdadero o falso?", instr="Vrai ou faux", size=20, gap=8)
e.ex("B1", "Vrai ou faux", "Verdadero", "Le volume 1 est sorti le 26 novembre ; la plateforme a brièvement planté",
     "El volumen 1 se estrenó el 26 de noviembre. ¿Verdadero o falso?", instr="Vrai ou faux", size=20, gap=8)
e.ex("B1", "Vrai ou faux", "Falso", "73 % vont toujours en magasin (OBS)",
     "Ya nadie va a la tienda física. ¿Verdadero o falso?", instr="Vrai ou faux", size=20, gap=8)
e.end_report()
if e.ci < 3:
    sx = COLX[3]
    p.rect(sx, ey + 56, CW, 760, fill="#f0eee5")
    p.text(sx + 22, ey + 104, "PARA SEGUIR", 24, "sans", True, OLIVE)
    p.para(sx + 22, ey + 140, "Haz tu lista de Navidad en español: un regalo nuevo, uno de segunda mano y uno para compartir. Escribe el precio de cada uno y el total. Después, el viernes 25, mira un episodio en español con subtítulos en español.", 21.5, "serif", False, INK, CW - 44, 1.42)
    p.para(sx + 22, ey + 470, "Pour aller plus loin : liste tes cadeaux en espagnol (neuf, occasion, partagé), additionne les prix et regarde un épisode sous-titré en espagnol le 25.", 20, "sans", False, GREY, CW - 44, 1.42)
p.foot(5)
p.save(f"{OUT}/p5-juventud.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · A FONDO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("A FONDO　En profondeur", "La Lucerna", "NIVEL B2　Las nuevas Cortes　Le nouveau Parlement")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P6-main")
f.title("El miércoles se constituyen las nuevas Cortes", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B2　La política nacional española")
f.para("El martes, España escucha los números de El Gordo. El miércoles 23, a las 10:00, escucha otra cosa: la sesión constitutiva del Congreso y del Senado, tres semanas y media después de las elecciones del 29 de noviembre. El martes 22, la Diputación Permanente de las Cortes salientes aún se reúne: el sorteo y el cambio de Parlamento van casi de la mano.")
f.para("¿Cómo empieza? Primero preside la mesa de edad: el diputado de más edad, con los dos más jóvenes como secretarios. Después se elige la Mesa del Congreso, nueve personas: presidencia, cuatro vicepresidencias y cuatro secretarías. Para presidir en la primera votación hacen falta 176 votos, la mayoría absoluta de 350. Luego, cada diputado promete o jura acatar la Constitución y se declara constituida la Cámara.")
f.para("¿Y la proclamación de los electos? Al cierre de esta edición, el 14 de diciembre, aún no estaba completada. El 12 de diciembre, la Junta Electoral Central rechazó los recursos de Vox sobre el voto exterior (CERA) y ordenó proclamar a los electos según el escrutinio general. Las juntas proclamaron después a los electos y las credenciales se presentaron en el Congreso hasta el 22 de diciembre; la publicación de los resultados generales en el BOE sigue pendiente, dentro del plazo legal de cuarenta días.")
f.para("Constituidas las Cortes, los grupos parlamentarios se forman en cinco días y el Rey abre la ronda de consultas para proponer un candidato a la investidura. Esa votación aún no tiene fecha oficial. El miércoles 23, Cayetana Álvarez de Toledo (PP) fue elegida presidenta del Congreso con 186 votos, y Pedro Rollán (PP) fue reelegido presidente del Senado con 156.")
f.para("La investidura, cuando llegue, seguirá el guion conocido: el Rey propone un candidato tras consultar a los grupos; en la primera votación necesita 176 votos y, 48 horas después, en la segunda basta la mayoría simple, más síes que noes. Si en dos meses desde la primera votación nadie es elegido, se convocan nuevas elecciones. Nada de eso ocurrió el miércoles: el miércoles solo nacieron las Cámaras.")
f.gloss("la sesión constitutiva, la séance constitutive · la mesa de edad, le bureau d’âge · acatar la Constitución, respecter la Constitution · la investidura, le vote d’investiture.")
f.head("LA OTRA CIFRA", 25)
f.para("El martes y el miércoles se cruzan dos mayorías: los 176 votos que necesita una presidencia y los millones de décimos que se comparten. Del dinero jugado en la lotería, el 70 % vuelve en premios y el 30 % no; por eso el debate del anuncio importa. Compartir no cambia la probabilidad —sigue siendo de 1 entre 100.000 para El Gordo—, pero cambia el precio de la ilusión: entre cuatro, el décimo cuesta cinco euros por persona.")
f.box("EL MIÉRCOLES 23　La procédure", [
    ("10:00 — sesión constitutiva del Congreso y del Senado (les deux chambres siègent à 10 h)", "serif", False, INK, 20.5, 1.35),
    ("Mesa de edad — preside el diputado de más edad (le député le plus âgé préside d’abord)", "serif", False, INK, 20.5, 1.35),
    ("176 — votos para presidir en primera votación (176 voix pour présider, au premier tour)", "serif", False, INK, 20.5, 1.35),
    ("Después — juramento o promesa y Cámara constituida (serment ou promesse, puis la chambre est constituée)", "serif", False, INK, 20.5, 1.35),
])
f.end_report()

bx = COLX[3]
steps = [
    "29 NOV. — España vota en las elecciones generales.",
    "12 DIC. — La Junta Electoral Central rechaza los recursos sobre el voto exterior y ordena proclamar.",
    "14 DIC. — Al cierre, la proclamación aún no está completada.",
    "22 DIC. — El Gordo por la mañana; Diputación Permanente de las Cortes salientes.",
    "23 DIC. — Sesión constitutiva, a las 10:00: mesa de edad, Mesa y juramento.",
    "5 DÍAS — Plazo para formar los grupos parlamentarios.",
    "DESPUÉS — El Rey abre la ronda de consultas; la investidura, sin fecha oficial.",
]
tl_h = 68 + sum(len(wrap(t, "serif", False, 19, CW - 44)) * 19 * 1.35 + 29 for t in steps) + 20
p.rect(bx, 200, CW, tl_h, fill=BOX)
yy3 = 200 + 16
p.text(bx + 22, yy3 + 26, "DEL 29N AL 23 DE DICIEMBRE", 24, "sans", True, OLIVE)
yy3 += 52
for t in steps:
    yy3 = p.para(bx + 22, yy3 + 19, t, 19, "serif", False, INK, CW - 44, 1.35) + 10
tl_end = 200 + tl_h
by3 = tl_end + 26
bb = ("La lotería, en cifras frías: la probabilidad de que tu número sea El Gordo es de 1 entre 100.000. Por serie hay 15.304 premios, así que tocar algo es más fácil que tocar el grande, pero nadie puede prometer un número «de la suerte». Y si toca: los primeros 40.000 euros por décimo no pagan impuestos; del resto se retiene el 20 %. El Gordo, 400.000 euros, deja 328.000 en mano. El plazo para cobrar termina el lunes 22 de marzo de 2027.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill="#f0eee5")
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "¿Y SI TOCA?　Probabilité", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh, "timeline box height", tl_h)

gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "LEER LOS GRÁFICOS　176 votos y 328.000 euros en mano", 26, "sans", True, OLIVE)
bx1, bw_, bhh = MX, 2 * CW + GUT, 322
p.rect(bx1, gy + 28, bw_, bhh, fill=BOX)
p.text(bx1 + 22, gy + 68, "EL CONGRESO　votos para presidir", 21, "sans", True, INK)
yy = gy + 96
for lab, v in [("Mayoría absoluta", 176), ("Resto de la Cámara", 174)]:
    p.text(bx1 + 22, yy + 24, lab, 21, "serif", True, INK)
    p.rect(bx1 + 310, yy + 6, v * 2.4, 22, fill=OLIVE)
    p.text(bx1 + 328 + v * 2.4, yy + 24, f"{v}", 20.5, "serif", False, INK)
    yy += 31
p.para(bx1 + 22, gy + bhh - 30, "El Congreso tiene 350 diputados. En la primera votación, presidir exige 176 votos: la mitad más uno. Sin esa mayoría, hay que pactar.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
rx = COLX[2]
p.rect(rx, gy + 28, 2 * CW + GUT, bhh, fill="#f0eee5")
p.text(rx + 22, gy + 68, "EL GORDO, DESPUÉS DE IMPUESTOS", 21, "sans", True, INK)
yy = gy + 96
for lab, v, unit in [("Premio bruto", 400, ".000 €"), ("Exento", 40, ".000 €"), ("Retención 20 %", 72, ".000 €"), ("En mano", 328, ".000 €")]:
    p.text(rx + 22, yy + 24, lab, 21, "serif", True, INK)
    p.rect(rx + 430, yy + 6, v * 0.78, 22, fill=OLIVE)
    p.text(rx + 448 + v * 0.78, yy + 24, f"{v}{unit}", 20.5, "serif", False, INK)
    yy += 31
p.para(rx + 22, gy + bhh - 30, "Cálculo: 400.000 menos 40.000 exentos son 360.000; el 20 % de 360.000 son 72.000. Quedan 328.000 euros por décimo.", 17.5, "sans", False, GREY, 2 * CW + GUT - 44, 1.3)

ey = 1940
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Exercices page 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Niveaux mélangés — cherche ton numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEER LOS GRÁFICOS", 24)
e.bridge("Regarde les deux graphiques ci-dessus et choisis la bonne réponse.")
e.ex("B2", "Choix multiple", "B", "La majorité absolue est de 176 voix",
     "La mayoría absoluta son... A. 350 votos · B. 176 votos · C. 174 votos", size=17, gap=1)
e.ex("B2", "Choix multiple", "A", "Le Congrès compte 350 députés",
     "El Congreso tiene... A. 350 diputados · B. 176 diputados · C. 23 diputados", size=17, gap=1)
e.ex("B2", "Choix multiple", "C", "Sans majorité, il faut négocier",
     "Sin la mayoría, hay que... A. votar el décimo · B. gobernar solo · C. pactar con otros", size=17, gap=1)
e.ex("B2", "Choix multiple", "B", "El Gordo laisse 328 000 euros après impôt",
     "El Gordo deja en mano... A. 400.000 euros · B. 328.000 euros · C. 72.000 euros", size=17, gap=1)
e.ex("B2", "Choix multiple", "C", "Les premiers 40 000 euros par billet sont exonérés",
     "Están exentos los primeros... A. 20.000 euros · B. 72.000 euros · C. 40.000 euros", size=17, gap=1)
e.ex("B2", "Choix multiple", "B", "La retenue est de 72 000 euros (20 % de 360 000)",
     "La retención es de... A. 40.000 euros · B. 72.000 euros · C. 328.000 euros", size=17, gap=1)
e.head("B　COMPRENSIÓN", 24)
e.ex("B2", "Choix multiple", "B", "Séance constitutive : mercredi 23 à 10 h",
     "La sesión constitutiva es el miércoles a las... A. 9:00 · B. 10:00 · C. 21:00", size=17, gap=1)
e.ex("B2", "Choix multiple", "A", "Le député le plus âgé préside le bureau d’âge",
     "La mesa de edad la preside... A. el diputado de más edad · B. el Rey · C. el más joven", size=17, gap=1)
e.ex("B2", "Choix multiple", "C", "Le 14 décembre, proclamation non achevée",
     "Al cierre, el 14 de diciembre, la proclamación... A. ya es oficial · B. no existe · C. aún no está completada", size=17, gap=1)
e.ex("B2", "Choix multiple", "B", "Groupes formés dans les cinq jours",
     "Los grupos parlamentarios se forman en... A. dos meses · B. cinco días · C. 48 horas", size=17, gap=1)
e.head("C　LA LOTERÍA EN CIFRAS", 24)
e.ex("B2", "Choix multiple", "B", "Probabilité d’El Gordo : 1 sur 100 000",
     "La probabilidad de El Gordo es de 1 entre... A. 1.807 · B. 100.000 · C. 205", size=17, gap=1)
e.ex("B2", "Choix multiple", "A", "15 304 prix par série",
     "Por serie hay... A. 15.304 premios · B. 100.000 premios · C. 205 premios", size=17, gap=1)
e.ex("B2", "Choix multiple", "C", "Prix réclamables jusqu’au 22 mars 2027 inclus",
     "El plazo para cobrar termina el... A. 22 de diciembre · B. 6 de enero · C. 22 de marzo de 2027", size=17, gap=1)
e.ex("B2", "Choix multiple", "B", "Deuxième prix : 108 000 euros après impôt",
     "El segundo premio, 125.000 euros, deja en mano... A. 125.000 euros · B. 108.000 euros · C. 85.000 euros", size=17, gap=1)
e.head("D　PALABRAS CLAVE", 24)
e.bridge("Complète avec un mot de l’encadré : constitutiva · proclamación · mayoría · retención")
e.ex("B2", "Compléter des phrases", "constitutiva", "sesión constitutiva = séance constitutive",
     "La sesión ___ es el miércoles 23.", instr="Compléter", size=17, gap=1)
e.ex("B2", "Compléter des phrases", "proclamación", "proclamación = proclamation officielle des élus",
     "La ___ de los electos aún no está completada.", instr="Compléter", size=17, gap=1)
e.ex("B2", "Compléter des phrases", "mayoría", "mayoría absoluta = majorité absolue",
     "Presidir exige la ___ absoluta: 176 votos.", instr="Compléter", size=17, gap=1)
e.ex("B2", "Compléter des phrases", "retención", "retención = impôt retenu à la source",
     "La ___ del 20 % deja 328.000 euros en mano.", instr="Compléter", size=17, gap=1)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-afondo.svg")
print("P6 saved, exercises so far:", len(REG))
