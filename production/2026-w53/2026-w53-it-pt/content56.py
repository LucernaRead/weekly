# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · GIOVANI (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("GIOVANI　JUVENTUDE", "La Lucerna", "LIVELLO B1　Sanremo e buoni propositi　Sanremo e boas resoluções")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("25 canzoni segrete e i desideri del 2027", 37)
f.byline("Dalla redazione de La Lucerna　Livello: B1")
f.para("Le canzoni di Sanremo 2027 esistono già, ma nessuno le ha ascoltate: sono 25, una per ogni Campione, e saranno cantate per la prima volta al Teatro Ariston dal 16 al 20 febbraio. Per ora conosciamo solo i nomi dei cantanti e i titoli: tra i Campioni ci sono Salmo, alla sua prima volta a Sanremo, Ghali, Annalisa, Achille Lauro, Alfa, Tananai e The Kolors, e torna anche Jalisse.")
f.para("La notte del 31 dicembre, però, alcuni di loro sono già nelle piazze: Salmo canta a Sassari con Zucchero, The Kolors sono nel programma di Canale 5 da Alghero e Rose Villain canta a Milano. Prima il Capodanno in piazza, poi le canzoni nuove a febbraio: è la strada dei giovani cantanti italiani.")
f.para("E i buoni propositi? Secondo l'indagine Acri-Ipsos Doxa sul risparmio, i giovani della Gen Z sono ottimisti per sé stessi, ma pessimisti per l'Italia: il 41% non ha un obiettivo chiaro di risparmio e solo il 10% ha una pensione integrativa. Secondo l'Osservatorio GenerationShip 2026 (Changes Unipol), tra gli occupati di 18–35 anni uno su tre non mette da parte soldi e solo il 27% ci riesce ogni mese.")
f.para("E il cinema dei giovani? Venerdì 1 gennaio esce «Angry Birds 3», con le voci italiane di Alessandro Cattelan e Maccio Capatonda: una storia di famiglia, per cominciare l'anno ridendo. La classifica del fine settimana è TO-FILL.")
f.para("I titoli delle canzoni sono già una piccola lezione: nomi, verbi e immagini. A febbraio ascolteremo le parole intere; a Capodanno, le voci nelle piazze.", 23.5)
f.box("IL PIANO DELLA SETTIMANA", [
    ("1. Lunedì: lo sci di Bormio, discesa libera", "serif", False, INK, 21, 1.36),
    ("2. Martedì e mercoledì: la pallavolo di Coppa Italia", "serif", False, INK, 21, 1.36),
    ("3. Giovedì: Capodanno in piazza, brindisi a mezzanotte", "serif", False, INK, 21, 1.36),
    ("4. Venerdì: «Angry Birds 3» al cinema", "serif", False, INK, 21, 1.36),
    ("5. Sabato e domenica: la Serie A ricomincia", "serif", False, INK, 21, 1.36),
])
f.para("E il vostro proposito per il 2027? Scrivetelo in italiano, in due frasi: a pagina 7 le lettere dei lettori aspettano le vostre parole vere.", 23.5)
f.para("Due titoli li conosciamo già dalla settimana scorsa: Primogenito e Santamarea, vincitori tra i Giovani, cantano «Una carezza a mano chiusa» e «Chiamami temporale». Sono immagini, non solo parole: una carezza con la mano chiusa è una carezza che non arriva, un temporale è una tempesta improvvisa. I titoli italiani sono piccole poesie.", 23.5)
f.para("E i soldi dei giovani? La stessa indagine GenerationShip: metà dei lavoratori di 23–35 anni guadagna meno di 1.500 euro netti al mese. Il buon proposito più difficile, per molti, non è lo sport: è mettere da parte qualcosa.", 23.5)
f.para("Per questo i buoni propositi del 2027 sono concreti: un piccolo risparmio ogni mese, un libro in italiano, una canzone di Sanremo da imparare a memoria a febbraio. Piccoli passi, come le lenticchie del cenone: una alla volta.", 23.5)
f.gloss("il Campione · il titolo · il risparmio · l'obiettivo · la pensione integrativa.")
f.para("Intanto, il 31 dicembre la musica è nelle piazze e nelle case: chi canta, chi balla, chi guarda la televisione in famiglia. Il 2027 comincia con una canzone: a febbraio sapremo quale.", 23.5)
f.end_report()

ix = COLX[3]
image(p, "mina1960.jpg", ix + 81, 200, 260, 330)
cy3 = caption(p, ix + 81, 530, 260, "Mina no Festival de Sanremo de 1960: em 2027, os Campioni serão 25, com canções ainda secretas.",
              "Foto: autor desconhecido — Wikimedia Commons, domínio público")
