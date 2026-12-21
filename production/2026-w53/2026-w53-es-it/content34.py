# -*- coding: utf-8 -*-
# W53 ES core (VOL.10) — P3 Puerta Santa/TV/cine + P4 San Silvestre/Liga.
# TO-FILL: Puerta Santa ceremony (31 Dec 11:30); San Silvestre results (31 Dec);
# LaLiga J18 scores 2-3 Jan.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　Cultura", "La Lucerna", "A2 → B1　Una puerta que se abre　La Porta Santa")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Una puerta que se abre solo en Año Santo", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: A2 → B1")
f.para("El jueves 31 de diciembre, a las 11:30, Santiago de Compostela abre la Puerta Santa de su catedral. La puerta, en la Praza da Quintana, solo se abre en Año Santo, y 2027 lo es porque el 25 de julio, día del apóstol Santiago, cae en domingo. El resto de los años, la puerta está cerrada y tapiada. Este jueves se abre, queda abierta todo 2027 y se cierra el 31 de diciembre de 2027.")
f.para("La ceremonia es a mediodía, no por la tarde como otras veces. Antes sonará el jobel, un cuerno de carnero que anuncia el año de gracia, tocado por el músico gallego Abraham Cupeiro. Después, el arzobispo Francisco Prieto preside la misa. El miércoles 30, a las 11:40, hay otro acto: la Traslación del Apóstol y la Ofrenda Nacional. El botafumeiro, el gran incensario, sigue en reparación y no se usa estos días.")
f.para("Para el peregrino hay palabras nuevas: la credencial es el pasaporte del Camino, donde se ponen los sellos; la Compostela es el diploma final. La oficina del peregrino ya tiene credencial especial para 2027, pero cierra el 1 de enero: quien llegue ese día recoge su Compostela el sábado 2. El ambiente de la apertura se rellena tras la ceremonia: [TO-FILL — PUERTA SANTA, jueves 31, 11:30, fuente de la catedral].")
f.para("Y por la noche, la tele. Este año las campanadas tienen dos plazas: la Puerta del Sol de Madrid y la Praza do Obradoiro de Santiago. En La 1 presentan Jesús Vázquez, Silvia Abril y Manuel Carrasco, con campanadas también desde Las Palmas de Gran Canaria, una hora después. En Antena 3 repiten Cristina Pedroche y Alberto Chicote, por undécimo año juntos. Telecinco y Cuatro se van a Santiago, al balcón del Pazo de Raxoi. La audiencia se sabrá el 1 y el 2 de enero; hasta entonces, nadie ha ganado nada.")
f.gloss("el Año Santo, Anno Santo · la Puerta Santa, Porta Santa · el peregrino, pellegrino · la credencial, passaporto del pellegrino · el sello, timbro.")
f.head("EN EL CINE, AÑO NUEVO", 24)
f.para("El viernes 1 de enero, fiesta, se estrena en cines «Perfectos conocidos», de Javier Fesser, y en Movistar Plus llega «La bola negra», de Javier Calvo y Javier Ambrossi, a partir de una obra inacabada de Lorca. También hay cine familiar para la tarde del 1. La taquilla del primer fin de semana se rellena con datos de la distribuidora: [TO-FILL — TAQUILLA, 1-3 de enero].")
f.para("Tres planes y un solo jueves: a las 11:30 se abre una puerta en Santiago, por la tarde se corre en Madrid y a medianoche se comen las uvas. España despide el año abriendo, corriendo y contando hasta doce.")
f.para("La credencial nueva del Año Santo se presentó el 20 de noviembre. El Camino, además, mueve a los pueblos: albergues, bares y tiendas de Galicia esperan un 2027 de muchos peregrinos, y la Xunta ha anunciado una inversión de más de 125 millones de euros para el Xacobeo y el turismo, según la prensa gallega. La cifra es de la administración; el resultado, en personas y en euros, se contará a final de 2027.")
f.para("La cultura de esta semana no es un museo: es una puerta que se abre, una plaza que escucha y un camino que empieza otra vez.")
f.box("EL JUEVES 31　Il giovedì", [
    ("11:30 — Puerta Santa, Santiago (si apre la Porta Santa)", "serif", False, INK, 21, 1.36),
    ("16:50 — primera oleada de la San Silvestre (prima partenza)", "serif", False, INK, 21, 1.36),
    ("24:00 — campanadas y doce uvas (rintocchi e uva)", "serif", False, INK, 21, 1.36),
])
f.end_report()

