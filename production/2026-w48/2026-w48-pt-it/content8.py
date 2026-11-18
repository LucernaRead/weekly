# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS　Esercizi e risposte", "A Lucerna", "PAGINA 8　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE A CRÔNICA", 22, OLIVE, 5)
f.ex("B1", "Testo con spazi", "A", "Venerdì 27 novembre è il Black Friday",
     "Sexta, 27 de novembro, é ___ no Brasil. (A. Black Friday · B. o Natal)", size=14.5, gap=0)
f.ex("B1", "Testo con spazi", "B", "Il Black Friday è arrivato in Brasile nel 2010",
     "A Black Friday chegou ao Brasil em ___ . (A. 2000 · B. 2010)", size=14.5, gap=0)
f.ex("B1", "Testo con spazi", "B", "La soluzione ufficiale è uscita mercoledì 18 novembre",
     "O gabarito oficial saiu na quarta, ___ . (A. 30 · B. 18)", size=14.5, gap=0)
f.ex("B1", "Testo con spazi", "A", "I voti individuali escono a gennaio 2027",
     "A nota individual sai em 18 de ___ de 2027. (A. janeiro · B. novembro)", size=14.5, gap=0)
f.ex("B1", "Testo con spazi", "B", "Il Giappone ha battuto il Brasile 3–2",
     "No sábado, 14, o Japão venceu o Brasil por ___ . (A. 2 a 1 · B. 3 a 2)", size=14.5, gap=0)
f.ex("B1", "Testo con spazi", "A", "Vinícius ha segnato due gol",
     "Vini Jr. marcou ___ vezes contra o Japão. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "Testo con spazi", "A", "L'Avvento inizia domenica 29 novembre",
     "O Advento começa no domingo, ___ de novembro. (A. 29 · B. 25)", size=14.5, gap=0)
f.ex("B1", "Testo con spazi", "B", "La finale della Coppa del Brasile è il 6 dicembre",
     "A final da Copa do Brasil é no dia ___ de dezembro. (A. 16 · B. 6)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Scelta multipla", "A", "Negli Stati Uniti, il Black Friday è il venerdì dopo il Giorno del Ringraziamento",
     "A Black Friday nos Estados Unidos é... A. na sexta depois do Dia de Ação de Graças · B. no Natal · C. na Páscoa", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "B", "La soluzione ufficiale è pubblicata dall'Inep",
     "O gabarito oficial é publicado... A. pelos cursinhos · B. pelo Inep · C. pelas escolas", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "B", "Sakamoto ha segnato il gol della vittoria del Giappone",
     "O Japão venceu o Brasil com um gol de... A. Vini Jr. · B. Sakamoto · C. Kubo", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "A", "Finale della Copa Sudamericana: Atlético-MG × Boca Juniors",
     "A final da Sul-Americana é entre... A. Atlético-MG e Boca Juniors · B. Palmeiras e Flamengo · C. Grêmio e Vasco", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "B", "L'Avvento ha quattro domeniche",
     "O Advento tem... A. três domingos · B. quatro domingos · C. cinco domingos", size=14.5, gap=0)
