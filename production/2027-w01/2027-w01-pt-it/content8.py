# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS", "A Lucerna", "A grande prova da semana + todas as respostas")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE AS FRASES", 22, OLIVE, 5)
f.ex("B1", "Completa le frasi", "A", "Le lezioni riprendono lunedì 4 gennaio, in Portogallo.",
     "As aulas voltam na segunda, ___ de janeiro. (A. 4 · B. 1º)", size=14.5, gap=0)
f.ex("B1", "Completa le frasi", "A", "L’insediamento del presidente: martedì 5 gennaio.",
     "A posse do presidente é na terça, ___ de janeiro. (A. 5 · B. 1º)", size=14.5, gap=0)
f.ex("B1", "Completa le frasi", "A", "L’Epifania cade mercoledì 6 gennaio.",
     "O Dia de Reis é na quarta, ___ . (A. 6 · B. 25)", size=14.5, gap=0)
f.ex("B1", "Completa le frasi", "A", "Il secondo periodo va fino al 19 marzo.",
     "O segundo período vai até ___ de março. (A. 19 · B. 4)", size=14.5, gap=0)
f.ex("B1", "Completa le frasi", "A", "Il mercato nazionale chiude il 1º febbraio.",
     "O prazo nacional da janela fecha em ___ de fevereiro. (A. 1º · B. 19)", size=14.5, gap=0)
f.ex("B1", "Completa le frasi", "A", "Cinque Casas de Vidro, una per regione.",
     "As Casas de Vidro são ___ . (A. cinco · B. uma)", size=14.5, gap=0)
f.ex("B1", "Completa le frasi", "A", "La Copinha ha 128 squadre Under 20.",
     "A Copinha tem ___ times sub-20. (A. 128 · B. 32)", size=14.5, gap=0)
f.ex("B1", "Completa le frasi", "A", "La finale della Taça da Liga: sabato 9 alle 20.15.",
     "A final da Taça é às ___ de sábado, 9. (A. 20h15 · B. 11h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Scelta multipla", "A", "BBB 27 comincia lunedì 11 gennaio.",
     "O BBB 27 estreia... A. na segunda, 11 · B. na sexta, 8 · C. no dia 18", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "B", "Chi trova la fava porta il bolo-rei l’anno dopo.",
     "Quem encontra a fava... A. ganha um prêmio · B. traz o bolo no ano seguinte · C. canta", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "B", "I saldi non hanno una data ufficiale in Portogallo.",
     "Os saldos, em Portugal... A. começam no dia 4 · B. não têm data oficial · C. são proibidos", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "A", "FC Porto–Benfica martedì 5, a Leiria.",
     "FC Porto × Benfica é... A. na terça, 5 · B. no sábado, 9 · C. na segunda, 4", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "A", "Il Famalicão ha eliminato il Braga ai rigori.",
     "Quem eliminou o Braga nos penáltis? A. o Famalicão · B. o Sporting · C. o Benfica", size=14.5, gap=0)
f.ex("A2", "Scelta multipla", "A", "Il nuovo salario minimo: R$ 1.743.",
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=14.5, gap=0)
f.ex("B2", "Scelta multipla", "A", "51,79%: i voti validi del presidente rieletto.",
     "O número 51,79%, na página 6, mede... A. os votos válidos · B. o salário · C. os saldos", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "C", "Dirk Stoop ha dipinto il Terreiro do Paço nel 1662.",
     "Dirk Stoop, na imagem da página 1, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na segunda, 4, ela voltou ao trabalho depois das festas e viu a Copinha na televisão. Na terça, 5, ela acompanhou a posse do presidente de manhã e, à noite, o Porto × Benfica de Leiria. Na quarta, 6, ela desmontou a árvore de Natal e comeu bolo de reis com a família. Na sexta, 8, ela votou nas Casas de Vidro do BBB. No sábado, 9, ela vai ver a final da Taça da Liga.", 15.5, lh=1.3, split=False)
f.ex("A2", "Scelta multipla", "B", "Marina abita a Recife.",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "Scelta multipla", "B", "Martedì 5 ha seguito l’insediamento e Porto × Benfica.",
     "Na terça, 5, Marina... A. viajou de avião · B. viu a posse e o jogo · C. foi à escola", size=14.5, gap=0)
f.ex("A2", "Scelta multipla", "A", "Mercoledì 6 ha smontato l’albero di Natale.",
     "Na quarta, 6, Marina... A. desmontou a árvore · B. foi ao cinema · C. correu uma maratona", size=14.5, gap=0)
f.ex("A2", "Scelta multipla", "A", "Venerdì 8 ha votato per le Casas de Vidro del BBB.",
     "Na sexta, 8, Marina... A. votou nas Casas de Vidro · B. foi a Leiria · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Forma le frasi", "As aulas voltam na segunda.", "soggetto + verbo + tempo",
     "as aulas / voltam / na segunda → ___", instr="Forma la frase", size=14.5, gap=0)
