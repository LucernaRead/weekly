# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · AVALIAÇÃO E RESPOSTAS =================
CURPAGE[0] = 8
p = BSPage4()
p.band("AVALIAÇÃO E RESPOSTAS　Oefeningen en antwoorden", "A Lucerna", "PAGINA 8　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　COMPLETE AS FRASES", 22, OLIVE, 5)
f.ex("B1", "Zinnen aanvullen", "A", "Op maandag 7 is de tweede dag van de Fuvest.",
     "Na segunda, 7, é o segundo dia ___ . (A. da Fuvest · B. do Enem)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De 13e maand wordt in twee delen betaald: november en december.",
     "O 13º salário é pago em ___ parcelas. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "B", "Flamengo is kampioen met 81 punten.",
     "O Flamengo é o campeão brasileiro de 2026 com ___ pontos. (A. 74 · B. 81)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Palmeiras is viervoudig kampioen: 4 Libertadores-titels.",
     "O Palmeiras é o tetracampeão da Libertadores: ___ títulos. (A. 4 · B. 5)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "B", "De hoogste boom van São Paulo is 57 meter hoog.",
     "A árvore do Ibirapuera tem ___ metros. (A. 55 · B. 57)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De derde kaars, de roze, wordt aangestoken op zondag 13.",
     "A terceira vela do Advento acende-se no dia ___ de dezembro. (A. 13 · B. 20)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De tweede fase van de Fuvest begint op zondag 6.",
     "A segunda fase da Fuvest é no domingo, ___ . (A. 6 · B. 20)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "B", "De finale van de Copa is op zondag 6 december.",
     "A final da Copa do Brasil é no dia ___ de dezembro. (A. 16 · B. 6)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Meerkeuze", "A", "Het tweede deel van de 13e maand komt uiterlijk op vrijdag 18.",
     "A segunda parcela do 13º vem até... A. a sexta, 18 · B. o dia 20 · C. o dia 30", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "B", "Het eerste deel is de helft van het loon, zonder aftrek.",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço do salário", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "B", "Het plan voorziet R$ 1.741; het officiële bedrag komt per decreet.",
     "O salário mínimo previsto para 2027 é de... A. R$ 1.621 · B. R$ 1.741 · C. R$ 1.861", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "A", "De finale was Palmeiras × Estudiantes, in Montevideo.",
     "A final da Libertadores foi entre... A. Palmeiras e Estudiantes · B. Flamengo e Boca · C. Grêmio e Palmeiras", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "B", "Spotify heeft de datum van Wrapped 2026 nog niet bekendgemaakt.",
     "O Spotify Wrapped 2026... A. já tem data oficial · B. ainda não tem data oficial · C. saiu em novembro", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "De Adventskrans heeft vier kaarsen: drie paarse en één roze.",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "Meerkeuze", "B", "1.741 is het verwachte minimum voor 2027, volgens het plan.",
     "O número 1.741, na página 6, mede... A. o mínimo de 2026 · B. o mínimo previsto para 2027 · C. o 13º salário", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "C", "Honthorst is de schilder van «A Adoração do Menino» (1619–1620).",
     "Gerard van Honthorst, na pintura da página 3, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Beatriz mora em Belo Horizonte. No sábado, 5, ela vê a árvore do Ibirapuera acender na televisão. No domingo, 6, ela assiste à final da Copa com a família. Na segunda, 7, ela confere o resultado da Unesp na internet. Na terça, 8, é feriado na cidade dela: ela descansa e estuda para a segunda fase da Unesp. No domingo, 13, ela faz a segunda fase da Unesp — e acende a terceira vela do Advento com a família.", 15.5, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "B", "Beatriz woont in Belo Horizonte.",
     "Onde mora Beatriz? A. em São Paulo · B. em Belo Horizonte · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "B", "Op maandag 7 bekijkt ze het resultaat van de Unesp.",
     "Na segunda, 7, Beatriz... A. trabalha · B. confere o resultado da Unesp · C. faz a Fuvest", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "Dag 8 is een feestdag in Belo Horizonte, een van de 13 hoofdsteden.",
     "Na terça, 8, é feriado... A. em Belo Horizonte · B. em São Paulo · C. em todo o Brasil", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "Op zondag 13 doet ze de tweede fase van de Unesp.",
     "No domingo, 13, Beatriz... A. faz a segunda fase da Unesp · B. faz o Enem · C. viaja", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Zinnen vormen", "O 13º cai na sexta.", "onderwerp + werkwoord + de tijd",
     "o 13º / cai / na sexta → ___", instr="Zinnen vormen", size=14.5, gap=0)
