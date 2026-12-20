# -*- coding: utf-8 -*-
# W51 ES core (VOL.8) — P5 Benidorm Fest / Stranger Things + P6 la investidura.
# TO-FILL: P6 result box (official 29-N results). Pensions filled 2026-12-15.
# W50 §6 consistency: winner is PP / Feijóo (Sánchez called to congratulate).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JUVENTUD (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JUVENTUD　Giovani", "La Lucerna", "NIVEL B1　Benidorm Fest y las series　Benidorm Fest e le serie")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Benidorm Fest: el jueves 17 suenan las canciones", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B1")
f.para("El jueves 17 de diciembre se dan a conocer las 18 canciones candidatas del Benidorm Fest 2027. Es el momento en que el festival pasa de nombres a música: empiezan las escuchas, los favoritos y la conversación en las redes.")
f.para("Los artistas se presentaron el 14 de octubre, elegidos entre 896 canciones recibidas: Vicco, Merche, Isabel Aaiún, Bombai, Ladilla Rusa, Andrés Koi —ex-Dvicio— y Pipiolas, entre otros. Las galas serán en el Palau d'Esports L'Illa de Benidorm: semifinales el martes 26 y el jueves 28 de enero de 2027, y la final el sábado 30 de enero.")
f.para("Sigue en el aire si el ganador representará a España en Eurovisión: el presidente de RTVE ha propuesto mantener la retirada y decide el Consejo de Administración. De momento, la música manda: el jueves 17, a escuchar.")
f.para("Y en casa, en el sofá: hace un año, el jueves 25 de diciembre de 2025, llegó a Netflix el volumen 2 de la temporada final de «Stranger Things»: tres episodios —«Shock Jock», «Escape from Camazotz» y «The Bridge»—. El volumen 1 se había estrenado el 26 de noviembre, con cuatro episodios, y llegó a colapsar temporalmente la plataforma. El capítulo final, el miércoles 31 de diciembre, también en cines en Estados Unidos. La pregunta de la semana: ¿qué pasó con Once y con Vecna?")
f.box("BENIDORM FEST, EN CIFRAS　In cifre", [
    ("18 — canciones candidatas, se conocen el jueves 17 (18 canzoni in gara, annunciate giovedì 17 dicembre)", "serif", False, INK, 21, 1.36),
    ("896 — canciones recibidas por RTVE (RTVE ha ricevuto 896 canzoni)", "serif", False, INK, 21, 1.36),
    ("30 — de enero, sábado: la final, en Benidorm (sabato 30 gennaio: la finale)", "serif", False, INK, 21, 1.36),
    ("25 — de diciembre, jueves: «Stranger Things», volumen 2, hace un año (giovedì 25 dicembre: «Stranger Things», volume 2, un anno fa)", "serif", False, INK, 21, 1.36),
])
f.gloss("la escucha, un ascolto · el favorito, il favorito per la vittoria · la semifinal, una semifinale · colapsar, andare in crash · el capítulo final, l'ultimo episodio.")
f.end_report()

# col 3: microphone illustration + box + ¿Y tú?
ix = COLX[3]
illus_micro(p, ix + 65, 210, s=1.7)
cy3 = caption(p, ix, 500, CW - 8, "El micrófono: el jueves 17 suenan las 18 canciones del Benidorm Fest.",
              "Ilustración de la redacción, no una fotografía")
shb = ["Festival para unos, series para otros: el jueves suenan las canciones y el viernes 25 vuelve «Stranger Things», un año después.",
       "Diciembre es mes de estrenos en la tele y en el cine: dos películas grandes esta semana y una serie para Navidad.",
       "Consejo de la redacción: escucha las 18 canciones el jueves y elige tu favorita antes de que lo hagan las redes."]
sy3 = cy3 + 24
sh = 48 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.53 + 33 for t in shb)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "BENIDORM O SERIES", 24, "sans", True, OLIVE)
yy3 += 52
for t in shb:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Qué canción te gusta más del Benidorm Fest? ¿Vuelves a ver «Stranger Things» el 25 o esperas al final? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Qual è la tua canzone preferita del Benidorm Fest? «Stranger Things» la riguardi il 25 o aspetti il finale? Scrivi due frasi e mandale.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　TOCCA A TE", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Qual è la tua canzone preferita del Benidorm Fest? «Stranger Things» la riguardi il 25 o aspetti il finale? Scrivi due frasi e mandale.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　ESERCIZI　PAGINA 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　livelli misti: cerca per numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Leggi l'articolo di pagina 5 e scegli la risposta giusta.")
e.ex("B1", "Scelta multipla", "B", "Le 18 canzoni in gara si conoscono il 17 dicembre",
     "Las canciones se conocen el... A. martes 15 · B. jueves 17 · C. sábado 19", size=20, gap=8)
