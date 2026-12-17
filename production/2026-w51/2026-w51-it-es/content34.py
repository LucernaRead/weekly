# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　CULTURA", "La Lucerna", "A2 → B1　Sanremo 2027: il cast　Sanremo 2027: el reparto")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("Sanremo 2027: venerdì 11 dicembre il cast dei Big", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: A2 → B1")
f.para("Venerdì 11 dicembre, in prima serata su Rai 1, durante «Sarà Sanremo», il direttore artistico Stefano De Martino ha annunciato i Big del Festival di Sanremo 2027, la 77ª edizione, in programma dal 16 al 20 febbraio 2027 al Teatro Ariston. Non sono 24, ma 25: la finale di Sanremo Giovani è finita in pareggio, e i vincitori sono due.")
f.para("I sei finalisti di Sanremo Giovani: Florinda con «Senza 'e te», Petit con «Sei tu», Santamarea con «Tutto questo mare dentro», Lens con «Che scemo», Nausica e l'Inganno con «Ancora», Primogenito con «Ho già le mie battaglie». La finale è finita in pareggio: Primogenito e Santamarea diventano Campioni tutti e due, insieme agli altri ventitré Big svelati la stessa sera dal direttore artistico.")
f.para("E le indiscrezioni? Annalisa, Tananai, Emma, Ghali e il ritorno dei Jalisse, a trent'anni dalla vittoria del 1997, ci sono davvero. Irama e Angelina Mango, invece, non sono nell'elenco ufficiale, arrivato venerdì 11 dicembre.")
f.para("E il vincitore? Alex Fontana, che ha vinto X Factor giovedì 3 dicembre, guarda già a Sanremo: ne parliamo a pagina 5.")
f.gloss("il direttore artistico · il finalista · l'indiscrezione · il Campione · il vincitore.")
f.head("I 25 BIG", 25)
f.para("Ecco i 25 Big con le canzoni: Salmo «Non volevo», Emma «Sempre sempre», Loredana Bertè «Primafila», Centomilacarie «Felici con poco», Gaia «Bonita», Tamango «Canzone per il festival della canzone», Annalisa «Anna ti sei fatta male», Fresh Mula «Grazie al cielo», Paola & Chiara «Dov'è l'amore?», Alfa «Milleuno», Sarah Toscano «Si vive di notte», Ghali «Utopia», California «Disinnamorarsi», Tananai «Cara killer», Emma Nolde «Faremo più paura di loro», Settembre «Forse mai, respiro», Jalisse «Dai e dai», Rose Villain «Il meteo dà sole ma io vedo solo precipitazioni all'orizzonte», 22Simba «Il vento», The Kolors «Tra di noi», Diodato «È stato bellissimo», Lumiero «Ridere», Achille Lauro «Finché esistono le stelle», e i due vincitori di Sanremo Giovani: Primogenito «Una carezza a mano chiusa» e Santamarea «Chiamami temporale».", 23.5)
f.head("IL CINEMA ITALIANO VINCE", 25)
f.para("«Succederà questa notte», il nuovo film di Nanni Moretti, con Jasmine Trinca e Louis Garrel, è uscito giovedì 3 dicembre e nel weekend 3–6 dicembre è primo per numero di spettatori: 144.028 presenze e 1.061.425 euro. Subito dietro «La notte delle fragole» di Ficarra e Picone: 142.325 presenze, ma 1.062.022 euro di incasso — prima per soldi, seconda per spettatori.", 23.5)
f.para("Dal 1º dicembre Cinetel classifica i film per presenze, non più per incassi: una novità che cambia il modo di leggere il box office.", 23.5)
f.head("ÖZPETEK GIOVEDÌ 17", 25)
f.para("Giovedì 17 dicembre esce «Nella gioia e nel dolore», il nuovo film di Ferzan Özpetek: arriva il giorno dopo il Dunesday, come controproposta italiana d'autore. Ne parliamo a pagina 1.", 23.5)
f.end_report()

