# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PRIMA PAGINA (A2) =================
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL. 10　DECIMA EDIZIONE", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "OGNI SETTIMANA IN ITALIANO　CADA SEMANA", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SETTIMANA DAL 28 DICEMBRE 2026 AL 3 GENNAIO 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SEMANARIO ITALIANO　VOL.10　CAPODANNO　CENONE　SERIE A", 36, "serif", True, OLIVE, anchor="middle", spacing=8.5)
p.text(975, 372, "TEXTOS EN ITALIANO　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "GIOVEDÌ 31 DICEMBRE: CAPODANNO IN PIAZZA!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Concerti in piazza, brindisi a mezzanotte e il conto alla rovescia in tutta Italia.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "A mezzanotte", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "In diretta su Rai 1 da Palermo", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "LA NOTIZIA　EN PORTADA", 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Capodanno in piazza: l'Italia conta alla rovescia", 44, "serif", True, INK, 1388, 1.2)
p.text(MX, hy + 28, "Dalla redazione de La Lucerna　Livello: A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Giovedì 31 dicembre l'Italia festeggia il Capodanno in piazza. A Palermo la Rai trasmette in diretta «L'anno che verrà», con Marco Liorni. Lo spettacolo è in piazza Ruggero Settimo, davanti al Teatro Politeama.")
f.para("Ogni città ha il suo concerto: a Napoli, in piazza del Plebiscito, cantano Marco Mengoni e Angelina Mango; a Roma, al Circo Massimo, ci sono Fiorella Mannoia, Mannarino, Noemi e Gigi D'Agostino; a Genova canta Max Pezzali e a Sassari ci sono Zucchero e Salmo. A Bologna, in piazza Maggiore, a mezzanotte si brucia il Vecchione per dire addio al 2026.")
f.para("Attenzione, però: a Milano, in piazza del Duomo, l'ingresso è gratuito ma serve la prenotazione, e i posti sono 20.000. A Torino la festa è al chiuso, all'Inalpi Arena, con Emma e Ditonellapiaga: ingresso gratuito con prenotazione e cauzione di 5 euro. E in televisione c'è la sfida: Canale 5 trasmette da Alghero, in Sardegna.")
f.para("E venerdì 1 gennaio? È Capodanno, giorno di festa: pranzo in famiglia, il concerto della Fenice in televisione e, a Roma, il tradizionale tuffo nel Tevere a mezzogiorno. Buon anno da La Lucerna!")
f.bridge("Nota — il conto alla rovescia: diez, nueve, ocho... hasta medianoche. Il cenone: la gran cena del 31 de diciembre.")
f.head("CHI CANTA A PALERMO?", 25)
f.para("A Palermo il programma completo dello spettacolo Rai è TO-FILL: a metà dicembre la Rai non aveva ancora annunciato tutti i cantanti. Anche il pubblico nelle piazze e gli ascolti tv sono TO-FILL.", 23.5)
f.para("Per chi resta a casa, la sera comincia con il cenone: lenticchie e cotechino per la fortuna, poi il brindisi con lo spumante a mezzanotte. A pagina 2 i costi e i viaggi.", 23.5)
f.box("LA SETTIMANA IN CIFRE", [
    ("31 — dicembre, giovedì: Capodanno in piazza", "serif", False, INK, 20.5, 1.35),
    ("20.000 — i posti gratuiti con prenotazione a Milano", "serif", False, INK, 20.5, 1.35),
    ("1 — gennaio, venerdì: Capodanno, giorno di festa", "serif", False, INK, 20.5, 1.35),
    ("2 — gennaio: la Serie A riprende con la 17ª giornata", "serif", False, INK, 20.5, 1.35),
], tsize=17.5)
f.head("ADESSO TU　AHORA TÚ", 25)
f.ex("A2", "Completa la frase", "31", "La fiesta de Año Nuevo es el 31 de diciembre",
     "La festa in piazza è giovedì ___ dicembre.", size=20, gap=7)
f.ex("A2", "Completa la frase", "Palermo", "La Rai transmite desde Palermo",
     "La Rai trasmette in diretta da ___.", size=20, gap=7)
f.ex("A2", "Completa la frase", "Marco Liorni", "Marco Liorni presenta el espectáculo de la Rai",
     "Lo spettacolo «L'anno che verrà» è presentato da ___.", size=20, gap=7)
f.ex("A2", "Completa la frase", "prenotazione", "En Milán hace falta reservar",
     "A Milano l'ingresso è gratuito, ma serve la ___.", size=20, gap=7)
f.ex("A2", "Completa la frase", "20.000", "En Milán hay 20.000 plazas",
     "In piazza del Duomo i posti sono ___.", size=20, gap=7)
f.ex("B1", "Completa la frase", "Vecchione", "En Bolonia se quema el Vecchione",
     "A Bologna a mezzanotte si brucia il ___.", size=20, gap=7)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "LA SETTIMANA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "GIORNO PER GIORNO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Qué pasa, día a día", 19, "sans", False, GREY)
sett = [
    "LUN 28 — Sci: discesa libera a Bormio, sulla Stelvio, alle 11.30.",
    "MAR 29 — Sci: super-G a Bormio; pallavolo, Coppa Italia.",
    "MER 30 — Pallavolo: quarti di Coppa; a Orvieto comincia Umbria Jazz Winter.",
    "GIO 31 — San Silvestro: cenone, concerti in piazza, brindisi a mezzanotte.",
    "VEN 1 — Capodanno: concerto della Fenice e tre film nuovi al cinema.",
    "SAB 2 — Serie A: si ricomincia! Cagliari–Genoa alle 12.30.",
    "DOM 3 — Serie A: Bologna–Juventus alle 20.45 chiude la giornata.",
]
byy = gy + 148
for t in sett:
    byy = p.para(gx + 22, byy + 12, t, 19, "serif", False, INK, gw - 44, 1.36) + 2
byy = p.para(gx + 22, byy + 12, "Las fechas y los horarios pueden cambiar.", 18.5, "sans", False, GREY, gw - 44, 1.36) + 4
print("P1 settimana ends", byy)

sy = 1312
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "IN QUESTO NUMERO", 24, "sans", True, OLIVE)
som = [
    ("Pag. 2", "Il cenone e i viaggi", "A2"),
    ("Pag. 3", "Fenice, jazz e cinema", "A2→B1"),
    ("Pag. 4", "Sport: sci, Serie A, volley", "B1"),
    ("Pag. 5", "Giovani: Sanremo e desideri", "B1"),
    ("Pag. 6", "La manovra e i numeri", "B2"),
    ("Pag. 7", "Frasi della settimana", "A2→B2"),
    ("Pag. 8", "Esercizi e risposte", "tutti"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 104, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = 1652
p.text(gx, my + 24, "LA PAROLA DELLA SETTIMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "« il brindisi » : a mezzanotte si alza il bicchiere e si dice «Buon anno!»", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "Jueves 31 de diciembre, en la plaza o en casa: el brindisi es para todos.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1864, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "politeama.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "El Teatro Politeama de Palermo en una foto antigua: el jueves 31 de diciembre, la plaza ante el teatro acoge el espectáculo de la Rai.",
        "Foto: Giuseppe Damiani Almeyda — Wikimedia Commons, dominio público")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-cenone")
f2.head("IL CENONE IN CIFRE", 25)
f2.para("Quanto costa la cena del 31 dicembre? Secondo Federconsumatori, il cenone classico costa 57,78 euro a persona. A pagina 2 la spesa, le lenticchie e i viaggi di 10 milioni di italiani.", 22.5)
f2.para("Il consiglio: prenotate presto, in piazza e a tavola!", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN BREVE　EN BREVE", 24, "sans", True, OLIVE)
brefs = [
    ("SCI", "Lunes 28 y martes 29 de diciembre, la Copa del Mundo vuelve a Bormio. (Página 4)"),
    ("MANOVRA", "El Senado debe aprobar la ley antes del 31 de diciembre. (Página 6)"),
    ("SANREMO", "25 cantantes, 25 canciones nuevas: en febrero, el Festival. (Página 5)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.30) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ LAMPO　QUIZ RELÁMPAGO", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lee la primera página y elige la respuesta correcta　Respuestas en la página 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "Opción múltiple", "B", "La fiesta en la plaza es el jueves 31 de diciembre",
      "Il Capodanno in piazza è... A. mercoledì 30 dicembre · B. giovedì 31 dicembre · C. venerdì 1 gennaio", size=21)
qf.ex("A2", "Opción múltiple", "A", "La Rai transmite desde Palermo",
      "La Rai trasmette da... A. Palermo · B. Alghero · C. Milano", size=21)
qf.ex("A2", "Opción múltiple", "C", "El Año Nuevo es el viernes 1 de enero",
      "Il 1 gennaio quest'anno è... A. giovedì · B. sabato · C. venerdì", size=21)
qf.ex("A2", "Opción múltiple", "A", "La Serie A vuelve el 2 de enero",
      "La Serie A riprende... A. il 2 gennaio · B. il 31 dicembre · C. il 6 gennaio", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-prima.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VITA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VITA　VIDA COTIDIANA", "La Lucerna", "LIVELLO A2　Il cenone e i viaggi　El cenone y los viajes")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Lenticchie per la fortuna, conti a tavola", 37)
f.byline("Dalla redazione de La Lucerna　Livello: A2")
f.para("Giovedì 31 dicembre, a cena, in Italia non mancano mai le lenticchie: sono piccole e rotonde come monete, e la tradizione dice che portano fortuna e soldi nel nuovo anno. Con le lenticchie si mangia il cotechino, e a mezzanotte si brinda con lo spumante.")
f.para("Ma quanto costa il cenone? Secondo l'Osservatorio Nazionale Federconsumatori, il menu classico costa in media 57,78 euro a persona, quasi come l'anno scorso; il menu economico costa 33,27 euro. E il 32,5% delle famiglie taglia almeno una portata: una cena più semplice, ma con le lenticchie di sempre.")
f.para("E i viaggi? Secondo Tecnè per Federalberghi, per tutte le feste, da Natale all'Epifania, partono 19 milioni di italiani e il 91% resta in Italia. Per il solo Capodanno partono in 10 milioni; chi viaggia solo per Capodanno sono 4,53 milioni, e 3,94 milioni restano in Italia. Spesa media: 679 euro a persona, per circa 4,5 notti.")
f.para("E i botti? In molte città i sindaci li vietano: a Treviso, per esempio, il divieto va dal 30 dicembre al 7 gennaio, con multe da 25 a 500 euro. Le ragioni sono gli animali, le persone fragili e l'aria pulita. In piazza, invece, ci sono la musica e le luci ufficiali: la festa è la stessa, senza pericoli.")
f.head("SALDI E BEFANA", 25)
f.para("Sabato 2 gennaio in Valle d'Aosta cominciano i saldi invernali; nella maggior parte delle regioni si comincia martedì 5 gennaio. E mercoledì 6 gennaio è l'Epifania, la festa della Befana: i bambini trovano dolci nella calza e la Lotteria Italia assegna il primo premio da 5 milioni di euro.", 23.5)
f.para("Attenzione: i saldi non cominciano lo stesso giorno in tutta Italia. Ogni regione decide la sua data: controllate sempre il calendario della vostra città.", 23.5)
f.bridge("Nota — la portata: un plato de la cena, por ejemplo el primero o el segundo. I botti: los petardos y fuegos artificiales privados.")
f.box("LA FRASE PER RICORDARE", [
    ("«Lenticchie a Capodanno, soldi tutto l'anno»: è il proverbio della tavola italiana.", "serif", False, INK, 21.5, 1.4),
], tsize=21.5)
f.para("E i buoni propositi? A Capodanno tutti promettono: più sport, meno telefono, più libri in italiano. A pagina 5 leggiamo che cosa desiderano davvero i giovani italiani per il 2027.", 23.5)
f.para("Il consiglio della redazione? Per il cenone: una lista della spesa, le lenticchie in tavola e un brindisi semplice. La fortuna, forse, non viene dalle lenticchie: viene dal tempo con le persone che amiamo.", 23.5)
f.para("E che cosa si mangia, esattamente? Il menu classico del cenone ha antipasti, un primo, il cotechino con le lenticchie e il dolce, con lo spumante per il brindisi. Il menu economico ha le stesse lenticchie, ma piatti più semplici e meno portate.", 23.5)
f.para("E dove vanno? Tra chi parte solo per Capodanno e resta in Italia, il 33,5% sceglie la montagna e il 27,3% le città d'arte. In automobile parte il 64% dei viaggiatori, in treno solo il 3,7%. In media si resta fuori 4,5 notti: una piccola vacanza, non solo una notte.", 23.5)
f.para("E chi non parte? Molti restano a casa perché i soldi non bastano: secondo l'indagine, il 38,3% di chi non viaggia dice che è una questione di denaro. Per loro il cenone in famiglia e la musica in piazza sono la festa più bella.", 23.5)
f.gloss("le lenticchie · il cotechino · la portata · i botti · i saldi · la calza.")
f.end_report()

ix = COLX[3]
image(p, "spumante.jpg", ix, 200, CW, 270)
cy3 = caption(p, ix, 470, CW, "Un dulce y una copa de Asti spumante: a medianoche del 31 de diciembre se brinda por el año nuevo.",
              "Foto: autor desconocido — Wikimedia Commons, dominio público")
facts = ["57,78 euro: il cenone classico a persona (Federconsumatori).",
         "10 milioni: gli italiani in viaggio per Capodanno (Federalberghi).",
         "6 gennaio: l'Epifania, la festa della Befana."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LO SAPEVI?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Dove festeggi il Capodanno? Escribe dos frases en italiano y envíalas a la redacción: las mejores saldrán en el VOL.11 (página 7, «Lettere dei lettori»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　¿Y TÚ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P2 col3 ends", ey3 + eh)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "I PONTI DEL 2027: LA PRIMA LEZIONE È IL CALENDARIO", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Dal 1 al 6 gennaio", 20, "sans", False, GREY, anchor="end")
p.para(MX, dy + 72, "Venerdì 1 gennaio è festa: con sabato 2 e domenica 3 sono tre giorni di riposo. E mercoledì 6 gennaio è l'Epifania: chi chiede due giorni di ferie, lunedì 4 e martedì 5, resta a casa sei giorni. In Italia questo si chiama «fare il ponte».", 22.5, "serif", False, INK, RIGHT - MX, 1.45)
p.para(MX, dy + 196, "Nel 2027 cinque feste cadono nel fine settimana, ma il 4 ottobre, San Francesco d'Assisi, è un lunedì: un nuovo ponte d'autunno. La prima lezione dell'anno, in Italia, è leggere il calendario!", 21, "serif", False, INK, RIGHT - MX, 1.45)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EJERCICIOS PÁGINA 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Las respuestas están en la página 8 · Encuentra el ejercicio por su número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　I NUMERI DEL CENONE", 25)
e.bridge("Completa las frases con los números del texto.")
e.ex("A2", "Completa la frase", "57,78", "El cenone clásico cuesta 57,78 euros por persona",
     "Il cenone classico costa ___ euro a persona.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "33,27", "El menú económico cuesta 33,27 euros",
     "Il menu economico costa ___ euro a persona.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "10", "Por Año Nuevo viajan 10 millones de italianos",
     "Per Capodanno partono ___ milioni di italiani.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "91", "El 91% de quienes viajan en fiestas se queda en Italia",
     "Il ___% di chi parte per tutte le feste resta in Italia.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "6", "La Epifanía es el 6 de enero",
     "L'Epifania è mercoledì ___ gennaio.", instr="Completa", size=20, gap=8)
e.keep_next(200)
e.head("B　IL PRESENTE", 25)
e.bridge("Completa con el verbo en presente.")
e.ex("A2", "Completa la frase", "mangiamo", "mangiare: noi mangiamo le lenticchie",
     "A Capodanno noi ___ (mangiare) le lenticchie.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "costa", "costare: il cenone costa 57,78 euro",
     "Il cenone classico ___ (costare) 57,78 euro.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "partono", "partire: 10 milioni di italiani partono",
     "Per Capodanno ___ (partire) 10 milioni di italiani.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "brindiamo", "brindare: a mezzanotte brindiamo",
     "A mezzanotte noi ___ (brindare) con lo spumante.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "cominciano", "cominciare: i saldi cominciano il 5 gennaio",
     "In molte regioni i saldi ___ (cominciare) il 5 gennaio.", instr="Completa", size=20, gap=8)
e.keep_next(200)
e.head("C　COMPRENSIONE", 25)
e.bridge("Lee la página 2 y elige la respuesta correcta.")
e.ex("A2", "Opción múltiple", "B", "Las lentejas traen suerte y dinero",
     "Le lenticchie a Capodanno portano... A. la pioggia · B. fortuna e soldi · C. il freddo", size=20, gap=8)
e.ex("A2", "Opción múltiple", "A", "En Treviso, botti prohibidos del 30 de diciembre al 7 de enero",
     "A Treviso i botti sono vietati... A. dal 30 dicembre al 7 gennaio · B. solo il 25 dicembre · C. mai", size=20, gap=8)
e.ex("A2", "Opción múltiple", "B", "Las rebajas en el Valle de Aosta empiezan el 2 de enero",
     "In Valle d'Aosta i saldi cominciano... A. il 5 gennaio · B. il 2 gennaio · C. il 6 gennaio", size=20, gap=8)
e.ex("B1", "Opción múltiple", "A", "Con dos días libres te quedas en casa seis días",
     "Chi chiede ferie il 4 e il 5 gennaio resta a casa... A. sei giorni · B. tre giorni · C. due giorni", size=20, gap=8)
e.keep_next(520)
e.head("D　LE PAROLE DEL CAPODANNO", 22)
e.match_set("A2", "Relaciona las palabras",
            ["le lenticchie", "il cenone", "i botti", "il ponte"],
            ["la gran cena del 31 de diciembre",
             "pequeñas y redondas como monedas",
             "dos días libres, seis días en casa",
             "petardos prohibidos en muchas ciudades"],
            ["b", "a", "d", "c"],
            ["lenticchie = como monedas (b)", "cenone = cena del 31 de diciembre (a)",
             "botti = petardos prohibidos (d)", "ponte = días libres entre dos fiestas (c)"],
            instr="Relaciona con la definición")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vita.svg")
print("P2 saved, exercises so far:", len(REG))
