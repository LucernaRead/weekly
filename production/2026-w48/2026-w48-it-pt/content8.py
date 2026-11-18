# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/2026-w48-it-pt/svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · VALUTAZIONE E RISPOSTE =================
CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　AVALIAÇÃO E RESPOSTAS", "La Lucerna", "Página 8　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Cloze", "A", "A Itália vence a França 3–1",
     "L'Italia batte 3–1 la ___ a San Siro. (A. Francia · B. Belgio)", size=15.5, gap=1)
f.ex("B1", "Cloze", "B", "A Bélgica vence a Itália 4–1",
     "Il Belgio vince ___ contro l'Italia. (A. 3–1 · B. 4–1)", size=15.5, gap=1)
f.ex("B1", "Cloze", "A", "A França termina em primeiro do grupo com 13 pontos",
     "La Francia chiude il girone con ___ punti. (A. 13 · B. 10)", size=15.5, gap=1)
f.ex("B1", "Cloze", "B", "A BookCity abre em Milão",
     "BookCity apre lunedì 23 novembre a ___. (A. Torino · B. Milano)", size=15.5, gap=1)
f.ex("B1", "Cloze", "B", "O Festival de Cinema de Turim abre a 24 de novembro",
     "Il Torino Film Festival apre martedì ___ novembre. (A. 23 · B. 24)", size=15.5, gap=1)
f.ex("B1", "Cloze", "A", "O prazo das emendas termina a 17 de novembro",
     "Il termine per gli emendamenti è il ___ novembre. (A. 17 · B. 23)", size=15.5, gap=1)
