# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · GIOVANI (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("GIOVANI　JEUNESSE", "La Lucerna", "LIVELLO B1　Alex Fontana vince X Factor　Alex Fontana remporte X Factor")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Alex Fontana vince X Factor", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: B1")
f.para("Giovedì 3 dicembre, all'Unipol Forum di Assago, davanti a più di 7.500 spettatori, Alex Fontana ha vinto la ventesima edizione di X Factor. Ha 27 anni, viene da Secondigliano, a Napoli, ed era nella squadra di Jake La Furia. Il suo inedito è «Vivian»: con la vittoria ha ottenuto un contratto discografico con Warner Music.")
f.para("Secondi i Mad-Dog, terza Patrizia Napolano, quarto Giacomo Calò. E adesso? Alex guarda già a Sanremo: dopo dieci anni di musica, il successo è arrivato in una sera. La sua storia piace ai giovani: dieci anni di prove, poi il palco di X Factor e la vittoria.")
f.para("E sabato 19 dicembre, su Rai 1, c'è la finale della 21ª edizione di «Ballando con le Stelle», con Milly Carlucci. La prima semifinale è andata in onda sabato 5 dicembre: Anna Safroncik, in coppia con Leonardo Lini, ha vinto la puntata con 100 punti bonus e tutti e tre i tesoretti, e ora è in testa alla classifica generale.")
f.para("Tra le favorite per la vittoria finale restano Aurora Ramazzotti, Noemi Bocchi (con Giovanni Pernice) e Monica Guerritore. Chi vincerà sabato 19 dicembre? La redazione vi racconta la finale nel prossimo numero.")
f.box("IL PIANO DELLA SETTIMANA", [
    ("1. Mercoledì: il Dunesday al cinema, Dune e Avengers", "serif", False, INK, 21, 1.36),
    ("2. Giovedì: «Nella gioia e nel dolore» di Özpetek", "serif", False, INK, 21, 1.36),
    ("3. Venerdì: lo sciopero merci; Lecce–Inter, ore 20.45", "serif", False, INK, 21, 1.36),
    ("4. Sabato: la finale di «Ballando»; Roma–Juventus, ore 20.45", "serif", False, INK, 21, 1.36),
    ("5. Domenica: Atalanta–Napoli, ore 20.45", "serif", False, INK, 21, 1.36),
])
f.gloss("il vincitore · l'inedito · il contratto · il tesoretto · la semifinale.")
f.end_report()

# col 3: concerto portrait (260x330 centred) + facts + e tu? (sequential)
ix = COLX[3]
image(p, "concerto.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "Un cantante sul palco, davanti al pubblico: X Factor è il talent più seguito dai giovani.",
              "Foto: Austin Neill — Wikimedia Commons, CC0")
facts = ["Alex Fontana: 27 anni, di Secondigliano (Napoli).",
         "X Factor: finale giovedì 3 dicembre, oltre 7.500 spettatori.",
         "Ballando: finale sabato 19 dicembre, Rai 1."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "I GIOVANI IN NUMERI", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Quale giovane cantante ti piace di più? Écris deux phrases en italien."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　ET TOI ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EXERCICES PAGE 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Les réponses sont page 8 · Retrouvez l'exercice par son numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Lis la page 5 et choisis la bonne réponse.")
e.ex("B1", "Choix multiple", "A", "Alex Fontana a remporté X Factor jeudi 3 dicembre",
     "Alex Fontana ha vinto X Factor... A. il 3 dicembre · B. l'11 dicembre · C. il 19 dicembre", size=20, gap=8)
e.ex("B1", "Choix multiple", "C", "Alex Fontana vient de Secondigliano, à Naples",
     "Alex Fontana viene da... A. Roma · B. Milano · C. Secondigliano, a Napoli", size=20, gap=8)
e.ex("B1", "Choix multiple", "A", "Son inedito, c'est «Vivian»",
     "Il suo inedito è... A. «Vivian» · B. «Senza 'e te» · C. «Ancora»", size=20, gap=8)
e.ex("B1", "Choix multiple", "A", "La finale de «Ballando», c'est samedi 19 dicembre",
     "La finale di «Ballando» è... A. sabato 19 dicembre · B. domenica 20 dicembre · C. venerdì 18 dicembre", size=20, gap=8)
e.ex("B1", "Choix multiple", "B", "Anna Safroncik a gagné la demi-finale avec 100 points bonus",
     "Anna Safroncik ha vinto la semifinale con... A. 50 punti · B. 100 punti bonus · C. 200 punti", size=20, gap=8)
