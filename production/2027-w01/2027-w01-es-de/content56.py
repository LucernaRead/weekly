# -*- coding: utf-8 -*-
# 2027-w01 ES core (VOL.11) — P5 cartas/cambios + P6 El Niño y rebajas en cifras.
# TO-FILL: El Niño winning numbers (6 Jan 12:00); rebajas confirmed dates/sales.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JUVENTUD (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JUVENTUD　Jugend", "La Lucerna", "NIVEL B1　Cartas y cambios　Briefe und Umtausch")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("La carta a los Reyes y el arte de cambiar", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B1")
f.para("La semana de Reyes empieza con una carta. La fórmula es vieja y funciona: «Queridos Reyes Magos: este año me he portado bien. Me gustaría un libro, una bufanda y tiempo para leer». Pedir con «me gustaría» es pedir sin exigir, y vale igual en la carta, en la tienda y en el chat de la familia. Quien escribe la lista corta y clara acierta más que quien pide de todo.")
f.para("El martes 5, la cabalgata; el miércoles 6, los regalos. Y el jueves 7 llega la otra cara de Reyes: los cambios. Cambiar un regalo tiene su arte: guarda el tique, no quites las etiquetas antes de probarlo y pregunta el plazo, porque cada tienda pone el suyo. Si el cambio es en rebajas, ojo con el precio: la etiqueta debe mostrar el precio anterior, el más bajo de los últimos 30 días, y el descuento se calcula sobre ese precio, no sobre uno inventado.")
f.para("Las rebajas de enero no tienen fecha oficial única desde 2012: cada comercio decide. La costumbre es abrir en la web y la aplicación la tarde del miércoles 6 y en tienda el jueves 7, pero al cierre de esta edición las grandes cadenas aún no habían anunciado sus horas para 2027: lo de otros años es costumbre, no anuncio. Antes de comprar, compara el precio anterior y piensa si lo necesitas o solo está barato.")
f.para("Y una semana después de los propósitos, toca revisarlos. Nada de listas imposibles: tres propósitos pequeños y con fecha. «Leeré diez páginas antes de dormir», «correré dos días por semana», «ahorraré diez euros cada viernes». Un hábito tarda semanas en quedarse; por eso el propósito bueno es el que cabe en un martes cualquiera.")
f.box("LA SEMANA JOVEN　Kalender", [
    ("5 ene — cabalgata, 18:00; zapatos fuera (Umzug; Schuhe raus)", "serif", False, INK, 21, 1.36),
    ("6 ene — Reyes: regalos y roscón (Dreikönigstag)", "serif", False, INK, 21, 1.36),
    ("6 ene tarde — rebajas en la app, por costumbre* (online zuerst)", "serif", False, INK, 21, 1.36),
    ("7 ene — rebajas en tienda y cambios* (Laden und Umtausch)", "serif", False, INK, 21, 1.36),
])
f.para("*Fechas de costumbre: cada cadena anunciará las suyas. Para cambiar, el tique manda: sin papel, muchas tiendas solo dan un vale.", 21)
f.box("PEDIR BIEN　Gut wünschen", [
    ("1. Corto — tres cosas, no treinta (drei Dinge, nicht dreißig)", "serif", False, INK, 21, 1.36),
    ("2. Cortés — «me gustaría», no «quiero ya» (höflich bitten)", "serif", False, INK, 21, 1.36),
    ("3. Claro — talla, color y para qué (Größe, Farbe, wofür)", "serif", False, INK, 21, 1.36),
])
f.para("El gimnasio también nota enero: poco y cada semana gana a mucho y un solo día. Dormir bien y moverse dos o tres días son los propósitos que siguen vivos en febrero.")
f.para("Y el jueves 7, con la cuesta de enero en mente, haz la lista en el teléfono: comprar con lista es la rebaja más grande.")
f.head("ESCRIBIR LA CARTA", 25)
f.para("La fórmula es saludo + balance + petición: «Queridos Reyes: este año he leído en español cada domingo. Me gustaría un diccionario». Si el plan es de esta semana, «voy a + infinitivo»: «Voy a ver la cabalgata el martes».", 23)
f.gloss("la carta, der Brief · el tique, der Kassenbon · el plazo, die Frist · el vale, der Gutschein · la cuesta de enero, der teure Januar.")
f.end_report()

ix = COLX[3]
illus_micro(p, ix + 65, 210, s=1.7)
cy3 = caption(p, ix, 500, CW - 8, "Un micrófono para pedir en voz alta: «me gustaría», sin exigir.",
              "Ilustración de la redacción, no una fotografía")
