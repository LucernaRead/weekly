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
f.head("A　COMPLETE AS FRASES", 22, OLIVE, 5)
f.ex("B1", "Completa la frase", "A", "Lunedì 7 è il secondo giorno della Fuvest.",
     "Na segunda, 7, é o segundo dia ___ . (A. da Fuvest · B. do Enem)", size=14.5, gap=0)
f.ex("B1", "Completa la frase", "A", "La tredicesima è pagata in due rate: novembre e dicembre.",
     "O 13º salário é pago em ___ parcelas. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "Completa la frase", "B", "Il Flamengo è campione con 81 punti.",
     "O Flamengo é o campeão brasileiro de 2026 com ___ pontos. (A. 74 · B. 81)", size=14.5, gap=0)
f.ex("B1", "Completa la frase", "A", "Il Palmeiras è tetracampione: 4 titoli di Libertadores.",
     "O Palmeiras é o tetracampeão da Libertadores: ___ títulos. (A. 4 · B. 5)", size=14.5, gap=0)
f.ex("B1", "Completa la frase", "B", "L'albero più alto di San Paolo è alto 57 metri.",
     "A árvore do Ibirapuera tem ___ metros. (A. 55 · B. 57)", size=14.5, gap=0)
f.ex("B1", "Completa la frase", "A", "La terza candela, la rosa, si accende domenica 13.",
     "A terceira vela do Advento acende-se no dia ___ de dezembro. (A. 13 · B. 20)", size=14.5, gap=0)
f.ex("B1", "Completa la frase", "A", "La seconda fase della Fuvest comincia domenica 6.",
     "A segunda fase da Fuvest é no domingo, ___ . (A. 6 · B. 20)", size=14.5, gap=0)
f.ex("B1", "Completa la frase", "B", "La finale della Coppa è domenica 6 dicembre.",
     "A final da Copa do Brasil é no dia ___ de dezembro. (A. 16 · B. 6)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Scelta multipla", "A", "La seconda rata arriva entro venerdì 18.",
     "A segunda parcela do 13º vem até... A. a sexta, 18 · B. o dia 20 · C. o dia 30", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "B", "La prima rata è metà stipendio, senza trattenute.",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço do salário", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "B", "Il progetto prevede R$ 1.741; il valore ufficiale esce per decreto.",
     "O salário mínimo previsto para 2027 é de... A. R$ 1.621 · B. R$ 1.741 · C. R$ 1.861", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "A", "La finale è stata Palmeiras × Estudiantes, a Montevideo.",
     "A final da Libertadores foi entre... A. Palmeiras e Estudiantes · B. Flamengo e Boca · C. Grêmio e Palmeiras", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "B", "Spotify non ha ancora annunciato la data del Wrapped 2026.",
     "O Spotify Wrapped 2026... A. já tem data oficial · B. ainda não tem data oficial · C. saiu em novembro", size=14.5, gap=0)
f.ex("A2", "Scelta multipla", "A", "La corona dell'Avvento ha quattro candele: tre viola e una rosa.",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "Scelta multipla", "B", "1.741 è il minimo previsto per il 2027, secondo il progetto.",
     "O número 1.741, na página 6, mede... A. o mínimo de 2026 · B. o mínimo previsto para 2027 · C. o 13º salário", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "C", "Honthorst è il pittore di «A Adoração do Menino» (1619–1620).",
     "Gerard van Honthorst, na pintura da página 3, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Beatriz mora em Belo Horizonte. No sábado, 5, ela vê a árvore do Ibirapuera acender na televisão. No domingo, 6, ela assiste à final da Copa com a família. Na segunda, 7, ela confere o resultado da Unesp na internet. Na terça, 8, é feriado na cidade dela: ela descansa e estuda para a segunda fase da Unesp. No domingo, 13, ela faz a segunda fase da Unesp — e acende a terceira vela do Advento com a família.", 15.5, lh=1.3, split=False)
f.ex("A2", "Scelta multipla", "B", "Beatriz vive a Belo Horizonte.",
     "Onde mora Beatriz? A. em São Paulo · B. em Belo Horizonte · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "Scelta multipla", "B", "Lunedì 7 controlla il risultato dell'Unesp.",
     "Na segunda, 7, Beatriz... A. trabalha · B. confere o resultado da Unesp · C. faz a Fuvest", size=14.5, gap=0)
f.ex("A2", "Scelta multipla", "A", "Il giorno 8 è festa a Belo Horizonte, una delle 13 capitali.",
     "Na terça, 8, é feriado... A. em Belo Horizonte · B. em São Paulo · C. em todo o Brasil", size=14.5, gap=0)
f.ex("A2", "Scelta multipla", "A", "Domenica 13 fa la seconda fase dell'Unesp.",
     "No domingo, 13, Beatriz... A. faz a segunda fase da Unesp · B. faz o Enem · C. viaja", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Costruzione di frasi", "O 13º cai na sexta.", "soggetto + verbo + il tempo",
     "o 13º / cai / na sexta → ___", instr="Costruzione di frasi", size=14.5, gap=0)