ix = COLX[3]
image(p, "santiago_quintana.jpg", ix, 200, CW, 300)
cy3 = caption(p, ix, 500, CW - 8, "La Puerta Santa, cerrada: el jueves 31 a las 11:30 se abre para todo 2027.",
              "August Dominus, CC0 (Wikimedia Commons)")
shb = ["En TV3, Laura Escanes y Miki Núñez presentan las campanadas por cuarto año.",
       "Telemadrid empieza su especial a las 23:30: «Ding Dong, Feliz 2027».",
       "El año pasado, La 1 reunió a unos 5,97 millones de espectadores: es la cifra a batir, no un resultado de este año."]
sy3 = cy3 + 24
sh = 48 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.53 + 33 for t in shb)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LAS CADENAS", 24, "sans", True, OLIVE)
yy3 += 52
for t in shb:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Verás las campanadas en la tele o estarás en una plaza? ¿Con quién comes las uvas? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Capodanno in TV o in piazza? Con chi mangi l'uva? Scrivi due frasi.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Capodanno in TV o in piazza? Con chi mangi l'uva? Scrivi due frasi.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Esercizi p. 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　Livelli misti: cerca il numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Leggi i testi di pagina 3 e scegli la risposta giusta.")
e.ex("A2", "Scelta multipla", "B", "Porta Santa: giovedì 31, 11:30",
     "La Puerta Santa se abre el jueves a las... A. 9:00 · B. 11:30 · C. 24:00", size=20, gap=8)
e.ex("A2", "Scelta multipla", "C", "25 luglio 2027 di domenica: Anno Santo",
     "2027 es Año Santo porque el 25 de julio cae en... A. lunes · B. jueves · C. domingo", size=20, gap=8)
e.ex("B1", "Scelta multipla", "A", "credencial = passaporto del pellegrino",
     "La credencial es... A. el pasaporte del peregrino · B. un diploma · C. una puerta", size=20, gap=8)
e.ex("B1", "Scelta multipla", "B", "Pedroche e Chicote insieme per l'undicesimo anno",
     "Pedroche y Chicote presentan juntos por... A. primer año · B. undécimo año · C. cuarto año", size=20, gap=8)