# col 3: mina portrait (260x330 centred) + facts + e tu? (sequential)
ix = COLX[3]
image(p, "mina1960.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "Mina al Festival di Sanremo del 1960: Sanremo è la storia della musica italiana.",
              "Foto: autore sconosciuto — Wikimedia Commons, dominio pubblico")
facts = ["Venerdì 11 dicembre: «Sarà Sanremo», ore 21.30, Rai 1.",
         "Sanremo 2027: dal 16 al 20 febbraio, al Teatro Ariston.",
         "Giovedì 17 dicembre: Özpetek al cinema."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "IL PROGRAMMA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Quale cantante vuoi vedere a Sanremo 2027? Escribe dos frases en italiano y envíalas a la redacción."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　¿Y TÚ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EJERCICIOS PÁGINA 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Las respuestas están en la página 8 · Busca el ejercicio por su número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Lee la página 3 y elige la respuesta correcta.")
e.ex("A2", "Opción múltiple", "B", "«Sarà Sanremo» es el viernes 11 de diciembre",
     "«Sarà Sanremo» è... A. il 6 dicembre · B. l'11 dicembre · C. il 16 febbraio", size=20, gap=8)
e.ex("A2", "Opción múltiple", "A", "Los Big de Sanremo 2027 son 25",
     "I Big di Sanremo 2027 sono... A. 25 · B. 24 · C. 6", size=20, gap=8)
e.ex("B1", "Opción múltiple", "B", "Sanremo Giovani terminó en empate: dos ganadores",
     "I vincitori di Sanremo Giovani sono... A. uno · B. due · C. sei", size=20, gap=8)
e.ex("A2", "Opción múltiple", "A", "Sanremo 2027 se celebra del 16 al 20 de febrero",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=20, gap=8)
e.ex("B1", "Opción múltiple", "C", "«Succederà questa notte» es una película de Nanni Moretti",
     "«Succederà questa notte» è un film di... A. Özpetek · B. Ficarra e Picone · C. Nanni Moretti", size=20, gap=8)
e.keep_next(260)  # B head + bridge + word box + first ex must stay in one column
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("Completa con palabras del texto. Atención: algunas palabras van en plural.")
e.para("direttore · finalista · vincitore · indiscrezione · Campione · presenze", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Completa la frase", "direttore", "El director artístico es Stefano De Martino",
     "Stefano De Martino è il ___ artistico di Sanremo.", instr="Completa la frase", size=20, gap=8)
e.ex("A2", "Completa la frase", "finalisti", "finalisti = los seis jóvenes en competición",
     "I sei ___ di Sanremo Giovani aspettano la finale.", instr="Completa la frase", size=20, gap=8)
e.ex("B1", "Completa la frase", "vincitore", "vincitore = quien gana la final",
     "Il ___ di Sanremo Giovani diventa Campione.", instr="Completa la frase", size=20, gap=8)
e.ex("B1", "Completa la frase", "indiscrezioni", "indiscrezioni = rumores no oficiales sobre los nombres",
     "Prima dell'elenco ufficiale, i nomi dei Big erano solo ___.", instr="Completa la frase", size=20, gap=8)
e.ex("B1", "Completa la frase", "Campione", "Campione = quien gana el Festival",
     "Chi vince Sanremo diventa ___ del Festival.", instr="Completa la frase", size=20, gap=8)
e.ex("B1", "Completa la frase", "presenze", "presenze = los espectadores en sala",
     "Il film di Moretti è primo per ___: 144.028 spettatori.", instr="Completa la frase", size=20, gap=8)
e.keep_next(260)  # C head + bridge + first ex must stay in one column
e.head("C　I DUE PASSATI", 25)
e.bridge("Completa con el passato prossimo.")
e.ex("B1", "Completa la frase", "è uscito", "uscire al passato prossimo: è uscito",
     "Il film di Moretti ___ (uscire) giovedì 3 dicembre.", instr="Completa la frase", size=20, gap=8)
e.ex("B1", "Completa la frase", "ha cambiato", "cambiare al passato prossimo: ha cambiato",
     "Cinetel ___ (cambiare) la classifica dal 1º dicembre.", instr="Completa la frase", size=20, gap=8)
e.ex("B1", "Completa la frase", "hanno vinto", "vincere al passato prossimo: hanno vinto",
     "I Jalisse ___ (vincere) Sanremo nel 1997.", instr="Completa la frase", size=20, gap=8)
e.ex("B1", "Completa la frase", "è stato", "essere al passato prossimo: è stato primo",
     "Il film di Moretti ___ (essere) primo nel weekend 3–6 dicembre.", instr="Completa la frase", size=20, gap=8)
e.head("D　COSTRUISCI LE FRASI", 25)
e.bridge("Pon las palabras en el orden correcto.")
e.ex("B1", "Forma frases", "Sanremo 2027 si tiene dal 16 al 20 febbraio.", "Soggetto + verbo",
     "Sanremo 2027 / si tiene / dal 16 al 20 febbraio → ___", instr="Forma frases", size=20, gap=8)
e.ex("A2", "Forma frases", "I vincitori diventano Campioni.", "Soggetto + verbo",
     "i vincitori / diventano / Campioni → ___", instr="Forma frases", size=20, gap=8)
e.ex("B1", "Forma frases", "Il film di Moretti è primo per presenze.", "Soggetto + verbo + complemento",
     "il film di Moretti / è / primo per presenze → ___", instr="Forma frases", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　DEPORTE", "La Lucerna", "LIVELLO B1　Serie A: la 14ª giornata　Serie A: la 14.ª jornada")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("La 14ª giornata: la Lazio resta prima", 37)
f.byline("Dalla redazione sportiva de La Lucerna　Livello di lettura: B1")
f.para("La 14ª giornata regala gol e spettacolo: otto partite giocate, dal 4 al 6 dicembre. La Lazio pareggia 2–2 con l'Atalanta e resta capolista con 36 punti. La Roma perde 1–0 a Bologna e resta a 33 punti: finisce la sua serie di 13 partite senza sconfitte, e la Lazio resta l'unica squadra imbattuta del campionato.")
f.para("Gli altri: Monza–Como 2–0, Frosinone–Inter 4–4 — otto gol in una partita! —, Napoli–Lecce 0–1, Genoa–Torino 2–2, Juventus–Udinese 4–0, Milan–Parma 1–0. Lunedì 7 dicembre, nei posticipi: Venezia–Sassuolo 2–1 e Fiorentina–Cagliari 3–1.")
f.para("I gol del weekend: a Roma l'Atalanta va avanti 2–0 con Kessié su rigore e Krstović, poi la Lazio pareggia con Floriani Mussolini e Zaccagni; a Frosinone l'Inter rimonta da 4–1 a 4–4: Pio Esposito segna il 4–2 e il 4–4, Luis Henrique il 4–3. E domenica 13 dicembre c'è il derby: Lazio–Roma alle 12.30, allo Stadio Olimpico.")
f.para("E la 15ª giornata, dall'11 al 14 dicembre? Nel derby di domenica 13 dicembre la Lazio batte la Roma 2–1 e vola a 39 punti, cinque sopra Inter e Milan, fermate sul 3–3 dal Torino e sull'1–1 a Napoli. Gli altri risultati: Udinese–Frosinone 2–3, Cagliari–Venezia 0–0, Lecce–Sassuolo 0–1, Como–Bologna 2–1, Parma–Fiorentina 1–0, Atalanta–Genoa 3–0 e la sorpresa Juventus–Monza 1–2. E la 16ª giornata? Dal 18 al 20 dicembre: sabato 19 dicembre Roma–Juventus alle 20.45, domenica 20 dicembre Atalanta–Napoli alle 20.45.")
f.para("E in Coppa Italia? Martedì 15 dicembre Bologna–Palermo, mercoledì 16 dicembre Napoli–Fiorentina, alle 21.00: gara secca, chi vince va ai quarti; in caso di parità, direttamente ai rigori. E in Champions? La 6ª giornata, l'8 e il 9 dicembre: Roma–Sporting 0–0, Napoli–Club Brugge 2–1, Real Betis–Como 0–0, Borussia Dortmund–Inter 2–1. In classifica il Como è quarto con 13 punti, l'Inter 13ª con 9, il Napoli 25º con 7 e la Roma 29ª con 6.")
f.gloss("la capolista · l'imbattuta · la rimonta · il pareggio · i rigori.")
f.end_report()

# col 3: stadio image + classifica + e tu? (sequential)
bx = COLX[3]
image(p, "stadio.jpg", bx, 200, CW, 110)
cy3 = caption(p, bx, 310, CW, "Lo Stadio Olimpico di Roma: domenica 13 dicembre c'è il derby Lazio–Roma, alle 12.30.",
              "Foto: Wikimedia Commons — dominio pubblico")
cb = cy3 + 24
p.rect(bx, cb, CW, 470, fill=BOX)
p.text(bx + 22, cb + 40, "LA CLASSIFICA　DOPO 14 GIORNATE", 18.5, "sans", True, OLIVE)
classifica = [
    "1. Lazio — 36 punti",
    "2. Roma — 33 punti",
    "3. Inter — 33 punti",
    "4. Milan — 33 punti",
    "5. Como — 29 punti",
    "6. Frosinone — 24 punti",
    "7. Juventus — 24 punti",
]
yy3 = cb + 78
for t in classifica:
    p.text(bx + 22, yy3 + 21, t, 21, "serif", False, INK)
    yy3 += 44  # 7 rows now: 54.4px steps overflowed the 470 box + note into the E TU? box
p.para(bx + 22, yy3 + 14, "Dopo la 14ª giornata completa: Fiorentina 12 punti, Venezia 10 — fuori dalla zona retrocessione —, Sassuolo 9.", 19, "sans", False, GREY, CW - 44, 1.35)
ey3 = cb + 470 + 26
etvous = "E tu? Quale partita guardi domenica 13 dicembre? Escribe dos frases en italiano."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(bx, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E TU?　¿Y TÚ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P4 col3 ends", ey3 + eh)

# ---- schedule table (full width, compact) ----
ty = 1140
p.text(MX, ty, "IL PROGRAMMA DELLA 15ª GIORNATA　EL PROGRAMA DE LA 15.ª JORNADA (11–14 DE DICIEMBRE)", 26, "sans", True, OLIVE)
rows = [
    ("VEN 11.12", "Udinese – Frosinone 2–3", ""),
    ("SAB 12.12", "Cagliari – Venezia 0–0", "Lecce – Sassuolo 0–1"),
    ("SAB 12.12", "Como – Bologna 2–1", ""),
    ("DOM 13.12", "Lazio – Roma 2–1", "Inter – Torino 3–3"),
    ("DOM 13.12", "Parma – Fiorentina 1–0", "Napoli – Milan 1–1"),
    ("LUN 14.12", "Atalanta – Genoa 3–0", "Juventus – Monza 1–2"),
]
yy = ty + 16
for i, (d, m1, m2) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 58, fill=BOX if i % 2 == 0 else PAPER)
    p.text(MX + 18, yy + 27, d, 20, "sans", True, OLIVE)
    p.text(MX + 185, yy + 38, m1, 21, "serif", True, INK)
    if m2:
        p.text(MX + 700, yy + 38, m2, 21, "serif", False, INK)
    yy += 58
p.para(MX, yy + 26, "La 15ª giornata si è giocata dall'11 al 14 dicembre: nel derby di domenica 13 dicembre la Lazio ha battuto la Roma 2–1.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EJERCICIOS PÁGINA 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Las respuestas están en la página 8 · Busca el ejercicio por su número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Lee la página 4 y elige la respuesta correcta.")
e.ex("B1", "Opción múltiple", "B", "La Lazio tiene 36 puntos",
     "La Lazio ha... A. 33 punti · B. 36 punti · C. 35 punti", size=20, gap=8)
e.ex("B1", "Opción múltiple", "B", "Bologna–Roma termina 1–0",
     "Bologna–Roma finisce... A. 0–0 · B. 1–0 · C. 2–2", size=20, gap=8)
e.ex("B1", "Opción múltiple", "A", "Frosinone–Inter termina 4–4",
     "Frosinone–Inter finisce... A. 4–4 · B. 0–0 · C. 1–5", size=20, gap=8)
e.ex("B1", "Opción múltiple", "B", "El derbi es el domingo 13 de diciembre a las 12.30",
     "Il derby Lazio–Roma è... A. sabato 12 dicembre · B. domenica 13 dicembre · C. lunedì 14 dicembre", size=20, gap=8)
e.ex("B1", "Opción múltiple", "A", "Roma–Juventus es el sábado 19 de diciembre",
     "Roma–Juventus è... A. sabato 19 dicembre · B. domenica 20 dicembre · C. venerdì 18 dicembre", size=20, gap=8)
e.keep_next(520)  # B head must stay with its match_set block
e.head("B　LE PAROLE", 25)
e.match_set("B1", "Relaciona las palabras",
            ["la capolista", "l'imbattuta", "il pareggio", "la rimonta"],
            ["la squadra che non ha mai perso",
             "la prima in classifica, la squadra in vetta",
             "il recupero di una squadra che va sotto",
             "il risultato di parità, 2–2"],
            ["b", "a", "d", "c"],
            ["capolista = primera en la clasificación (b)", "imbattuta = nunca ha perdido (a)", "pareggio = un empate (d)", "rimonta = la remontada (c)"],
            instr="Relaciona las palabras")
e.head("C　I COMPARATIVI", 25)
e.bridge("Completa con el comparativo (mira la clasificación).")
e.ex("B1", "Completa la frase", "più", "La Lazio (36) tiene más puntos que la Roma (33)",
     "La Lazio ha ___ punti della Roma. (molti)", instr="Completa la frase", size=20, gap=8)
e.ex("B1", "Completa la frase", "meno", "La Juventus (24) tiene menos puntos que el Como (29)",
     "La Juventus ha ___ punti del Como. (pochi)", instr="Completa la frase", size=20, gap=8)
e.ex("B1", "Completa la frase", "più bella", "Frosinone–Inter es el mejor partido de la jornada",
     "Per i tifosi, Frosinone–Inter è la partita ___ della giornata. (bella)", instr="Completa la frase", size=20, gap=8)
e.ex("B2", "Completa la frase", "meglio", "bene: el comparativo irregular es meglio",
     "La Lazio gioca bene. → La Lazio gioca ___ (bene).", instr="Completa la frase", size=20, gap=8)
e.head("D　IL PASSATO DELLO SPORT", 25)
e.bridge("Completa con el passato prossimo.")
e.ex("B1", "Completa la frase", "ha pareggiato", "pareggiare: la Lazio ha pareggiato 2–2 con l'Atalanta",
     "La Lazio ___ (pareggiare) 2–2 con l'Atalanta.", instr="Completa la frase", size=20, gap=8)
e.ex("B1", "Completa la frase", "ha perso", "perdere: la Roma ha perso 1–0 a Bologna",
     "La Roma ___ (perdere) 1–0 a Bologna.", instr="Completa la frase", size=20, gap=8)
e.ex("B1", "Completa la frase", "ha vinto", "vincere: la Juventus ha vinto 4–0 con l'Udinese",
     "La Juventus ___ (vincere) 4–0 con l'Udinese.", instr="Completa la frase", size=20, gap=8)
e.ex("B2", "Completa la frase", "sono arrivati", "arrivare con essere, plurale: sono arrivati",
     "I tifosi ___ (arrivare) allo stadio alle cinque.", instr="Completa la frase", size=20, gap=8)
e.ex("B1", "Completa la frase", "abbiamo guardato", "guardare con avere: abbiamo guardato",
     "Noi ___ (guardare) la partita in televisione.", instr="Completa la frase", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
