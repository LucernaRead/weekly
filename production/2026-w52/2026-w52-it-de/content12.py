# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PRIMA PAGINA (A2) =================
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL. 9　NONA EDIZIONE", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "OGNI SETTIMANA IN ITALIANO　JEDE WOCHE AUF ITALIENISCH", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SETTIMANA DAL 21 AL 27 DICEMBRE 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "ITALIEN-WOCHE　VOL.9　SUPERCOPPA　NATALE　CINEMA", 36, "serif", True, OLIVE, anchor="middle", spacing=8.5)
p.text(975, 372, "IL GIORNALE SETTIMANALE PER IMPARARE — L'ITALIA VERA, IN ITALIANO, DALL'ITALIA", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "MARTEDÌ 22 DICEMBRE: LA FINALE A SAN SIRO!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Inter e Lazio, una sola partita, un solo trofeo: la Supercoppa torna in Italia.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "Ore 21.00", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "In diretta sulle reti Mediaset", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "LA NOTIZIA　TITELTHEMA", 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "La Supercoppa torna a casa", 44, "serif", True, INK, 1388, 1.2)
p.text(MX, hy + 28, "Dalla redazione de La Lucerna　Livello: A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Martedì 22 dicembre, alle 21, Inter e Lazio si sono sfidate a San Siro. La Supercoppa è tornata in Italia dopo quattro edizioni a Riad: una sola partita ha deciso il trofeo, davanti al pubblico di Milano.")
f.para("Perché proprio Inter e Lazio? L'Inter ha vinto il campionato e la Coppa Italia della stagione scorsa: in finale di Coppa, a maggio, ha battuto la Lazio 2–0. La Lazio, finalista di Coppa, è quindi l'altra squadra della finale. Se dopo 90 minuti il risultato è pari, si giocano due tempi supplementari da 15 minuti; poi, se serve, i rigori.")
f.para("E la Serie A? Il campionato si ferma per Natale dopo la 16ª giornata, dal 18 al 20 dicembre, e riprende il 2 gennaio. In Italia non c'è una giornata di Santo Stefano come in Inghilterra: il 26 dicembre si gioca a pallavolo e a basket, non a calcio. Ne parliamo a pagina 4.")
f.para("E poi? Venerdì 25 dicembre è Natale, sabato 26 è Santo Stefano: due giorni di festa, pranzi in famiglia e tre film nuovi al cinema. Buona settimana e buon Natale da La Lucerna!")
f.bridge("Hinweis — la finale secca: ein einziges Spiel, wer gewinnt, holt die Trophäe. La sosta natalizia: die Weihnachtspause der Liga.")
f.head("CHI HA VINTO?　WER GEWINNT?", 25)
f.para("La Lazio è arrivata alla finale prima in campionato, con 42 punti e ancora imbattuta; l'Inter era seconda con 37 punti. E la finale ha confermato i valori: ha vinto la Lazio 2–1, con una doppietta di Isaksen (29' e 56'); per l'Inter ha segnato Spence al 76'.", 23.5)
f.para("Per i tifosi della Lazio è stata una trasferta speciale: la squadra più in forma d'Italia ha giocato la finale in casa dell'Inter. Per i tifosi dell'Inter, invece, era la sera per chiudere un anno perfetto: campionato, Coppa e Supercoppa. Alla fine il trofeo lo ha sollevato la Lazio, sotto le luci di San Siro, due giorni prima della Vigilia.", 23.5)
f.box("LA SETTIMANA IN CIFRE", [
    ("22 — dicembre, ore 21.00: Inter–Lazio a San Siro", "serif", False, INK, 20.5, 1.35),
    ("39 — i punti della Lazio, prima in Serie A", "serif", False, INK, 20.5, 1.35),
    ("25 — dicembre, venerdì: Natale, tre film nuovi", "serif", False, INK, 20.5, 1.35),
    ("2 — gennaio: la Serie A riprende con la 17ª giornata", "serif", False, INK, 20.5, 1.35),
], tsize=17.5)
f.head("ADESSO TU　ÜBE JETZT", 25)
f.ex("A2", "Vervollständige den Satz", "22", "Das Finale ist am 22. Dezember",
     "La finale di Supercoppa è il ___ dicembre.", size=20, gap=7)
f.ex("A2", "Vervollständige den Satz", "San Siro", "Das Finale ist in San Siro, Mailand",
     "La finale si gioca a ___, a Milano.", size=20, gap=7)
f.ex("A2", "Vervollständige den Satz", "Lazio", "Inter tritt gegen Lazio an",
     "L'Inter sfida la ___ in finale.", size=20, gap=7)
f.ex("A2", "Vervollständige den Satz", "Riad", "Die letzten vier Ausgaben waren in Riad",
     "Le ultime quattro edizioni erano a ___.", size=20, gap=7)
f.ex("A2", "Vervollständige den Satz", "21", "Das Spiel beginnt um 21 Uhr",
     "La partita comincia alle ___.", size=20, gap=7)
f.ex("B1", "Vervollständige den Satz", "rigori", "Bei Gleichstand: nach Verlängerung Elfmeter",
     "Se il risultato resta pari, decidono i ___.", size=20, gap=7)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "LA SETTIMANA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "GIORNO PER GIORNO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Woche　Cosa succede, giorno per giorno", 19, "sans", False, GREY)
sett = [
    "LUN 21 — Sci: slalom in notturna in Alta Badia; alle 21.50 il solstizio d'inverno.",
    "MAR 22 — Supercoppa: Inter–Lazio a San Siro, ore 21.00.",
    "MER 23 — Sci: la 3Tre di Madonna di Campiglio, in notturna.",
    "GIO 24 — La Vigilia: cena di pesce e messa di mezzanotte.",
    "VEN 25 — Natale: pranzo in famiglia e tre film nuovi al cinema.",
    "SAB 26 — Santo Stefano: pallavolo e basket, avanzi a tavola.",
    "DOM 27 — Derby di pallavolo Milano–Monza; viaggi di ritorno.",
]
byy = gy + 148
for t in sett:
    byy = p.para(gx + 22, byy + 12, t, 19, "serif", False, INK, gw - 44, 1.36) + 2
byy = p.para(gx + 22, byy + 12, "Date e orari possono cambiare.", 18.5, "sans", False, GREY, gw - 44, 1.36) + 4
print("P1 settimana ends", byy)

sy = 1312
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "IN QUESTO NUMERO", 24, "sans", True, OLIVE)
som = [
    ("Pag. 2", "Panettone o pandoro?", "A2"),
    ("Pag. 3", "Natale al cinema e presepi", "A2→B1"),
    ("Pag. 4", "Sport: finale e sci in notturna", "B1"),
    ("Pag. 5", "Giovani: le ricerche dell'anno", "B1"),
    ("Pag. 6", "La manovra di Natale", "B2"),
    ("Pag. 7", "Frasi della settimana", "A2→B2"),
    ("Pag. 8", "Esercizi e risposte", "tutti"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 88, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = 1652
p.text(gx, my + 24, "LA PAROLA DELLA SETTIMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "« la finale secca » : una sola partita decide il trofeo, senza andata e ritorno.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "Dienstag, 22. Dezember, Inter–Lazio: Wer gewinnt, hebt die Supercoppa.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1864, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "sansiro.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "San Siro in una cartolina degli anni Cinquanta: martedì 22 dicembre lo stadio ospita Inter–Lazio.",
        "Foto: autore sconosciuto — Wikimedia Commons, dominio pubblico")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-cinema25")
f2.head("IL CINEMA DI NATALE", 25)
f2.para("Venerdì 25 dicembre escono tre film nuovi: due commedie italiane, «Bentornati al Sud» e «Salute!», e «Jumanji: Open World». Il bilancio del Dunesday, vinto da «Avengers: Doomsday», è a pagina 3.", 22.5)
f2.para("Il consiglio: il 22 la finale, il 25 il cinema!", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN BREVE　KURZ GEMELDET", 24, "sans", True, OLIVE)
brefs = [
    ("SANREMO", "Primogenito e Santamarea vincono tra i Giovani: i Campioni sono 25. (Pagina 3)"),
    ("MANOVRA", "Die Camera hat am 22. Dezember zugestimmt; Schlussabstimmung im Senat am 29. Dezember. (Pagina 6)"),
    ("SCI", "Zwei Nachtslaloms: Meillard in Alta Badia, Rassat in Campiglio. (Pagina 4)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.30) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ LAMPO　BLITZQUIZ", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lies die erste Seite und wähle die richtige Antwort　Antworten auf Seite 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "Mehrfachauswahl", "B", "Das Finale ist Dienstag, 22. Dezember",
      "La finale di Supercoppa è... A. lunedì 21 dicembre · B. martedì 22 dicembre · C. venerdì 25 dicembre", size=21)
qf.ex("A2", "Mehrfachauswahl", "A", "Lazio hat 39 Punkte",
      "La Lazio è prima con... A. 39 punti · B. 34 punti · C. 33 punti", size=21)
qf.ex("A2", "Mehrfachauswahl", "C", "Weihnachten ist Freitag, 25. Dezember",
      "Natale quest'anno è... A. giovedì · B. sabato · C. venerdì", size=21)
qf.ex("A2", "Mehrfachauswahl", "A", "Die Serie A geht am 2. Januar weiter",
      "La Serie A riprende... A. il 2 gennaio · B. il 26 dicembre · C. il 27 dicembre", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-prima.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VITA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VITA　ALLTAG", "La Lucerna", "LIVELLO A2　Panettone o pandoro?　Panettone oder Pandoro?")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Panettone o pandoro? L'Italia si divide", 37)
f.byline("Dalla redazione de La Lucerna　Livello: A2")
f.para("A Natale, in Italia, la domanda è sempre la stessa: panettone o pandoro? Secondo un'indagine AstraRicerche per Magazzini Gabrielli, il panettone è «irrinunciabile» per il 42,0% degli italiani, il pandoro per il 38,8%. Ma le generazioni non sono d'accordo: i più anziani scelgono il panettone (53%), i più giovani il pandoro (46%).")
f.para("E il portafoglio? Più di una famiglia su due (52,6%) spende come l'anno scorso per il cibo di Natale, ma il 42,3% dice che il suo potere d'acquisto è più basso del 2025. Secondo Federconsumatori, i prezzi tipici di Natale salgono del 4,1% e la spesa media è di 181,60 euro a persona. Un panettone costa in media 16,97 euro, un pandoro 16,47 euro.")
f.para("E le vacanze? Nella maggior parte delle regioni l'ultimo giorno di scuola è martedì 22 dicembre; in altre, come Emilia-Romagna e Toscana, si va a scuola fino al 23. Quasi tutti tornano in classe giovedì 7 gennaio, dopo l'Epifania; in Sicilia l'8 gennaio. Venerdì 25 dicembre è Natale, sabato 26 è Santo Stefano: due feste di fila, poi la domenica.")
f.para("E i viaggi? Le partenze più affollate sono il 23 e il 24 dicembre; la seconda ondata di viaggi è dal 26 al 27. Ma una buona notizia c'è: a Natale gli scioperi nei trasporti passeggeri sono vietati fino al 7 gennaio. Treni e aerei viaggiano: è la tregua di Natale.")
f.head("LA VIGILIA E GLI AVANZI", 25)
f.para("Giovedì 24 dicembre è la Vigilia: non è un giorno di festa ufficiale, ma negozi e uffici chiudono presto. La sera si mangia pesce e molti vanno alla messa di mezzanotte. Il 26, Santo Stefano, si mangiano gli avanzi del pranzo di Natale e si va a trovare parenti e amici.", 23.5)
f.para("E i mercatini? A Bolzano il mercatino chiude il 25 dicembre; a Trento, invece, apre dalle 16 alle 20. Due città vicine, due Natali diversi!", 23.5)
f.bridge("Hinweis — irrinunciabile: was nicht fehlen darf. Gli avanzi: das Essen, das nach dem Festmahl übrig bleibt.")
f.box("LA FRASE PER RICORDARE", [
    ("«Panettone o pandoro?» A Natale, in Italia, tutti devono scegliere: e tu, da che parte stai?", "serif", False, INK, 21.5, 1.4),
], tsize=21.5)
f.para("E Capodanno? Giovedì 31 dicembre è l'ultimo giorno dell'anno: cene con gli amici, brindisi a mezzanotte e buoni propositi per il 2027. Ne parliamo nel prossimo numero: questa settimana, intanto, godiamoci il Natale.", 23.5)
f.para("E chi paga a rate? Secondo Federconsumatori, più di un terzo di chi fa regali potrebbe usare il «compra ora, paga dopo»: prima il regalo, poi le rate a gennaio. È comodo, ma attenzione: a gennaio arrivano anche i saldi e le bollette dell'inverno.", 23.5)
f.para("Il consiglio della redazione? Un budget chiaro, una lista dei regali e un po' di tempo in più: a Natale la cosa più preziosa non è il panettone, è il tempo con le persone che amiamo.", 23.5)
f.gloss("la Vigilia · gli avanzi · il potere d'acquisto · la tregua · irrinunciabile.")
f.end_report()

ix = COLX[3]
image(p, "panettone.jpg", ix, 200, CW, 270)
cy3 = caption(p, ix, 470, CW, "Il panettone milanese, con uvetta e canditi: per il 42,0% degli italiani a Natale non può mancare.",
              "Foto: Codice1000 — Wikimedia Commons, dominio pubblico")
facts = ["42,0%: il panettone è irrinunciabile (AstraRicerche).",
         "181,60 euro: la spesa media di Natale (Federconsumatori).",
         "7 gennaio: quasi tutte le scuole riaprono."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LO SAPEVI?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Panettone o pandoro? Schreib zwei Sätze auf Italienisch und schick sie an die Redaktion: Die besten erscheinen in VOL.10 (Seite 7, «Lettere dei lettori»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　UND DU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P2 col3 ends", ey3 + eh)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "IL SOLSTIZIO: LA NOTTE PIÙ LUNGA DELL'ANNO　DIE SONNENWENDE", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Lunedì 21 dicembre, ore 21.50", 20, "sans", False, GREY, anchor="end")
p.para(MX, dy + 72, "Lunedì 21 dicembre, alle 21.50, comincia l'inverno: è il solstizio, il giorno più corto dell'anno. A Roma la luce dura circa 9 ore e 8 minuti, a Milano circa 8 ore e 42 minuti. Da martedì le giornate ricominciano, piano piano, ad allungarsi.", 22.5, "serif", False, INK, RIGHT - MX, 1.45)
p.para(MX, dy + 196, "Un proverbio dice: «Santa Lucia, il giorno più corto che ci sia». Ma Santa Lucia è il 13 dicembre: il giorno più corto vero è il solstizio, il 21 dicembre. I proverbi sono belli, ma il calendario ha sempre ragione!", 21, "serif", False, INK, RIGHT - MX, 1.45)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　ÜBUNGEN SEITE 2", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Die Antworten stehen auf Seite 8 · Finde die Übung anhand der Nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　I NUMERI DEL NATALE", 25)
e.bridge("Vervollständige die Sätze mit den Zahlen aus dem Text.")
e.ex("A2", "Vervollständige den Satz", "42,0", "Panettone ist für 42,0 % unverzichtbar",
     "Il panettone è irrinunciabile per il ___% degli italiani.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "38,8", "Pandoro ist für 38,8 % unverzichtbar",
     "Il pandoro è irrinunciabile per il ___%.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "181,60", "Die Ausgaben: im Schnitt 181,60 Euro",
     "La spesa media di Natale è di ___ euro a persona.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "25", "Weihnachten ist am 25. Dezember",
     "Natale è venerdì ___ dicembre.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "26", "Stephanstag ist am 26. Dezember",
     "Santo Stefano è sabato ___ dicembre.", instr="Einsetzen", size=20, gap=8)
e.keep_next(200)
e.head("B　IL PRESENTE", 25)
e.bridge("Vervollständige mit dem Verb im Präsens.")
e.ex("A2", "Vervollständige den Satz", "scegliamo", "scegliere: noi scegliamo il panettone",
     "Noi ___ (scegliere) il panettone.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "costa", "costare: un panettone costa 16,97 euro",
     "Un panettone ___ (costare) in media 16,97 euro.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "chiude", "chiudere: il mercatino di Bolzano chiude il 25",
     "Il mercatino di Bolzano ___ (chiudere) il 25 dicembre.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "viaggiano", "viaggiare: treni e aerei viaggiano",
     "A Natale treni e aerei ___ (viaggiare) senza scioperi.", instr="Einsetzen", size=20, gap=8)
e.ex("A2", "Vervollständige den Satz", "comincia", "cominciare: l'inverno comincia il 21 dicembre",
     "L'inverno ___ (cominciare) il 21 dicembre.", instr="Einsetzen", size=20, gap=8)
e.keep_next(200)
e.head("C　COMPRENSIONE", 25)
e.bridge("Lies Seite 2 und wähle die richtige Antwort.")
e.ex("A2", "Mehrfachauswahl", "B", "Die Jüngeren wählen Pandoro (46 %)",
     "I più giovani scelgono... A. il panettone · B. il pandoro · C. niente", size=20, gap=8)
e.ex("A2", "Mehrfachauswahl", "A", "Die Vigilia ist am 24. Dezember",
     "La Vigilia è... A. il 24 dicembre · B. il 25 dicembre · C. il 26 dicembre", size=20, gap=8)
e.ex("A2", "Mehrfachauswahl", "B", "Trento-Markt: am 25. von 16 bis 20 Uhr offen",
     "Il 25 dicembre il mercatino di Trento... A. è chiuso · B. apre dalle 16 alle 20 · C. apre alle 9", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "A", "Kürzester Tag: Sonnenwende, 21. Dezember",
     "Il giorno più corto dell'anno è... A. il 21 dicembre · B. il 13 dicembre · C. il 25 dicembre", size=20, gap=8)
e.keep_next(520)
e.head("D　LE PAROLE DEL NATALE", 22)
e.match_set("A2", "Wörter zuordnen",
            ["la Vigilia", "gli avanzi", "il solstizio", "la tregua"],
            ["il cibo che resta dopo il pranzo",
             "la sera prima di Natale, il 24 dicembre",
             "niente scioperi nei trasporti a Natale",
             "il giorno più corto dell'anno"],
            ["b", "a", "d", "c"],
            ["Vigilia = der Abend vor Weihnachten (b)", "avanzi = das Essen, das übrig bleibt (a)",
             "solstizio = der kürzeste Tag (d)", "tregua = keine Streiks (c)"],
            instr="Wörter zuordnen")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vita.svg")
print("P2 saved, exercises so far:", len(REG))
