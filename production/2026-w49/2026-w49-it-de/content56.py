# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · GIOVANI (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("GIOVANI　JUGEND", "La Lucerna", "LIVELLO B1　Sanremo Giovani e Travolta　Sanremo Giovani und Travolta")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Sanremo Giovani: sei finalisti, un posto tra i Big", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: B1")
f.para("Sabato 21 novembre sono stati annunciati i sei finalisti di Sanremo Giovani: Florinda, Petit e Santamarea, dal percorso di Sanremo Giovani, e Lens, Nausica e l'inganno e Primogenito, da Area Sanremo: sei giovani, sei canzoni, un solo posto tra i Big di Sanremo 2027.")
f.para("La finale è venerdì 11 dicembre, alle 21.30, su Rai 1, dal Teatro del Casinò: si chiama «Sarà Sanremo». Vince chi sceglie la commissione musicale: non c'è il televoto. Chi vince diventa il ventiquattresimo Campione di Sanremo 2027: gli altri ventitré li annuncia la stessa sera il direttore artistico Stefano De Martino.")
f.para("Sanremo 2027 si tiene dal 16 al 20 febbraio, al Teatro Ariston. Tra gli eliminati, due nomi noti: rob, vincitore di X Factor 2025, e eroCaddeo, secondo classificato. La musica dei giovani, insomma, non è solo un gioco: è una gara vera.")
f.para("E il cinema? Al Torino Film Festival, John Travolta, 72 anni, ha ricevuto la Stella della Mole e ha presentato il suo primo film da regista, «Propeller: One-Way Night Coach». Da Tony Manero de «La febbre del sabato sera» a regista: una lezione per chi sogna il cinema. Il festival ha chiuso mercoledì 2 dicembre: miglior film «L'Espèce explosive» di Sarah Arnold, premio speciale della giuria a «Girl in the Night» di Luka Marčetić. Stella della Mole anche a Pamela Anderson, Fanny Ardant e Mira Sorvino.")
f.box("IL PIANO DELLA SETTIMANA", [
    ("1. Lunedì: si chiude la 13ª giornata (Montag: der 13. Spieltag endet)", "serif", False, INK, 21, 1.36),
    ("2. Martedì: Coppa Italia, Inter–Genoa (Dienstag: Coppa Italia, Inter–Genoa)", "serif", False, INK, 21, 1.36),
    ("3. Mercoledì: chiude il Torino Film Festival (Mittwoch: Ende des Torino Film Festival)", "serif", False, INK, 21, 1.36),
    ("4. Giovedì: «Novembre 1963» al cinema (Donnerstag: «Novembre 1963» im Kino)", "serif", False, INK, 21, 1.36),
    ("5. Domenica: il sorteggio di Euro 2028 (Sonntag: Auslosung der Euro 2028)", "serif", False, INK, 21, 1.36),
])
f.gloss("il finalista, Finalist · il televoto, Televoting · la commissione, Jury · il direttore artistico, künstlerischer Leiter · il vincitore, Sieger.")
f.end_report()

# col 3: mina portrait (260x330 centred) + facts + e tu? (sequential)
ix = COLX[3]
image(p, "mina1960.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "Mina al Festival di Sanremo del 1960: Sanremo è la storia della musica italiana.",
              "Foto: autore sconosciuto — Wikimedia Commons, dominio pubblico")
facts = ["Sanremo Giovani: sei finalisti, un posto tra i Big di Sanremo 2027.",
         "«Sarà Sanremo»: venerdì 11 dicembre, ore 21.30, Rai 1.",
         "Sanremo 2027: dal 16 al 20 febbraio, al Teatro Ariston."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "I GIOVANI IN NUMERI", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Quale giovane cantante ti piace di più? Scrivi due frasi in italiano."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Wer ist dein liebster junger Sänger? Schreib zwei Sätze und schick sie uns.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　UND DU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Wer ist dein liebster junger Sänger? Schreib zwei Sätze und schick sie uns.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　ÜBUNGEN SEITE 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Die Stufen sind gemischt — Antworten nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Lies den Artikel auf Seite 5 und wähle die richtige Antwort.")
