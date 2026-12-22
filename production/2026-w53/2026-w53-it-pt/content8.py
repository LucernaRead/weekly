# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　AVALIAÇÃO E RESPOSTAS", "La Lucerna", "Página 8　A grande prova da semana + todas as respostas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Escolha múltipla", "A", "O Ano Novo na praça é quinta-feira, 31 de dezembro",
     "Il Capodanno in piazza è giovedì ___ dicembre. (A. 31 · B. 30)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "A Rai transmite de Palermo",
     "La Rai trasmette da ___. (A. Palermo · B. Alghero)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "Em Milão há 20.000 lugares",
     "A Milano i posti in piazza sono ___. (A. 20.000 · B. 2.000)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "A descida livre de Bormio é a 28 de dezembro",
     "La discesa libera di Bormio è il ___ dicembre. (A. 28 · B. 29)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "O Ano Novo é sexta-feira, 1 de janeiro",
     "Capodanno è venerdì ___ gennaio. (A. 1 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "Os Campioni de Sanremo 2027 são 25",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "O cenone clássico custa 57,78 euros",
     "Il cenone classico costa ___ euro. (A. 57,78 · B. 33,27)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "Três filmes novos estreiam a 1 de janeiro",
     "Tre film nuovi escono il ___ gennaio. (A. 1 · B. 31)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Escolha múltipla", "B", "A Epifania é quarta-feira, 6 de janeiro",
     "L'Epifania è... A. venerdì 1 gennaio · B. mercoledì 6 gennaio · C. sabato 2 gennaio", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "Sanremo 2027 realiza-se de 16 a 20 de fevereiro",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "91% de quem viaja em todas as festas fica em Itália",
     "Di chi parte per tutte le feste, resta in Italia... A. il 91% · B. il 33,5% · C. il 27,3%", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "Os quartos de final da Coppa Italia são a 29 e 30 de dezembro",
     "I quarti di Coppa Italia di pallavolo sono... A. il 2 e 3 gennaio · B. il 29 e 30 dicembre · C. il 6 e 7 febbraio", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "A manovra tem de ser aprovada até 31 de dezembro",
     "La manovra deve essere approvata entro... A. il 28 dicembre · B. il 31 dicembre · C. il 6 gennaio", size=15.5, gap=1)
f.ex("B2", "Escolha múltipla", "B", "«Il governo propone» ainda não é lei",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "O concerto da Fenice de 1 de janeiro é às 11.15",
     "Il concerto della Fenice del 1 gennaio è... A. alle 16 · B. alle 11.15 · C. alle 20", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "A Serie A recomeça sábado, 2 de janeiro",
     "La Serie A riprende... A. sabato 2 gennaio · B. giovedì 31 dicembre · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Palermo: giovedì 31 dicembre va in piazza Ruggero Settimo per lo spettacolo Rai con sua sorella. Marco vive a Milano: giovedì sera resta a casa per il cenone con i genitori, lenticchie e cotechino. Venerdì 1 gennaio Giulia guarda il concerto della Fenice in televisione, Marco va al cinema a vedere «Angry Birds 3». Sabato 2 gennaio Giulia guarda Cagliari–Genoa, Marco prepara la calza per la Befana.", 16.5, lh=1.3, split=False)
f.ex("A2", "Escolha múltipla", "B", "Giulia vai à praça em Palermo",
     "Chi va in piazza la notte di Capodanno? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "Marco, quinta-feira à noite, fica em casa para o cenone",
     "Marco, giovedì sera, resta... A. a casa per il cenone · B. in piazza a Palermo · C. al cinema", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "A Befana é a 6 de janeiro",
     "La Befana è mercoledì... A. 6 gennaio · B. 1 gennaio · C. 2 gennaio", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "O melhor título é «Una settimana di Capodanno»",
     "Il titolo migliore è... A. «Una settimana di Capodanno» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Forma frases", "Giovedì è il 31 dicembre.", "O dia da semana vem primeiro",
     "giovedì / è / il 31 dicembre → ___", instr="Forma frases", size=15.5, gap=1)
