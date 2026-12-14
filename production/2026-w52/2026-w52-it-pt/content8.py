# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　AVALIAÇÃO E RESPOSTAS", "La Lucerna", "Página 8　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Escolha múltipla", "A", "A final da Supercoppa é na terça-feira, 22 de dezembro",
     "La finale di Supercoppa è martedì ___ dicembre. (A. 22 · B. 21)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "A final joga-se em San Siro, em Milão",
     "La finale si gioca a ___. (A. San Siro · B. Roma)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "A Lazio tem 39 pontos após 15 jornadas",
     "La Lazio ha ___ punti dopo 15 giornate. (A. 39 · B. 34)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "Lazio–Roma acaba 2–1",
     "Lazio–Roma finisce ___. (A. 2–1 · B. 0–0)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "O Natal é na sexta-feira, 25 de dezembro",
     "Natale è venerdì ___ dicembre. (A. 25 · B. 26)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "Os Campioni de Sanremo 2027 são 25",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "As alterações à manovra são cerca de 6.558",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.558 · B. 660)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "Três filmes novos estreiam a 25 de dezembro",
     "Tre film nuovi escono il ___ dicembre. (A. 25 · B. 16)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Escolha múltipla", "B", "Santo Stefano é no sábado, 26 de dezembro",
     "Santo Stefano è... A. venerdì 25 dicembre · B. sabato 26 dicembre · C. domenica 27 dicembre", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "Sanremo 2027 realiza-se de 16 a 20 de fevereiro",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "O panettone é imprescindível para 42,0%",
     "Il panettone è irrinunciabile per... A. il 42,0% · B. il 38,8% · C. il 53%", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "O slalom de Alta Badia é na segunda-feira, 21 de dezembro",
     "Lo slalom in notturna in Alta Badia è... A. martedì 22 dicembre · B. lunedì 21 dicembre · C. mercoledì 23 dicembre", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "A manovra tem de ser aprovada até 31 de dezembro",
     "La manovra deve essere approvata entro... A. il 16 dicembre · B. il 31 dicembre · C. il 7 gennaio", size=15.5, gap=1)
f.ex("B2", "Escolha múltipla", "B", "«Il governo propone» ainda não é lei",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "O desportista mais pesquisado é Jannik Sinner",
     "Lo sportivo più cercato del 2026 è... A. Valentino Rossi · B. Jannik Sinner · C. Alex Vinatzer", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "A Serie A recomeça no sábado, 2 de janeiro",
     "La Serie A riprende... A. sabato 2 gennaio · B. sabato 26 dicembre · C. giovedì 7 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Roma: martedì 22 dicembre guarda la finale di Supercoppa in televisione con suo fratello, tifoso della Lazio. Marco vive a Milano: martedì sera va a San Siro con sua madre. Venerdì 25 dicembre Giulia va al cinema a vedere «Salute!», Marco prepara il pandoro. Sabato 26 dicembre Giulia guarda la pallavolo, Marco va a trovare i nonni con gli avanzi del pranzo.", 16.5, lh=1.3, split=False)
f.ex("A2", "Escolha múltipla", "B", "A Giulia vê a final na televisão",
     "Chi guarda la finale in televisione? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "Na terça-feira à noite, o Marco vai a San Siro",
     "Marco, martedì sera, va... A. a San Siro · B. al cinema · C. a scuola", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "Santo Stefano é no sábado, 26 de dezembro",
     "Santo Stefano è sabato... A. 26 dicembre · B. 25 dicembre · C. 27 dicembre", size=15.5, gap=1)
f.ex("A2", "Escolha múltipla", "A", "O melhor título é «Una settimana di Natale»",
     "Il titolo migliore è... A. «Una settimana di Natale» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Forma frases", "Martedì è il 22 dicembre.", "O dia da semana vem primeiro",
     "martedì / è / il 22 dicembre → ___", instr="Forma frases", size=15.5, gap=1)
f.ex("B1", "Forma frases", "La finale è martedì.", "Sujeito + verbo + dia",
     "la finale / è / martedì → ___", instr="Forma frases", size=15.5, gap=1)
f.ex("B1", "Forma frases", "A che ora è la finale?", "A pergunta começa com «a che ora»",
     "a che ora / è / la finale / ? → ___", instr="Forma frases", size=15.5, gap=1)
f.ex("B1", "Forma frases", "Il mercatino chiude a Bolzano.", "Sujeito + verbo + lugar",
     "il mercatino / chiude / a Bolzano → ___", instr="Forma frases", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Encontra o erro", "Martedì", "22 de dezembro de 2026 é terça-feira, não segunda",
     "«La finale è lunedì 22 dicembre.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("A2", "Encontra o erro", "La manovra", "«manovra» é feminino: la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("B1", "Encontra o erro", "Venerdì", "O Natal é na sexta-feira, 25 de dezembro, não no sábado",
     "«Natale è sabato 25 dicembre.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("B2", "Encontra o erro", "39 punti", "A Lazio tem 39 pontos, não 34",
     "«La Lazio ha 34 punti.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Associa as palavras",
            ["la finale secca", "la capolista", "gli avanzi", "il solstizio"],
            ["o dia mais curto do ano",
             "um só jogo decide o troféu",
             "a comida que sobra depois do almoço de Natal",
             "a primeira da classificação, a equipa da frente"],
            ["b", "d", "c", "a"],
            ["finale secca = um só jogo (b)", "capolista = primeira da classificação (d)",
             "avanzi = comida que sobra (c)", "solstizio = dia mais curto (a)"],
            instr="Associa palavras")
f.head("G　DIALOGO ALLO STADIO", 22, OLIVE, 5)
f.ex("B1", "Escolha múltipla", "A", "biglietti = os lugares no estádio",
     "— Cerco due ___ per Inter–Lazio. (A. biglietti · B. panettoni)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "alle 21 = a hora do jogo",
     "— La partita comincia ___. (A. alle 21 · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "B", "quanto costa? = o preço",
     "— Quanto ___ il biglietto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "pagare con carta = pagar com cartão",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Escolha múltipla", "A", "A final é a 22 de dezembro, em San Siro",
     "— La finale è il ___ dicembre. (A. 22 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Martedì 22 dicembre vado a San Siro con mia madre a vedere la finale di Supercoppa. "
          "Alle 21 la partita comincia: Inter e Lazio, una sola sera, un solo trofeo. "
          "Mia madre tifa Lazio, perché è prima in classifica e non ha mai perso. "
          "Io dico che l'Inter è più forte nelle finali: ha già vinto campionato e Coppa. "
          "Alla fine, chi vince alza la coppa sotto le luci di Milano. "
          "Il biglietto costa poco, e la sera è fredda ma bellissima. "
          "Una finale, due squadre, una sola notte: la Supercoppa è tornata a casa.")
NWORDS = len(MODELO.split())
f.bridge(f"Tema de escrita (sem uma única resposta certa); o texto modelo ({NWORDS} palavras) está abaixo.")
f.ex("B1", "Escrita", "(tema aberto, texto modelo abaixo)", f"Texto modelo no quadro H ({NWORDS} palavras)",
     "«Una sera a San Siro» Scrivi 80–100 parole: la finale, le due squadre, il tuo pronostico.", instr="Escrever", size=15.5, gap=1)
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
