# -*- coding: utf-8 -*-
# W48 ES core (VOL.5) — P5 Black Friday / P6 how votes are counted. Fresh text, structure mirrors W47.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JUVENTUD (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JUVENTUD　Giovani", "La Lucerna", "NIVEL B1　Black Friday con cabeza　Black Friday con giudizio")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Black Friday con cabeza: comprar sin perder la cabeza", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B1")
f.para("El viernes 27 de noviembre es el Black Friday: las tiendas y las webs bajan los precios por un día. Y el lunes 30 es el Cyber Monday, el lunes de las ofertas en internet.")
f.para("Comprar con cabeza es fácil si preguntas tres cosas: ¿lo necesito de verdad? ¿Cuánto costaba antes? ¿Puedo devolverlo? Un precio bajo no es una ganga si no lo necesitas.")
f.para("Ojo con las trampas: algunos precios suben antes del viernes para «bajar» después. Compara el precio en dos o tres tiendas antes de pagar, guarda el ticket y lee las condiciones de la devolución.")
f.para("Y no olvides la otra cita de la semana: el miércoles 25 es el último día para enviar el voto por correo, y el domingo 29, España vota, de 9:00 a 20:00. Primero votar; después, comprar.")
f.box("EL PLAN DE LA SEMANA　Piano", [
    ("1. El lunes 23: debates en la tele, RTVE 22:00 (lunedì: i dibattiti in TV)", "serif", False, INK, 21, 1.36),
    ("2. El martes 24: Champions, Real Madrid–PSV, 21:00 (martedì sera: la Champions League)", "serif", False, INK, 21, 1.36),
    ("3. El miércoles 25: último día para enviar el voto por correo (mercoledì: ultimo giorno per il voto per corrispondenza)", "serif", False, INK, 21, 1.36),
    ("4. El viernes 27: Black Friday y fin de la campaña, 24:00 (venerdì: Black Friday e fine della campagna)", "serif", False, INK, 21, 1.36),
    ("5. El domingo 29: España vota, 9:00–20:00; empieza el Adviento (domenica: giorno del voto; inizia l'Avvento)", "serif", False, INK, 21, 1.36),
])
f.gloss("la ganga = l'affare · la devolución = il reso · el ticket = lo scontrino · la trampa = la trappola · comparar = confrontare.")
f.end_report()

# col 3: Christmas market painting + facts + ¿Y tú?
ix = COLX[3]
image(p, "mercado_navidad1930.jpg", ix, 200, CW, 326)
cy3 = caption(p, ix, 526, CW, "Un mercado de Navidad en Núremberg, en 1930: puestos de dulces y regalos, como los de hoy. Comprar con calma es la mejor oferta.",
              "Cuadro: Wilhelm Ritter (1860–1948) — dominio público (Wikimedia Commons)")
facts = ["El Black Friday es el viernes 27: compara precios antes de pagar.",
         "El voto por correo se envía hasta el miércoles 25: en Correos.",
         "El domingo 29, España vota de 9:00 a 20:00."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "COMPRAR CON CABEZA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Qué comprarías en el Black Friday: algo útil o un capricho? ¿Prefieres comprar en la tienda o por internet? Escribe dos frases en español."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Cosa compreresti il Black Friday: qualcosa di utile o un capriccio? Preferisci comprare in negozio o online? Scrivi due frasi e mandale.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　TOCCA A TE", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Cosa compreresti il Black Friday: qualcosa di utile o un capriccio? Preferisci comprare in negozio o online? Scrivi due frasi e mandale.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　ESERCIZI　PAGINA 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　livelli misti: cerca per numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Leggi l'articolo di pagina 5 e scegli la risposta giusta.")
e.ex("B1", "Scelta multipla", "A", "Black Friday, venerdì 27 novembre",
     "El Black Friday es el... A. viernes 27 · B. lunes 23 · C. domingo 29", size=20, gap=8)
e.ex("B1", "Scelta multipla", "C", "Cyber Monday, lunedì 30 novembre",
     "El Cyber Monday es el... A. viernes 27 · B. domingo 29 · C. lunes 30", size=20, gap=8)
e.ex("B1", "Scelta multipla", "B", "Il voto per corrispondenza entro il 25",
     "El voto por correo se envía hasta... A. el lunes 23 · B. el miércoles 25 · C. el domingo 29", size=20, gap=8)
e.ex("B1", "Scelta multipla", "C", "I seggi sono aperti dalle 9:00 alle 20:00",
     "El domingo 29, los colegios abren... A. todo el día · B. de noche · C. de 9:00 a 20:00", size=20, gap=8)
