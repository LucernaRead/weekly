# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS　Toets en antwoorden", "A Lucerna", "PAGINA 8　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE A CRÔNICA", 22, OLIVE, 5)
f.ex("B1", "Cloze", "A", "Vrijdag 27 november is het Black Friday",
     "Sexta, 27 de novembro, é ___ no Brasil. (A. Black Friday · B. o Natal)", size=14.5, gap=0)
f.ex("B1", "Cloze", "B", "Black Friday kwam in 2010 naar Brazilië",
     "A Black Friday chegou ao Brasil em ___ . (A. 2000 · B. 2010)", size=14.5, gap=0)
f.ex("B1", "Cloze", "B", "De officiële antwoorden verschenen op woensdag 18 november",
     "O gabarito oficial saiu na quarta, ___ . (A. 30 · B. 18)", size=14.5, gap=0)
f.ex("B1", "Cloze", "A", "Individuele uitslagen verschijnen in januari 2027",
     "A nota individual sai em 18 de ___ de 2027. (A. janeiro · B. novembro)", size=14.5, gap=0)
f.ex("B1", "Cloze", "B", "Japan won met 3–2 van Brazilië",
     "No sábado, 14, o Japão venceu o Brasil por ___ . (A. 2 a 1 · B. 3 a 2)", size=14.5, gap=0)
f.ex("B1", "Cloze", "A", "Vinícius scoorde twee doelpunten",
     "Vini Jr. marcou ___ vezes contra o Japão. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "Cloze", "A", "De Advent begint op zondag 29 november",
     "O Advento começa no domingo, ___ de novembro. (A. 29 · B. 25)", size=14.5, gap=0)
f.ex("B1", "Cloze", "B", "De finale van de Copa do Brasil is op 6 december",
     "A final da Copa do Brasil é no dia ___ de dezembro. (A. 16 · B. 6)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Meerkeuze", "A", "In de Verenigde Staten is Black Friday de vrijdag na Thanksgiving",
     "A Black Friday nos Estados Unidos é... A. na sexta depois do Dia de Ação de Graças · B. no Natal · C. na Páscoa", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "B", "De officiële antwoorden worden door Inep gepubliceerd",
     "O gabarito oficial é publicado... A. pelos cursinhos · B. pelo Inep · C. pelas escolas", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "B", "Sakamoto scoorde het winnende doelpunt voor Japan",
     "O Japão venceu o Brasil com um gol de... A. Vini Jr. · B. Sakamoto · C. Kubo", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "A", "Finale van de Copa Sudamericana: Atlético-MG × Boca Juniors",
     "A final da Sul-Americana é entre... A. Atlético-MG e Boca Juniors · B. Palmeiras e Flamengo · C. Grêmio e Vasco", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "B", "De Advent heeft vier zondagen",
     "O Advento tem... A. três domingos · B. quatro domingos · C. cinco domingos", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "De adventskrans heeft vier kaarsen",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "Meerkeuze", "B", "3 is het aantal werkdagen tot de officiële antwoorden",
     "O número 3, na página 6, mede... A. os gols do Japão · B. os dias úteis até o gabarito · C. os feriados", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "A", "De Rua 25 de Março ligt in São Paulo",
     "A Rua 25 de Março, na pintura de Ferrigno, fica... A. em São Paulo · B. no Rio · C. em Brasília", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Mariana mora em São Paulo. Na sexta, 27, ela acorda cedo: é Black Friday. De manhã, ela compara os preços na internet e anota três ofertas. No domingo, 29, ela acende a primeira vela do Advento com a família. Na segunda, ela volta ao trabalho e conta: a semana teve ofertas, gabarito e Natal.", 15.5, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "B", "Mariana woont in São Paulo",
     "Onde mora Mariana? A. no Rio · B. em São Paulo · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "B", "Op vrijdag vergelijkt ze de prijzen online",
     "Na sexta, 27, Mariana... A. trabalha · B. compara os preços na internet · C. faz o Enem", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "Op zondag steekt ze de eerste kaars van de Advent aan",
     "No domingo, 29, Mariana acende... A. a primeira vela do Advento · B. o gabarito · C. uma aula", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "B", "Op maandag gaat ze weer aan het werk",
     "Na segunda, Mariana... A. confere a nota final · B. volta ao trabalho · C. faz o Enem", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Zinnen bouwen", "O gabarito saiu na quarta.", "Onderwerp + werkwoord + tijd",
     "o gabarito / saiu / na quarta → ___", instr="Zinnen bouwen", size=14.5, gap=0)