shb = ["«Me gustaría» pide sin exigir: en la carta y en la tienda.",
       "En rebajas, el precio anterior es el más bajo de los últimos 30 días.",
       "Consejo: guarda el tique y pregunta el plazo de cambio."]
sy3 = cy3 + 24
sh = 48 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.53 + 33 for t in shb)
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "PEDIR Y CAMBIAR", 24, "sans", True, OLIVE)
yy3 += 52
for t in shb:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Y tú? ¿Qué pedirías a los Reyes este año? ¿Esperas a las rebajas o compras antes? Escribe dos frases en español y envíalas a la redacción."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Was wünschst du dir von den Königen? Wartest du auf Rabatte oder kaufst du vorher? Schreib zwei Sätze.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "¿Y TÚ?　Und du?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Was wünschst du dir von den Königen? Wartest du auf Rabatte oder kaufst du vorher? Schreib zwei Sätze.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Übungen zu Seite 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Aufgaben gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIÓN", 25)
e.bridge("Lies Seite 5 und wähle die richtige Antwort.")
e.ex("B1", "Multiple Choice", "B", "me gustaría: höflich, ohne zu fordern",
     "«Me gustaría un libro» es pedir... A. exigiendo · B. sin exigir · C. en pasado", size=20, gap=8)
e.ex("B1", "Multiple Choice", "C", "rebajas: kein offizielles Datum, jeder Laden entscheidet",
     "Las rebajas en España... A. empiezan el 1 de enero · B. son el 5 · C. no tienen fecha oficial única", size=20, gap=8)
e.ex("B1", "Multiple Choice", "A", "Früherer Preis: tiefster der letzten 30 Tage",
     "El precio anterior es el más bajo de los últimos... A. 30 días · B. 7 días · C. 12 meses", size=20, gap=8)
e.ex("B1", "Multiple Choice", "B", "Online üblich ab 6. Jan. abends",
     "En la app, las rebajas suelen abrir el... A. 5 de enero · B. 6 de enero por la tarde · C. 31 de diciembre", size=20, gap=8)
e.ex("B1", "Multiple Choice", "C", "Umtausch: Bon behalten, Frist fragen",
     "Para cambiar un regalo conviene... A. quitar las etiquetas · B. esperar un mes · C. guardar el tique y preguntar el plazo", size=20, gap=8)
e.head("B　PALABRAS DEL TEXTO", 25)
e.bridge("Mit den Wörtern aus dem Kasten ausfüllen.")
e.para("carta · tique · rebajas · plazo · vale", 18, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Sätze vervollständigen", "carta", "carta = Brief",
     "Escribo la ___ a los Reyes el lunes.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "tique", "tique = Kassenbon",
     "Guarda el ___ para cambiar el regalo.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "rebajas", "rebajas = Schlussverkauf",
     "El jueves llegan las ___ a las tiendas.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "plazo", "plazo = Frist",
     "Pregunta el ___ de cambio en la tienda.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "vale", "vale = Gutschein",
     "Sin tique, muchas tiendas dan un ___.", instr="Ausfüllen", size=20, gap=8)
e.head("C　EL GERUNDIO", 25)
e.bridge("Mit dem Gerundium (-ando / -iendo) vervollständigen.")
e.ex("B1", "Sätze vervollständigen", "esperando", "esperar → esperando",
     "Estoy ___ las rebajas de enero. (esperar)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "viendo", "ver → viendo",
     "El martes estaremos ___ la cabalgata. (ver)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "escribiendo", "escribir → escribiendo",
     "Ella está ___ su carta a los Reyes. (escribir)", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Sätze vervollständigen", "comiendo", "comer → comiendo",
     "Todos están ___ roscón el miércoles. (comer)", instr="Ausfüllen", size=20, gap=8)
e.head("D　¿VERDADERO O FALSO?", 25)
e.ex("B1", "Richtig oder falsch", "Verdadero", "me gustaría ist die höfliche Bitte",
     "«Me gustaría» es la fórmula cortés para pedir. ¿Verdadero o falso?", instr="Beurteilen", size=20, gap=8)
e.ex("B1", "Richtig oder falsch", "Falso", "Ketten 2027 noch ohne Uhrzeit; Brauch ist keine Ankündigung",
     "Las cadenas ya han anunciado su hora de rebajas 2027. ¿Verdadero o falso?", instr="Beurteilen", size=20, gap=8)
e.ex("B1", "Richtig oder falsch", "Verdadero", "Ohne Bon oft nur Gutschein",
     "Sin tique, muchas tiendas solo dan un vale. ¿Verdadero o falso?", instr="Beurteilen", size=20, gap=8)
