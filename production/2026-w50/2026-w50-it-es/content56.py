# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · GIOVANI (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("GIOVANI　JÓVENES", "La Lucerna", "LIVELLO B1　Sarà Sanremo")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Sarà Sanremo: sei voci, due vincitori", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: B1")
f.para("Venerdì 11 dicembre, alle 21.30, su Rai 1, dal Teatro del Casinò di Sanremo, si gioca «Sarà Sanremo»: i sei finalisti cantano un brano inedito per un posto tra i Campioni di Sanremo 2027. Decide la commissione musicale: non c'è il televoto. E la sorpresa: i vincitori sono stati due.")
f.para("I sei finalisti: Florinda con «Senza 'e te», Petit con «Sei tu», Santamarea con «Tutto questo mare dentro», Lens con «Che scemo», Nausica e l'Inganno con «Ancora», Primogenito con «Ho già le mie battaglie». Hanno vinto ex aequo Primogenito e Santamarea, e il direttore artistico Stefano De Martino li ha ammessi entrambi: i Campioni di Sanremo 2027 saranno venticinque, non ventiquattro.")
f.para("Sanremo 2027 si tiene dal 16 al 20 febbraio, al Teatro Ariston. A febbraio Primogenito canterà «Una carezza a mano chiusa» e Santamarea «Chiamami temporale». I 23 Big svelati da De Martino: Salmo, Emma, Loredana Bertè, Centomilacarie, Gaia, Tamango, Annalisa, FreshMula, Paola&Chiara, Alfa, Sarah Toscano, Ghali, California, Tananai, Emma Nolde, Settembre, Jalisse, Rose Villain, 22Simba, The Kolors, Diodato, Lumiero e Achille Lauro. E intanto gli italiani scommettono: al TotoFestival, il gioco dei pronostici, sono arrivate quasi 16.000 schedine in due settimane.")
f.para("I più pronosticati? Emma Marrone, con il 30,7% delle schedine, poi Alfa con il 22,8% e i Jalisse con il 22,5%. Ma il verdetto vero arriva venerdì 11 dicembre.")
f.box("IL PIANO DELLA SETTIMANA", [
    ("1. Lunedì: la Prima della Scala, «Otello»", "serif", False, INK, 21, 1.36),
    ("2. Martedì: l'Immacolata, festa nazionale", "serif", False, INK, 21, 1.36),
    ("3. Mercoledì: riprende la manovra in commissione", "serif", False, INK, 21, 1.36),
    ("4. Venerdì: «Sarà Sanremo», ore 21.30 su Rai 1", "serif", False, INK, 21, 1.36),
    ("5. Domenica: il derby Lazio–Roma, ore 12.30", "serif", False, INK, 21, 1.36),
])
f.gloss("il finalista · il brano · l'inedito · la commissione · il pronostico.")
f.end_report()

# col 3: mina portrait (260x330 centred) + facts + e tu? (sequential)
ix = COLX[3]
image(p, "mina1960.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "Mina al Festival di Sanremo del 1960: Sanremo è la storia della musica italiana.",
              "Foto: autore sconosciuto — Wikimedia Commons, dominio pubblico")
facts = ["Sanremo Giovani: sei finalisti, due vincitori ex aequo tra i Big.",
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
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　¿Y TÚ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P5 col3 ends", ey3 + eh)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EJERCICIOS PÁGINA 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Las respuestas están en la página 8 · Busca el ejercicio por su número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Lee la página 5 y elige la respuesta correcta.")
e.ex("B1", "Opción múltiple", "B", "Hay seis finalistas de Sanremo Giovani",
     "I finalisti di Sanremo Giovani sono... A. quattro · B. sei · C. ventiquattro", size=20, gap=8)
e.ex("B1", "Opción múltiple", "B", "La final es el viernes 11 de diciembre",
     "La finale «Sarà Sanremo» è... A. il 6 dicembre · B. l'11 dicembre · C. il 16 febbraio", size=20, gap=8)
e.ex("B1", "Opción múltiple", "C", "A los ganadores los elige el jurado musical, sin televoto",
     "I vincitori sono scelti... A. dal televoto · B. dal pubblico · C. dalla commissione musicale", size=20, gap=8)