f.ex("B1", "Zinnen vormen", "O Palmeiras venceu por 1 a 0.", "onderwerp + werkwoord + het resultaat",
     "o palmeiras / venceu / por 1 a 0 → ___", instr="Zinnen vormen", size=14.5, gap=0)
f.ex("B1", "Zinnen vormen", "A árvore tem 57 metros.", "onderwerp + werkwoord + de maat",
     "a árvore / tem / 57 metros → ___", instr="Zinnen vormen", size=14.5, gap=0)
f.ex("B1", "Zinnen vormen", "A final é no domingo, 6.", "onderwerp + werkwoord + de tijd",
     "a final / é / no domingo, 6 → ___", instr="Zinnen vormen", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Herschrijven", "O Flamengo foi o campeão brasileiro de 2026.", "In de verleden tijd wordt «é» «foi».",
     "O Flamengo é o campeão brasileiro de 2026. → No passado: ___", instr="Herschrijf", size=14.5, gap=0)
f.ex("B1", "Herschrijven", "A árvore vai acender no sábado.", "Gebruik in de toekomende tijd «vai + infinitief».",
     "A árvore acendeu no sábado. → No futuro: ___", instr="Herschrijf", size=14.5, gap=0)
f.ex("B1", "Herschrijven", "Os jogadores do Palmeiras venceram o Estudiantes.", "In het meervoud wordt «venceu» «venceram».",
     "O Palmeiras venceu o Estudiantes. → Os jogadores do Palmeiras ___", instr="Herschrijf", size=14.5, gap=0)
f.ex("B2", "Herschrijven", "Em 2027, o mínimo será R$ 1.741.", "In 2027 voorziet het plan R$ 1.741.",
     "O mínimo é R$ 1.621. → Em 2027: ___", instr="Herschrijf", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Woorden combineren",
            ["a taça", "o 13º salário", "a vela", "o rebaixamento"],
            ["o salário extra de dezembro",
             "o troféu do campeão",
             "a luz que se acende no Advento",
             "a queda para a Série B"],
            ["b", "a", "c", "d"],
            ["taça = de trofee van de kampioen (b)", "13º = het extra decemberloon (a)", "vela = het licht dat in de Advent wordt aangestoken (c)", "rebaixamento = de degradatie naar de Série B (d)"],
            instr="Combineer de woorden")
f.head("G　NA BILHETERIA", 22, OLIVE, 5)
f.ex("B1", "Zinnen aanvullen", "A", "Het stadion van de finale is het Mané Garrincha.",
     "— O jogo é no ___ Garrincha. (A. Mané · B. Maracanã)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De finale is op 6 december.",
     "— A final é no dia ___ de dezembro. (A. 6 · B. 15)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Grêmio jaagt op de zesde Copa-titel.",
     "— O Grêmio busca o ___ título. (A. sexto · B. primeiro)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De kaartjes kosten van R$ 189 tot R$ 798.",
     "— Os ingressos custam de R$ 189 a R$ ___ . (A. 798 · B. 100)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "«Obrigado» = dankjewel.",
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
f.bridge(f"Open vraag (zonder één juist antwoord); de modeltekst heeft {NWORDS} woorden, zie hieronder.")
f.ex("B1", "Schrijven", "(open vraag — modeltekst hieronder)", f"Zie de modeltekst in sectie H op deze pagina ({NWORDS} woorden)",
     "«O fim de ano no Brasil» Escreva 80–100 palavras: um cartão de Natal para um amigo, contando o que aconteceu nesta semana (a final, a árvore do Ibirapuera, o vestibular).", instr="Schrijven", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: Rua 25 de Março (col 3, below the exercises flow) ----
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1150 - iy8)
assert img_h >= 150, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "rua25.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "De Rua 25 de Março, in São Paulo, in een schilderij van Antonio Ferrigno (1894).",
        "Pintura: Antonio Ferrigno / Wikimedia Commons — Domínio público")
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
    af.para(f"— Pagina {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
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
