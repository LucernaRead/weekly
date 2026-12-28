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
p.band("JUVENTUD　Youth", "La Lucerna", "NIVEL B1　Regalos y series　Presents and series")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Regalos de segunda mano y series de Navidad", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B1")
f.para("Esta Navidad, regalar no siempre es comprar nuevo. Según una encuesta de Milanuncios y Appinio, el 56 % de los encuestados se plantea regalar algo de segunda mano, frente al 54 % de 2025. Y casi una cuarta parte, el 24,6 %, dice que recibir un regalo de segunda mano le hace incluso más ilusión. La ropa manda: el 70,4 % regalará ropa o complementos; después vienen la tecnología, los libros y los juguetes.")
f.para("¿Dónde nacen las ideas? Según un estudio de Shopfully y YouGov, el 42,7 % de los jóvenes de 18 a 24 años busca inspiración en las redes sociales; entre los mayores de 65, solo el 7,7 %. El presupuesto medio de los jóvenes es de 177 euros. Y la inteligencia artificial entra en la lista: OBS Business School calcula que el 31 % usa la IA en algún paso de la compra, aunque el 73 % sigue yendo a la tienda física.")
f.para("Cada encuesta pregunta a gente distinta, así que los números no se mezclan: son fotos diferentes de la misma Navidad. Lo que se repite en todas es el gesto de compartir: un libro usado con una nota dentro, un décimo entre amigos, una tarde de series en el sofá.")
f.para("Y en casa, en el sofá: el viernes 25 de diciembre llega a Netflix el volumen 2 de la temporada final de «Stranger Things»: tres episodios, «Shock Jock», «Escape from Camazotz» y «The Bridge». El volumen 1 se estrenó el 26 de noviembre y llegó a colapsar temporalmente la plataforma. El capítulo final es el jueves 31 de diciembre. La pregunta de la semana: ¿qué pasará con Once y con Vecna?")
f.box("LOS REGALOS　Presents in figures", [
    ("56 % — se plantea regalar de segunda mano (Milanuncios/Appinio; considering second-hand presents)", "serif", False, INK, 21, 1.36),
    ("42,7 % — de 18 a 24 años busca ideas en redes (Shopfully/YouGov; 18–24s look on social media)", "serif", False, INK, 21, 1.36),
    ("31 % — usa la IA en algún paso de la compra (OBS; uses AI somewhere in the buying)", "serif", False, INK, 21, 1.36),
    ("25 — de diciembre: «Stranger Things», volumen 2 (25 December: volume 2)", "serif", False, INK, 21, 1.36),
])
f.para("El año se despide también con pantallas grandes: el 25 se estrena «Jumanji: Mundo abierto» en los cines y el 31 termina «Stranger Things». Entre la serie, el cine y el décimo compartido, la semana joven tiene tres citas: el martes, los números; el viernes, la pantalla; y el domingo, la San Silvestre. Compartir, otra vez, es el verbo de la semana.")
f.box("OTRAS CIFRAS　More figures", [
    ("73 % — sigue yendo a la tienda física (OBS; still goes to a real shop)", "serif", False, INK, 21, 1.36),
    ("177 — euros, presupuesto medio joven (Shopfully/YouGov; average young budget)", "serif", False, INK, 21, 1.36),
    ("70,4 % — regalará ropa o complementos (Milanuncios/Appinio; clothes or accessories)", "serif", False, INK, 21, 1.36),
])
f.head("COMPARTIR ES REGALAR", 25)
f.para("El lema de El Gordo sirve también para los regalos: compartir nos da la vida. Un décimo entre cuatro amigos cuesta cinco euros por persona; un libro de segunda mano con una dedicatoria cuesta poco y dura años; una tarde de series compartida no cuesta nada. La encuesta de Milanuncios lo resume sin querer: lo que ilusiona no es que el regalo sea nuevo, es que alguien ha pensado en ti.")
f.gloss("de segunda mano, second-hand · la encuesta, a survey · el presupuesto, a budget · la ilusión, excitement · colapsar, to crash.")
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
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Are you giving anything second-hand this Christmas? Watching Stranger Things on the 25th, or waiting for the finale? Write two sentences.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　Over to you", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Are you giving anything second-hand this Christmas? Watching Stranger Things on the 25th, or waiting for the finale? Write two sentences.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Page 5 exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed — find your number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Read the page 5 article and choose. Mind where each number comes from.")
e.ex("B1", "Multiple choice", "B", "56% are considering giving second-hand presents (Milanuncios/Appinio)",
     "Se plantea regalar de segunda mano el... A. 24,6 % · B. 56 % · C. 70,4 %", size=20, gap=8)