e.ex("B1", "Mehrfachauswahl", "B", "Im Finale von Sanremo Giovani stehen sechs Kandidaten",
     "I finalisti di Sanremo Giovani sono... A. quattro · B. sei · C. ventiquattro", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "B", "Finale am Freitag, 11. Dezember",
     "La finale «Sarà Sanremo» è... A. il 6 dicembre · B. l'11 dicembre · C. il 16 febbraio", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "C", "Der Sieger wird von der Musikjury gewählt, ohne Televoting",
     "Il vincitore è scelto... A. dal televoto · B. dal pubblico · C. dalla commissione musicale", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "A", "Sanremo 2027 findet vom 16. bis 20. Februar statt",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=20, gap=8)
e.ex("B1", "Mehrfachauswahl", "A", "Travolta erhält mit 72 Jahren den Preis für sein Lebenswerk",
     "John Travolta ha... A. 72 anni · B. 44 anni · C. 60 anni", size=20, gap=8)
e.keep_next(260)  # F7/F8-class: B head + bridge + word box + first ex must stay in one column
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("Setze die Wörter aus dem Kasten ein. Achtung: Einige Wörter müssen in den Plural.")
e.para("finalista · televoto · commissione · vincitore · direttore · canzone", 20, "sans", True, OLIVE, 1.35, 6, split=False)
e.ex("B1", "Vervollständige den Satz", "finalisti", "finalisti = Finalisten (Plural)",
     "I sei ___ di Sanremo Giovani aspettano la finale.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "Vervollständige den Satz", "televoto", "televoto = Televoting",
     "Alla finale non c'è il ___.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "Vervollständige den Satz", "commissione", "commissione = Jury",
     "Il vincitore è scelto dalla ___ musicale.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "Vervollständige den Satz", "vincitore", "vincitore = Sieger",
     "Il ___ diventa il 24º Campione di Sanremo 2027.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "Vervollständige den Satz", "direttore", "direttore artistico = künstlerischer Leiter",
     "Stefano De Martino è il ___ artistico di Sanremo.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "Vervollständige den Satz", "canzoni", "canzoni = Lieder (Plural)",
     "Sei giovani, sei ___, un solo posto.", instr="Einsetzen", size=20, gap=8)
e.keep_next(200)  # F7-class: C head + bridge + first ex must stay in one column
e.head("C　IL FUTURO", 25)
e.bridge("Ergänze mit dem futuro semplice.")
e.ex("B1", "Vervollständige den Satz", "vedremo", "vedere im Futur, noi: vedremo",
     "Venerdì 11 dicembre noi ___ (vedere) la finale in televisione.", instr="Einsetzen", size=20, gap=8)
e.ex("B2", "Vervollständige den Satz", "ci sarà", "esserci, Futur: ci sarà (es wird geben)",
     "A Sanremo ___ (esserci) una sola vincitrice o un solo vincitore.", instr="Einsetzen", size=20, gap=8)
e.ex("B1", "Vervollständige den Satz", "canteranno", "cantare im Futur, loro: canteranno",
     "I sei finalisti ___ (cantare) dal Teatro del Casinò.", instr="Einsetzen", size=20, gap=8)
e.ex("B2", "Vervollständige den Satz", "durerà", "durare, Futur: durerà",
     "Sanremo 2027 ___ (durare) dal 16 al 20 febbraio.", instr="Einsetzen", size=20, gap=8)
e.head("D　VERO O FALSO?", 25)
e.ex("B1", "Richtig oder falsch", "Vero", "Im Finale von Sanremo Giovani stehen sechs Kandidaten",
     "I finalisti di Sanremo Giovani sono sei. Vero o falso?", instr="Richtig oder falsch", size=20, gap=8)