f.ex("B1", "Zinnen bouwen", "Vini Jr. marcou duas vezes.", "Onderwerp + werkwoord + manier",
     "vini jr. / marcou / duas vezes → ___", instr="Zinnen bouwen", size=14.5, gap=0)
f.ex("B1", "Zinnen bouwen", "O Advento começa no domingo.", "Onderwerp + werkwoord + tijd",
     "o advento / começa / no domingo → ___", instr="Zinnen bouwen", size=14.5, gap=0)
f.ex("B1", "Zinnen bouwen", "A Black Friday é no dia 27.", "Onderwerp + werkwoord + tijd",
     "a black friday / é / no dia 27 → ___", instr="Zinnen bouwen", size=14.5, gap=0)
f.head("E　TRADUZA", 22, OLIVE, 5)
f.ex("A2", "Vertaling", "Vrijdag 27 november is het Black Friday.", "Zie de kop van pagina 1",
     "Sexta, 27 de novembro, é Black Friday. → ___", instr="Vertaling", size=14.5, gap=0)
f.ex("B1", "Vertaling", "Brazilië verloor met 2–3 van Japan.", "perder para = verliezen van",
     "O Brasil perdeu para o Japão por 3 a 2. → ___", instr="Vertaling", size=14.5, gap=0)
f.ex("B1", "Vertaling", "A nota individual sai em 18 de janeiro de 2027.", "individual = individueel",
     "“De individuele uitslagen verschijnen op 18 januari 2027.” → ___", instr="Vertaling", size=14.5, gap=0)
f.ex("B2", "Vertaling", "O Advento tem quatro domingos.", "tem = hebben",
     "“De Advent heeft vier zondagen.” → ___", instr="Vertaling", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Woordenschat koppelen",
            ["a oferta", "o gabarito", "a vela", "a derrota"],
            ["as respostas oficiais das questões objetivas",
             "um preço mais baixo por um tempo curto",
             "a luz que se acende no Advento",
             "o resultado de quem perde um jogo"],
            ["b", "a", "c", "d"],
            ["oferta=de lage prijs voor een beperkte tijd b", "gabarito=de officiële antwoorden op de meerkeuzevragen a", "vela=het licht dat in de Advent wordt aangestoken c", "derrota=het resultaat van een nederlaag d"],
            instr="Koppel")
f.head("G　DIÁLOGO NA BILHETERIA", 22, OLIVE, 5)
f.ex("B1", "Cloze", "A", "Het Mané Garrincha-stadion",
     "— O jogo é no ___ Garrincha. (A. Mané · B. Maracanã)", size=14.5, gap=0)
f.ex("B1", "Cloze", "A", "De finale is op 6 december",
     "— A final é no dia ___ de dezembro. (A. 6 · B. 15)", size=14.5, gap=0)
f.ex("B1", "Cloze", "A", "Grêmio jaagt op een zesde titel",
     "— O Grêmio busca o ___ título. (A. sexto · B. primeiro)", size=14.5, gap=0)
f.ex("B1", "Cloze", "A", "Kaartjes worden online verkocht",
     "— Os ingressos estão à venda ___ internet. (A. na · B. no)", size=14.5, gap=0)
f.ex("B1", "Cloze", "A", "obrigado = dank je",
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
f.bridge(f"Schrijfopdracht; de modeltekst ({NWORDS} woorden) staat hieronder.")
f.ex("B1", "Schrijven", "(open opdracht — modeltekst hieronder)", f"Zie de modeltekst in onderdeel H van deze pagina ({NWORDS} woorden)",
     "«A sua semana de 23 a 29 de novembro» Escreva 80–100 palavras: o que você faz na sexta, no sábado e no domingo, e o que a Black Friday e o Advento significam para você.", instr="Schrijven", size=14.5, gap=0)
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
p.text(MX, 1302, "RESPOSTAS　Antwoorden — per pagina gerangschikt; zoek je nummer", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Een korte toelichting per antwoord　✓ markeert de modeltekst", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PÁGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schrijven":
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