e.ex("B1", "Scelta multipla", "C", "botafumeiro in riparazione, non si usa",
     "El botafumeiro estos días... A. suena a las 11:30 · B. abre la puerta · C. está en reparación", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("Completa con le parole del riquadro.")
e.para("puerta · peregrino · credencial · campanadas · plaza", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Completare frasi", "puerta", "Puerta Santa = Porta Santa",
     "La ___ Santa se abre el jueves 31.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completare frasi", "peregrino", "peregrino = pellegrino",
     "El ___ llega a Santiago con su credencial.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "credencial", "Sulla credencial vanno i timbri",
     "En la ___ se ponen los sellos del Camino.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "campanadas", "campanadas = rintocchi",
     "A medianoche suenan las doce ___.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "plaza", "La piazza do Obradoiro",
     "Telecinco presenta desde la ___ do Obradoiro.", instr="Completa", size=20, gap=8)
e.head("C　EL FUTURO", 25)
e.bridge("Completa con il futuro.")
e.ex("B1", "Completare frasi", "abrirá", "abrir → abrirá (si aprirà)",
     "Santiago ___ la Puerta Santa el jueves. (abrir)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "veremos", "ver → veremos (vedremo)",
     "Nosotros ___ las campanadas en la tele. (ver)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "llegará", "llegar → llegará (arriverà)",
     "El peregrino ___ el sábado 2. (llegar)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "habrá", "haber → habrá (ci sarà)",
     "___ dos plazas a medianoche. (haber)", instr="Completa", size=20, gap=8)
e.head("D　REESCRIBE", 25)
e.bridge("Riscrivi come richiesto.")
e.ex("B1", "Trasformare frasi", "La Puerta Santa se abre el jueves.", "Soggetto prima, tempo alla fine",
     "Se abre la Puerta Santa el jueves. → ___ (empieza por «La Puerta Santa»)", instr="Riscrivi", size=20, gap=8)
e.ex("B1", "Trasformare frasi", "¿A qué hora se abre la Puerta Santa?", "Parola interrogativa all'inizio",
     "Se abre a las 11:30. Pregunta la hora → ___", instr="Riscrivi", size=20, gap=8)
e.ex("B1", "Trasformare frasi", "Las campanadas son a medianoche.", "ser per l'ora",
     "Las campanadas / son / a medianoche → ___", instr="Riscrivi", size=20, gap=8)
e.ex("B1", "Trasformare frasi", "El jueves hay dos plazas a medianoche.", "hay = c'è / ci sono",
     "El jueves / hay / dos plazas / a medianoche → ___", instr="Riscrivi", size=20, gap=8)
e.end_report()
if e.ci < 3:
    sx = COLX[3]
    p.rect(sx, ey + 56, CW, 760, fill="#f0eee5")
    p.text(sx + 22, ey + 104, "PARA SEGUIR", 24, "sans", True, OLIVE)
    p.para(sx + 22, ey + 140, "Tres planes para esta semana: aprende tres palabras del Camino (credencial, sello, peregrino); el jueves, sigue la apertura de la Puerta Santa; y el viernes 1, elige una película española. Escribe tus tres palabras y envíalas a la redacción.", 21.5, "serif", False, INK, CW - 44, 1.42)
    p.para(sx + 22, ey + 470, "Continua: impara tre parole del Cammino, giovedì guarda l'apertura della Porta Santa, venerdì scegli un film spagnolo.", 20, "sans", False, GREY, CW - 44, 1.42)
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · DEPORTE (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("DEPORTE　Sport", "La Lucerna", "NIVEL B1　Correr y derbis　Corsa e derby")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Hasta 42.000 personas corren hacia 2027", 32)
f.byline("De la redacción deportiva de La Lucerna　Nivel de lectura: B1")
f.para("El jueves 31 de diciembre, Madrid corre. La San Silvestre Vallecana popular, en su 49.ª edición, sale de Concha Espina y termina en Vallecas: 10 kilómetros y 40.000 plazas; con la internacional, hasta 42.000 corredores en total. El 18 de diciembre la inscripción ya iba por el 99,55 %, en el último precio, 31 euros; cerró el miércoles 23 a las 23:00. La camiseta oficial es también el dorsal, y el chip va en la zapatilla.")
f.para("No sale todo el mundo a la vez: hay oleadas. A las 16:50, sillas de ruedas y handbikes; a las 17:00, quien acredita menos de 50 minutos; después, oleadas a las 17:15, 17:35, 17:55 y 18:20, de 8.000 personas como máximo. La carrera internacional, la 62.ª edición, tiene 2.000 plazas: la élite femenina sale a las 19:55 y el resto, a las 19:56. Marcas exigentes: menos de 39 minutos los hombres y de 45 las mujeres. Termina en el estadio de Vallecas hacia las 20:40, a tiempo de cenar y comer las uvas. Los resultados se rellenan tras la carrera: [TO-FILL — SAN SILVESTRE, ganadores y tiempos, jueves 31].")
f.para("Y el fin de semana vuelve la Liga. La jornada 18, la primera tras el parón, se juega del sábado 2 al lunes 4 de enero. El sábado, Rayo–Atlético a las 14:00 y, a las 21:00, el derbi de Barcelona: Espanyol–Barcelona en el RCDE Stadium. El domingo, Real Madrid–Getafe a las 16:15 y, a las 21:00, el derbi gallego: Celta–Deportivo en Balaídos. Galicia, que el jueves abre la Puerta Santa, cierra la semana con su derbi. Los resultados del 2 y el 3 se rellenan tras cada partido: [TO-FILL — JORNADA 18, resultados del 2-3 de enero].")
f.para("Correr disfrazado también es tradición: gorros, luces y equipos enteros de amigos. Para muchos, la Vallecana no es una marca, es la foto del año que termina.")
f.box("LA CARRERA　La corsa", [
    ("31 dic — San Silvestre Vallecana, 10 km (31 dicembre, 10 km)", "serif", False, INK, 21, 1.36),
    ("40.000 — plazas en la popular (40.000 posti nella popolare)", "serif", False, INK, 21, 1.36),
    ("19:55/19:56 — salida internacional, 2.000 plazas (partenze élite)", "serif", False, INK, 21, 1.36),
])
f.gloss("la oleada, ondata di partenza · el dorsal, pettorale · acreditar, certificare il tempo · el derbi, derby · la jornada, giornata.")
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 290, fill=BOX)
p.text(bx + 22, 240, "RESULTADOS: JUEVES 31", 23, "sans", True, OLIVE)
p.para(bx + 22, 282, "Ganadores y tiempos de la San Silvestre Vallecana internacional: [TO-FILL — tras la carrera del jueves 31, fuente de la organización].", 21.5, "serif", False, INK, CW - 44, 1.42)
p.rect(bx, 516, CW, 260, fill=BOX)
p.text(bx + 22, 556, "VUELVE LA LIGA", 23, "sans", True, OLIVE)
p.para(bx + 22, 598, "Jornada 18, del 2 al 4 de enero. Sábado 21:00, Espanyol–Barcelona. Domingo 21:00, Celta–Deportivo. Resultados: [TO-FILL].", 21.5, "serif", False, INK, CW - 44, 1.42)
ey3 = 802
etvous = "¿Y tú? ¿Corres una San Silvestre o la ves desde la acera? ¿Qué derbi te interesa más? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Corri la San Silvestre o la guardi dal marciapiede? Quale derby preferisci? Scrivi due frasi.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "¿Y TÚ?　E tu?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Corri la San Silvestre o la guardi dal marciapiede? Quale derby preferisci? Scrivi due frasi.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

ty = 1140
p.text(MX, ty, "LA SEMANA DEL DEPORTE　La settimana sportiva", 26, "sans", True, OLIVE)
rows = [
    ("JUE 31 · 16:50", "San Silvestre Vallecana: primera oleada"),
    ("JUE 31 · 19:55", "Carrera internacional: élite femenina 19:55, resto 19:56"),
    ("SÁB 2 · 14:00", "Rayo – Atlético (jornada 18)"),
    ("SÁB 2 · 21:00", "Espanyol – Barcelona, derbi en el RCDE Stadium"),
    ("DOM 3 · 16:15", "Real Madrid – Getafe"),
    ("DOM 3 · 21:00", "Celta – Deportivo, derbi gallego en Balaídos"),
    ("LUN 4 · 21:00", "Betis – Alavés (cierre de la jornada)"),
    ("RESULTADOS", "[TO-FILL — San Silvestre y jornada 18, fuente oficial]"),
]
yy = ty + 16
for i, (d, m) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 44, fill="#f4efe0" if i % 2 == 0 else "#efe8d2")
    p.text(MX + 18, yy + 29, d, 20.5, "sans", True, OLIVE)
    p.text(MX + 430, yy + 29, m, 21, "serif", False, INK)
    yy += 44
