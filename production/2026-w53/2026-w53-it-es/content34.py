# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA", "La Lucerna", "A2 → B1　Fenice, jazz e cinema　La Fenice, jazz y cine")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Il Capodanno in musica: da Venezia a Orvieto", 37)
f.byline("Dalla redazione de La Lucerna　Livello: A2 → B1")
f.para("A Venezia il nuovo anno comincia con la musica classica: al Teatro La Fenice il direttore d'orchestra Gianandrea Noseda dirige l'orchestra e il coro, con il soprano Asmik Grigorian e il tenore Martin Muehle. I concerti sono quattro: martedì 29 dicembre alle 20, mercoledì 30 alle 17, giovedì 31 alle 16 e venerdì 1 gennaio alle 11.15.")
f.para("Il concerto del 1 gennaio è anche in televisione: Rai 1 lo trasmette dalle 12.20. Nel programma ci sono Verdi, Puccini, Respighi e Mascagni, e alla fine, come sempre, il coro «Va, pensiero» e il brindisi della «Traviata», «Libiam ne' lieti calici»: lo stesso brindisi del cenone, ma in musica.")
f.para("E a Orvieto? Dal 30 dicembre al 3 gennaio la città ospita Umbria Jazz Winter: 85 concerti, 19 gruppi e circa 120 musicisti in cinque luoghi del centro storico. Brad Mehldau suona il pianoforte da solo le sere dell'1, 2 e 3 gennaio, e il 1 gennaio pomeriggio c'è un concerto gospel nel Duomo. Una città intera che suona per cinque giorni.")
f.para("E il cinema? Giovedì 31 dicembre esce «Rocky sono io», la storia del giovane Stallone che vuole recitare nel suo film. Venerdì 1 gennaio arrivano tre film: «Angry Birds 3» per le famiglie, «The Debut» di Jesse Eisenberg e «Werwulf», un film di paura di Robert Eggers. La classifica del fine settimana è TO-FILL.")
f.para("Un dettaglio pratico: per il concerto del 1 gennaio alla Fenice ogni persona può comprare al massimo quattro biglietti. E chi resta a casa ha due concerti in televisione la stessa mattina: la Fenice su Rai 1 dalle 12.20 e, su Rai 2 dalle 12.30, il concerto di Capodanno di Vienna.", 23.5)
f.para("A Orvieto la musica è anche per i bambini: i laboratori UJ4Kids sono gratuiti le mattine del 30 e 31 dicembre e del 2 e 3 gennaio, e la banda Funk Off suona gratis per le strade del centro. Il jazz, qui, non è solo per gli esperti: è la festa di tutta la città.", 23.5)
f.gloss("il direttore d'orchestra · il soprano · il tenore · il coro · il brindisi.")
f.head("DUE MODI DI FESTEGGIARE", 25)
f.para("Venezia o Orvieto? Alla Fenice si ascolta l'opera in teatro, in silenzio; a Orvieto si cammina per le strade con la musica jazz. Il 31 dicembre, a Orvieto, c'è anche un cenone jazz con il conto alla rovescia a mezzanotte.", 23.5)
f.head("IL CONSIGLIO", 25)
f.para("Il 31 dicembre: cenone a casa o concerto in piazza. Il 1 gennaio: la Fenice in televisione la mattina, un film nuovo il pomeriggio. Buon anno in musica!", 23.5)
f.head("E SANREMO?", 25)
f.para("La musica di febbraio è già pronta: i 25 Campioni di Sanremo 2027 sono stati annunciati l'11 dicembre e le canzoni sono nuove, ancora segrete. A pagina 5 leggiamo i nomi e i titoli: le canzoni le ascolteremo solo al Festival, dal 16 al 20 febbraio.", 23.5)
f.para("Intanto, la notte del 31 dicembre, alcuni cantanti di Sanremo sono già nelle piazze: Salmo canta a Sassari, per esempio. Prima la piazza, poi il palco dell'Ariston.", 23.5)
f.para("E per chi ama le storie: «Rocky sono io» racconta un giovane attore sconosciuto che scrive un film e vuole esserne il protagonista. È una storia vera di cinquant'anni fa: credere in un'idea, anche quando nessuno ci crede.", 23.5)
f.end_report()

ix = COLX[3]
image(p, "fenice.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "Renato Capecchi en la Fenice de Venecia en 1950: el teatro acoge los conciertos de Año Nuevo.",
              "Foto: autor desconocido — Wikimedia Commons, dominio público")