f.ex("B1", "Forma frases", "Il concerto è giovedì.", "Sujeito + verbo + dia",
     "il concerto / è / giovedì → ___", instr="Forma frases", size=15.5, gap=1)
f.ex("B1", "Forma frases", "A che ora è il brindisi?", "A pergunta começa por «a che ora»",
     "a che ora / è / il brindisi / ? → ___", instr="Forma frases", size=15.5, gap=1)
f.ex("B1", "Forma frases", "La Serie A riprende sabato.", "Sujeito + verbo + dia",
     "la Serie A / riprende / sabato → ___", instr="Forma frases", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Encontra o erro", "Giovedì", "31 de dezembro de 2026 é quinta-feira, não sexta",
     "«Capodanno è venerdì 31 dicembre.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("A2", "Encontra o erro", "La manovra", "«manovra» é feminino: la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("B1", "Encontra o erro", "2 gennaio", "A Serie A recomeça a 2 de janeiro, não a 31 de dezembro",
     "«La Serie A riprende il 31 dicembre.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("B2", "Encontra o erro", "25", "Os Campioni de Sanremo são 25, não 24",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Associa as palavras",
            ["il brindisi", "il cenone", "il ponte", "l'esercizio provvisorio"],
            ["dois dias de férias, seis dias em casa",
             "à meia-noite levanta-se o copo",
             "o Estado gasta um duodécimo por mês",
             "o grande jantar de 31 de dezembro"],
            ["b", "d", "a", "c"],
            ["brindisi = copo à meia-noite (b)", "cenone = jantar de 31 de dezembro (d)",
             "ponte = férias entre duas festas (a)", "esercizio provvisorio = um duodécimo (c)"],
            instr="Associa palavras")
f.head("G　DIALOGO IN PIAZZA", 22, OLIVE, 5)
f.ex("B1", "Escolha múltipla", "A", "prenotazione = o lugar reservado",
     "— Per Milano serve la ___ gratuita. (A. prenotazione · B. lenticchia)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "a mezzanotte = a hora do brindisi",
     "— Il brindisi è ___. (A. a mezzanotte · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "quanto costa? = o preço",
     "— Quanto ___ il cenone classico? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "pagare con carta = pagar com cartão",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "A festa na praça é a 31 de dezembro",
     "— La festa in piazza è il ___ dicembre. (A. 31 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Giovedì 31 dicembre festeggio il Capodanno in piazza con i miei amici. "
          "La sera comincia con il cenone a casa di mia sorella: lenticchie, cotechino e un dolce. "
          "Alle undici andiamo in piazza per il concerto: c'è tanta gente e la musica è bellissima. "
          "A mezzanotte facciamo il conto alla rovescia e brindiamo con lo spumante: «Buon anno!» "
          "Il mio proposito per il 2027 è semplice: leggere un libro in italiano ogni mese. "
          "Il primo gennaio dormo fino a tardi e guardo il concerto della Fenice in televisione.")
NWORDS = len(MODELO.split())
f.bridge(f"Escrita (sem uma única resposta certa); o texto modelo ({NWORDS} palavras) está abaixo.")
f.ex("B1", "Escrita", "(tema livre, texto modelo abaixo)", f"Texto modelo na caixa H ({NWORDS} palavras)",
     "«La mia notte di Capodanno» Scrivi 80–100 parole: la cena, la piazza, il tuo proposito.", instr="Escrever", size=15.5, gap=1)
f.para("Texto modelo: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Escrever e ler uma carta: a escrita é o último exercício da semana.",
            "Foto: Johannes Vermeer — Wikimedia Commons, domínio público")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　RESPOSTAS — página por página, procura pelo número", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Cada resposta com uma nota breve · ✓ = escrita", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Escrita":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13, lh=1.14, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-valutazione.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