e.ex("B1", "Scelta multipla", "C", "RTVE ha ricevuto 896 canzoni",
     "RTVE recibió... A. 18 canciones · B. 232 canciones · C. 896 canciones", size=20, gap=8)
e.ex("B1", "Scelta multipla", "A", "La finale è sabato 30 gennaio 2027",
     "La final del Benidorm Fest es el... A. 30 de enero · B. 28 de enero · C. 26 de enero", size=20, gap=8)
e.ex("B1", "Scelta multipla", "B", "Il volume 2 di «Stranger Things» è uscito il 25 dicembre",
     "El volumen 2 de «Stranger Things» se estrenó el... A. 26 de noviembre · B. 25 de diciembre · C. 31 de diciembre", size=20, gap=8)
e.ex("B1", "Scelta multipla", "C", "L'ultimo episodio è mercoledì 31 dicembre, anche nei cinema americani",
     "El capítulo final es el... A. 25 de diciembre · B. 30 de enero · C. 31 de diciembre", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("Completa con le parole del riquadro. Attenzione: alcune parole vanno coniugate.")
e.para("canción · escucha · semifinal · favorito · capítulo", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Completare frasi", "canción", "canción = canzone",
     "Vicco presenta una ___ en el Benidorm Fest.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "escuchas", "escucha = ascolto (plurale)",
     "El jueves empiezan las ___ de las 18 canciones.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "semifinales", "semifinal = semifinale (plurale)",
     "Las ___ son el 26 y el 28 de enero.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "favorito", "favorito = favorito per la vittoria",
     "Cada uno tiene su ___ para ganar el festival.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "capítulo", "capítulo final = ultimo episodio",
     "El ___ final es el 31 de diciembre.", instr="Completa", size=20, gap=8)
e.head("C　EL GERUNDIO", 25)
e.bridge("Completa le frasi con il gerundio (-ando / -iendo).")
e.ex("B1", "Completare frasi", "escuchando", "escuchar → escuchando",
     "El jueves estaremos ___ las canciones. (escuchar)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "viendo", "ver → viendo",
     "El 25 estaremos ___ «Stranger Things». (ver)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "cantando", "cantar → cantando",
     "Vicco está ___ su canción en Benidorm. (cantar)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "esperando", "esperar → esperando",
     "Todos estaban ___ el capítulo final. (esperar)", instr="Completa", size=20, gap=8)
e.head("D　¿VERDADERO O FALSO?", 25)
e.ex("B1", "Vero o falso", "Verdadero", "Le 18 canzoni si conoscono giovedì 17",
     "Se conocen 18 canciones el jueves 17. ¿Verdadero o falso?", instr="Vero o falso", size=20, gap=8)
e.ex("B1", "Vero o falso", "Falso", "La finale è il 30 gennaio, non il 19 dicembre",
     "La final del Benidorm Fest es el 19 de diciembre. ¿Verdadero o falso?", instr="Vero o falso", size=20, gap=8)
e.ex("B1", "Vero o falso", "Verdadero", "Il volume 1 è uscito il 26 novembre e ha mandato in crash la piattaforma",
     "El volumen 1 se estrenó el 26 de noviembre. ¿Verdadero o falso?", instr="Vero o falso", size=20, gap=8)
e.ex("B1", "Vero o falso", "Falso", "Non si sa ancora se il vincitore andrà all'Eurovision",
     "Ya se sabe que el ganador irá a Eurovisión. ¿Verdadero o falso?", instr="Vero o falso", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-juventud.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · A FONDO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("A FONDO　APPROFONDIMENTO", "La Lucerna", "NIVEL B2　Cómo se elige un presidente　Come si elegge un presidente")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P6-main")
f.title("Cómo se elige un presidente: la investidura", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B2　La política nacional española")
f.para("Feijóo ganó las elecciones del 29 de noviembre. Ganar no basta: para ser presidente hay que ganar también la investidura, la votación del Congreso. Y eso se negocia: Alberto Núñez Feijóo (PP) y Santiago Abascal (Vox) negocian a puerta cerrada la investidura y un acuerdo de legislatura; quieren pactar en diciembre.")
f.para("El calendario ya está marcado: las nuevas Cortes se constituyen el miércoles 23 de diciembre y el presidente del Senado prevé la investidura entre el 15 y el 20 de enero. En paralelo, el PSOE ha puesto en marcha una gestora de 22 integrantes presidida por Francina Armengol.")
f.para("¿Cómo funciona la investidura? El Rey abre una ronda de consultas y propone un candidato. En la primera votación, el candidato necesita la mayoría absoluta: 176 escaños de 350. Si no la consigue, 48 horas después hay una segunda votación, donde basta la mayoría simple: más síes que noes. Si en dos meses ningún candidato es elegido, se convocan nuevas elecciones.")
f.para("Los números oficiales del 29-N aún no están cerrados: el escrutinio general es del 4 al 7 de diciembre y el resultado oficial, con el voto exterior, se publica después (véase el cuadro). Lo que no cambia: la mayoría absoluta son 176 escaños.")
f.box("EL RESULTADO — PP, 132 escaños", [
    ("Resultado oficial del 29-N: escrutinio general, del 4 al 7 de diciembre, con el voto exterior, y proclamación de electos; fuente: Junta Electoral Central / Ministerio del Interior.", "serif", False, INK, 20.5, 1.35),
    ("Participación: 79,52 % · PP: 9.203.551 votos / 132 escaños · PSOE: 8.168.941 / 117", "serif", False, INK, 20.5, 1.35),
    ("Vox: 4.555.225 / 52 · ¿Mayoría absoluta (176)? No: PP + Vox + UPN-PP = 186", "serif", False, INK, 20.5, 1.35),
])
f.end_report()

# col 3: timeline + cesta box (sequential, measured)
bx = COLX[3]
steps = [
    "29 NOV. — España vota, de 9:00 a 20:00; en Canarias, hasta las 19:00.",
    "4–7 DIC. — Escrutinio general: el resultado oficial, con el voto exterior.",
    "8–16 DIC. — Proclamación de electos.",
    "23 DIC. — Se constituyen las nuevas Cortes, a las 10:00.",
    "15–20 ENE. — La investidura, según el presidente del Senado.",
    "ENERO — El Rey abre la ronda de consultas y propone candidato.",
    "2 MESES — Si nadie es elegido, nuevas elecciones.",
]
tl_h = 68 + sum(len(wrap(t, "serif", False, 19, CW - 44)) * 19 * 1.35 + 29 for t in steps) + 20
p.rect(bx, 200, CW, tl_h, fill=BOX)
yy3 = 200 + 16
p.text(bx + 22, yy3 + 26, "DEL 29N A LA INVESTIDURA", 24, "sans", True, OLIVE)
yy3 += 52
for t in steps:
    yy3 = p.para(bx + 22, yy3 + 19, t, 19, "serif", False, INK, CW - 44, 1.35) + 10
tl_end = 200 + tl_h
by3 = tl_end + 26
bb = ("La cesta de Navidad sube un 8,6 %: la OCU cifra así la subida media de 17 alimentos frescos desde diciembre de 2025, más del doble que la inflación de noviembre (4,0 %) y el máximo desde 2018. Las pensiones contributivas suben un 3,5 % desde enero de 2027: el INE confirmó el martes 15 el IPC de noviembre, un 4,0 % definitivo, y la media de doce meses queda en el 3,5 %. Las mínimas y no contributivas suben entre un 8,8 % y un 14,2 %. Y el 1 de enero de 2027 la edad de jubilación sube a los 67 años. La campaña de Navidad generará 588.365 contratos, un 9,1 % más que en 2025 (Randstad); el paro bajó en 4.234 personas en noviembre, hasta 2,4 millones.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill="#f0eee5")
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "LA CESTA SUBE UN 8,6 %", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh, "timeline box height", tl_h)

# ---- bar charts (Congress seats + calendar) ----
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
# right column: the calendar to the investiture
rx = COLX[2]
p.rect(rx, gy + 28, 2 * CW + GUT, bhh, fill="#f0eee5")
p.text(rx + 22, gy + 68, "¿CUÁNDO SE SABE EL GOBIERNO?", 21, "sans", True, INK)
yy = gy + 96
for lab, v, unit in [("La votación", 1, "día"), ("Escrutinio general", 4, "días"), ("Hasta las nuevas Cortes", 24, "días"), ("Hasta la investidura", 47, "–52 días")]:
    p.text(rx + 22, yy + 24, lab, 21, "serif", True, INK)
    p.rect(rx + 430, yy + 6, v * 6.4, 22, fill=OLIVE)
    p.text(rx + 448 + v * 6.4, yy + 24, f"{v} {unit}", 20.5, "serif", False, INK)
    yy += 31
p.para(rx + 22, gy + bhh - 30, "Del 29 de noviembre al 23 de diciembre hay 24 días. Del 29 de noviembre a la investidura, del 15 al 20 de enero, hay entre 47 y 52 días. El resultado oficial del 29-N aún no está cerrado.", 17.5, "sans", False, GREY, 2 * CW + GUT - 44, 1.3)

# ---- P6 exercises ----
ey = 1940
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　ESERCIZI　PAGINA 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　livelli misti: cerca per numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEER LOS GRÁFICOS", 24)
e.bridge("Guarda i due grafici qui sopra e scegli la risposta giusta.")
e.ex("B2", "Scelta multipla", "B", "La maggioranza assoluta è di 176 seggi",
     "La mayoría absoluta son... A. 350 escaños · B. 176 escaños · C. 174 escaños", size=17, gap=1)
e.ex("B2", "Scelta multipla", "A", "Il Congresso ha 350 deputati",
     "El Congreso tiene... A. 350 diputados · B. 176 diputados · C. 24 diputados", size=17, gap=1)
e.ex("B2", "Scelta multipla", "C", "Senza la maggioranza assoluta bisogna negoziare con altri",
     "Sin la mayoría, un partido tiene que... A. votar otra vez · B. gobernar solo · C. pactar con otros", size=17, gap=1)
e.ex("B2", "Scelta multipla", "B", "Lo scrutinio generale dura 4 giorni (4–7 dicembre)",
     "El escrutinio general dura... A. 1 día · B. 4 días · C. 24 días", size=17, gap=1)
e.ex("B2", "Scelta multipla", "C", "Dal 29 novembre al 23 dicembre sono 24 giorni",
     "Del 29 de noviembre al 23 de diciembre hay... A. 4 días · B. 16 días · C. 24 días", size=17, gap=1)
e.ex("B2", "Scelta multipla", "B", "Fino all'investidura passano 47–52 giorni dal 29 novembre",
     "Hasta la investidura hay... A. 24 días · B. entre 47 y 52 días · C. 176 días", size=17, gap=1)
e.head("B　COMPRENSIÓN", 24)
e.ex("B2", "Scelta multipla", "B", "Feijóo tratta l'investidura con Abascal a porte chiuse",
     "Feijóo negocia la investidura con... A. Armengol · B. Abascal · C. el Rey", size=17, gap=1)
e.ex("B2", "Scelta multipla", "A", "Le nuove Cortes si costituiscono il 23 dicembre",
     "Las nuevas Cortes se constituyen el... A. 23 de diciembre · B. 15 de enero · C. 29 de noviembre", size=17, gap=1)
e.ex("B2", "Scelta multipla", "C", "L'investidura è prevista dal 15 al 20 gennaio",
     "La investidura se prevé entre el... A. 4 y el 7 de diciembre · B. 8 y el 16 de diciembre · C. 15 y el 20 de enero", size=17, gap=1)
e.ex("B2", "Scelta multipla", "B", "Al secondo voto basta la maggioranza semplice",
     "En la segunda votación basta... A. la mayoría absoluta · B. la mayoría simple · C. el pleno", size=17, gap=1)
e.head("C　LA CESTA Y LAS PENSIONES", 24)
e.ex("B2", "Scelta multipla", "B", "Il paniere natalizio sale in media dell'8,6%",
     "La cesta de Navidad sube un... A. 4,0 % · B. 8,6 % · C. 9,1 %", size=17, gap=1)
e.ex("B2", "Scelta multipla", "A", "L'inflazione di novembre è del 4,0%",
     "La inflación de noviembre es del... A. 4,0 % · B. 8,6 % · C. 3,5 %", size=17, gap=1)
e.ex("B2", "Scelta multipla", "C", "La campagna di Natale genera 588.365 contratti",
     "La campaña de Navidad generará... A. 2,4 millones de contratos · B. 4.234 contratos · C. 588.365 contratos", size=17, gap=1)
e.ex("B2", "Scelta multipla", "B", "L'età pensionabile sale a 67 anni dal 1º gennaio 2027",
     "La edad de jubilación sube a los 67 años el... A. 23 de diciembre · B. 1 de enero de 2027 · C. 15 de enero", size=17, gap=1)
e.head("D　PALABRAS CLAVE", 24)
e.bridge("Completa con le parole del riquadro: investidura · escaño · mayoría · gestora")
e.ex("B2", "Completare frasi", "investidura", "investidura = votazione di investitura",
     "Para ser presidente hay que ganar la ___.", instr="Completa", size=17, gap=1)
e.ex("B2", "Completare frasi", "escaños", "escaño = seggio (plurale)",
     "La mayoría absoluta son 176 ___.", instr="Completa", size=17, gap=1)
e.ex("B2", "Completare frasi", "mayoría", "mayoría = maggioranza",
     "En la segunda votación basta la ___ simple.", instr="Completa", size=17, gap=1)
e.ex("B2", "Completare frasi", "gestora", "gestora = commissione di gestione",
     "El PSOE ha puesto en marcha una ___ de 22 integrantes.", instr="Completa", size=17, gap=1)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-afondo.svg")
print("P6 saved, exercises so far:", len(REG))