facts = ["1 gennaio, ore 11.15: il concerto della Fenice, in tv dalle 12.20.",
         "Orvieto, 30 dicembre–3 gennaio: 85 concerti jazz.",
         "1 gennaio: tre film nuovi al cinema."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "IL PROGRAMMA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? A Capodanno preferisci l'opera, il jazz o il cinema? Escribe dos frases en italiano."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　¿Y TÚ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P3 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EJERCICIOS PÁGINA 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Las respuestas están en la página 8 · Encuentra el ejercicio por su número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Lee la página 3 y elige la respuesta correcta.")
e.ex("A2", "Opción múltiple", "B", "El concierto de la Fenice del 1 de enero es a las 11.15",
     "Il concerto del 1 gennaio alla Fenice è... A. alle 16 · B. alle 11.15 · C. alle 20", size=20, gap=8)
e.ex("A2", "Opción múltiple", "C", "En Orvieto hay 85 conciertos de jazz",
     "A Orvieto i concerti jazz sono... A. 19 · B. 120 · C. 85", size=20, gap=8)
e.ex("B1", "Opción múltiple", "B", "Noseda dirige la orquesta y el coro de la Fenice",
     "Chi dirige alla Fenice? A. Brad Mehldau · B. Gianandrea Noseda · C. Marco Liorni", size=20, gap=8)
e.ex("A2", "Opción múltiple", "A", "«Rocky sono io» se estrena el 31 de diciembre",
     "«Rocky sono io» esce... A. il 31 dicembre · B. il 1 gennaio · C. il 3 gennaio", size=20, gap=8)
e.ex("B1", "Opción múltiple", "C", "«Werwulf» es una película de miedo de Robert Eggers",
     "«Werwulf» è... A. una commedia · B. un film per bambini · C. un film di paura", size=20, gap=8)
e.keep_next(260)
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("Completa con las palabras del texto. Atención: algunas palabras van en plural.")
e.para("orchestra · coro · soprano · tenore · concerto · palco", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Completa la frase", "orchestra", "Noseda dirige la orquesta de la Fenice",
     "Noseda dirige l'___ e il coro della Fenice.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "coro", "«Va, pensiero» es un coro de Verdi",
     "«Va, pensiero» è il ___ più famoso di Verdi.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "soprano", "Asmik Grigorian es la soprano",
     "Asmik Grigorian è il ___ del concerto.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "tenore", "Martin Muehle es el tenor",
     "Martin Muehle è il ___ del concerto.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "concerti", "En Orvieto hay 85 conciertos",
     "A Orvieto ci sono 85 ___ in cinque giorni.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "palco", "En febrero los cantantes suben al escenario del Ariston",
     "A febbraio i cantanti salgono sul ___ dell'Ariston.", instr="Completa", size=20, gap=8)
e.keep_next(260)
e.head("C　IL FUTURO DELLA MUSICA", 25)
e.bridge("Completa con el futuro semplice.")
e.ex("B1", "Completa la frase", "dirigerà", "dirigere al futuro: dirigerà",
     "Il 1 gennaio Noseda ___ (dirigere) alla Fenice.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "suonerà", "suonare al futuro: suonerà il pianoforte",
     "Brad Mehldau ___ (suonare) il pianoforte a Orvieto.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "usciranno", "uscire al futuro, plurale: usciranno",
     "Il 1 gennaio ___ (uscire) tre film nuovi.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "ascolteremo", "ascoltare al futuro, noi: ascolteremo",
     "Le canzoni di Sanremo le ___ (ascoltare) a febbraio.", instr="Completa", size=20, gap=8)
e.keep_next(430)
e.head("D　COSTRUISCI LE FRASI", 25)
e.bridge("Pon las palabras en el orden correcto.")
e.ex("B1", "Ordena las palabras", "Il concerto della Fenice è il 1 gennaio.", "Sujeto + verbo",
     "il concerto della Fenice / è / il 1 gennaio → ___", instr="Ordena las palabras", size=20, gap=8)
e.ex("A2", "Ordena las palabras", "A Orvieto ci sono 85 concerti.", "Lugar + ci sono",
     "a Orvieto / ci sono / 85 concerti → ___", instr="Ordena las palabras", size=20, gap=8)
e.ex("B1", "Ordena las palabras", "Tre film nuovi escono il 1 gennaio.", "Sujeto + verbo",
     "tre film nuovi / escono / il 1 gennaio → ___", instr="Ordena las palabras", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　DEPORTE", "La Lucerna", "LIVELLO B1　Sci, pallavolo e Serie A　Esquí, voleibol y Serie A")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Prima lo sci, poi la pallavolo, infine il calcio", 37)
f.byline("Dalla redazione sportiva de La Lucerna　Livello: B1")
f.para("La settimana comincia sulla neve: lunedì 28 dicembre, a Bormio, la Coppa del Mondo di sci torna sulla pista Stelvio con la discesa libera maschile, alle 11.30; martedì 29, alla stessa ora, c'è il super-G. La Stelvio è lunga 3.442 metri, con un dislivello di 1.023 metri: dopo i Giochi di Milano Cortina, la Coppa del Mondo torna a casa. I risultati sono TO-FILL.")
f.para("E la pallavolo? Martedì 29 e mercoledì 30 dicembre si giocano i quarti di finale della Coppa Italia, in gara unica: chi vince va alla Final Four di Roma, il 6 e 7 febbraio. Le partite sono Piacenza–Modena, Perugia–Monza, Trentino–Verona e Civitanova–Cisterna. Le quattro semifinaliste sono TO-FILL.")
f.para("E il calcio? La Serie A riprende sabato 2 gennaio con la 17ª giornata: la prima partita del nuovo anno è Cagliari–Genoa, alle 12.30, e la sera c'è Monza–Milan alle 20.45. Domenica 3 gennaio chiude Bologna–Juventus, alle 20.45. I risultati e la classifica sono TO-FILL.")
f.para("E il 1 gennaio? A Roma, a mezzogiorno, è atteso il tradizionale tuffo nel Tevere dal Ponte Cavour: un salto nell'acqua fredda per cominciare l'anno. È una tradizione dal 1946, ma si guarda soltanto: il fiume è freddo e la corrente è forte.")
f.para("A Bormio c'è una novità: lunedì 28 dicembre la premiazione della discesa libera è in piazza Cavour, nel centro del paese, gratis per tutti. Il vincitore riceve anche un anello speciale, la Stele della Stelvio. I biglietti per le tribune partono da 39 euro.", 23.5)
f.para("E dopo i quarti di Coppa, la pallavolo continua: sabato 2 gennaio Perugia gioca contro Milano in campionato e domenica 3 ci sono cinque partite, con Trentino–Verona per la seconda volta in quattro giorni. Nel calcio, invece, dopo la 17ª giornata si gioca subito: la 18ª è dal 5 al 7 gennaio, anche il giorno della Befana.", 23.5)
f.gloss("la discesa libera · il super-G · i quarti di finale · la gara unica · la ripresa.")
f.end_report()

bx = COLX[3]
image(p, "bormio.jpg", bx, 200, CW, 150)
cy3 = caption(p, bx, 350, CW, "Las gradas de Bormio para los Juegos de Milán-Cortina: el lunes 28 de diciembre vuelve aquí la Copa del Mundo de esquí.",
              "Foto: Dispe — Wikimedia Commons, CC0")
cb = cy3 + 24
p.rect(bx, cb, CW, 430, fill=BOX)
p.text(bx + 22, cb + 34, "LA 17ª GIORNATA DI SERIE A", 18.5, "sans", True, OLIVE)
p.text(bx + 22, cb + 58, "SABATO 2 E DOMENICA 3 GENNAIO", 18.5, "sans", True, OLIVE)
partite = [
    "Sab 12.30 — Cagliari–Genoa",
    "Sab 15.00 — Fiorentina–Lazio",
    "Sab 15.00 — Torino–Venezia",
    "Sab 18.00 — Roma–Frosinone",
    "Sab 20.45 — Monza–Milan",
    "Dom 12.30 — Inter–Sassuolo",
    "Dom 15.00 — Como–Lecce",
    "Dom 15.00 — Udinese–Atalanta",
    "Dom 18.00 — Parma–Napoli",
    "Dom 20.45 — Bologna–Juventus",
]
yy3 = cb + 78
for t in partite:
    p.text(bx + 22, yy3 + 20, t, 20, "serif", False, INK)
    yy3 += 29
p.para(bx + 22, yy3 + 12, "Dieci partite, quattro orari al giorno: risultati TO-FILL.", 17.5, "sans", False, GREY, CW - 44, 1.3)
ey3 = cb + 430 + 26
etvous = "E tu? Sci, pallavolo o calcio: qual è il tuo sport di Capodanno? Escribe dos frases."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(bx, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E TU?　¿Y TÚ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P4 col3 ends", ey3 + eh)

ty = 1140
p.text(MX, ty, "IL PROGRAMMA SPORTIVO DELLA SETTIMANA　EL DEPORTE DE LA SEMANA", 26, "sans", True, OLIVE)
rows = [
    ("LUN 28.12", "Sci, Bormio: discesa libera maschile 11.30", "Premiazione in piazza Cavour"),
    ("MAR 29.12", "Sci, Bormio: super-G 11.30", "Pallavolo: Piacenza–Modena 20.45"),
    ("MER 30.12", "Pallavolo, Coppa Italia: tre quarti di finale", "Perugia, Trentino, Civitanova"),
    ("VEN 01.01", "Roma: tuffo nel Tevere a mezzogiorno (atteso)", "Si guarda, non si imita"),
    ("SAB 02.01", "Serie A: Cagliari–Genoa 12.30, Monza–Milan 20.45", "Pallavolo: Perugia–Milano 20.30"),
    ("DOM 03.01", "Serie A: Bologna–Juventus 20.45", "Pallavolo: cinque partite"),
]
yy = ty + 16
for i, (d, m1, m2) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 58, fill=BOX if i % 2 == 0 else PAPER)
    p.text(MX + 18, yy + 27, d, 20, "sans", True, OLIVE)
    p.text(MX + 185, yy + 38, m1, 21, "serif", True, INK)
    if m2:
        p.text(MX + 1150, yy + 38, m2, 21, "serif", False, INK)
    yy += 58
p.para(MX, yy + 26, "Risultati di sci, pallavolo e Serie A: TO-FILL, da inserire dopo le gare.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EJERCICIOS PÁGINA 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Las respuestas están en la página 8 · Encuentra el ejercicio por su número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Lee la página 4 y elige la respuesta correcta.")
e.ex("B1", "Opción múltiple", "B", "El descenso libre de Bormio es el lunes 28 de diciembre",
     "La discesa libera a Bormio è... A. martedì 29 dicembre · B. lunedì 28 dicembre · C. sabato 2 gennaio", size=20, gap=8)
e.ex("B1", "Opción múltiple", "B", "La Stelvio mide 3.442 metros de largo",
     "La pista Stelvio è lunga... A. 1.023 metri · B. 3.442 metri · C. 2.000 metri", size=20, gap=8)
e.ex("B1", "Opción múltiple", "A", "El primer partido de 2027 es Cagliari–Genoa",
     "La prima partita di Serie A del 2027 è... A. Cagliari–Genoa · B. Monza–Milan · C. Bologna–Juventus", size=20, gap=8)
e.ex("B1", "Opción múltiple", "B", "Los cuartos de la Coppa Italia son el 29 y el 30 de diciembre",
     "I quarti di Coppa Italia di pallavolo sono... A. il 2 e 3 gennaio · B. il 29 e 30 dicembre · C. il 6 e 7 febbraio", size=20, gap=8)
e.ex("B1", "Opción múltiple", "A", "El salto al Tíber se espera el 1 de enero a mediodía",
     "Il tuffo nel Tevere è atteso... A. il 1 gennaio a mezzogiorno · B. il 31 dicembre a mezzanotte · C. il 6 gennaio", size=20, gap=8)
e.keep_next(520)
e.head("B　LE PAROLE", 25)
e.match_set("B1", "Relaciona las palabras",
            ["la discesa libera", "i quarti di finale", "la gara unica", "la ripresa"],
            ["un partido: quien gana avanza",
             "la carrera de esquí más rápida",
             "el campeonato vuelve tras la pausa",
             "cuatro partidos, cuatro plazas en semifinales"],
            ["b", "d", "a", "c"],
            ["discesa libera = la carrera más rápida (b)", "quarti = cuatro partidos (d)",
             "gara unica = un solo partido (a)", "ripresa = vuelve a empezar (c)"],
            instr="Relaciona con la definición")
e.head("C　I COMPARATIVI", 25)
e.bridge("Completa con el comparativo.")
e.ex("B1", "Completa la frase", "più lunga", "La Stelvio es más larga que el desnivel",
     "La pista è ___ del dislivello. (lunga)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "meno", "El super-G es menos rápido que el descenso libre",
     "Il super-G è ___ veloce della discesa libera. (poco)", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "più bella", "El partido más bonito de la jornada",
     "Per i tifosi, Bologna–Juventus è la partita ___ della giornata. (bella)", instr="Completa", size=20, gap=8)
e.ex("B2", "Completa la frase", "meglio", "bene: el comparativo irregular es meglio",
     "La squadra gioca bene. → La squadra gioca ___ (bene).", instr="Completa", size=20, gap=8)
e.head("D　IL FUTURO DELLO SPORT", 25)
e.bridge("Completa con el futuro semplice.")
e.ex("B1", "Completa la frase", "tornerà", "tornare al futuro: la Coppa tornerà a Bormio",
     "La Coppa del Mondo ___ (tornare) a Bormio lunedì 28.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "giocheranno", "giocare al futuro, loro: giocheranno",
     "Sabato 2 gennaio le squadre ___ (giocare) la 17ª giornata.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "vinceranno", "vincere al futuro, loro: vinceranno",
     "Quattro squadre ___ (vincere) i quarti di Coppa Italia.", instr="Completa", size=20, gap=8)
e.ex("B2", "Completa la frase", "ci saranno", "esserci al futuro, plurale: ci saranno",
     "Domenica 3 gennaio ___ (esserci) cinque partite di pallavolo.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "guarderemo", "guardare al futuro, noi: guarderemo",
     "Noi ___ (guardare) Bologna–Juventus domenica sera.", instr="Completa", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
