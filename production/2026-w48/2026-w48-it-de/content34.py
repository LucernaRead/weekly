# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-it-de/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURA (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURA　KULTUR", "La Lucerna", "A2 → B1　BookCity e la Luna　BookCity und der Mond")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P3-main")
f.title("BookCity apre i libri: sette giorni con la Luna", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: A2 → B1")
f.para("Lunedì 23 novembre, alle 20, al Teatro Dal Verme di Milano, apre BookCity, la festa dei libri e della lettura: la quindicesima edizione, dal 23 al 29 novembre, con il tema «Il senno sulla Luna», ispirato all'Orlando furioso di Ludovico Ariosto: sette giorni di libri, ragioni e follie, con 1.360 eventi, 2.487 protagonisti e 1.164 libri presentati, in 443 sedi.")
f.para("L'apertura è con lo scrittore statunitense Colson Whitehead, due volte vincitore del Premio Pulitzer, in dialogo con Francesco Costa. Il sindaco Giuseppe Sala gli consegna il Sigillo della Città. Il programma, per la prima volta, è curato da uno scrittore: Marco Balzano.")
f.para("La settimana è piena di incontri: martedì 24 novembre Daniel Pennac, mercoledì 25 novembre l'astronauta Samantha Cristoforetti, giovedì 26 novembre Milena Gabanelli e poi Fabio Volo al Castello Sforzesco. Mercoledì 25 novembre, per la Giornata contro la violenza sulle donne, BookCity propone un palinsesto speciale.")
f.para("La chiusura è domenica 29 novembre, alle 20, al Teatro Franco Parenti: Samantha Harvey, vincitrice del Booker Prize 2024, e Paolo Giordano parlano di scienza e letteratura, «Dallo spazio profondo al cuore della Terra». E per chi legge in italiano, BookCity è anche una scuola: ogni incontro è una lezione di lingua viva.")
f.gloss("il senno, die Vernunft · la follia, der Wahnsinn · il protagonista, Protagonist / Gast · il curatore, Kurator · l'incontro, das Treffen.")
f.head("IL SENNO SULLA LUNA", 25)
f.para("Nell'Orlando furioso, Astolfo vola sulla Luna per recuperare il senno perduto di Orlando, custodito in un'ampolla. La Luna, per Ariosto, è il luogo dove finiscono le cose perdute sulla Terra: il senno, il tempo, le speranze. BookCity prende questa immagine e la fa diventare una settimana di libri: leggere è un modo per ritrovare il senno.", 23.5)
f.end_report()

# col 3: ariosto portrait (260x330 centred) + facts + e tu? (sequential)
ix = COLX[3]
image(p, "ariosto.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "Ludovico Ariosto, l'autore dell'Orlando furioso: il tema di BookCity viene da lui.",
              "Foto: Dosso Dossi — Wikimedia Commons, dominio pubblico")
facts = ["Lunedì 23, ore 20: apertura con Colson Whitehead, Teatro Dal Verme.",
         "Mercoledì 25, ore 20: Samantha Cristoforetti al Museo della Scienza.",
         "Domenica 29, ore 20: chiusura con Samantha Harvey e Paolo Giordano."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "IL PROGRAMMA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Quale libro porti a BookCity? Scrivi due frasi in italiano e mandale alla redazione."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Welches Buch nimmst du zur BookCity mit? Schreib zwei Sätze und schick sie ein.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　UND DU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Welches Buch nimmst du zur BookCity mit? Schreib zwei Sätze und schick sie ein.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P3 col3 ends", ey3 + eh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　ÜBUNGEN SEITE 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Die Stufen sind gemischt — Antworten nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Lies den Artikel auf Seite 3 und wähle die richtige Antwort.")
e.ex("A2", "Mehrfachauswahl", "B", "BookCity eröffnet am 23. November",
     "BookCity apre... A. il 22 novembre · B. il 23 novembre · C. il 29 novembre", size=20, gap=8)
e.ex("A2", "Mehrfachauswahl", "C", "BookCity ist in seiner 15. Ausgabe",
     "BookCity è alla sua... A. 14ª edizione · B. 32ª edizione · C. 15ª edizione", size=20, gap=8)
e.ex("A2", "Mehrfachauswahl", "B", "Das diesjährige Motto stammt von Ariosto",
     "Il tema viene da... A. Dante · B. Ariosto · C. Manzoni", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "A", "Kurator dieser Ausgabe ist Marco Balzano",
     "Il curatore del programma è... A. Marco Balzano · B. Francesco Costa · C. Giuseppe Sala", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "B", "Schluss ist am 29. November",
     "La chiusura è... A. il 28 novembre · B. il 29 novembre · C. il 30 novembre", size=20, gap=8)
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("Setze die Wörter aus dem Kasten ein.")
e.para("senno · follia · protagonista · curatore · incontro · ampolla", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Vervollständige den Satz", "senno", "senno = Vernunft",
     "Il tema di BookCity è «Il ___ sulla Luna».", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "Orlando", "Astolfo holt Orlandos Vernunft zurück",
     "Astolfo vola sulla Luna per il senno di ___.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "Vervollständige den Satz", "curatore", "curatore = Kurator",
     "Il ___ del programma è Marco Balzano.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "protagonisti", "protagonisti = Gäste (Plural)",
     "BookCity ha 2.487 ___.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "Vervollständige den Satz", "ampolla", "ampolla = kleine Flasche",
     "Il senno di Orlando è in un'___ sulla Luna.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "incontro", "incontro = Treffen",
     "Ogni ___ è una lezione di lingua viva.", instr="Einsetzen", size=20, gap=8)
e.head("C　IL PASSATO PROSSIMO", 25)
e.bridge("Ergänze mit dem passato prossimo — achte auf die Hilfsverben avere / essere.")
e.ex("B1", "Vervollständige den Satz", "ha vinto", "vincere mit avere: ha vinto",
     "Whitehead ___ (vincere) due volte il Premio Pulitzer.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "Vervollständige den Satz", "è volato", "volare mit essere: è volato",
     "Astolfo ___ (volare) sulla Luna per il senno di Orlando.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "Vervollständige den Satz", "sono arrivati", "arrivare mit essere, Plural sono arrivati",
     "I lettori ___ (arrivare) a Milano per BookCity.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "Vervollständige den Satz", "abbiamo letto", "leggere mit avere: abbiamo letto",
     "Noi ___ (leggere) l'Orlando furioso a scuola.", instr="Einsetzen", size=20, gap=8)
e.head("D　COSTRUISCI LE FRASI", 25)
e.bridge("Setze die Wörter zu richtigen Sätzen zusammen.")
e.ex("B1", "Sätze bilden", "BookCity apre a Milano il 23 novembre.", "Subjekt + Verb + Ort + Datum",
     "BookCity / apre / a Milano / il 23 novembre → ___", instr="Sätze bilden", size=20, gap=8)
e.ex("A2", "Sätze bilden", "La Luna custodisce il senno di Orlando.", "Subjekt + Verb + Objekt",
     "la Luna / custodisce / il senno / di Orlando → ___", instr="Sätze bilden", size=20, gap=8)
e.ex("B1", "Sätze bilden", "La chiusura è al Teatro Franco Parenti.", "Subjekt + Verb + Ort",
     "la chiusura / è / al Teatro Franco Parenti → ___", instr="Sätze bilden", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultura.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　SPORT", "La Lucerna", "LIVELLO B1　Nations League e Serie A　Nations League und Serie A")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1080, tag="P4-main")
f.title("Torna la Serie A: la 12ª giornata e poi la Champions", 37)
f.byline("Dalla redazione sportiva de La Lucerna　Livello di lettura: B1")
f.para("La Serie A torna sabato 21 novembre con la 12ª giornata, che si chiude lunedì 23: sabato la Lazio capolista gioca in casa con il Lecce, domenica sera, alle 20.45, c'è il big match Atalanta–Inter, a Bergamo. Lunedì sera, alle 20.45, Monza–Fiorentina chiude la giornata.")
f.para("La classifica, dopo 11 giornate, dice: Lazio 29 punti, Inter 28, Roma 27, Milan 24, Como 23. La Lazio è ancora imbattuta; la Roma ha il miglior attacco, 31 gol. In coda, l'Udinese è ultima, con 5 punti.")
f.para("Attenzione: questa edizione va in stampa prima delle partite, quindi i risultati della 12ª giornata non ci sono ancora: li trovate nel prossimo numero, con la classifica aggiornata. La 13ª giornata, invece, è già in calendario: venerdì 27 novembre Venezia–Bologna, sabato 28 Torino–Lazio e Inter–Genoa, domenica 29 Como–Juventus.")
f.para("E in Europa? Martedì 24 novembre il Napoli gioca a Manchester con il City, mercoledì 25 novembre l'Inter riceve lo Stoccarda a San Siro e la Roma gioca a Parigi. Dopo quattro giornate, l'Inter ha 6 punti, la Roma 4, il Napoli 3: la strada per gli ottavi è ancora lunga.")
f.para("E la Nazionale? Le due notti azzurre sono finite: 3–1 con la Francia, 4–1 con il Belgio. La Francia chiude prima con 13 punti, il Belgio secondo con 12, l'Italia terza con 10: ai quarti vanno Francia e Belgio. L'Italia resta in Lega A e guarda a Euro 2028.")
f.gloss("la vetta, die Spitze · imbattuto, ungeschlagen · il big match, das Spitzenspiel · il girone, die Gruppe · gli ottavi, das Achtelfinale.")
f.end_report()

# col 3: nazionale image + classifica + e tu? (sequential)
bx = COLX[3]
image(p, "nazionale1938.jpg", bx, 200, CW, 110)
cy3 = caption(p, bx, 310, CW, "Una vecchia foto della Nazionale italiana: la maglia azzurra non cambia mai.",
              "Foto: Wikimedia Commons — dominio pubblico")
cb = cy3 + 24
p.rect(bx, cb, CW, 470, fill=BOX)
p.text(bx + 22, cb + 40, "LA CLASSIFICA　DOPO 11 GIORNATE", 18.5, "sans", True, OLIVE)
classifica = [
    "1. Lazio — 29 punti",
    "2. Inter — 28 punti",
    "3. Roma — 27 punti",
    "4. Milan — 24 punti",
    "5. Como — 23 punti",
    "20. Udinese — 5 punti",
]
yy3 = cb + 78
for t in classifica:
    yy3 = p.para(bx + 22, yy3 + 21, t, 21, "serif", False, INK, CW - 44, 1.4) + 4
p.para(bx + 22, yy3 + 14, "La Lazio è ancora imbattuta; la Roma ha il miglior attacco, 31 gol.", 19, "sans", False, GREY, CW - 44, 1.35)
ey3 = cb + 470 + 26
etvous = "E tu? Quale partita guardi domenica sera? Scrivi due frasi in italiano."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Welches Spiel siehst du Sonntagabend? Schreib zwei Sätze auf Italienisch.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(bx, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(bx + 22, yy3 + 26, "E TU?　UND DU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Welches Spiel siehst du Sonntagabend? Schreib zwei Sätze auf Italienisch.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P4 col3 ends", ey3 + eh)

# ---- schedule table (full width, compact) ----
ty = 1140
p.text(MX, ty, "IL PROGRAMMA DELLA 12ª GIORNATA　SPIELPLAN DES 12. SPIELTAGS (21.–23. NOVEMBER)", 26, "sans", True, OLIVE)
rows = [
    ("SAB 21.11", "Como – Cagliari 15.00", "Lazio – Lecce 15.00"),
    ("SAB 21.11", "Parma – Roma 18.00", "Napoli – Torino 20.45"),
    ("DOM 22.11", "Juventus – Venezia 12.30", "Bologna – Udinese 15.00"),
    ("DOM 22.11", "Sassuolo – Genoa 15.00", "Milan – Frosinone 18.00"),
    ("22–23.11", "Atalanta – Inter 20.45", "Monza – Fiorentina lun 20.45"),
]
yy = ty + 16
for i, (d, m1, m2) in enumerate(rows):
    p.rect(MX, yy, RIGHT - MX, 62, fill=BOX if i % 2 == 0 else PAPER)
    p.text(MX + 18, yy + 29, d, 20, "sans", True, OLIVE)
    p.text(MX + 185, yy + 40, m1, 21, "serif", True, INK)
    p.text(MX + 700, yy + 40, m2, 21, "serif", False, INK)
    yy += 62
p.para(MX, yy + 26, "I risultati della 12ª giornata e la classifica aggiornata saranno nel prossimo numero. La 13ª giornata si gioca dal 27 al 30 novembre: Torino–Lazio sabato 28, Inter–Genoa sabato 28, Como–Juventus domenica 29.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

# ---- P4 exercises ----
ey = 1580
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　ÜBUNGEN SEITE 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Die Stufen sind gemischt — Antworten nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Lies den Artikel auf Seite 4 und wähle die richtige Antwort.")
e.ex("B1", "Mehrfachauswahl", "B", "Lazio führt mit 29 Punkten",
     "La Lazio ha... A. 28 punti · B. 29 punti · C. 27 punti", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "B", "Das Spitzenspiel ist am Sonntagabend in Bergamo",
     "Atalanta–Inter si gioca... A. sabato · B. domenica sera · C. lunedì", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "A", "Roma hat den besten Angriff, 31 Tore",
     "La Roma ha il miglior attacco con... A. 31 gol · B. 24 gol · C. 29 gol", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "C", "Udinese ist Letzter mit 5 Punkten",
     "L'ultima in classifica è... A. il Monza · B. il Venezia · C. l'Udinese", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "B", "Der 12. Spieltag endet am Montag",
     "La 12ª giornata si chiude... A. domenica · B. lunedì · C. sabato", size=20, gap=8)
e.head("B　LE PAROLE", 25)
e.match_set("B1", "Wörter zuordnen",
            ["la vetta", "imbattuto", "il girone", "gli ottavi"],
            ["il turno dopo la fase a gironi",
             "che non ha mai perso",
             "il gruppo di squadre in un torneo",
             "il primo posto in classifica, la cima"],
            ["d", "b", "c", "a"],
            ["vetta = die Spitze, d", "imbattuto = ungeschlagen, b", "girone = Gruppe, c", "ottavi = Achtelfinale, a"],
            instr="Wörter zuordnen")
e.head("C　I COMPARATIVI", 25)
e.bridge("Ergänze mit dem Komparativ (siehe Tabelle).")
e.ex("B1", "Vervollständige den Satz", "più", "Lazio hat mehr Punkte als Inter: più",
     "La Lazio ha ___ punti dell'Inter. (molti)", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "Vervollständige den Satz", "meno", "Udinese hat weniger Punkte als Lazio: meno",
     "L'Udinese ha ___ punti della Lazio. (pochi)", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "Vervollständige den Satz", "più bella", "più + bella: Sonntagabend ist der schönste (ein Urteil)",
     "Per i tifosi, la serata di domenica è la serata ___ del weekend. (bella)", instr="Einsetzen", size=20, gap=8)
e.ex("B2", "Satzmuster", "meglio", "Der Komparativ von bene ist unregelmäßig: meglio",
     "La Lazio gioca bene. → La Lazio gioca ___ (bene).", instr="Einsetzen", size=20, gap=8)
e.head("D　IL PASSATO DELLO SPORT", 25)
e.bridge("Ergänze mit dem passato prossimo.")
e.ex("B1", "Vervollständige den Satz", "ha battuto", "battere: ha battuto",
     "L'Italia ___ (battere) 3–1 la Francia a San Siro.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "Vervollständige den Satz", "ha vinto", "vincere: ha vinto",
     "Il Belgio ___ (vincere) 4–1 contro l'Italia.", instr="Einsetzen", size=20, gap=8)
e.ex("B2", "Vervollständige den Satz", "sono arrivati", "arrivare mit essere, Plural sono arrivati",
     "I tifosi ___ (arrivare) allo stadio alle cinque.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "Vervollständige den Satz", "abbiamo guardato", "guardare mit avere: abbiamo guardato",
     "Noi ___ (guardare) la partita in televisione.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "Vervollständige den Satz", "ha segnato", "segnare: ha segnato",
     "Pio Esposito ___ (segnare) due gol contro la Francia.", instr="Einsetzen", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