e.keep_next(260)  # B head + bridge + word box + first ex must stay in one column
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("Complète avec des mots du texte. Attention : certains mots vont au pluriel.")
e.para("vincitore · inedito · contratto · tesoretto · semifinale · squadra", 20, "sans", True, OLIVE, 1.35, 6, split=False)
e.ex("B1", "Complète la phrase", "vincitore", "vincitore = vainqueur",
     "Alex Fontana è il ___ di X Factor 2026.", instr="Complète", size=20, gap=8)
e.ex("B1", "Complète la phrase", "inedito", "inedito = la chanson nouvelle, jamais publiée",
     "«Vivian» è l'___ di Alex Fontana.", instr="Complète", size=20, gap=8)
e.ex("B1", "Complète la phrase", "contratto", "contratto = l'accord avec la maison de disques",
     "Con la vittoria Alex ha ottenuto un ___ discografico.", instr="Complète", size=20, gap=8)
e.ex("B1", "Complète la phrase", "tesoretti", "tesoretti = les prix bonus de l'émission",
     "Anna Safroncik ha vinto tutti e tre i ___.", instr="Complète", size=20, gap=8)
e.ex("B1", "Complète la phrase", "semifinale", "semifinale = l'émission avant la finale",
     "La ___ è andata in onda sabato 5 dicembre.", instr="Complète", size=20, gap=8)
e.ex("B1", "Complète la phrase", "squadra", "squadra = le groupe d'un juge",
     "Alex era nella ___ di Jake La Furia.", instr="Complète", size=20, gap=8)
e.keep_next(200)  # C head + bridge + first ex must stay in one column
e.head("C　IL FUTURO", 25)
e.bridge("Complète avec le futuro semplice.")
e.ex("B1", "Complète la phrase", "vedremo", "vedere al futuro, noi: vedremo",
     "Sabato 19 dicembre noi ___ (vedere) la finale di «Ballando».", instr="Complète", size=20, gap=8)
e.ex("B2", "Complète la phrase", "ci saranno", "esserci al futuro, plurale: ci saranno",
     "A Sanremo ___ (esserci) 24 Campioni.", instr="Complète", size=20, gap=8)
e.ex("B1", "Complète la phrase", "canterà", "cantare al futuro, lui: canterà",
     "Alex ___ (cantare) a Sanremo?", instr="Complète", size=20, gap=8)
e.ex("B2", "Complète la phrase", "durerà", "durare al futuro: durerà tutta la sera",
     "La finale ___ (durare) tutta la sera.", instr="Complète", size=20, gap=8)
e.head("D　VERO O FALSO?", 25)
e.ex("B1", "Vrai ou faux", "Vero", "Alex Fontana a remporté X Factor jeudi 3 dicembre",
     "Alex Fontana ha vinto X Factor giovedì 3 dicembre. Vero o falso?", instr="Vrai ou faux", size=20, gap=8)
e.ex("B1", "Vrai ou faux", "Falso", "Alex Fontana vient de Secondigliano, pas de Rome",
     "Alex Fontana viene da Roma. Vero o falso?", instr="Vrai ou faux", size=20, gap=8)
e.ex("B2", "Vrai ou faux", "Falso", "Anna Safroncik est en tête du classement général",
     "Anna Safroncik è ultima in classifica. Vero o falso?", instr="Vrai ou faux", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-giovani.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APPROFONDIMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APPROFONDIMENTO　APPROFONDISSEMENT", "La Lucerna", "LIVELLO B2　La manovra e il caro bollette　La loi de finances et la vie chère")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("La manovra e il caro bollette: i voti veri", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: B2　La legge di bilancio e i numeri")
