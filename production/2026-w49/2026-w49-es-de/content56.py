# -*- coding: utf-8 -*-
# W49 ES core (VOL.6) — P5 TikTok youth / P6 read the 29-N result.
# Fill round (2026-12-23): P6 result table filled from official counts (see
# content12.py header / WEEKLY-KIT.md §6); exercises still use system facts.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JUVENTUD (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JUVENTUD　Jugend", "La Lucerna", "NIVEL B1　TikTok: #gta6 y un hombro　TikTok: GTA 6 und eine Schulter")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("En TikTok mandan el #gta6 y un hombro", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B1")
f.para("Esta semana, en el TikTok español, manda un videojuego que todavía no ha salido: #gta6 suma 748,6 millones de visualizaciones en siete días. Y con él, #gta y #gtavi. La canción más usada de la semana en Instagram es el tema de GTA 6.")
f.para("Y manda también un hombro: «Dame Hombro» nació en octubre en una acera de Madrid, cuando el freestyler colombiano Kevin Wai invitó a la gente a rapear sobre un dembow. El dominicano Bulin 47 se sumó en la calle. Hoy hay 264.200 vídeos con ese sonido en TikTok y el gesto del hombro lo imita todo el mundo.")
f.para("El sonido español sigue en las listas: «BbY WOW», de Karol G con la española Judeline y el productor Rusowsky, está entre los sonidos que más crecen en el mundo. Y #larevuelta, el programa de David Broncano, suma 172,4 millones de visualizaciones.")
f.para("Y entre juego y música, la vida real: #universidad, #examen y #examenes suman millones de visualizaciones. Diciembre es mes de exámenes y los estudiantes ya están en modo estudio.")
f.box("TIKTOK EN CIFRAS　Zahlen", [
    ("748,6 M — visualizaciones de #gta6 en siete días en España (#gta6: 748,6 Mio. in 7 Tagen)", "serif", False, INK, 21, 1.36),
    ("264.200 — vídeos en TikTok con el sonido «Dame Hombro» (264.200 Videos)", "serif", False, INK, 21, 1.36),
    ("172,4 M — visualizaciones de #larevuelta (#larevuelta: 172,4 Mio.)", "serif", False, INK, 21, 1.36),
    ("38 M — visualizaciones de #universidad: llegan los exámenes (#universidad: 38 Mio.)", "serif", False, INK, 21, 1.36),
])
f.gloss("freestyler = Freestyle-Rapper · dembow = Rhythmus · hombro = Schulter · examen = Prüfung · modo estudio = Lernmodus")
f.end_report()

# col 3: shopping hashtags box + facts + ¿Y tú?
ix = COLX[3]
shb = ["El Black Friday también manda en TikTok: #ofertasparati suma 462,6 millones de visualizaciones.",
       "Y #tiktokshopblackfriday, 318,7 millones: comprar por el móvil ya es normal.",
       "En España, el presupuesto medio del Black Friday es de 175 euros."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in shb) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "COMPRAR POR EL MÓVIL", 24, "sans", True, OLIVE)
yy3 += 52
for t in shb:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Has visto el vídeo de «Dame Hombro»? ¿Qué sonido usas tú en TikTok: música, humor o estudio? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Hast du das Video zu „Dame Hombro“ gesehen? Welchen Sound nutzt du auf TikTok: Musik, Humor oder Lernen? Schreib uns zwei Sätze.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　Und du?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Hast du das Video zu „Dame Hombro“ gesehen? Welchen Sound nutzt du auf TikTok: Musik, Humor oder Lernen? Schreib uns zwei Sätze.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Übungen Seite 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Aufgaben gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Lies Seite 5 und wähle die richtige Antwort.")
e.ex("B1", "Multiple Choice", "A", "#gta6: 748,6 Mio. Aufrufe in 7 Tagen",
     "#gta6 suma en siete días... A. 748,6 millones · B. 264.200 · C. 172,4 millones", size=20, gap=8)