e.ex("B1", "Richtig oder falsch", "Falso", "Früherer Preis: tiefster in 30 Tagen, nicht erfunden",
     "El precio anterior puede ser uno inventado. ¿Verdadero o falso?", instr="Beurteilen", size=20, gap=8)
e.end_report()
if e.ci < 3:
    sx = COLX[3]
    p.rect(sx, ey + 56, CW, 760, fill="#f0eee5")
    p.text(sx + 22, ey + 104, "PARA SEGUIR", 24, "sans", True, OLIVE)
    p.para(sx + 22, ey + 140, "Escribe tu carta a los Reyes en español, con saludo, balance y petición: «Queridos Reyes… Me gustaría…». Después, el jueves 7, mira una etiqueta de rebajas y comprueba el precio anterior.", 21.5, "serif", False, INK, CW - 44, 1.42)
    p.para(sx + 22, ey + 470, "Weiter: Schreib einen Brief an die Könige; prüfe Do. ein Rabattetikett und den früheren Preis.", 20, "sans", False, GREY, CW - 44, 1.42)
p.foot(5)
p.save(f"{OUT}/p5-juventud.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · A FONDO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("A FONDO　Vertiefung", "La Lucerna", "NIVEL B2　El Niño y las rebajas　Lotterie und Rabatte in Zahlen")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P6-main")
f.title("El Niño y las rebajas: leer los números de enero", 32)
f.byline("De la redacción de La Lucerna　Nivel de lectura: B2　Premios, impuestos y precios")
f.para("El miércoles 6 de enero a las 12:00 (11:00 en Canarias) se sortea la Lotería del Niño en el Salón de Sorteos de Madrid. El décimo cuesta 20 euros y el billete entero, de diez décimos, 200. Se emiten 55 series de 100.000 números y el 70 % de lo jugado va a premios: 770 millones de euros. El primer premio son 200.000 euros por décimo; el segundo, 75.000; el tercero, 25.000.")
f.para("El Niño reparte más premios pequeños que Navidad: 37.922 premios por serie, con tres reintegros que devuelven los 20 euros del décimo. Las aproximaciones al primer premio pagan 1.000 euros por décimo, y hay extracciones de cuatro cifras (350 euros), de tres (100) y de dos (40). Los números premiados se rellenan tras el sorteo: [TO-FILL — EL NIÑO, números premiados, miércoles 6, lista oficial].")
f.para("Hacienda también juega: los primeros 40.000 euros de cada décimo premiado están exentos y lo que pasa de ahí paga un gravamen especial del 20 %. Así, el primer premio deja 168.000 euros netos y el segundo, 68.000; el tercero, de 25.000, no paga. Los premios de menos de 2.000 euros se cobran en una administración; los de 2.000 o más, en el banco. El plazo para cobrar es de tres meses desde el sorteo.")
f.para("El jueves 7, la otra cifra de enero: las rebajas. Desde 2012 no hay fecha oficial: el artículo 25 de la Ley de Ordenación del Comercio Minorista deja el inicio y la duración «según el criterio de cada comerciante». La costumbre es abrir en la web la tarde del 6 y en tienda el 7, pero cada cadena anuncia lo suyo. Las fechas confirmadas y las ventas del primer día se rellenan cuando existan: [TO-FILL — REBAJAS, fechas confirmadas y ventas, desde el 7 de enero].")
f.gloss("el décimo, das Zehntellos · el reintegro, Einsatz zurück · exento, steuerfrei · el gravamen, die Sondersteuer · el precio anterior, der frühere Preis.")
f.head("EL PRECIO ANTERIOR", 25)
f.para("La regla que protege al comprador es el precio anterior: cuando una tienda anuncia una rebaja, el precio de referencia debe ser el más bajo aplicado a ese producto durante los 30 días anteriores. Si un abrigo costó 80 euros en diciembre, bajó a 64 en una promoción y el 7 de enero se anuncia «antes 100, ahora 50», el «antes» es falso: el precio anterior verdadero es 64. Leer la etiqueta es leer dos precios y una fecha.")
f.para("Conviene leer cada cifra de enero con su estado. El programa de premios del Niño está publicado antes del sorteo: es la cifra cerrada. Los números ganadores no existen hasta el miércoles a las 12:00. Y las rebajas tienen ley cerrada (precio anterior de 30 días) pero fechas abiertas: cada comercio decide. Esta página no adelanta ni el número ni la fecha; solo marca qué se sabe y qué falta.")
f.para("Leer enero es leer qué cifra es ley, cuál es costumbre y cuál aún no existe.")
f.box("ENERO EN CIFRAS　Zahlentafel", [
    ("20 — euros, el décimo del Niño (20 Euro je Los)", "serif", False, INK, 20.5, 1.35),
    ("200.000 — euros, primer premio por décimo (Hauptgewinn)", "serif", False, INK, 20.5, 1.35),
    ("168.000 — euros netos del primer premio (nach Steuer)", "serif", False, INK, 20.5, 1.35),
    ("30 — días, el precio anterior de referencia (Preis der letzten 30 Tage)", "serif", False, INK, 20.5, 1.35),
])
f.end_report()