e.ex("B1", "Multiple choice", "C", "42.7% of 18–24s look for ideas on social media",
     "Busca ideas en las redes el... A. 7,7 % de los jóvenes · B. 31 % · C. 42,7 % de 18 a 24 años", size=20, gap=8)
e.ex("B1", "Multiple choice", "A", "Average young present budget: 177 euros",
     "El presupuesto medio de los jóvenes es de... A. 177 euros · B. 483 euros · C. 70 euros", size=20, gap=8)
e.ex("B1", "Multiple choice", "B", "Stranger Things volume 2 lands on 25 December",
     "El volumen 2 de «Stranger Things» llega el... A. 26 de noviembre · B. 25 de diciembre · C. 31 de diciembre", size=20, gap=8)
e.ex("B1", "Multiple choice", "C", "The finale is on Thursday 31 December",
     "El capítulo final es el... A. 25 de diciembre · B. 27 de diciembre · C. 31 de diciembre", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("Fill in with a word from the box. Careful: some words change form.")
e.para("encuesta · presupuesto · ilusión · capítulo · regalo", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Sentence completion", "encuesta", "encuesta = a survey",
     "La ___ de Milanuncios pregunta por los regalos.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "presupuesto", "presupuesto = a budget",
     "Mi ___ para regalos es de 177 euros.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "ilusión", "hacer ilusión = to make someone excited",
     "Un libro usado me hace mucha ___.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "capítulo", "capítulo final = the final episode",
     "El ___ final es el 31 de diciembre.", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "regalos", "regalo = a present (plural here)",
     "Los ___ de segunda mano también ilusionan.", instr="Fill in", size=20, gap=8)
e.head("C　EL GERUNDIO", 25)
e.bridge("Complete the sentences with the gerund (-ando / -iendo).")
e.ex("B1", "Sentence completion", "buscando", "buscar → buscando",
     "Estoy ___ ideas en las redes. (buscar)", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "viendo", "ver → viendo",
     "El 25 estaremos ___ «Stranger Things». (ver)", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "comprando", "comprar → comprando",
     "Ella está ___ un libro de segunda mano. (comprar)", instr="Fill in", size=20, gap=8)
e.ex("B1", "Sentence completion", "esperando", "esperar → esperando",
     "Todos están ___ el capítulo final. (esperar)", instr="Fill in", size=20, gap=8)
e.head("D　¿VERDADERO O FALSO?", 25)
e.ex("B1", "True or false", "Verdadero", "56% are considering giving second-hand presents, up from 54% in 2025",
     "El 56 % se plantea regalar de segunda mano. ¿Verdadero o falso?", instr="True or false", size=20, gap=8)
e.ex("B1", "True or false", "Falso", "Different samples: the figures do not merge into one average",
     "Todas las encuestas preguntan a la misma gente. ¿Verdadero o falso?", instr="True or false", size=20, gap=8)
e.ex("B1", "True or false", "Verdadero", "Volume 1 premiered 26 November and briefly crashed the platform",
     "El volumen 1 se estrenó el 26 de noviembre. ¿Verdadero o falso?", instr="True or false", size=20, gap=8)
e.ex("B1", "True or false", "Falso", "73% still go to a real shop (OBS)",
     "Ya nadie va a la tienda física. ¿Verdadero o falso?", instr="True or false", size=20, gap=8)
e.end_report()
if e.ci < 3:
    sx = COLX[3]
    p.rect(sx, ey + 56, CW, 760, fill="#f0eee5")
    p.text(sx + 22, ey + 104, "PARA SEGUIR", 24, "sans", True, OLIVE)
    p.para(sx + 22, ey + 140, "Haz tu lista de Navidad en español: un regalo nuevo, uno de segunda mano y uno para compartir. Escribe el precio de cada uno y el total. Después, el viernes 25, mira un episodio en español con subtítulos en español.", 21.5, "serif", False, INK, CW - 44, 1.42)
    p.para(sx + 22, ey + 470, "Keep going: list your presents in Spanish (new, second-hand, shared), add up the price, and watch one episode with Spanish subtitles on the 25th.", 20, "sans", False, GREY, CW - 44, 1.42)
p.foot(5)
p.save(f"{OUT}/p5-juventud.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · A FONDO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("A FONDO　In depth", "La Lucerna", "NIVEL B2　Las nuevas Cortes　The new parliament")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P6-main")
f.title("El miércoles se constituyen las nuevas Cortes", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B2　La política nacional española")
f.para("El martes, España escucha los números de El Gordo. El miércoles 23, a las 10:00, escucha otra cosa: la sesión constitutiva del Congreso y del Senado, tres semanas y media después de las elecciones del 29 de noviembre. El martes 22, la Diputación Permanente de las Cortes salientes aún se reúne: el sorteo y el cambio de Parlamento van casi de la mano.")
f.para("¿Cómo empieza? Primero preside la mesa de edad: el diputado de más edad, con los dos más jóvenes como secretarios. Después se elige la Mesa del Congreso, nueve personas: presidencia, cuatro vicepresidencias y cuatro secretarías. Para presidir en la primera votación hacen falta 176 votos, la mayoría absoluta de 350. Luego, cada diputado promete o jura acatar la Constitución y se declara constituida la Cámara.")
f.para("¿Y la proclamación de los electos? Al cierre de esta edición, el 14 de diciembre, aún no estaba completada. El 12 de diciembre, la Junta Electoral Central rechazó los recursos de Vox sobre el voto exterior (CERA) y ordenó proclamar a los electos según el escrutinio general. Las juntas proclamaron después a los electos y las credenciales se presentaron en el Congreso hasta el 22 de diciembre; la publicación de los resultados generales en el BOE sigue pendiente, dentro del plazo legal de cuarenta días.")
f.para("Constituidas las Cortes, los grupos parlamentarios se forman en cinco días y el Rey abre la ronda de consultas para proponer un candidato a la investidura. Esa votación aún no tiene fecha oficial. El miércoles 23, Cayetana Álvarez de Toledo (PP) fue elegida presidenta del Congreso con 186 votos, y Pedro Rollán (PP) fue reelegido presidente del Senado con 156.")
f.para("La investidura, cuando llegue, seguirá el guion conocido: el Rey propone un candidato tras consultar a los grupos; en la primera votación necesita 176 votos y, 48 horas después, en la segunda basta la mayoría simple, más síes que noes. Si en dos meses desde la primera votación nadie es elegido, se convocan nuevas elecciones. Nada de eso ocurrió el miércoles: el miércoles solo nacieron las Cámaras.")
f.gloss("la sesión constitutiva, the constitutive sitting · la mesa de edad, the age bureau · acatar la Constitución, to abide by the Constitution · la investidura, the investiture vote.")
f.head("LA OTRA CIFRA", 25)
f.para("El martes y el miércoles se cruzan dos mayorías: los 176 votos que necesita una presidencia y los millones de décimos que se comparten. Del dinero jugado en la lotería, el 70 % vuelve en premios y el 30 % no; por eso el debate del anuncio importa. Compartir no cambia la probabilidad —sigue siendo de 1 entre 100.000 para El Gordo—, pero cambia el precio de la ilusión: entre cuatro, el décimo cuesta cinco euros por persona.")
f.box("EL MIÉRCOLES 23　Procedure", [
    ("10:00 — sesión constitutiva del Congreso y del Senado (both chambers sit at 10:00)", "serif", False, INK, 20.5, 1.35),
    ("Mesa de edad — preside el diputado de más edad (the oldest deputy chairs first)", "serif", False, INK, 20.5, 1.35),
    ("176 — votos para presidir en primera votación (176 votes to preside, first ballot)", "serif", False, INK, 20.5, 1.35),
    ("Después — juramento o promesa y Cámara constituida (oath or promise, then the chamber is constituted)", "serif", False, INK, 20.5, 1.35),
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
p.text(bx + 22, yy3 + 26, "¿Y SI TOCA?　Odds and tax", 24, "sans", True, OLIVE)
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
p.text(MX, ey + 28, "EJERCICIOS　Page 6 exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed — find your number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEER LOS GRÁFICOS", 24)
e.bridge("Look at the two charts above and choose the correct answer.")
e.ex("B2", "Multiple choice", "B", "An absolute majority is 176 votes",
     "La mayoría absoluta son... A. 350 votos · B. 176 votos · C. 174 votos", size=17, gap=1)
e.ex("B2", "Multiple choice", "A", "Congress has 350 deputies",
     "El Congreso tiene... A. 350 diputados · B. 176 diputados · C. 23 diputados", size=17, gap=1)
e.ex("B2", "Multiple choice", "C", "Without a majority, you must negotiate",
     "Sin la mayoría, hay que... A. votar el décimo · B. gobernar solo · C. pactar con otros", size=17, gap=1)
e.ex("B2", "Multiple choice", "B", "El Gordo leaves 328,000 euros after tax",
     "El Gordo deja en mano... A. 400.000 euros · B. 328.000 euros · C. 72.000 euros", size=17, gap=1)
e.ex("B2", "Multiple choice", "C", "The first 40,000 euros per ticket are tax-free",
     "Están exentos los primeros... A. 20.000 euros · B. 72.000 euros · C. 40.000 euros", size=17, gap=1)
e.ex("B2", "Multiple choice", "B", "Withholding is 72,000 euros (20% of 360,000)",
     "La retención es de... A. 40.000 euros · B. 72.000 euros · C. 328.000 euros", size=17, gap=1)
e.head("B　COMPRENSIÓN", 24)
e.ex("B2", "Multiple choice", "B", "Constitutive sitting: Wednesday 23 at 10:00",
     "La sesión constitutiva es el miércoles a las... A. 9:00 · B. 10:00 · C. 21:00", size=17, gap=1)
e.ex("B2", "Multiple choice", "A", "The oldest deputy chairs the age bureau",
     "La mesa de edad la preside... A. el diputado de más edad · B. el Rey · C. el más joven", size=17, gap=1)
e.ex("B2", "Multiple choice", "C", "At press time, 14 December, proclamation was not complete",
     "Al cierre, el 14 de diciembre, la proclamación... A. ya es oficial · B. no existe · C. aún no está completada", size=17, gap=1)
e.ex("B2", "Multiple choice", "B", "Parliamentary groups form within five days",
     "Los grupos parlamentarios se forman en... A. dos meses · B. cinco días · C. 48 horas", size=17, gap=1)
e.head("C　LA LOTERÍA EN CIFRAS", 24)
e.ex("B2", "Multiple choice", "B", "Odds of El Gordo: 1 in 100,000",
     "La probabilidad de El Gordo es de 1 entre... A. 1.807 · B. 100.000 · C. 205", size=17, gap=1)
e.ex("B2", "Multiple choice", "A", "15,304 prizes per series",
     "Por serie hay... A. 15.304 premios · B. 100.000 premios · C. 205 premios", size=17, gap=1)
e.ex("B2", "Multiple choice", "C", "Prizes can be claimed until 22 March 2027",
     "El plazo para cobrar termina el... A. 22 de diciembre · B. 6 de enero · C. 22 de marzo de 2027", size=17, gap=1)
e.ex("B2", "Multiple choice", "B", "Second prize leaves 108,000 after tax (125,000 − 17,000)",
     "El segundo premio, 125.000 euros, deja en mano... A. 125.000 euros · B. 108.000 euros · C. 85.000 euros", size=17, gap=1)
e.head("D　PALABRAS CLAVE", 24)
e.bridge("Fill in with a word from the box: constitutiva · proclamación · mayoría · retención")
e.ex("B2", "Sentence completion", "constitutiva", "sesión constitutiva = constitutive sitting",
     "La sesión ___ es el miércoles 23.", instr="Fill in", size=17, gap=1)
e.ex("B2", "Sentence completion", "proclamación", "proclamación = official proclamation of the elected",
     "La ___ de los electos aún no está completada.", instr="Fill in", size=17, gap=1)
e.ex("B2", "Sentence completion", "mayoría", "mayoría absoluta = absolute majority",
     "Presidir exige la ___ absoluta: 176 votos.", instr="Fill in", size=17, gap=1)
e.ex("B2", "Sentence completion", "retención", "retención = tax withheld",
     "La ___ del 20 % deja 328.000 euros en mano.", instr="Fill in", size=17, gap=1)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-afondo.svg")
print("P6 saved, exercises so far:", len(REG))