facts = ["25 Campioni, 25 canzoni nuove: Sanremo, 16–20 febbraio.",
         "Salmo a Sassari il 31 dicembre, poi all'Ariston.",
         "Gen Z: ottimisti per sé, pessimisti per l'Italia."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "I GIOVANI IN NUMERI", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Qual è il tuo buon proposito per il 2027? Escreve duas frases em italiano."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　E TU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P5 col3 ends", ey3 + eh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EXERCÍCIOS PÁGINA 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "As respostas estão na página 8 · Encontra o exercício pelo número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　COMPRENSIONE", 25)
e.bridge("Lê a página 5 e escolhe a resposta certa.")
e.ex("B1", "Escolha múltipla", "A", "As canções de Sanremo serão cantadas em fevereiro",
     "Le canzoni di Sanremo 2027 saranno cantate... A. a febbraio all'Ariston · B. il 31 dicembre in piazza · C. a Natale in televisione", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "C", "Salmo canta em Sassari a 31 de dezembro",
     "La notte del 31 dicembre Salmo canta... A. a Milano · B. ad Alghero · C. a Sassari", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "A", "Os jovens são otimistas para si, pessimistas para Itália",
     "Secondo l'indagine, i giovani sono... A. ottimisti per sé, pessimisti per l'Italia · B. ottimisti per tutto · C. pessimisti per tutto", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "A", "«Angry Birds 3» estreia a 1 de janeiro",
     "«Angry Birds 3» esce... A. il 1 gennaio · B. il 31 dicembre · C. il 16 febbraio", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "B", "Os Campioni de Sanremo são 25",
     "I Campioni di Sanremo 2027 sono... A. 24 · B. 25 · C. 19", size=20, gap=8)
e.keep_next(260)
e.head("B　LE PAROLE DEL TESTO", 25)
e.bridge("Completa com as palavras do texto. Atenção: algumas palavras vão para o plural.")
e.para("titolo · risparmio · obiettivo · piazza · canzone · proposito", 20, "sans", True, OLIVE, 1.35, 6, split=False)
e.ex("B1", "Completa a frase", "titoli", "Por agora conhecemos os nomes e os títulos",
     "Per ora conosciamo solo i nomi e i ___ delle canzoni.", instr="Completa a frase", size=20, gap=8)
e.ex("B1", "Completa a frase", "risparmio", "O inquérito Acri-Ipsos Doxa é sobre a poupança",
     "L'indagine Acri-Ipsos Doxa parla del ___ degli italiani.", instr="Completa a frase", size=20, gap=8)
e.ex("B1", "Completa a frase", "obiettivo", "41% não têm um objetivo claro de poupança",
     "Il 41% dei giovani non ha un ___ chiaro di risparmio.", instr="Completa a frase", size=20, gap=8)
e.ex("B1", "Completa a frase", "piazza", "O Ano Novo na praça, depois as canções em fevereiro",
     "Prima il Capodanno in ___, poi le canzoni nuove.", instr="Completa a frase", size=20, gap=8)
e.ex("B1", "Completa a frase", "canzoni", "As canções de Sanremo são 25 e secretas",
     "Le ___ di Sanremo sono 25 e ancora segrete.", instr="Completa a frase", size=20, gap=8)
e.ex("B1", "Completa a frase", "proposito", "A tua boa resolução para 2027",
     "Qual è il tuo buon ___ per il 2027?", instr="Completa a frase", size=20, gap=8)
e.keep_next(200)
e.head("C　IL FUTURO", 25)
e.bridge("Completa com o futuro simples.")
e.ex("B1", "Completa a frase", "canterà", "cantare al futuro: Salmo canterà a Sassari",
     "Il 31 dicembre Salmo ___ (cantare) a Sassari.", instr="Completa a frase", size=20, gap=8)
e.ex("B2", "Completa a frase", "ci saranno", "esserci al futuro, plurale: ci saranno",
     "A Sanremo ___ (esserci) 25 Campioni.", instr="Completa a frase", size=20, gap=8)
e.ex("B1", "Completa a frase", "ascolteremo", "ascoltare al futuro, noi: ascolteremo",
     "A febbraio noi ___ (ascoltare) le canzoni nuove.", instr="Completa a frase", size=20, gap=8)
e.ex("B2", "Completa a frase", "durerà", "durare al futuro: il Festival durerà cinque giorni",
     "Il Festival ___ (durare) dal 16 al 20 febbraio.", instr="Completa a frase", size=20, gap=8)