e.ex("B1", "Richtig oder falsch", "Falso", "Sieger: Musikjury, kein Televoting",
     "Il vincitore è scelto dal televoto. Vero o falso?", instr="Richtig oder falsch", size=20, gap=8)
e.ex("B2", "Richtig oder falsch", "Falso", "Torino FF endet 2. Dezember, nicht 24. November",
     "Il Torino Film Festival chiude il 24 novembre. Vero o falso?", instr="Richtig oder falsch", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-giovani.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APPROFONDIMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APPROFONDIMENTO　VERTIEFUNG", "La Lucerna", "LIVELLO B2　La manovra verso il voto　Das Haushaltsgesetz auf dem Weg zur Abstimmung")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("La manovra: la settimana delle decisioni", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: B2　La legge di bilancio e i numeri")
f.para("La manovra è la legge di bilancio: il documento che dice come lo Stato spende e dove trova i soldi. Il Documento programmatico di bilancio (DPB), mandato a Bruxelles il 15 ottobre, prevede per il 2027 una crescita del +0,8% e un deficit del 3,4% del PIL. Il 28 ottobre il Consiglio dei ministri ha approvato il disegno di legge: circa 26 miliardi di euro, 157 articoli.")
f.para("E adesso comincia la settimana delle decisioni: sono arrivati circa 6.600 emendamenti, un terzo dalla maggioranza: Fratelli d'Italia 307, Forza Italia circa 800, Lega quasi 900. Lunedì 23 novembre, alle 18, arriva la comunicazione sull'ammissibilità; martedì 24 scadono i ricorsi; giovedì 26 i gruppi indicano gli emendamenti «segnalati», quelli da portare avanti.")
f.para("Poi il calendario è stretto: dal 9 dicembre la discussione generale, dal 12 dicembre i voti; entro il 22 dicembre il mandato al relatore, il 23 dicembre l'Aula della Camera; dopo Natale, il Senato in fretta. L'approvazione definitiva deve arrivare entro il 29 dicembre: altrimenti, esercizio provvisorio.")
f.para("I nodi? Le pensioni: Fratelli d'Italia chiede l'indicizzazione piena fino a 3.000 euro, il testo ora arriva a 2.447,40 euro. La sanità: più soldi, ma quanti? La Lega insiste su «Quota 64», il fondo per andare in pensione a 64 anni: 850 milioni di euro per la prima tranche, dice Salvini. E tre capitoli di condono edilizio. E le tasse? Il disegno di legge, all'articolo 9, allarga il secondo scaglione Irpef: l'aliquota del 33% arriva fino a 55.000 euro di reddito, invece di 50.000. Ma è solo una proposta: decide il Parlamento. Attenzione: approvato dal governo non vuol dire già legge.")
f.bridge("Bei Redaktionsschluss hatte die Abstimmung noch nicht begonnen: Diese Ausgabe nennt nur das Verfahren, die Termine und die öffentlich bekannten Positionen — keine Abstimmungsergebnisse, keine erfundenen Umfragen oder Zitate.")
f.gloss("l'emendamento, Änderungsantrag · l'ammissibilità, Zulässigkeit · il ricorso, Einspruch · il segnalato, vorrangiger Änderungsantrag · l'indicizzazione, Indexierung · il condono, Amnestie · lo scaglione, Steuerstufe.")
f.end_report()