bx = COLX[3]
steps = [
    "5 ENE. — Cabalgata de Reyes, 18:00 en Madrid y Alcoy.",
    "6 ENE. 10:00 — Cierra la venta de décimos del Niño.",
    "6 ENE. 12:00 — Sorteo del Niño: [TO-FILL — números].",
    "6 ENE. TARDE — Rebajas en la web, por costumbre.",
    "7 ENE. — Rebajas en tienda; cole en unas comunidades.",
    "8–10 ENE. — Jornada 19 de la Liga.",
    "3 MESES — Plazo para cobrar un premio del Niño.",
]
tl_h = 68 + sum(len(wrap(t, "serif", False, 19, CW - 44)) * 19 * 1.35 + 29 for t in steps) + 20
p.rect(bx, 200, CW, tl_h, fill=BOX)
yy3 = 200 + 16
p.text(bx + 22, yy3 + 26, "DEL 5 AL 7 DE ENERO", 24, "sans", True, OLIVE)
yy3 += 52
for t in steps:
    yy3 = p.para(bx + 22, yy3 + 19, t, 19, "serif", False, INK, CW - 44, 1.35) + 10
tl_end = 200 + tl_h
by3 = tl_end + 26
bb = ("¿Y el roscón? Dos precios, dos mundos, en diciembre: un roscón mediano de barrio, de 400 a 650 gramos, rondaba los 11–16,50 euros; uno de autor en Barcelona costaba 40 euros el clásico y 53 con relleno. No es el mismo roscón ni el mismo servicio: se paga la masa, el relleno y el nombre. Leer precios es leer qué incluye cada uno, también en Reyes.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill="#f0eee5")
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "¿Y EL ROSCÓN?　Kuchenpreise", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh, "timeline box height", tl_h)

gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "LEER LOS GRÁFICOS　168.000 euros netos y el precio anterior", 26, "sans", True, OLIVE)
bx1, bw_, bhh = MX, 2 * CW + GUT, 322
p.rect(bx1, gy + 28, bw_, bhh, fill=BOX)
p.text(bx1 + 22, gy + 68, "EL NIÑO, POR DÉCIMO (BRUTO)", 21, "sans", True, INK)
yy = gy + 96
for lab, v in [("Primero", 200), ("Segundo", 75), ("Tercero", 25)]:
    p.text(bx1 + 22, yy + 24, lab, 21, "serif", True, INK)
    p.rect(bx1 + 310, yy + 6, v * 2.2, 22, fill=OLIVE)
    p.text(bx1 + 328 + v * 2.2, yy + 24, f"{v}.000 €", 20.5, "serif", False, INK)
    yy += 31