f.para("La manovra è la legge di bilancio: il documento che dice come lo Stato spende e dove trova i soldi. Il Documento programmatico di bilancio (DPB), mandato a Bruxelles il 15 ottobre, prevede per il 2027 una crescita del +0,8% e un deficit del 3,4% del PIL. Il 28 ottobre il Consiglio dei ministri ha approvato il disegno di legge: circa 26 miliardi di euro, 157 articoli.")
f.para("E adesso comincia la settimana dei voti veri: sono arrivati circa 6.558 emendamenti, di cui circa 700 «segnalati», quelli da portare avanti. Dopo i primi voti in commissione Bilancio, giovedì 3 e venerdì 4 dicembre, i lavori riprendono mercoledì 9 dicembre, dopo il ponte. Giovedì 10 dicembre scade il termine per gli emendamenti dei relatori e del governo: da lì comincia la trattativa vera.")
f.para("Poi il calendario è stretto: votazioni previste anche sabato 12 e domenica 13 dicembre; chiusura dei lavori in commissione attesa entro il 16 dicembre; approdo in Aula il 18 dicembre; via libera definitivo atteso entro il 30–31 dicembre. Altrimenti, esercizio provvisorio. I risultati dei voti del 16 dicembre saranno inseriti prima della stampa (TO-FILL).")
f.para("I nodi? Le pensioni, la sanità, il condono edilizio, la rottamazione. E le tasse? Il disegno di legge, all'articolo 9, allarga il secondo scaglione Irpef: l'aliquota del 33% arriva fino a 55.000 euro di reddito, invece di 50.000. Il forfettario sale a 100.000 euro, in attesa del via libera dell'Unione europea. Il Fondo sanitario arriva a 146,3 miliardi di euro, 3,4 miliardi in più rispetto al 2026. Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti. Ma è solo una proposta: decide il Parlamento. Attenzione: approvato dal governo non vuol dire già legge.")
f.para("E il caro bollette? La presidente del Consiglio Giorgia Meloni ha annunciato ad Atreju un nuovo intervento da 2,5 miliardi di euro contro il caro energia. Ma la tredicesima detassata, a lungo promessa, non è rientrata nella manovra. E il Natale costa di più: i numeri sono a pagina 2.")
f.bridge("Note — À l'heure où nous mettons sous presse, les votes ne sont pas encore terminés : ce numéro ne décrit que la procédure, les dates et les chiffres publics, pas les résultats des votes.")
f.gloss("l'emendamento · lo scaglione · il relatore · la copertura · il deficit.")
f.end_report()

# col 3: timeline + leggere i numeri (sequential, measured)
bx = COLX[3]
p.rect(bx, 200, CW, 640, fill=BOX)
p.text(bx + 22, 240, "LA STRADA DELLA MANOVRA", 22, "sans", True, OLIVE)
steps = [
    ("3–4 DIC.", "Primi voti in commissione Bilancio."),
    ("9 DIC.", "Riprendono i lavori dopo il ponte."),
    ("10 DIC.", "Scade il termine per gli emendamenti."),
    ("12–13 DIC.", "Votazioni anche sabato e domenica."),
    ("16 DIC.", "Chiusura dei lavori in commissione."),
]
sy3 = 282
for w, t in steps:
    p.text(bx + 22, sy3 + 21, w, 20, "sans", True, OLIVE)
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

# ---- Real-data chart: Serie A classifica after MD14 (8 matches played) ----
gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "LA CLASSIFICA DOPO 14 GIORNATE　LE CLASSEMENT APRÈS 14 JOURNÉES", 26, "sans", True, OLIVE)
dpb = [("Lazio", 36),
       ("Roma", 33),
       ("Inter", 33),
       ("Milan", 33),
       ("Como", 29),
       ("Frosinone", 24),
       ("Juventus", 24)]
bx1, bw_, bhh = MX, 2 * CW + GUT, 322
p.rect(bx1, gy + 28, bw_, bhh, fill=BOX)
p.text(bx1 + 22, gy + 68, "PUNTI DOPO 14 GIORNATE　dati reali, dalla Serie A", 21, "sans", True, INK)
yy = gy + 96
for lab, v in dpb:
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    labw = text_w(lab, "serif", True, 20)
    p.rect(bx1 + 40 + labw, yy + 6, v * 16, 22, fill=OLIVE)
    p.text(bx1 + 58 + labw + v * 16, yy + 24, f"{v}", 20.5, "serif", False, INK)
    yy += 29