f.ex("B1", "Forma le frasi", "A posse é na terça, 5.", "soggetto + verbo + tempo",
     "a posse / é / na terça, 5 → ___", instr="Forma la frase", size=14.5, gap=0)
f.ex("B1", "Forma le frasi", "O bolo-rei tem uma fava.", "soggetto + verbo + oggetto",
     "o bolo-rei / tem / uma fava → ___", instr="Forma la frase", size=14.5, gap=0)
f.ex("B1", "Forma le frasi", "O mercado abre na segunda.", "soggetto + verbo + tempo",
     "o mercado / abre / na segunda → ___", instr="Forma la frase", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Trasforma le frasi", "As aulas voltaram na segunda.", "Al passato, «voltam» diventa «voltaram».",
     "As aulas voltam na segunda. → No passado: ___", instr="Trasforma", size=14.5, gap=0)
f.ex("B1", "Trasforma le frasi", "«Jumanji» vai estrear na quinta.", "Futuro prossimo: «vai + infinito».",
     "«Jumanji» estreia na quinta. → No futuro: ___", instr="Trasforma", size=14.5, gap=0)
f.ex("B1", "Trasforma le frasi", "O Famalicão eliminou o Braga.", "Al passato, «elimina» diventa «eliminou».",
     "O Famalicão elimina o Braga. → No passado: ___", instr="Trasforma", size=14.5, gap=0)
f.ex("B2", "Trasforma le frasi", "As aulas voltarão em fevereiro.", "Al futuro, «voltam» diventa «voltarão».",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="Trasforma", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Abbina le parole",
            ["o recomeço", "a posse", "a fava", "o rumor"],
            ["o início oficial de um cargo",
             "começar outra vez, depois da pausa",
             "a notícia ainda sem confirmação",
             "o feijão seco escondido no bolo-rei"],
            ["b", "a", "d", "c"],
            ["recomeço = ricominciare dopo la pausa (b)", "posse = l’inizio ufficiale di un incarico (a)", "fava = la fava secca nascosta nel bolo-rei (d)", "rumor = una notizia non ancora confermata (c)"],
            instr="Abbina")
f.head("G　NO RECOMEÇO", 22, OLIVE, 5)
f.ex("B1", "Completa le frasi", "A", "«Bom recomeço» è il saluto della settimana.",
     "— Bom ___! (A. recomeço · B. feriado)", size=14.5, gap=0)
f.ex("B1", "Completa le frasi", "A", "Le lezioni riprendono lunedì 4.",
     "— As aulas voltam na ___? (A. segunda, 4 · B. sexta, 1º)", size=14.5, gap=0)
f.ex("B1", "Completa le frasi", "A", "L’insediamento è il 5 gennaio.",
     "— A posse é no dia ___? (A. 5 de janeiro · B. 1º de janeiro)", size=14.5, gap=0)
f.ex("B1", "Completa le frasi", "A", "Biglietti delle semifinali: da 16 a 26 euro; finale da 21 euro.",
     "— Os bilhetes das meias-finais custam de ___ euros? (A. 16 a 26 · B. 100 a 200)", size=14.5, gap=0)
f.ex("B1", "Completa le frasi", "A", "«Obrigado» = grazie.",
     "— Bom recomeço! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querida amiga, o meu recomeço é na segunda. "
          "Voltei às aulas com a mochila cheia e vi os saldos na rua da escola. "
          "Na terça, acompanhei a posse na televisão e, à noite, o Porto contra o Benfica. "
          "Na quarta, comi bolo-rei com a família e desmontei a árvore de Natal. "
          "Na sexta, votei nas Casas de Vidro e, no sábado, vou ver a final da Taça. "
          "Te desejo um bom recomeço, com saúde, música e boas notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])
f.bridge(f"Domanda aperta (senza un’unica risposta); il testo modello ha {NWORDS} parole, vedi sotto.")
f.ex("B1", "Scrittura", "Testo modello qui sopra", f"Testo modello qui sopra ({NWORDS} parole)",
     "«O meu recomeço de janeiro» ou «A minha volta às aulas». Escreva 80–100 palavras: um cartão para um amigo, contando a sua semana (a escola ou o trabalho, a festa, os planos).", instr="Scrivi", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "Copacabana, a Rio, tra il 1927 e il 1933: a gennaio la spiaggia accoglie le vacanze estive del Brasile.",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　Tutte le risposte, pagina per pagina — cerca il numero della domanda", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Ogni domanda ha una breve nota. Il ✓ segna la domanda aperta.", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Pagina {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Scrittura":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.14, gap=0, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-avaliacao.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