e.ex("B1", "Multiple Choice", "C", "„Dame Hombro“: auf einer Straße in Madrid",
     "«Dame Hombro» nació en... A. un estudio · B. un teatro · C. una acera de Madrid", size=20, gap=8)
e.ex("B1", "Multiple Choice", "B", "Bulin 47 kommt aus der Dominikanischen Rep.",
     "Bulin 47 es un artista... A. colombiano · B. dominicano · C. español", size=20, gap=8)
e.ex("B1", "Multiple Choice", "C", "#larevuelta: 172,4 Mio. Aufrufe",
     "#larevuelta suma... A. 38 millones · B. 264.200 · C. 172,4 millones", size=20, gap=8)
e.ex("B1", "Multiple Choice", "B", "Dezember ist Prüfungszeit",
     "Diciembre es mes de... A. vacaciones · B. exámenes · C. elecciones", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("Ergänze mit den Wörtern im Kasten. Achtung: manche ändern die Form.")
e.para("hombro · examen · sonido · acera · vídeo", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Sätze vervollständigen", "hombro", "hombro = Schulter",
     "El gesto del ___ lo imita todo el mundo.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "acera", "acera = Gehweg",
     "«Dame Hombro» nació en una ___ de Madrid.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "sonido", "sonido = Sound, Klang",
     "Hay 264.200 vídeos con ese ___.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "exámenes", "Plural von examen: exámenes",
     "Diciembre es mes de ___.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "vídeos", "Plural von vídeo: vídeos",
     "En TikTok hay millones de ___ con #gta6.", instr="Ausfüllen", size=20, gap=8)
e.head("C　EL GERUNDIO", 25)
e.bridge("Ergänze mit dem Gerundium (-ando / -iendo).")
e.ex("B1", "Sätze vervollständigen", "rapeando", "rapear → rapeando",
     "Kevin Wai invitó a la gente a rapear: la gente estaba ___ en la calle. (rapear)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "estudiando", "estudiar → estudiando",
     "Los estudiantes ya están ___ para diciembre. (estudiar)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "creciendo", "crecer → creciendo",
     "«BbY WOW» está ___ en las listas del mundo. (crecer)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "viendo", "ver → viendo",
     "Todo el mundo está ___ el vídeo del hombro. (ver)", instr="Ausfüllen", size=20, gap=8)
e.head("D　¿VERDADERO O FALSO?", 25)
e.ex("B1", "Richtig oder falsch", "Verdadero", "#gta6 führt diese Woche TikTok Spanien an",
     "#gta6 manda en el TikTok español esta semana. ¿Verdadero o falso?", instr="Richtig oder falsch", size=20, gap=8)
e.ex("B1", "Richtig oder falsch", "Falso", "„Dame Hombro“: Straße in Madrid, kein Studio",
     "«Dame Hombro» nació en un estudio de grabación. ¿Verdadero o falso?", instr="Richtig oder falsch", size=20, gap=8)
e.ex("B1", "Richtig oder falsch", "Verdadero", "Judeline ist Spanierin",
     "Judeline es una cantante española. ¿Verdadero o falso?", instr="Richtig oder falsch", size=20, gap=8)
e.ex("B1", "Richtig oder falsch", "Falso", "#larevuelta: Broncanos Show, kein Videospiel",
     "«#larevuelta» es un videojuego. ¿Verdadero o falso?", instr="Richtig oder falsch", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-juventud.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · A FONDO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("A FONDO　Vertiefung", "La Lucerna", "NIVEL B2　Leer el resultado del 29-N　Das Ergebnis des 29-N lesen")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P6-main")
f.title("Leer el resultado del 29-N: votos, escaños y pactos", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B2　La política nacional española")
f.para("El domingo 29, a las 20:00, cerraron los colegios electorales. Entonces empezó el escrutinio: se abren las urnas, se cuentan las papeletas y se publica el resultado, provincia a provincia. En La Lucerna solo publicamos datos oficiales, con su fuente.")
f.para("España no suma los votos en una sola lista nacional: cada provincia reparte sus escaños por separado, con el método D'Hondt. Un partido necesita, en cada provincia, al menos el 3% de los votos para entrar en el reparto.")
f.para("El Congreso tiene 350 diputados. La mayoría absoluta son 176 escaños: quien los tiene, gobierna solo; quien no los tiene, tiene que pactar. Por eso la noche del 29 no solo importa quién gana, sino con quién puede sumar.")
f.para("Y ojo con las encuestas: antes de votar, tres institutos decían cosas distintas. 40dB, en su encuesta del 22 de noviembre, daba al PP un 31,9% y al PSOE un 31,6%: solo tres décimas. Data10, en su encuesta del 20 de noviembre, daba al PP un 32,5% y al PSOE un 26,5%: seis puntos. Y el CIS, en su encuesta de noviembre, decía que el PSOE iba por delante, unos diez puntos. Una encuesta no es un resultado.")
f.para("Y ojo con el calendario: el resultado de la noche del 29 fue provisional. El escrutinio general, con el voto exterior, fue del 4 al 7 de diciembre — movió un escaño en A Coruña, del BNG al PSOE — y las nuevas Cortes se constituyen el 23 de diciembre. Leer un resultado es leer también su fecha.")
f.box("EL RESULTADO, EN CIFRAS", [
    ("Resultado oficial del 29-N: escaños del escrutinio general (4–7 dic., con voto CERA); votos y participación, escrutinio provisional de Interior (99,99 %). Fuente: JEC / Interior.", "serif", False, INK, 20.5, 1.35),
    ("Participación: 79,52 % · PP: 9.203.551 votos / 132 escaños · PSOE: 8.168.941 / 117", "serif", False, INK, 20.5, 1.35),
    ("Vox: 4.555.225 / 52 · Frente Amplio: 1.434.767 / 10 · ¿Mayoría absoluta (176)? No: PP + Vox = 184 (con UPN-PP, 186)", "serif", False, INK, 20.5, 1.35),
])
f.end_report()

# col 3: timeline + result-reading box (sequential, measured)
bx = COLX[3]
steps = [
    "13–27 NOV. — Campaña electoral: 15 días de actos y debates.",
    "24–28 NOV. — Prohibido publicar encuestas: silencio de sondeos.",
    "28 NOV. — Jornada de reflexión: silencio, sin propaganda.",
    "29 NOV. — España vota, de 9:00 a 20:00; en Canarias, hasta las 19:00.",
    "29 NOV. — Por la noche, resultados provisionales, provincia a provincia.",
    "30 NOV. — Cyber Monday: la semana empieza con ofertas.",
    "4–7 DIC. — Escrutinio general: el resultado oficial.",
    "6 DIC. — Día de la Constitución; puente hasta el martes 8.",
    "8 DIC. — La Champions vuelve: Barça–Manchester City, 21:00.",
    "23 DIC. — Se constituyen las nuevas Cortes.",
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
bb = ("Tres preguntas para la noche del 29: ¿cuántos votos? ¿Cuántos escaños? ¿Con quién suma? "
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
p.para(rx + 22, gy + bhh - 30, "Del 29 de noviembre al 23 de diciembre hay 24 días. El escrutinio general fue del 4 al 7 de diciembre: cuatro días. El resultado de la noche del 29 fue provisional.", 17.5, "sans", False, GREY, 2 * CW + GUT - 44, 1.3)

# ---- P6 exercises ----
ey = 1940
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Übungen Seite 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Aufgaben gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEER LOS GRÁFICOS", 25)
e.bridge("Sieh dir die beiden Grafiken oben an und wähle.")
e.ex("B2", "Multiple Choice", "B", "Absolute Mehrheit: 176 Sitze",
     "La mayoría absoluta son... A. 350 escaños · B. 176 escaños · C. 174 escaños", size=18, gap=2)
e.ex("B2", "Multiple Choice", "A", "Kongress: 350 Sitze insgesamt",
     "El Congreso tiene... A. 350 diputados · B. 176 diputados · C. 24 diputados", size=18, gap=2)
e.ex("B2", "Multiple Choice", "C", "Ohne Mehrheit: Bündnis verhandeln",
     "Sin la mayoría, un partido tiene que... A. votar otra vez · B. gobernar solo · C. pactar con otros", size=18, gap=2)
e.ex("B2", "Multiple Choice", "B", "Amtliche Auszählung: 4 Tage (4.–7. Dez.)",
     "El escrutinio general dura... A. 1 día · B. 4 días · C. 24 días", size=18, gap=2)
e.ex("B2", "Multiple Choice", "C", "Neues Parlament: 23. Dezember",
     "Las nuevas Cortes se constituyen el... A. 29 de noviembre · B. 7 de diciembre · C. 23 de diciembre", size=18, gap=2)
e.ex("B2", "Multiple Choice", "B", "Nur amtliche Daten, mit Quelle",
     "La Lucerna publica aquí... A. una media mezclada · B. solo datos oficiales, con fuente · C. todos los sondeos", size=18, gap=2)
e.head("B　COMPRENSIÓN", 25)
e.ex("B2", "Multiple Choice", "B", "Auszählung ab 29., 20 Uhr, nach Schließung",
     "El escrutinio empieza... A. el lunes 23 · B. el domingo 29, a las 20:00 · C. el 23 de diciembre", size=18, gap=2)
e.ex("B2", "Multiple Choice", "A", "Sitze je Provinz, Verfahren D'Hondt",
     "Los escaños se reparten... A. provincia a provincia · B. en una sola lista nacional · C. por sorteo", size=18, gap=2)
e.ex("B2", "Multiple Choice", "C", "Mindestens 3 % je Provinz nötig",
     "Para entrar en el reparto, un partido necesita al menos el... A. 10% · B. 5% · C. 3%", size=18, gap=2)
e.ex("B2", "Multiple Choice", "B", "Ergebnis am Abend des 29.: vorläufig",
     "El resultado de la noche del 29 es... A. oficial · B. provisional · C. secreto", size=18, gap=2)
e.head("C　LAS ENCUESTAS", 24)
e.ex("B2", "Multiple Choice", "B", "40dB: PP 31,9 %, PSOE 31,6 % — 0,3 Punkte",
     "Según 40dB (22 de noviembre), PP–PSOE: ... A. 6 puntos · B. 0,3 puntos · C. 10 puntos", size=18, gap=2)
e.ex("B2", "Multiple Choice", "A", "Data10: PP 32,5 %, PSOE 26,5 % — 6 Punkte",
     "Según Data10 (20 de noviembre), PP–PSOE: ... A. 6 puntos · B. 0,3 puntos · C. 10 puntos", size=18, gap=2)
e.ex("B2", "Multiple Choice", "C", "CIS: PSOE ca. 10 Punkte vorn, umgekehrt",
     "Según el CIS, iba por delante... A. el PP · B. Vox · C. el PSOE", size=18, gap=2)
e.ex("B2", "Multiple Choice", "B", "24.–28. Nov.: Umfragen verboten",
     "No se publican encuestas del... A. 13 al 15 · B. 24 al 28 · C. 29 al 30", size=18, gap=2)
e.head("D　PALABRAS DEL RESULTADO", 24)
e.bridge("Ergänze mit: escrutinio · escaño · mayoría · pacto")
e.ex("B2", "Sätze vervollständigen", "escrutinio", "escrutinio = Auszählung",
     "El ___ empieza a las 20:00.", instr="Ausfüllen", size=18, gap=2)
e.ex("B2", "Sätze vervollständigen", "escaños", "escaño = Sitz (Plural)",
     "Cada provincia reparte sus ___.", instr="Ausfüllen", size=18, gap=2)
e.ex("B2", "Sätze vervollständigen", "mayoría", "mayoría = Mehrheit",
     "La ___ absoluta son 176 escaños.", instr="Ausfüllen", size=18, gap=2)
e.ex("B2", "Sätze vervollständigen", "pacto", "pacto = Pakt, Bündnis",
     "Sin mayoría, hay que buscar un ___.", instr="Ausfüllen", size=18, gap=2)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-afondo.svg")
print("P6 saved, exercises so far:", len(REG))