e.keep_next(430)
e.head("D　VERO O FALSO?", 25)
e.ex("B1", "Verdadeiro ou falso", "Vero", "As canções de Sanremo são novas e secretas",
     "Le canzoni di Sanremo 2027 sono nuove e ancora segrete. Vero o falso?", instr="Verdadeiro ou falso", size=20, gap=8)
e.ex("B1", "Verdadeiro ou falso", "Falso", "É a primeira vez de Salmo em Sanremo",
     "Salmo ha già cantato molte volte a Sanremo. Vero o falso?", instr="Verdadeiro ou falso", size=20, gap=8)
e.ex("B2", "Verdadeiro ou falso", "Falso", "Só 10% dos jovens têm pensão complementar",
     "Quasi tutti i giovani hanno una pensione integrativa. Vero o falso?", instr="Verdadeiro ou falso", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-giovani.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · APPROFONDIMENTO (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("APPROFONDIMENTO　DOSSIÊ", "La Lucerna", "LIVELLO B2　La manovra e i conti di Capodanno　A manovra e as contas")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1520, tag="P6-main")
f.title("L'ultima settimana della manovra", 37)
f.byline("Dalla redazione de La Lucerna　Livello: B2　La legge di bilancio e i numeri")
f.para("Mentre l'Italia prepara il cenone, a Roma il Parlamento chiude l'anno con la manovra, la legge di bilancio 2027: il Senato la esamina dal 28 al 30 dicembre e deve approvarla entro giovedì 31 dicembre, senza cambiare il testo che la Camera è chiamata ad approvare prima di Natale. Se la scadenza salta, scatta l'esercizio provvisorio: per non più di quattro mesi lo Stato spende un dodicesimo del bilancio ogni mese.")
f.para("Il percorso è stretto: alla Camera il voto di fiducia è in programma la sera del 21 dicembre e il voto finale il 22 dicembre, prima di Natale. Con la fiducia si vota sul testo del governo, prendere o lasciare. In Senato, poi, il testo deve passare così com'è: una sola modifica farebbe tornare la legge alla Camera, e il tempo non ci sarebbe. L'esito dei voti e la pubblicazione in Gazzetta Ufficiale sono TO-FILL.")
f.para("I numeri di partenza li conosciamo: la manovra vale circa 26 miliardi di euro. Ma approvato dal governo non vuol dire già legge: la legge esiste solo alla fine dell'iter, quando il testo è pubblicato in Gazzetta Ufficiale ed entra in vigore, il 1 gennaio.")
f.para("E le famiglie? A pagina 2 abbiamo visto i conti del cenone: 57,78 euro a persona per il menu classico, 33,27 per quello economico, secondo Federconsumatori. E per i viaggi di Capodanno, secondo Tecnè per Federalberghi, la spesa media è di 679 euro a persona: 582 euro in Italia, 1.388 all'estero.")
f.para("Capodanno, giovedì 31 dicembre, è quindi una scadenza doppia: a mezzanotte il brindisi nelle piazze, e entro la stessa notte l'ultima firma sulla legge. Il nuovo anno comincia con i conti in ordine, o con l'esercizio provvisorio.")
f.para("Per chi legge i numeri, la regola è semplice: una cifra senza fonte e senza data non è un'informazione, è una voce. Le indagini di questa pagina hanno una fonte e un nome: Federconsumatori per la tavola, Federalberghi per i viaggi. Due fotografie diverse dello stesso Capodanno.", 23.5)
f.para("E attenzione alle parole: «fiducia», «maxiemendamento» ed «esercizio provvisorio» non sono sinonimi. La fiducia è un voto, il maxiemendamento è un testo, l'esercizio provvisorio è la conseguenza di una scadenza mancata.", 23.5)
f.para("Un'ultima parola sul calendario: il Senato lavora dal 28 al 30 dicembre, tra Natale e Capodanno, perché la scadenza del 31 dicembre è scritta nella Costituzione. L'esercizio provvisorio, infatti, può durare al massimo quattro mesi: è una rete di sicurezza, non un programma di governo.", 23.5)
f.para("E il Presidente della Repubblica? La sera del 31 dicembre, come ogni anno, è atteso il suo messaggio di fine anno in televisione: l'orario e le parole saranno riportati dopo la diretta (TO-FILL). Prima il messaggio, poi il cenone, infine il brindisi: è il rito italiano dell'ultimo giorno dell'anno.", 23.5)
f.bridge("Nota — à data de impressão, as votações finais ainda não terminaram: este número descreve o procedimento, as datas e os números públicos, não os resultados.")
f.para("La parola della settimana è scadenza: la manovra il 31 dicembre, il cenone a mezzanotte.", 23.5)
f.gloss("la fiducia · il maxiemendamento · l'esercizio provvisorio · la Gazzetta Ufficiale · entrare in vigore.")
f.end_report()

bx = COLX[3]
p.rect(bx, 200, CW, 640, fill=BOX)
p.text(bx + 22, 240, "LA STRADA DELLA MANOVRA", 22, "sans", True, OLIVE)
steps = [
    ("21–22 DIC.", "Alla Camera, in programma: fiducia e voto finale."),
    ("28–30 DIC.", "Il Senato esamina il testo, senza modifiche."),
    ("31 DIC.", "Scadenza: approvazione entro Capodanno."),
    ("POI", "Firma del Presidente e Gazzetta Ufficiale."),
    ("1 GEN.", "La legge entra in vigore."),
]
sy3 = 282
for w, t in steps:
    p.text(bx + 22, sy3 + 21, w, 20, "sans", True, OLIVE)
    sy3 = p.para(bx + 22, sy3 + 52, t, 21, "serif", False, INK, CW - 44, 1.4) + 16
by3 = 866
bb = ("Davanti a una cifra, fai tre domande: chi la pubblica? Quando? "
      "È una proposta o una legge votata? Senza queste tre risposte, un numero dice poco.")
bh = 62 + len(wrap(bb, "serif", False, 21.5, CW - 44)) * 30.5 + 16
p.rect(bx, by3, CW, bh, fill=BOX)
yy3 = by3 + 16
p.text(bx + 22, yy3 + 26, "LEGGERE I NUMERI", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, bb, 21.5, "serif", False, INK, CW - 44, 1.42)
print("P6 col3 ends", by3 + bh)

gy = 1566
p.hline(MX, RIGHT, gy - 18, OLIVE, 2)
p.text(MX, gy + 10, "I CONTI DI CAPODANNO: TAVOLA E VIAGGI　AS CONTAS DO ANO NOVO", 26, "sans", True, OLIVE)
dpb = [("Cenone classico", 57.78, "57,78"), ("Cenone economico", 33.27, "33,27"),
       ("Viaggio in Italia", 582, "582"), ("Viaggio all'estero", 1388, "1.388")]
bx1, bw_, bhh = MX, 2 * CW + GUT, 322
p.rect(bx1, gy + 28, bw_, bhh, fill=BOX)
p.text(bx1 + 22, gy + 68, "EURO A PERSONA　dati reali: Federconsumatori e Federalberghi", 19, "sans", True, INK)
yy = gy + 96
scales = [0.28, 0.28, 0.28, 0.28]
for (lab, v, vs), sc in zip(dpb, scales):
    p.text(bx1 + 22, yy + 24, lab, 20, "serif", True, INK)
    p.rect(bx1 + 262, yy + 6, v * sc, 22, fill=OLIVE)
    p.text(bx1 + 280 + v * sc, yy + 24, vs, 20.5, "serif", False, INK)
    yy += 27
p.para(bx1 + 22, gy + bhh - 40, "Una sola scala per tutti: cenone (Federconsumatori) e viaggi (Tecnè per Federalberghi).", 17.5, "sans", False, GREY, bw_ - 44, 1.3)
bx2 = COLX[2]
p.rect(bx2, gy + 28, bw_, bhh, fill=BOX)
p.text(bx2 + 22, gy + 68, "I NUMERI DEI VIAGGI", 21, "sans", True, INK)
p.para(bx2 + 22, gy + 118, "10 milioni in viaggio per Capodanno", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 158, "Per tutte le feste il 91% resta in Italia; spesa media 679 euro.", 23, "serif", True, INK, bw_ - 44, 1.35)
p.para(bx2 + 22, gy + 198, "Montagna 33,5%, città d'arte 27,3%: tra chi parte solo per Capodanno e resta in Italia (Tecnè per Federalberghi).", 19.5, "serif", False, INK, bw_ - 44, 1.4)
p.para(bx2 + 22, gy + bhh - 62, "PROPOSTA ≠ LEGGE: il testo definitivo si conosce solo alla fine dell'iter in Parlamento.", 17.5, "sans", False, GREY, bw_ - 44, 1.3)

ey = 1930
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EXERCÍCIOS PÁGINA 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "As respostas estão na página 8 · Encontra o exercício pelo número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEGGERE IL GRAFICO", 25)
e.bridge("Olha para o gráfico das contas e escolhe a resposta certa.")
e.ex("B2", "Escolha múltipla", "B", "O cenone clássico custa 57,78 euros",
     "Il cenone classico costa... A. 33,27 euro · B. 57,78 euro · C. 679 euro", size=18, gap=2)