f.ex("A2", "Scelta multipla", "A", "La corona dell'Avvento ha quattro candele",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "Scelta multipla", "B", "3 è il numero di giorni lavorativi fino alla soluzione",
     "O número 3, na página 6, mede... A. os gols do Japão · B. os dias úteis até o gabarito · C. os feriados", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "A", "La Rua 25 de Março è a São Paulo",
     "A Rua 25 de Março, na pintura de Ferrigno, fica... A. em São Paulo · B. no Rio · C. em Brasília", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Mariana mora em São Paulo. Na sexta, 27, ela acorda cedo: é Black Friday. De manhã, ela compara os preços na internet e anota três ofertas. No domingo, 29, ela acende a primeira vela do Advento com a família. Na segunda, ela volta ao trabalho e conta: a semana teve ofertas, gabarito e Natal.", 15.5, lh=1.3, split=False)
f.ex("A2", "Scelta multipla", "B", "Mariana vive a São Paulo",
     "Onde mora Mariana? A. no Rio · B. em São Paulo · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "Scelta multipla", "B", "Il venerdì confronta i prezzi online",
     "Na sexta, 27, Mariana... A. trabalha · B. compara os preços na internet · C. faz o Enem", size=14.5, gap=0)
f.ex("A2", "Scelta multipla", "A", "La domenica accende la prima candela dell'Avvento",
     "No domingo, 29, Mariana acende... A. a primeira vela do Advento · B. o gabarito · C. uma aula", size=14.5, gap=0)
f.ex("A2", "Scelta multipla", "B", "Il lunedì torna al lavoro",
     "Na segunda, Mariana... A. confere a nota final · B. volta ao trabalho · C. faz o Enem", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Costruzione di frasi", "O gabarito saiu na quarta.", "soggetto + verbo + il tempo",
     "o gabarito / saiu / na quarta → ___", instr="Costruzione di frasi", size=14.5, gap=0)
f.ex("B1", "Costruzione di frasi", "Vini Jr. marcou duas vezes.", "soggetto + verbo + il modo",
     "vini jr. / marcou / duas vezes → ___", instr="Costruzione di frasi", size=14.5, gap=0)
f.ex("B1", "Costruzione di frasi", "O Advento começa no domingo.", "soggetto + verbo + il tempo",
     "o advento / começa / no domingo → ___", instr="Costruzione di frasi", size=14.5, gap=0)
f.ex("B1", "Costruzione di frasi", "A Black Friday é no dia 27.", "soggetto + verbo + il tempo",
     "a black friday / é / no dia 27 → ___", instr="Costruzione di frasi", size=14.5, gap=0)
f.head("E　TRADUZA", 22, OLIVE, 5)
f.ex("A2", "Traduzione", "Venerdì 27 novembre è il Black Friday.", "Vedi il titolo di pagina 1",
     "Sexta, 27 de novembro, é Black Friday. → ___", instr="Traduzione", size=14.5, gap=0)
f.ex("B1", "Traduzione", "Il Brasile ha perso 2–3 contro il Giappone.", "perder para = perdere contro",
     "O Brasil perdeu para o Japão por 3 a 2. → ___", instr="Traduzione", size=14.5, gap=0)
f.ex("B1", "Traduzione", "A nota individual sai em 18 de janeiro de 2027.", "individual = individuale",
     "“I risultati individuali escono il 18 gennaio 2027.” → ___", instr="Traduzione", size=14.5, gap=0)
f.ex("B2", "Traduzione", "O Advento tem quatro domingos.", "tem = avere",
     "“L'Avvento ha quattro domeniche.” → ___", instr="Traduzione", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Abbinare il lessico",
            ["a oferta", "o gabarito", "a vela", "a derrota"],
            ["as respostas oficiais das questões objetivas",
             "um preço mais baixo por um tempo curto",
             "a luz que se acende no Advento",
             "o resultado de quem perde um jogo"],
            ["b", "a", "c", "d"],
            ["oferta=il prezzo basso per un tempo limitato b", "gabarito=le soluzioni ufficiali delle domande a scelta multipla a", "vela=la luce accesa all'Avvento c", "derrota=il risultato di una sconfitta d"],
            instr="Abbina")
f.head("G　DIÁLOGO NA BILHETERIA", 22, OLIVE, 5)
f.ex("B1", "Testo con spazi", "A", "Lo stadio Mané Garrincha",
     "— O jogo é no ___ Garrincha. (A. Mané · B. Maracanã)", size=14.5, gap=0)
f.ex("B1", "Testo con spazi", "A", "La finale è il 6 dicembre",
     "— A final é no dia ___ de dezembro. (A. 6 · B. 15)", size=14.5, gap=0)
f.ex("B1", "Testo con spazi", "A", "Il Grêmio cerca il sesto titolo",
     "— O Grêmio busca o ___ título. (A. sexto · B. primeiro)", size=14.5, gap=0)
f.ex("B1", "Testo con spazi", "A", "I biglietti si vendono online",
     "— Os ingressos estão à venda ___ internet. (A. na · B. no)", size=14.5, gap=0)
f.ex("B1", "Testo con spazi", "A", "obrigado = grazie",
     "— Boa final! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Na segunda, 23 de novembro, começo a semana com uma lista: o que eu quero comprar na Black Friday. "
          "O gabarito do Enem já saiu na quarta, 18 — conferi as minhas respostas no portal do Inep. "
          "Na sexta, 27, acordo cedo e comparo os preços na internet. "
          "À tarde, vou à Rua 25 de Março e compro um livro com desconto. "
          "No sábado, conto os meus acertos e respiro: a nota só sai em janeiro. "
          "No domingo, 29, acendo a primeira vela do Advento com a família. "
          "Na segunda, volto ao trabalho: a semana teve ofertas, gabarito e Natal.")
NWORDS = len([w for w in MODELO.split() if w != "—"])  # strict word count: the standalone em dash is not a word (99, not 100)
f.bridge(f"Esercizio di scrittura (senza risposta unica); il testo modello ({NWORDS} parole) è sotto.")
f.ex("B1", "Scrittura", "(esercizio aperto — testo modello sotto)", f"Vedi il testo modello nella sezione H di questa pagina ({NWORDS} parole)",
     "«A sua semana de 23 a 29 de novembro» Escreva 80–100 palavras: o que você faz na sexta, no sábado e no domingo, e o que a Black Friday e o Advento significam para você.", instr="Scrittura", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)  # W47 fix1 D7: wrap at 395, not the full 422.5 column — Cairo renders Newsreader ~3% wider than PIL measures. Words, size (15) and strict 99-word count unchanged.
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: the final stadium (col 3, below the exercises flow) ----
# The exercise flow fills cols 0-2 to the bottom; only its last column has
# free space below f.y, so the image goes there, positioned dynamically.
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(250, 1150 - iy8)
assert img_h >= 150, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "garrincha.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "O estádio Mané Garrincha, em Brasília: a final é no dia 6 de dezembro.",
        "Foto: Luis Dantas — Domínio público")
print("P8 image ends ~", cap_end)

# ================= RESPOSTAS =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　Soluzioni — ordinate per pagina; cerca il tuo numero", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Una breve nota per risposta　✓ segna il testo modello", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Scrittura":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13, lh=1.12, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-avaliacao.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