p.para(bx1 + 22, gy + bhh - 10, "Dopo 8 partite della 14ª giornata; Venezia–Sassuolo e Fiorentina–Cagliari si giocano lunedì 7 dicembre.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
# right box: i numeri della manovra
bx2 = COLX[2]
p.rect(bx2, gy + 28, bw_, bhh, fill=BOX)
p.text(bx2 + 22, gy + 68, "I NUMERI DELLA MANOVRA", 21, "sans", True, INK)
p.para(bx2 + 22, gy + 118, "La manovra vale circa 26 miliardi", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 158, "Contro il caro energia: 2,5 miliardi.", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 198, "La tredicesima detassata non è rientrata nella manovra: la promessa resta fuori dal testo.", 19.5, "serif", False, INK, bw_ - 44, 1.4)
p.para(bx2 + 22, gy + bhh - 62, "PROPOSTA ≠ LEGGE: il testo definitivo si conosce solo alla fine dell'iter in Parlamento.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)

# ---- P6 exercises ----
ey = 1930
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EXERCICES PAGE 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Les réponses sont page 8 · Retrouvez l'exercice par son numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEGGERE IL GRAFICO", 25)
e.bridge("Regarde le graphique du classement et choisis la bonne réponse.")
e.ex("B2", "Choix multiple", "B", "En tête du classement, la Lazio avec 36 points",
     "La prima in classifica è... A. la Roma · B. la Lazio · C. l'Inter", size=18, gap=2)
e.ex("B2", "Choix multiple", "A", "La Roma a 33 points",
     "La Roma ha... A. 33 punti · B. 36 punti · C. 32 punti", size=18, gap=2)
e.ex("B2", "Choix multiple", "C", "36 − 33 = 3",
     "La differenza tra Lazio (36) e Roma (33) è... A. 1 · B. 2 · C. 3", size=18, gap=2)
e.ex("B2", "Choix multiple", "B", "33 + 33 = 66",
     "Roma (33) e Inter (33) insieme fanno... A. 65 punti · B. 66 punti · C. 63 punti", size=18, gap=2)
e.ex("B2", "Choix multiple", "B", "Como a 29 points et est cinquième",
     "Il Como ha... A. 24 punti · B. 29 punti · C. 27 punti", size=18, gap=2)
e.ex("B2", "Choix multiple", "A", "Les points du graphique sont des chiffres réels",
     "I punti del grafico sono... A. dati reali · B. dati inventati per l'esercizio · C. punti di ieri", size=18, gap=2)
e.head("B　COMPRENSIONE", 25)
e.ex("B2", "Choix multiple", "B", "La manovra est la loi de finances",
     "La manovra è... A. una festa · B. la legge di bilancio · C. un film", size=18, gap=2)
e.ex("B2", "Choix multiple", "A", "Il y a environ 6.558 amendements",
     "Gli emendamenti sono circa... A. 6.558 · B. 660 · C. 66.000", size=18, gap=2)
e.ex("B2", "Choix multiple", "A", "Le DPB a été envoyé à Bruxelles le 15 ottobre",
     "Il DPB è stato mandato a Bruxelles... A. il 15 ottobre · B. il 19 ottobre · C. il 28 ottobre", size=18, gap=2)
e.ex("B2", "Choix multiple", "B", "L'intervention contre la vie chère est de 2,5 milliards",
     "L'intervento contro il caro energia è di... A. 26 miliardi · B. 2,5 miliardi · C. 57,4 miliardi", size=18, gap=2)
e.head("C　IL CONGIUNTIVO", 25)
e.ex("B2", "Complète la phrase", "cambi", "è probabile che + subjonctif : cambi",
     "È probabile che il testo ___ (cambiare) ancora prima del voto.", instr="Complète", size=18, gap=2)
e.ex("B2", "Complète la phrase", "voti", "è possibile che + subjonctif : voti",
     "È possibile che la Camera ___ (votare) il testo a dicembre.", instr="Complète", size=18, gap=2)
e.ex("B2", "Complète la phrase", "trovi", "bisogna che + subjonctif : trovi",
     "Bisogna che il governo ___ (trovare) le coperture.", instr="Complète", size=18, gap=2)
e.ex("B2", "Complète la phrase", "decida", "è importante che + subjonctif : decida",
     "È importante che il Parlamento ___ (decidere) in tempo.", instr="Complète", size=18, gap=2)
e.head("D　LE PAROLE DELLA MANOVRA", 23)
e.bridge("Complète avec des mots du texte : manovra · deficit · copertura · scaglione")
e.ex("B2", "Complète la phrase", "manovra", "La manovra est la loi de finances",
     "La ___ è la legge di bilancio.", instr="Complète", size=18, gap=2)
e.ex("B2", "Complète la phrase", "deficit", "Le déficit prévu pour 2027 est de 3,4 % du PIB",
     "Il ___ previsto per il 2027 è del 3,4% del PIL.", instr="Complète", size=18, gap=2)
e.ex("B2", "Complète la phrase", "copertura", "Chaque mesure doit avoir son financement",
     "Ogni misura deve avere la sua ___.", instr="Complète", size=18, gap=2)
e.ex("B2", "Complète la phrase", "scaglione", "La tranche s'élargit (art. 9)",
     "Il secondo ___ Irpef si allarga fino a 55.000 euro.", instr="Complète", size=18, gap=2)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-approfondimento.svg")
print("P6 saved, exercises so far:", len(REG))
