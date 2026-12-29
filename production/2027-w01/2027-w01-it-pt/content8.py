# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　TESTE E RESPOSTAS", "La Lucerna", "O grande teste da semana + todas as respostas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Escolha múltipla", "A", "A Epifania é na quarta-feira, 6 de janeiro",
     "L'Epifania è mercoledì ___ gennaio. (A. 6 · B. 5)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "A Festa Nazionale della Befana é em Urbania",
     "La Festa Nazionale della Befana è a ___. (A. Urbania · B. Milano)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "O primeiro prémio da Lotteria é de 5 milhões",
     "Il primo premio della Lotteria è di ___ milioni. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "Os saldos começam a 5 de janeiro",
     "I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "Volta-se à escola na quinta-feira, 7 de janeiro",
     "Si torna a scuola giovedì ___ gennaio. (A. 7 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "Os Campioni de Sanremo 2027 são 25",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "O bilhete da Lotteria custa 5 euros",
     "Un biglietto della Lotteria costa ___ euro. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "«Cambiare l'acqua ai fiori» estreia a 5 de janeiro",
     "«Cambiare l'acqua ai fiori» esce il ___ gennaio. (A. 5 · B. 13)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Escolha múltipla", "B", "A Epifania é na quarta-feira, 6 de janeiro",
     "L'Epifania è... A. martedì 5 gennaio · B. mercoledì 6 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "Sanremo 2027 realiza-se de 16 a 20 de fevereiro",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 gennaio · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "O preço anterior é o mais baixo dos últimos 30 dias",
     "Il prezzo «prima» ai saldi è... A. il più basso degli ultimi 30 giorni · B. il più alto · C. inventato", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "Juventus–Torino é a 6 de janeiro, às 12.30",
     "Il derby Juventus–Torino è... A. il 5 gennaio · B. il 6 gennaio · C. il 10 gennaio", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "A descida em Val di Fassa é no sábado, 9 de janeiro",
     "La discesa libera femminile in Val di Fassa è... A. domenica 10 gennaio · B. sabato 9 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("B2", "Escolha múltipla", "B", "«Il governo propone» ainda não é lei",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "De Martino apresenta Sanremo pela primeira vez",
     "Stefano De Martino conduce Sanremo... A. da dieci anni · B. per la prima volta · C. mai", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "Inter–Juventus é no domingo, 10 de janeiro",
     "Inter–Juventus si gioca... A. domenica 10 gennaio · B. sabato 9 gennaio · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Urbania: martedì 5 gennaio va in piazza per la Festa della Befana e guarda la vecchina che scende dalla torre. Marco vive a Milano: mercoledì 6 gennaio guarda il Corteo dei Re Magi con i genitori. Giovedì 7 gennaio Giulia torna a scuola, Marco comincia a studiare per un esame all'università. Domenica 10 gennaio i due guardano Inter–Juventus in televisione.", 16.5, lh=1.3, split=False)
f.ex("A2", "Escolha múltipla", "B", "Giulia vê a Befana descer da torre",
     "Chi guarda la Befana che scende dalla torre? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "Marco vê o Corteo dei Re Magi em Milão",
     "Marco, mercoledì 6 gennaio, guarda... A. il Corteo dei Re Magi · B. la regata a Venezia · C. un film", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "A Befana é a 6 de janeiro",
     "La Befana è mercoledì... A. 6 gennaio · B. 5 gennaio · C. 7 gennaio", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "O melhor título é «Una settimana di Epifania»",
     "Il titolo migliore è... A. «Una settimana di Epifania» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Põe por ordem", "Mercoledì è il 6 gennaio.", "O dia da semana vem primeiro",
     "mercoledì / è / il 6 gennaio → ___", instr="Põe por ordem", size=15.5, gap=1)
f.ex("B1", "Põe por ordem", "Il corteo è mercoledì.", "Sujeito + verbo + dia",
     "il corteo / è / mercoledì → ___", instr="Põe por ordem", size=15.5, gap=1)
f.ex("B1", "Põe por ordem", "A che ora è l'estrazione?", "A pergunta começa por «a che ora»",
     "a che ora / è / l'estrazione / ? → ___", instr="Põe por ordem", size=15.5, gap=1)
f.ex("B1", "Põe por ordem", "I saldi cominciano martedì.", "Sujeito + verbo + dia",
     "i saldi / cominciano / martedì → ___", instr="Põe por ordem", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Encontra o erro", "Mercoledì", "6 de janeiro de 2027 é quarta-feira, não quinta-feira",
     "«L'Epifania è giovedì 6 gennaio.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("A2", "Encontra o erro", "5 gennaio", "Os saldos começam a 5 de janeiro, não a 6",
     "«I saldi cominciano il 6 gennaio.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("B1", "Encontra o erro", "7 gennaio", "Volta-se à escola a 7 de janeiro, não a 6",
     "«Si torna a scuola il 6 gennaio.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("B2", "Encontra o erro", "25", "Os Campioni de Sanremo são 25, não 24",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Liga as palavras",
            ["la calza", "il cartellino", "il derby", "l'imponibile"],
            ["o jogo entre duas equipas da mesma cidade",
             "a meia com os doces da Befana",
             "a base sobre a qual se calcula o imposto",
             "a pequena etiqueta com o preço"],
            ["b", "d", "a", "c"],
            ["calza = doces da Befana (b)", "cartellino = etiqueta com o preço (d)",
             "derby = mesma cidade (a)", "imponibile = base do imposto (c)"],
            instr="Liga as palavras")
f.head("G　DIALOGO AI SALDI", 22, OLIVE, 5)
f.ex("B1", "Escolha múltipla", "A", "taglia = o tamanho da peça",
     "— Scusi, avete la ___ M di questo cappotto? (A. taglia · B. calza)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "sconto = a redução do preço",
     "— Che ___ c'è su questo capo? (A. sconto · B. derby)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "quanto costa? = quanto custa?",
     "— Quanto ___ questo cappotto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "pagare con carta = pagar com cartão",
     "— Pago con ___. (A. carta · B. carbone)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "Os saldos começam a 5 de janeiro",
     "— I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Mercoledì 6 gennaio è l'Epifania, la festa della Befana. "
          "La mattina trovo la calza con i dolci vicino alla finestra: cioccolato, caramelle e un pezzo di carbone di zucchero. "
          "Poi vado in centro con la mia famiglia per guardare il corteo dei Re Magi: ci sono costumi belli e tanta gente. "
          "Il pomeriggio andiamo al cinema a vedere un film nuovo. "
          "La sera guardiamo la Lotteria Italia in televisione, ma il nostro biglietto non vince. "
          "Giovedì si torna a scuola: le feste sono finite, ma gennaio è appena cominciato.")
NWORDS = len(MODELO.split())
f.bridge(f"Tema de escrita (sem uma única resposta certa); o texto modelo ({NWORDS} palavras) está abaixo.")
f.ex("B1", "Escrita", "(tema aberto, texto modelo abaixo)", f"Texto modelo na caixa H ({NWORDS} palavras)",
     "«La mia Epifania» Scrivi 80–100 parole: la calza, la piazza, la sera.", instr="Escreve", size=15.5, gap=1)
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
p.text(MX, 1382, "RISPOSTE　RESPOSTAS — página a página, encontra-as pelo número", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Cada resposta com uma nota breve · ✓ = tema de escrita", 19.5, "sans", False, GREY, anchor="end")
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