f.ex("B1", "Cloze", "A", "O Advento começa a 29 de novembro",
     "L'Avvento comincia domenica ___ novembre. (A. 29 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Cloze", "A", "A Black Friday é na sexta-feira, 27 de novembro",
     "Il Black Friday è venerdì ___ novembre. (A. 27 · B. 30)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Escolha múltipla", "B", "A Itália é terceira do grupo com 10 pontos",
     "L'Italia ha chiuso il girone con... A. 13 punti · B. 10 punti · C. 12 punti", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "B", "Pio Esposito marca dois golos contra a França",
     "Pio Esposito segna contro la Francia... A. un gol · B. due gol · C. tre gol", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "O BookCity está na sua 15.ª edição",
     "BookCity è alla sua... A. 15ª edizione · B. 44ª edizione · C. 32ª edizione", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "C", "A linha de ajuda contra a violência é o 1522",
     "Il numero contro la violenza è... A. 112 · B. 97 · C. 1522", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "O mercado de Bolzano tem 112 casinhas de madeira",
     "Il mercatino di Bolzano ha... A. 97 casette · B. 112 casette · C. 443 casette", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "A lei tem de ser aprovada até 31 de dezembro",
     "La manovra deve essere approvata entro... A. il 31 dicembre · B. il 17 novembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", "Escolha múltipla", "B", "Uma proposta do governo ainda não é lei",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "O primeiro banco vermelho estava em Turim",
     "La prima panchina rossa nasce... A. a Roma · B. a Torino · C. a Milano", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Sara vive a Milano: lunedì 23 novembre va all'apertura di BookCity e ascolta Colson Whitehead. Marco vive a Torino: martedì 24 novembre va all'apertura del Torino Film Festival e vede il film di Roland Joffé. Venerdì 27 novembre, Sara compra un libro in sconto e Marco compra un biglietto per il cinema: è il Black Friday, ma la cultura non va in sconto.", 16.5, lh=1.3, split=False)
f.ex("A2", "Escolha múltipla", "B", "A Sara vai à abertura da BookCity",
     "Chi va all'apertura di BookCity? A. Marco · B. Sara · C. i due", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "O Marco vai na terça-feira ao Festival de Cinema de Turim",
     "Marco, martedì, va... A. al Torino Film Festival · B. a BookCity · C. al mercatino", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "B", "O livro com desconto é comprado pela Sara",
     "Il libro in sconto è comprato da... A. Marco · B. Sara · C. nessuno", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "O título resume duas cidades, duas aberturas",
     "Il titolo migliore è... A. «Due città, due aperture» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Forma frases", "Lunedì è il 23 novembre.", "A palavra de tempo primeiro",
     "lunedì / è / il 23 novembre → ___", instr="Forma frases", size=15.5, gap=1)
f.ex("B1", "Forma frases", "BookCity apre a Milano il 23 novembre.", "Sujeito + verbo + lugar + data",
     "BookCity / apre / a Milano / il 23 novembre → ___", instr="Forma frases", size=15.5, gap=1)
f.ex("B1", "Forma frases", "A che ora apre il festival?", "O grupo interrogativo no início",
     "a che ora / apre / il festival / ? → ___", instr="Forma frases", size=15.5, gap=1)
f.ex("B1", "Forma frases", "Il libro si legge a Milano.", "Sujeito + verbo + lugar",
     "il libro / si legge / a Milano → ___", instr="Forma frases", size=15.5, gap=1)
f.head("E　TRADUCI", 22, OLIVE, 5)
f.ex("A2", "Traduzir", "Para o dia 25 de novembro é preciso o número 1522.", "Compara com o original",
     "Per il 25 novembre serve il numero 1522. → ___", instr="Traduzir para português", size=15.5, gap=1)
f.ex("B1", "Traduzir", "Na segunda-feira abre a BookCity em Milão.", "Compara com o original",
     "Lunedì apre BookCity a Milano. → ___", instr="Traduzir para português", size=15.5, gap=1)
f.ex("B1", "Traduzir", "Sexta-feira é Black Friday.", "Compara com o original",
     "Venerdì è il Black Friday. → ___", instr="Traduzir para português", size=15.5, gap=1)
f.ex("B2", "Traduzir", "O texto ainda pode mudar.", "Compara com o original",
     "Il testo può ancora cambiare. → ___", instr="Traduzir para português", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Relaciona as palavras",
            ["la rimonta", "il girone", "la panchina rossa", "l'Avvento"],
            ["il tempo delle quattro domeniche prima di Natale",
             "il recupero di una squadra che va sotto",
             "il simbolo delle donne uccise",
             "il gruppo di squadre in un torneo"],
            ["b", "d", "c", "a"],
            ["rimonta = reviravolta, b", "girone = grupo, d", "panchina rossa = banco vermelho, c", "Avvento = Advento, a"],
            instr="Relaciona as palavras")
f.head("G　DIALOGO A BOOKCITY", 22, OLIVE, 5)
f.ex("B1", "Cloze", "B", "libro = livro",
     "— Cerco un ___ di Ariosto. (A. biglietto · B. libro)", size=15.5, gap=1)
f.ex("B1", "Cloze", "A", "poema = poema longo",
     "— L'Orlando furioso è un ___. (A. poema · B. film)", size=15.5, gap=1)
f.ex("B1", "Cloze", "B", "quanto costa? = quanto custa?",
     "— Quanto ___ questo libro? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Cloze", "A", "pagare con carta = pagar com cartão",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Cloze", "B", "A BookCity dura até 29 de novembro",
     "— BookCity dura fino al ___. (A. 6 dicembre · B. 29 novembre)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Lunedì 23 novembre vado a BookCity, a Milano: è il primo giorno della festa dei libri e ascolto Colson Whitehead al Teatro Dal Verme. "
          "Martedì guardo un film a Torino, al festival del cinema: 120 titoli, e io ne scelgo uno solo. "
          "Mercoledì leggo in piazza, con un libro nuovo. Venerdì compro un libro in sconto: è il Black Friday, ma la lettura non va in sconto. "
          "Domenica 29 novembre torno a casa, accendo la prima candela dell'Avvento e finisco il libro: una settimana di libri, cinema e calcio, come nel giornale.")
NWORDS = len(MODELO.split())
f.bridge(f"Tarefa de escrita (sem resposta única); texto modelo ({NWORDS} palavras) abaixo.")
f.ex("B1", "Escrita", "(Tarefa aberta — texto modelo abaixo)", f"Texto modelo na secção H abaixo ({NWORDS} palavras)",
     "«La tua settimana di libri» Scrivi 80–100 parole: un libro, un film, un mercatino.", instr="Escrever", size=15.5, gap=1)
f.para("Testo modello: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
# ---- Vermeer image under the exercises flow (measured slot, col 3) ----
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Una donna scrive una lettera: la scrittura è l'ultimo esercizio della settimana.",
            "Foto: Johannes Vermeer — Wikimedia Commons, dominio pubblico")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

# ================= RISPOSTE =================
p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　RESPOSTAS — POR PÁGINA: PROCURA O TEU NÚMERO", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Cada resposta tem uma nota de uma linha em português　✓ = tarefa com texto modelo", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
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