f.ex("B1", "Costruzione di frasi", "O Palmeiras venceu por 1 a 0.", "soggetto + verbo + il risultato",
     "o palmeiras / venceu / por 1 a 0 → ___", instr="Costruzione di frasi", size=14.5, gap=0)
f.ex("B1", "Costruzione di frasi", "A árvore tem 57 metros.", "soggetto + verbo + la misura",
     "a árvore / tem / 57 metros → ___", instr="Costruzione di frasi", size=14.5, gap=0)
f.ex("B1", "Costruzione di frasi", "A final é no domingo, 6.", "soggetto + verbo + il tempo",
     "a final / é / no domingo, 6 → ___", instr="Costruzione di frasi", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Riscrittura", "O Flamengo foi o campeão brasileiro de 2026.", "Al passato, «é» diventa «foi».",
     "O Flamengo é o campeão brasileiro de 2026. → No passado: ___", instr="Riscrittura", size=14.5, gap=0)
f.ex("B1", "Riscrittura", "A árvore vai acender no sábado.", "Al futuro, usa «vai + infinitivo».",
     "A árvore acendeu no sábado. → No futuro: ___", instr="Riscrittura", size=14.5, gap=0)
f.ex("B1", "Riscrittura", "Os jogadores do Palmeiras venceram o Estudiantes.", "Al plurale, «venceu» diventa «venceram».",
     "O Palmeiras venceu o Estudiantes. → Os jogadores do Palmeiras ___", instr="Riscrittura", size=14.5, gap=0)
f.ex("B2", "Riscrittura", "Em 2027, o mínimo será R$ 1.741.", "Nel 2027 il progetto prevede R$ 1.741.",
     "O mínimo é R$ 1.621. → Em 2027: ___", instr="Riscrittura", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Abbinare il lessico",
            ["a taça", "o 13º salário", "a vela", "o rebaixamento"],
            ["o salário extra de dezembro",
             "o troféu do campeão",
             "a luz que se acende no Advento",
             "a queda para a Série B"],
            ["b", "a", "c", "d"],
            ["taça = il trofeo del campione (b)", "13º = la paga extra di dicembre (a)", "vela = la luce che si accende all'Avvento (c)", "rebaixamento = la retrocessione in Série B (d)"],
            instr="Abbina")
f.head("G　NA BILHETERIA", 22, OLIVE, 5)
f.ex("B1", "Completa la frase", "A", "Lo stadio della finale è il Mané Garrincha.",
     "— O jogo é no ___ Garrincha. (A. Mané · B. Maracanã)", size=14.5, gap=0)
f.ex("B1", "Completa la frase", "A", "La finale è il 6 dicembre.",
     "— A final é no dia ___ de dezembro. (A. 6 · B. 15)", size=14.5, gap=0)
f.ex("B1", "Completa la frase", "A", "Il Grêmio cerca il sesto titolo di Coppa.",
     "— O Grêmio busca o ___ título. (A. sexto · B. primeiro)", size=14.5, gap=0)
f.ex("B1", "Completa la frase", "A", "I biglietti costano da R$ 189 a R$ 798.",
     "— Os ingressos custam de R$ 189 a R$ ___ . (A. 798 · B. 100)", size=14.5, gap=0)
f.ex("B1", "Completa la frase", "A", "«Obrigado» = ringraziamento.",
     "— Boa final! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querido amigo, o fim de ano chegou no Brasil. "
          "No domingo, 6, assisti à final da Copa com a família: Grêmio × Palmeiras, no Mané Garrincha. "
          "Foi uma festa. "
          "Na segunda, 7, conferi o resultado da Unesp na internet. "
          "No sábado, 5, vi a árvore do Ibirapuera acender na televisão: 57 metros de luz. "
          "No domingo, 13, acendo a terceira vela do Advento com a família. "
          "O Natal está chegando — e eu te desejo um Feliz Natal, com luz, música e boas notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])  # strict word count: the standalone em dash is not a word
f.bridge(f"Esercizio di scrittura (senza risposta unica); il testo modello ({NWORDS} parole) è sotto.")
f.ex("B1", "Scrittura", "(esercizio aperto — testo modello sotto)", f"Vedi il testo modello nella sezione H di questa pagina ({NWORDS} parole)",
     "«O fim de ano no Brasil» Escreva 80–100 palavras: um cartão de Natal para um amigo, contando o que aconteceu nesta semana (a final, a árvore do Ibirapuera, o vestibular).", instr="Scrittura", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: Rua 25 de Março (col 3, below the exercises flow) ----
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1150 - iy8)
assert img_h >= 150, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "rua25.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "La Rua 25 de Março, a San Paolo, in un dipinto di Antonio Ferrigno (1894).",
        "Pintura: Antonio Ferrigno / Wikimedia Commons — Domínio público")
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
    af.para(f"— Página {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