e.ex("B1", "Opción múltiple", "A", "Sanremo 2027 se celebra del 16 al 20 de febrero",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=20, gap=8)
e.ex("B1", "Opción múltiple", "A", "Emma Marrone es la favorita, con el 30,7 %",
     "La più pronosticata al TotoFestival è... A. Emma Marrone · B. Alfa · C. i Jalisse", size=20, gap=8)
e.keep_next(260)  # B head + bridge + word box + first ex must stay in one column
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("Completa con palabras del texto. Atención: algunas palabras van en plural.")
e.para("finalista · brano · commissione · vincitori · direttore · canzone", 20, "sans", True, OLIVE, 1.35, 6, split=False)
e.ex("B1", "Completa la frase", "finalisti", "finalisti = finalistas (plural)",
     "I sei ___ di Sanremo Giovani aspettano la finale.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "brano", "brano = la canción en competición",
     "Ogni finalista canta un ___ nuovo.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "commissione", "commissione = jurado",
     "I vincitori sono scelti dalla ___ musicale.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "vincitori", "vincitori = ganadores",
     "I due ___ diventano Campioni di Sanremo 2027.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "direttore", "direttore artistico = director artístico",
     "Stefano De Martino è il ___ artistico di Sanremo.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "canzoni", "canzoni = canciones (plural)",
     "Sei giovani, sei ___, due vincitori.", instr="Completa", size=20, gap=8)
e.keep_next(200)  # C head + bridge + first ex must stay in one column
e.head("C　IL FUTURO", 25)
e.bridge("Completa con el futuro semplice.")
e.ex("B1", "Completa la frase", "vedremo", "vedere al futuro, noi: vedremo",
     "Venerdì 11 dicembre noi ___ (vedere) la finale in televisione.", instr="Completa", size=20, gap=8)
e.ex("B2", "Completa la frase", "ci saranno", "esserci al futuro: ci saranno due vincitori",
     "A Sanremo ___ (esserci) due vincitori.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "canteranno", "cantare al futuro, loro: canteranno",
     "I sei finalisti ___ (cantare) dal Teatro del Casinò.", instr="Completa", size=20, gap=8)
e.ex("B2", "Completa la frase", "durerà", "durare al futuro: durerà cinque giorni",
     "Sanremo 2027 ___ (durare) dal 16 al 20 febbraio.", instr="Completa", size=20, gap=8)
e.head("D　VERO O FALSO?", 25)
e.ex("B1", "Verdadero o falso", "Vero", "Hay seis finalistas de Sanremo Giovani",
     "Hay seis finalistas de Sanremo Giovani. Vero o falso?", instr="Verdadero o falso", size=20, gap=8)
e.ex("B1", "Verdadero o falso", "Falso", "A los ganadores los elige el jurado, no el televoto",
     "I vincitori sono scelti dal televoto. Vero o falso?", instr="Verdadero o falso", size=20, gap=8)