tnote = "Horarios en hora peninsular. La inscripción de la Vallecana cerró el 23 de diciembre a las 23:00; el dorsal se recoge del 26 al 30. Resultados: [TO-FILL]."
p.para(MX, yy + 26, tnote, 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1720
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Esercizi p. 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　Livelli misti: cerca il numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Leggi i testi di pagina 4 e scegli la risposta giusta.")
e.ex("B1", "Scelta multipla", "B", "Vallecana: giovedì 31, 10 km",
     "La San Silvestre Vallecana es el... A. domingo 27 · B. jueves 31 · C. sábado 2", size=20, gap=8)
e.ex("B1", "Scelta multipla", "A", "Popolare: massimo 40.000 corridori",
     "El máximo de corredores de la popular es de... A. 40.000 · B. 2.000 · C. 8.000", size=20, gap=8)
e.ex("B1", "Scelta multipla", "C", "Élite femminile 19:55, resto 19:56",
     "La élite femenina de la carrera internacional sale a las... A. 16:50 · B. 17:00 · C. 19:55", size=20, gap=8)
e.ex("B1", "Scelta multipla", "B", "Derby di Barcellona: sabato 21:00",
     "El Espanyol–Barcelona es el sábado a las... A. 14:00 · B. 21:00 · C. 16:15", size=20, gap=8)
e.ex("B1", "Scelta multipla", "A", "Derby galiziano: Celta–Deportivo",
     "El derbi gallego es... A. Celta–Deportivo · B. Rayo–Atlético · C. Betis–Alavés", size=20, gap=8)
e.head("B　LAS PALABRAS", 25)
e.match_set("B1", "Abbinare parole",
            ["la oleada", "el dorsal", "el derbi", "la jornada"],
            ["una fecha del campeonato, con sus partidos",
             "el partido entre dos equipos de la misma zona",
             "el número que llevas en la camiseta",
             "cada grupo que sale a la vez en la carrera"],
            ["d", "c", "b", "a"],
            ["oleada=ondata di partenza d", "dorsal=pettorale c", "derbi=derby b", "jornada=giornata a"],
            instr="Abbina le parole")
e.head("C　COMPARATIVOS", 25)
e.bridge("Completa con il comparativo o la forma in -ísimo.")
e.ex("B1", "Completare frasi", "más famosa", "más + famosa (la più famosa)",
     "La Vallecana es la San Silvestre ___ de Madrid. (famosa)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "muchísimos", "muchísimos corredores = moltissimi corridori",
     "Madrid espera a ___ corredores el 31. (muchos)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "peor", "Comparativo di malo: peor",
     "Llegar tarde sería la ___ (malo) foto del año.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "mejor", "Comparativo di bueno: mejor",
     "Terminar en Vallecas sería la ___ (bueno) despedida.", instr="Completa", size=20, gap=8)
e.head("D　EL PRETÉRITO PERFECTO", 25)
e.bridge("Riscrivi al pretérito perfecto (passato prossimo).")
e.ex("B1", "Trasformare frasi", "La inscripción se ha cerrado el 23.", "cerrarse → se ha cerrado",
     "La inscripción se cierra el 23. → ___", instr="Riscrivi", size=20, gap=8)
e.ex("B1", "Trasformare frasi", "Muchas familias han vuelto a casa por Navidad.", "volver → han vuelto",
     "Muchas familias vuelven a casa por Navidad. → ___", instr="Riscrivi", size=20, gap=8)
e.ex("B1", "Trasformare frasi", "Madrid ha preparado los dorsales.", "preparar → ha preparado",
     "Madrid prepara los dorsales. → ___", instr="Riscrivi", size=20, gap=8)
e.ex("B1", "Trasformare frasi", "TVE ha elegido a tres presentadores.", "elegir → ha elegido",
     "TVE elige a tres presentadores. → ___", instr="Riscrivi", size=20, gap=8)
e.ex("B1", "Trasformare frasi", "La oficina ha presentado la credencial de 2027.", "presentar → ha presentado",
     "La oficina presenta la credencial de 2027. → ___", instr="Riscrivi", size=20, gap=8)
e.end_report()
p.rect(COLX[3], e.y + 24, CW, 430, fill="#f0eee5")
p.text(COLX[3] + 22, e.y + 72, "PARA SEGUIR", 24, "sans", True, OLIVE)
p.para(COLX[3] + 22, e.y + 108, "El jueves 31, sigue la Vallecana y escribe el tiempo del ganador. El fin de semana, dos derbis: anota los resultados y compáralos con la tabla de esta página.", 21.5, "serif", False, INK, CW - 44, 1.42)
p.foot(4)
p.save(f"{OUT}/p4-deporte.svg")
print("P4 saved, exercises so far:", len(REG))