e.ex("B2", "Escolha múltipla", "A", "57,78 − 33,27 = 24,51 euros de diferença",
     "La differenza tra i due cenoni è... A. 24,51 euro · B. 20 euro · C. 91 euro", size=18, gap=2)
e.ex("B2", "Escolha múltipla", "C", "A viagem ao estrangeiro custa 1.388 euros em média",
     "Il viaggio all'estero costa in media... A. 582 euro · B. 679 euro · C. 1.388 euro", size=18, gap=2)
e.ex("B2", "Escolha múltipla", "B", "582 + 679 = 1.261 (soma de duas médias diferentes)",
     "582 + 679 fa... A. 1.388 · B. 1.261 · C. 1.100", size=18, gap=2)
e.ex("B2", "Escolha múltipla", "B", "91% de quem viaja em todas as festas fica em Itália",
     "Di chi parte per tutte le feste, resta in Italia il... A. 33,5% · B. 91% · C. 27,3%", size=18, gap=2)
e.ex("B2", "Escolha múltipla", "A", "Os dados do gráfico são reais, com fonte",
     "I dati del grafico sono... A. dati reali con fonte · B. dati inventati · C. dati senza fonte", size=18, gap=2)
e.head("B　COMPRENSIONE", 25)
e.ex("B2", "Escolha múltipla", "B", "O Senado tem de aprovar até 31 de dezembro",
     "Il Senato deve approvare la manovra entro... A. il 28 dicembre · B. il 31 dicembre · C. il 6 gennaio", size=18, gap=2)