e.ex("B2", "Verdadero o falso", "Falso", "El Festival termina el 2 de diciembre",
     "Il Torino Film Festival chiude il 24 novembre. Vero o falso?", instr="Verdadero o falso", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-giovani.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APPROFONDIMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APPROFONDIMENTO　EN PROFUNDIDAD", "La Lucerna", "LIVELLO B2　La manovra verso il voto　La ley de presupuestos camino de la votación")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("La manovra: la settimana dei voti veri", 37)
f.byline("Dalla redazione de La Lucerna　Livello di lettura: B2　La legge di bilancio e i numeri")
f.para("La manovra è la legge di bilancio: il documento che dice come lo Stato spende e dove trova i soldi. Il Documento programmatico di bilancio (DPB), mandato a Bruxelles il 15 ottobre, prevede per il 2027 una crescita del +0,8% e un deficit del 3,4% del PIL. Il 28 ottobre il Consiglio dei ministri ha approvato il disegno di legge: circa 26 miliardi di euro, 157 articoli.")
f.para("E adesso comincia la settimana dei voti veri: sono arrivati circa 6.558 emendamenti, di cui circa 700 «segnalati», quelli da portare avanti. Dopo i primi voti in commissione Bilancio, giovedì 3 e venerdì 4 dicembre, i lavori riprendono mercoledì 9 dicembre, dopo il ponte. Giovedì 10 dicembre scade il termine per gli emendamenti dei relatori e del governo: da lì comincia la trattativa vera.")
f.para("Poi il calendario è stretto: votazioni previste anche sabato 12 e domenica 13 dicembre; chiusura dei lavori in commissione attesa entro il 16 dicembre; approdo in Aula il 18 dicembre; via libera definitivo atteso entro il 30–31 dicembre. Altrimenti, esercizio provvisorio.")
f.para("I nodi? Le pensioni, la sanità, il condono edilizio, la rottamazione. E le tasse? Il disegno di legge, all'articolo 9, allarga il secondo scaglione Irpef: l'aliquota del 33% arriva fino a 55.000 euro di reddito, invece di 50.000. Il forfettario sale a 100.000 euro, in attesa del via libera dell'Unione europea. Il Fondo sanitario arriva a 146,3 miliardi di euro, 3,4 miliardi in più. Ogni misura deve avere la sua copertura: i soldi per pagarla devono essere già previsti. Ma è solo una proposta: decide il Parlamento. Attenzione: approvato dal governo non vuol dire già legge.")
f.bridge("Nota — Al cierre de la edición las votaciones aún no han terminado: este número solo describe el procedimiento, las fechas y las cifras públicas, no los resultados de las votaciones.")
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

# ---- Real-data chart: Serie A classifica after MD13 (8 matches played) ----
gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "LA CLASSIFICA DOPO 13 GIORNATE　LA CLASIFICACIÓN TRAS 13 JORNADAS", 26, "sans", True, OLIVE)
dpb = [("Lazio", 35),
       ("Roma", 33),
       ("Inter", 32),
       ("Milan", 30),
       ("Como", 29),
       ("Frosinone", 23),
       ("Juventus", 21)]
bx1, bw_, bhh = MX, 2 * CW + GUT, 322
p.rect(bx1, gy + 28, bw_, bhh, fill=BOX)
p.text(bx1 + 22, gy + 68, "PUNTI DOPO 13 GIORNATE　dati reali, dalla Serie A", 21, "sans", True, INK)
yy = gy + 96
for lab, v in dpb:
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    labw = text_w(lab, "serif", True, 20)
    p.rect(bx1 + 40 + labw, yy + 6, v * 16, 22, fill=OLIVE)
    p.text(bx1 + 58 + labw + v * 16, yy + 24, f"{v}", 20.5, "serif", False, INK)
    yy += 29