e.ex("B1", "Scelta multipla", "B", "Confrontare i prezzi in due o tre negozi prima di pagare",
     "Antes de pagar, hay que comparar el precio en... A. una tienda · B. dos o tres tiendas · C. ningún sitio", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("Completa con le parole del riquadro. Attenzione: alcune parole vanno coniugate.")
e.para("ganga · devolución · ticket · trampa · comparar · sobre", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Completare frasi", "ganga", "ganga = affare",
     "Una ___ es un precio muy bajo.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "devolución", "devolución = reso",
     "Si no me gusta, pido la ___.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "ticket", "ticket = scontrino",
     "Guarda el ___ de la compra.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "trampa", "trampa = trappola",
     "Ojo con la ___ de los precios falsos.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "comparo", "comparar coniugato → comparo",
     "Antes de pagar, ___ (infinito: comparar) los precios.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completare frasi", "sobre", "sobre = busta",
     "El voto por correo viaja en un ___.", instr="Completa", size=20, gap=8)
e.head("C　IR A + INFINITIVO", 25)
e.bridge("Riscrivi le frasi con ir a + infinito (futuro imminente).")
e.ex("B1", "Trasformare frasi", "Voy a comparar precios antes de pagar.", "voy a + infinito",
     "Comparo precios antes de pagar. → ___", instr="Riscrivi", size=20, gap=8)
e.ex("B1", "Trasformare frasi", "Vas a votar el domingo 29.", "vas a + infinito",
     "Votas el domingo 29. → ___", instr="Riscrivi", size=20, gap=8)
e.ex("B1", "Trasformare frasi", "La tienda va a abrir a las 9:00.", "va a + infinito",
     "La tienda abre a las 9:00. → ___", instr="Riscrivi", size=20, gap=8)
e.ex("B1", "Trasformare frasi", "Van a enviar el voto por correo.", "van a + infinito",
     "Envían el voto por correo. → ___", instr="Riscrivi", size=20, gap=8)
e.head("D　¿VERDADERO O FALSO?", 25)
e.ex("B1", "Vero o falso", "Verdadero", "Black Friday, venerdì 27 novembre",
     "El Black Friday es el viernes 27. ¿Verdadero o falso?", instr="Vero o falso", size=20, gap=8)
e.ex("B1", "Vero o falso", "Falso", "La giornata di riflessione è sabato 28, non domenica",
     "La jornada de reflexión es el domingo 29. ¿Verdadero o falso?", instr="Vero o falso", size=20, gap=8)
e.ex("B1", "Vero o falso", "Verdadero", "Cyber Monday, lunedì 30 novembre",
     "El Cyber Monday es el lunes 30. ¿Verdadero o falso?", instr="Vero o falso", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-juventud.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · A FONDO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("A FONDO　APPROFONDIMENTO", "La Lucerna", "NIVEL B2　Leer el resultado: cómo se cuentan los votos　Leggere il risultato")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P6-main")
f.title("Leer el resultado: cómo se cuentan los votos", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B2　La política nacional española")
f.para("El domingo 29, a las 20:00, cierran los colegios electorales. Entonces empieza el escrutinio: se abren las urnas, se cuentan las papeletas y se publica el resultado, provincia a provincia. En La Lucerna solo publicamos datos oficiales, con su fuente.")
f.para("España no suma los votos en una sola lista nacional: cada provincia reparte sus escaños por separado, con el método D'Hondt. Un partido necesita, en cada provincia, al menos el 3% de los votos para entrar en el reparto.")
f.para("El Congreso tiene 350 diputados. La mayoría absoluta son 176 escaños: quien los tiene, gobierna solo; quien no los tiene, tiene que pactar. Por eso la noche del 29 no solo importa quién gana, sino con quién puede sumar.")
f.para("Y ojo con el calendario: el resultado de la noche del 29 es provisional. El escrutinio general es del 4 al 7 de diciembre, y las nuevas Cortes se constituyen el 23 de diciembre. Leer un resultado es leer también su fecha.")
f.para("Para leer la noche electoral, pregunta tres cosas: ¿cuántos votos? ¿Cuántos escaños? ¿Con quién suma? Sin esas tres respuestas, un titular dice poco.")
f.end_report()

# col 3: timeline + result-reading box (sequential, measured)
bx = COLX[3]
steps = [
    "23 NOV. — Debates en la tele: RTVE, ocho portavoces, 22:00; Atresmedia propone un debate a cuatro (sin el PSOE confirmado).",
    "24 NOV. — Empieza la prohibición de publicar encuestas; Champions, jornada 5.",
    "25 NOV. — Último día para enviar el voto por correo.",
    "26 NOV. — Está previsto un debate a cuatro de la Academia (sin confirmar).",
    "27 NOV. — Termina la campaña, 24:00; Black Friday.",
    "28 NOV. — Jornada de reflexión: silencio, sin propaganda.",
    "29 NOV. — España vota, de 9:00 a 20:00; empieza el Adviento.",
    "29 NOV. — Por la noche, resultados provisionales, provincia a provincia.",
    "4–7 DIC. — Escrutinio general: el resultado oficial.",
    "23 DIC. — Se constituyen las nuevas Cortes.",
]
tl_h = 68 + sum(len(wrap(t, "serif", False, 19, CW - 44)) * 19 * 1.35 + 29 for t in steps) + 20
p.rect(bx, 200, CW, tl_h, fill=BOX)
yy3 = 200 + 16
p.text(bx + 22, yy3 + 26, "DEL 23N AL 23D", 24, "sans", True, OLIVE)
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
p.para(rx + 22, gy + bhh - 30, "Del 29 de noviembre al 23 de diciembre hay 24 días. El escrutinio general es del 4 al 7 de diciembre: cuatro días. El resultado de la noche del 29 es provisional.", 17.5, "sans", False, GREY, 2 * CW + GUT - 44, 1.3)

# ---- P6 exercises ----
ey = 1940
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　ESERCIZI　PAGINA 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　livelli misti: cerca per numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEER LOS GRÁFICOS", 25)
e.bridge("Guarda i grafici e scegli.")
e.ex("B2", "Scelta multipla", "B", "La maggioranza assoluta è di 176 seggi",
     "La mayoría absoluta son... A. 350 escaños · B. 176 escaños · C. 174 escaños", size=18.5, gap=2)
e.ex("B2", "Scelta multipla", "A", "Il Congresso ha 350 deputati in tutto",
     "El Congreso tiene... A. 350 diputados · B. 176 diputados · C. 24 diputados", size=18.5, gap=2)
e.ex("B2", "Scelta multipla", "C", "Senza maggioranza assoluta bisogna negoziare un'alleanza",
     "Sin la mayoría, un partido tiene que... A. votar otra vez · B. gobernar solo · C. pactar con otros", size=18.5, gap=2)
e.ex("B2", "Scelta multipla", "B", "Lo scrutinio generale dura 4 giorni (4–7 dicembre)",
     "El escrutinio general dura... A. 1 día · B. 4 días · C. 24 días", size=18.5, gap=2)
e.ex("B2", "Scelta multipla", "C", "Il nuovo Parlamento si costituisce il 23 dicembre",
     "Las nuevas Cortes se constituyen el... A. 29 de noviembre · B. 7 de diciembre · C. 23 de diciembre", size=18.5, gap=2)
e.ex("B2", "Scelta multipla", "B", "Questo giornale pubblica solo dati ufficiali, con la fonte",
     "La Lucerna publica aquí... A. una media mezclada · B. solo datos oficiales, con fuente · C. todos los sondeos", size=18.5, gap=2)
e.head("B　COMPRENSIÓN", 25)
e.ex("B2", "Scelta multipla", "B", "Lo scrutinio comincia il 29 alle 20:00, alla chiusura dei seggi",
     "El escrutinio empieza... A. el lunes 23 · B. el domingo 29, a las 20:00 · C. el 23 de diciembre", size=18.5, gap=2)
e.ex("B2", "Scelta multipla", "A", "I seggi si assegnano provincia per provincia, con il metodo D'Hondt",
     "Los escaños se reparten... A. provincia a provincia · B. en una sola lista nacional · C. por sorteo", size=18.5, gap=2)
e.ex("B2", "Scelta multipla", "C", "Per la ripartizione, almeno il 3% dei voti in provincia",
     "Para entrar en el reparto, un partido necesita al menos el... A. 10% · B. 5% · C. 3%", size=18.5, gap=2)
e.ex("B2", "Scelta multipla", "B", "I risultati della sera del 29 sono provvisori",
     "El resultado de la noche del 29 es... A. oficial · B. provisional · C. secreto", size=18.5, gap=2)
e.head("C　EL SUBJUNTIVO", 25)
e.ex("B2", "Completare frasi", "sea", "es posible que + congiuntivo: sea",
     "Es posible que el resultado ___ (ser) ajustado.", instr="Completa", size=18.5, gap=2)
e.ex("B2", "Completare frasi", "cuente", "es importante que + congiuntivo: cuente",
     "Es importante que cada voto ___ (contar).", instr="Completa", size=18.5, gap=2)
e.ex("B2", "Completare frasi", "puedan", "para que + congiuntivo: puedan",
     "Publicamos la fuente para que todos ___ (poder) comprobarla.", instr="Completa", size=18.5, gap=2)
e.ex("B2", "Completare frasi", "tarden", "aunque + congiuntivo (futuro ignoto): tarden",
     "Aunque los resultados ___ (tardar), esperamos.", instr="Completa", size=18.5, gap=2)
e.head("D　PALABRAS DEL RESULTADO", 24)
e.bridge("Completa con una parola del riquadro: escrutinio · escaño · mayoría · pacto")
e.ex("B2", "Completare frasi", "escrutinio", "escrutinio = scrutinio",
     "El ___ empieza a las 20:00.", instr="Completa", size=18.5, gap=2)
e.ex("B2", "Completare frasi", "escaños", "escaño = seggio (plurale)",
     "Cada provincia reparte sus ___.", instr="Completa", size=18.5, gap=2)
e.ex("B2", "Completare frasi", "mayoría", "mayoría = maggioranza",
     "La ___ absoluta son 176 escaños.", instr="Completa", size=18.5, gap=2)
e.ex("B2", "Completare frasi", "pacto", "pacto = patto / alleanza",
     "Sin mayoría, hay que buscar un ___.", instr="Completa", size=18.5, gap=2)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-afondo.svg")
print("P6 saved, exercises so far:", len(REG))