p.para(bx1 + 22, gy + bhh - 30, "Cálculo: 200.000 menos 40.000 exentos son 160.000; el 20 % son 32.000; quedan 168.000 euros netos.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
rx = COLX[2]
p.rect(rx, gy + 28, 2 * CW + GUT, bhh, fill="#f0eee5")
p.text(rx + 22, gy + 68, "UN ABRIGO EN REBAJAS (EJEMPLO)", 21, "sans", True, INK)
yy = gy + 96
for lab, v, txt in [("Diciembre", 80, "80 €"), ("Promoción", 64, "64 €"), ("«Antes» falso", 100, "100 €"), ("7 de enero", 50, "50 €")]:
    p.text(rx + 22, yy + 24, lab, 21, "serif", True, INK)
    p.rect(rx + 430, yy + 6, v * 3.2, 22, fill=OLIVE)
    p.text(rx + 448 + v * 3.2, yy + 24, txt, 20.5, "serif", False, INK)
    yy += 31
p.para(rx + 22, gy + bhh - 30, "Ejemplo de práctica: el precio anterior verdadero es 64 euros, el más bajo de 30 días; «antes 100» sería falso.", 17.5, "sans", False, GREY, 2 * CW + GUT - 44, 1.3)

ey = 1940
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EJERCICIOS　Übungen zu Seite 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Aufgaben gemischt, nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEER LOS GRÁFICOS", 24)
e.bridge("Sieh dir die zwei Grafiken an und wähle richtig.")
e.ex("B2", "Multiple Choice", "B", "El Niño Hauptgewinn 200.000 €",
     "El primer premio del Niño es de... A. 75.000 euros · B. 200.000 euros · C. 25.000 euros", size=17, gap=1)
e.ex("B2", "Multiple Choice", "A", "Nach Steuer 168.000 Euro",
     "Tras Hacienda, el primer premio deja... A. 168.000 euros · B. 200.000 euros · C. 32.000 euros", size=17, gap=1)
e.ex("B2", "Multiple Choice", "C", "Steuerfrei: 40.000 Euro",
     "Están exentos los primeros... A. 2.000 euros · B. 20 euros · C. 40.000 euros", size=17, gap=1)
e.ex("B2", "Multiple Choice", "B", "Übungsbeispiel: wahrer früherer Preis 64 €",
     "En el ejemplo, el precio anterior verdadero es... A. 100 euros · B. 64 euros · C. 50 euros", size=17, gap=1)
e.ex("B2", "Multiple Choice", "C", "Zweiter Preis je Los 75.000 €",
     "El segundo premio es de... A. 25.000 euros · B. 200.000 euros · C. 75.000 euros", size=17, gap=1)
e.ex("B2", "Multiple Choice", "B", "Über dem Freibetrag 20 % Steuer",
     "Lo que pasa de 40.000 euros paga un... A. 70 % · B. 20 % · C. 3,5 %", size=17, gap=1)
e.head("B　COMPRENSIÓN", 24)
e.ex("B2", "Multiple Choice", "B", "El Niño: drei reintegros",
     "El Niño tiene... A. un reintegro · B. tres reintegros · C. ningún reintegro", size=17, gap=1)
e.ex("B2", "Multiple Choice", "A", "37.922 Gewinne je Serie",
     "Hay premios por serie... A. 37.922 · B. 100.000 · C. 55", size=17, gap=1)
e.ex("B2", "Multiple Choice", "C", "Unter 2.000 € in der Annahmestelle",
     "Un premio de 350 euros se cobra... A. en el banco · B. en la tienda · C. en una administración", size=17, gap=1)
e.ex("B2", "Multiple Choice", "B", "Einlösefrist drei Monate",
     "El plazo para cobrar es de... A. tres días · B. tres meses · C. un año", size=17, gap=1)
e.head("C　LAS REBAJAS EN CIFRAS", 24)
e.ex("B2", "Multiple Choice", "B", "Seit 2012 kein offizielles Datum",
     "Desde 2012, la fecha de rebajas la decide... A. el Gobierno · B. cada comerciante · C. la comunidad", size=17, gap=1)
e.ex("B2", "Multiple Choice", "A", "Früherer Preis: tiefster der letzten 30 Tage",
     "El precio anterior es el más bajo de los últimos... A. 30 días · B. 7 días · C. 3 meses", size=17, gap=1)
e.ex("B2", "Multiple Choice", "C", "Online üblich ab 6. Jan. abends",
     "En la web, las rebajas suelen abrir el... A. 5 por la mañana · B. 7 por la noche · C. 6 por la tarde", size=17, gap=1)
e.ex("B2", "Multiple Choice", "B", "70 % des Einsatzes für Gewinne",
     "Del Niño va a premios el... A. 20 % · B. 70 % · C. 100 %", size=17, gap=1)
e.head("D　PALABRAS CLAVE", 24)
e.bridge("Mit den Wörtern ausfüllen: décimo · reintegro · exento · precio anterior")
e.ex("B2", "Sätze vervollständigen", "décimo", "décimo = Zehntellos",
     "El ___ del Niño cuesta 20 euros.", instr="Ausfüllen", size=17, gap=1)
e.ex("B2", "Sätze vervollständigen", "reintegro", "reintegro = Einsatz zurück",
     "Cada ___ devuelve los 20 euros.", instr="Ausfüllen", size=17, gap=1)
e.ex("B2", "Sätze vervollständigen", "exento", "exento = steuerfrei",
     "El tercer premio está ___ de gravamen.", instr="Ausfüllen", size=17, gap=1)
e.ex("B2", "Sätze vervollständigen", "precio anterior", "precio anterior = früherer Preis",
     "La etiqueta muestra el ___ de 30 días.", instr="Ausfüllen", size=17, gap=1)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-afondo.svg")
print("P6 saved, exercises so far:", len(REG))