p.para(bx1 + 22, gy + bhh - 10, "Classifica completa: lunedì 30 novembre Lecce–Atalanta 1–2 e Cagliari–Milan 0–1.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
# right box: ranking UEFA
bx2 = COLX[2]
p.rect(bx2, gy + 28, bw_, bhh, fill=BOX)
p.text(bx2 + 22, gy + 68, "IL RANKING UEFA", 21, "sans", True, INK)
p.para(bx2 + 22, gy + 118, "L'Italia insegue il quinto posto", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 158, "Nel ranking stagionale l'Italia è 6ª con 9,214 punti.", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 198, "La 6ª giornata di Champions è l'8 e il 9 dicembre; giovedì 10 dicembre tocca a Europa League e Conference League.", 19.5, "serif", False, INK, bw_ - 44, 1.4)
p.para(bx2 + 22, gy + bhh - 62, "PROPOSTA ≠ LEGGE: il testo definitivo si conosce solo alla fine dell'iter in Parlamento.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)

# ---- P6 exercises ----
ey = 1930
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EJERCICIOS PÁGINA 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Las respuestas están en la página 8 · Busca el ejercicio por su número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEGGERE IL GRAFICO", 25)
e.bridge("Mira el gráfico de la clasificación y elige la respuesta correcta.")
e.ex("B2", "Opción múltiple", "B", "Primera en la clasificación, la Lazio con 35 puntos",
     "La prima in classifica è... A. la Roma · B. la Lazio · C. l'Inter", size=18, gap=2)
e.ex("B2", "Opción múltiple", "A", "La Roma tiene 33 puntos",
     "La Roma ha... A. 33 punti · B. 35 punti · C. 32 punti", size=18, gap=2)
e.ex("B2", "Opción múltiple", "B", "35 − 33 = 2",
     "La differenza tra Lazio (35) e Roma (33) è... A. 1 · B. 2 · C. 3", size=18, gap=2)
e.ex("B2", "Opción múltiple", "A", "33 + 32 = 65",
     "Roma (33) e Inter (32) insieme fanno... A. 65 punti · B. 67 punti · C. 63 punti", size=18, gap=2)
e.ex("B2", "Opción múltiple", "B", "El Como tiene 29 puntos y es cuarto",
     "Il Como ha... A. 21 punti · B. 29 punti · C. 27 punti", size=18, gap=2)
e.ex("B2", "Opción múltiple", "A", "Los puntos del gráfico son datos reales",
     "I punti del grafico sono... A. dati reali · B. dati inventati per l'esercizio · C. punti di ieri", size=18, gap=2)
e.head("B　COMPRENSIONE", 25)
e.ex("B2", "Opción múltiple", "B", "La manovra es la ley de presupuestos",
     "La manovra è... A. una festa · B. la legge di bilancio · C. un film", size=18, gap=2)
e.ex("B2", "Opción múltiple", "A", "Hay unas 6.558 enmiendas",
     "Gli emendamenti sono circa... A. 6.558 · B. 660 · C. 66.000", size=18, gap=2)
e.ex("B2", "Opción múltiple", "A", "El DPB se envió a Bruselas el 15 de octubre",
     "Il DPB è stato mandato a Bruxelles... A. il 15 ottobre · B. il 19 ottobre · C. il 28 ottobre", size=18, gap=2)
e.ex("B2", "Opción múltiple", "B", "El crecimiento previsto para 2027 es del +0,8 %",
     "La crescita prevista per il 2027 è... A. +3,4% · B. +0,8% · C. +5%", size=18, gap=2)
e.head("C　IL CONGIUNTIVO", 25)
e.ex("B2", "Completa la frase", "cambi", "è probabile che + subjuntivo: cambi",
     "È probabile che il testo ___ (cambiare) ancora prima del voto.", instr="Completa", size=18, gap=2)
e.ex("B2", "Completa la frase", "voti", "è possibile che + subjuntivo: voti",
     "È possibile che la Camera ___ (votare) il testo a dicembre.", instr="Completa", size=18, gap=2)
e.ex("B2", "Completa la frase", "trovi", "bisogna che + subjuntivo: trovi",
     "Bisogna che il governo ___ (trovare) le coperture.", instr="Completa", size=18, gap=2)
e.ex("B2", "Completa la frase", "decida", "è importante che + subjuntivo: decida",
     "È importante che il Parlamento ___ (decidere) in tempo.", instr="Completa", size=18, gap=2)
e.head("D　LE PAROLE DELLA MANOVRA", 23)
e.bridge("Completa con palabras del texto: manovra · deficit · copertura · scaglione")
e.ex("B2", "Completa la frase", "manovra", "La manovra es la ley de presupuestos",
     "La ___ è la legge di bilancio.", instr="Completa", size=18, gap=2)
e.ex("B2", "Completa la frase", "deficit", "El déficit previsto para 2027 es del 3,4 % del PIB",
     "Il ___ previsto per il 2027 è del 3,4% del PIL.", instr="Completa", size=18, gap=2)
e.ex("B2", "Completa la frase", "copertura", "Cada medida debe tener su financiación",
     "Ogni misura deve avere la sua ___.", instr="Completa", size=18, gap=2)
e.ex("B2", "Completa la frase", "scaglione", "El tramo se amplía (art. 9)",
     "Il secondo ___ Irpef si allarga fino a 55.000 euro.", instr="Completa", size=18, gap=2)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-approfondimento.svg")
print("P6 saved, exercises so far:", len(REG))