e.ex("B2", "Escolha múltipla", "A", "Sem aprovação, entra o esercizio provvisorio",
     "Senza approvazione in tempo scatta... A. l'esercizio provvisorio · B. la fiducia · C. il maxiemendamento", size=18, gap=2)
e.ex("B2", "Escolha múltipla", "A", "Se o Senado mudar o texto, a lei volta à Câmara",
     "Se in Senato il testo cambia... A. la legge torna alla Camera · B. è già legge · C. scatta subito l'esercizio provvisorio", size=18, gap=2)
e.ex("B2", "Escolha múltipla", "B", "A despesa média das viagens é de 679 euros",
     "La spesa media dei viaggi di Capodanno è... A. 57,78 euro · B. 679 euro · C. 26 miliardi", size=18, gap=2)
e.head("C　IL CONGIUNTIVO", 25)
e.ex("B2", "Completa a frase", "cambi", "è probabile che + conjuntivo: cambi",
     "Non è probabile che il testo ___ (cambiare) ancora in Senato.", instr="Completa a frase", size=18, gap=2)
e.ex("B2", "Completa a frase", "voti", "è possibile che + conjuntivo: voti",
     "È possibile che il Senato ___ (votare) il 30 dicembre.", instr="Completa a frase", size=18, gap=2)
e.ex("B2", "Completa a frase", "trovi", "bisogna che + conjuntivo: trovi",
     "Bisogna che il governo ___ (trovare) le coperture.", instr="Completa a frase", size=18, gap=2)
e.ex("B2", "Completa a frase", "decida", "è importante che + conjuntivo: decida",
     "È importante che il Parlamento ___ (decidere) entro il 31 dicembre.", instr="Completa a frase", size=18, gap=2)
e.head("D　LE PAROLE DELLA MANOVRA", 23)
e.bridge("Completa: fiducia · Gazzetta Ufficiale · esercizio provvisorio · manovra")
e.ex("B2", "Completa a frase", "manovra", "A manovra é a lei do orçamento",
     "La ___ è la legge di bilancio 2027.", instr="Completa a frase", size=18, gap=2)
e.ex("B2", "Completa a frase", "fiducia", "A questão de confiança é uma só votação",
     "La questione di ___ è un solo voto, prendere o lasciare.", instr="Completa a frase", size=18, gap=2)
e.ex("B2", "Completa a frase", "Gazzetta Ufficiale", "A lei publica-se na Gazzetta Ufficiale",
     "La legge approvata si pubblica in ___.", instr="Completa a frase", size=18, gap=2)
e.ex("B2", "Completa a frase", "esercizio provvisorio", "Sem lei até 31 de dezembro, entra o esercizio provvisorio",
     "Senza approvazione entro il 31 dicembre scatta l'___.", instr="Completa a frase", size=18, gap=2)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-approfondimento.svg")
print("P6 saved, exercises so far:", len(REG))