# col 3: timeline + leggere i numeri (sequential, measured)
bx = COLX[3]
p.rect(bx, 200, CW, 640, fill=BOX)
p.text(bx + 22, 240, "LA STRADA DELLA MANOVRA", 22, "sans", True, OLIVE)
steps = [
    ("23 NOV.", "Ammissibilità degli emendamenti, alle ore 18."),
    ("24 NOV.", "Scadono i ricorsi contro l'inammissibilità."),
    ("26 NOV.", "I gruppi indicano gli emendamenti «segnalati»."),
    ("9 DIC.", "Comincia la discussione generale in commissione."),
    ("29 DIC.", "Approvazione definitiva, o esercizio provvisorio."),
]
sy3 = 282
for w, t in steps:
    p.text(bx + 22, sy3 + 21, w, 20, "sans", True, OLIVE)
    # "23 NOV." (7 chars) is shorter than W48's "MAR 17 NOV." (11): body at bx+164.
    sy3 = p.para(bx + 164, sy3 + 21, t, 21, "serif", False, INK, CW - 22 - 164, 1.4) + 16
by3 = 866
bb = ("Davanti a una cifra della manovra, fai tre domande: chi la pubblica? Quando? "
      "È una proposta del governo o una legge votata? Senza queste tre risposte, un numero dice poco.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill=BOX)
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "LEGGERE I NUMERI", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh)

# ---- Real-data chart: Serie A classifica after MD12 (before Monza-Fiorentina) ----
gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "LA CLASSIFICA DOPO 12 GIORNATE　Tabelle nach 12 Spieltagen (vor Monza–Fiorentina)", 26, "sans", True, OLIVE)
dpb = [("Lazio", 32),
       ("Roma", 30),
       ("Inter", 29),
       ("Milan", 27),
       ("Como", 26),
       ("Juventus", 21)]
bx1, bw_, bhh = MX, 2 * CW + GUT, 322
p.rect(bx1, gy + 28, bw_, bhh, fill=BOX)
p.text(bx1 + 22, gy + 68, "PUNTI DOPO 12 GIORNATE　dati reali, dalla Serie A", 21, "sans", True, INK)
yy = gy + 96
for lab, v in dpb:
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    labw = text_w(lab, "serif", True, 20)
    p.rect(bx1 + 40 + labw, yy + 6, v * 16, 22, fill=OLIVE)
    p.text(bx1 + 58 + labw + v * 16, yy + 24, f"{v}", 20.5, "serif", False, INK)
    yy += 34
p.para(bx1 + 22, gy + bhh - 10, "Monza e Fiorentina hanno una partita in meno (23 novembre, ore 20.45).", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
# right box: probabilities
bx2 = COLX[2]
p.rect(bx2, gy + 28, bw_, bhh, fill=BOX)
p.text(bx2 + 22, gy + 68, "PROPOSTA ≠ LEGGE", 21, "sans", True, INK)
p.para(bx2 + 22, gy + 118, "«Il governo propone» ≠ «la legge dice»", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 158, "Una cifra raccontata ≠ una cifra votata", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 198, "Il testo definitivo si conosce solo alla fine dell'iter in Parlamento.", 19.5, "serif", False, INK, bw_ - 44, 1.4)
p.para(bx2 + 22, gy + bhh - 62, "Le cifre della manovra si aggiornano con il dibattito: controllale prima di citarle.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)

# ---- P6 exercises ----
ey = 1930
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　ÜBUNGEN SEITE 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten auf Seite 8　Die Stufen sind gemischt — Antworten nach Nummer suchen", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEGGERE IL GRAFICO", 25)
e.bridge("Sieh dir die Tabelle oben an und wähle die richtige Antwort.")
e.ex("B2", "Mehrfachauswahl", "B", "Tabellenführer ist Lazio mit 32 Punkten",
     "La prima in classifica è... A. la Roma · B. la Lazio · C. l'Inter", size=18, gap=2)
e.ex("B2", "Mehrfachauswahl", "A", "Roma hat 30 Punkte, 2 weniger als Lazio",
     "La Roma ha... A. 30 punti · B. 32 punti · C. 29 punti", size=18, gap=2)
e.ex("B2", "Mehrfachauswahl", "B", "32 − 30 = 2",
     "La differenza tra Lazio (32) e Roma (30) è... A. 1 · B. 2 · C. 3", size=18, gap=2)
e.ex("B2", "Mehrfachauswahl", "A", "30 + 29 = 59",
     "Roma (30) e Inter (29) insieme fanno... A. 59 punti · B. 61 punti · C. 57 punti", size=18, gap=2)
e.ex("B2", "Mehrfachauswahl", "B", "Como hat 26 Punkte und ist Fünfter",
     "Il Como ha... A. 21 punti · B. 26 punti · C. 27 punti", size=18, gap=2)
e.ex("B2", "Mehrfachauswahl", "A", "Die Tabellendaten sind echte offizielle Daten",
     "I punti del grafico sono... A. dati reali · B. dati inventati per l'esercizio · C. punti di ieri", size=18, gap=2)
e.head("B　COMPRENSIONE", 25)
e.ex("B2", "Mehrfachauswahl", "B", "Der Entwurf ist das Haushaltsgesetz",
     "La manovra è... A. una festa · B. la legge di bilancio · C. un film", size=18, gap=2)
e.ex("B2", "Mehrfachauswahl", "A", "Etwa 6.600 Änderungsanträge",
     "Gli emendamenti sono circa... A. 6.600 · B. 660 · C. 66.000", size=18, gap=2)
e.ex("B2", "Mehrfachauswahl", "A", "Das DPB ging am 15. Oktober nach Brüssel",
     "Il DPB è stato mandato a Bruxelles... A. il 15 ottobre · B. il 19 ottobre · C. il 28 ottobre", size=18, gap=2)
e.ex("B2", "Mehrfachauswahl", "B", "Wachstumsprognose für 2027: +0,8 %",
     "La crescita prevista per il 2027 è... A. +3,4% · B. +0,8% · C. +5%", size=18, gap=2)
e.head("C　IL CONGIUNTIVO", 25)
e.ex("B2", "Vervollständige den Satz", "cambi", "è probabile che + Konjunktiv cambi",
     "È probabile che il testo ___ (cambiare) ancora prima del voto.", instr="Einsetzen", size=18, gap=2)
e.ex("B2", "Vervollständige den Satz", "voti", "è possibile che + Konjunktiv voti",
     "È possibile che la Camera ___ (votare) il testo a dicembre.", instr="Einsetzen", size=18, gap=2)
e.ex("B2", "Vervollständige den Satz", "trovi", "bisogna che + Konjunktiv trovi",
     "Bisogna che il governo ___ (trovare) le coperture.", instr="Einsetzen", size=18, gap=2)
e.ex("B2", "Vervollständige den Satz", "decida", "è importante che + Konjunktiv decida",
     "È importante che il Parlamento ___ (decidere) in tempo.", instr="Einsetzen", size=18, gap=2)
e.head("D　LE PAROLE DELLA MANOVRA", 23)
e.bridge("Setze die Wörter aus dem Kasten ein: manovra · deficit · copertura · scaglione")
e.ex("B2", "Vervollständige den Satz", "manovra", "manovra = Haushaltsentwurf",
     "La ___ è la legge di bilancio.", instr="Einsetzen", size=18, gap=2)
e.ex("B2", "Vervollständige den Satz", "deficit", "deficit = Defizit",
     "Il ___ previsto per il 2027 è del 3,4% del PIL.", instr="Einsetzen", size=18, gap=2)
e.ex("B2", "Vervollständige den Satz", "copertura", "copertura = Finanzierung",
     "Ogni misura deve avere la sua ___.", instr="Einsetzen", size=18, gap=2)
e.ex("B2", "Vervollständige den Satz", "scaglione", "scaglione = Steuerstufe; 2. Stufe 50.000 → 55.000 Euro (Art. 9)",
     "Il secondo ___ Irpef si allarga fino a 55.000 euro.", instr="Einsetzen", size=18, gap=2)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-approfondimento.svg")
print("P6 saved, exercises so far:", len(REG))
