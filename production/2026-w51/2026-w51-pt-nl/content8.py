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
f.ex("B1", "Zinnen aanvullen", "A", "Ma., 7: tweede dag van de Fuvest.",
     "Na segunda, 7, é o segundo dia ___ . (A. da Fuvest · B. do Enem)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "13e maand in twee delen: nov. + dec.",
     "O 13º salário é pago em ___ parcelas. (A. duas · B. três)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Flamengo kampioen met 82 punten.",
     "O Flamengo é o campeão brasileiro de 2026 com ___ pontos. (A. 82 · B. 75)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Palmeiras vijfvoudig bekerwinnaar: 5 titels.",
     "O Palmeiras é o pentacampeão da Copa do Brasil: ___ títulos. (A. 5 · B. 6)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Mega da Virada: meer dan R$ 1 mrd.",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "4e kaars (paars) op zo., 20.",
     "A quarta vela do Advento acende-se no dia ___ de dezembro. (A. 20 · B. 13)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "2e fase van de Fuvest: zo., 6.",
     "A segunda fase da Fuvest é no domingo, ___ . (A. 6 · B. 20)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Trekking: vr., 1 jan., 11 uur.",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Meerkeuze", "A", "2e deel tot vr., 18.",
     "A segunda parcela do 13º vem até... A. a sexta, 18 · B. o dia 20 · C. o dia 30", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "B", "1e deel: de helft van het loon, zonder aftrek.",
     "A primeira parcela do 13º é... A. o salário inteiro · B. metade do salário · C. um terço do salário", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "B", "Prijs hoopt zich niet op: gaat naar de quina.",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "A", "Finale: Palmeiras × Grêmio, Mané Garrincha.",
     "A final da Copa foi entre... A. Palmeiras e Grêmio · B. Flamengo e Chapecoense · C. Grêmio e Mirassol", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "A", "Multishow-prijs: wo., 9.",
     "O Prêmio Multishow 2026 é... A. na quarta, 9 · B. no domingo, 20 · C. na sexta, 25", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "Adventskrans: vier kaarsen — drie paarse, één roze.",
     "A coroa do Advento tem... A. quatro velas · B. duas velas · C. dez velas", size=14.5, gap=0)
f.ex("B2", "Meerkeuze", "A", "50,4% = het covidaandeel in de SRAG-sterfgevallen.",
     "O número 50,4%, na página 6, mede... A. a parte da covid nas mortes por SRAG · B. os casos leves · C. o preço do bacalhau", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "C", "Thomas Nast tekende «Merry Old Santa Claus» (1881).",
     "Thomas Nast, no desenho da página 7, é... A. um jogador · B. um compositor · C. um desenhista", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Rafael mora em São Paulo. No domingo, 6, ele assistiu à final da Copa com a família: Palmeiras 2 × 1 Grêmio. Na segunda, 7, ele conferiu o resultado da Unesp na internet. Na quarta, 16, ele vai ao cinema ver «Vingadores: Doutor Destino». Na sexta, 18, chega a segunda parcela do 13º. No domingo, 20, ele acende a quarta vela do Advento com a família.", 15.5, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "B", "Rafael woont in São Paulo.",
     "Onde mora Rafael? A. no Rio de Janeiro · B. em São Paulo · C. em Brasília", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "B", "Ma., 7: hij bekijkt het Unesp-resultaat.",
     "Na segunda, 7, Rafael... A. trabalha · B. confere o resultado da Unesp · C. faz a Fuvest", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "Wo., 16: hij gaat naar «Vingadores» in de bioscoop.",
     "Na quarta, 16, Rafael... A. vai ao cinema ver «Vingadores» · B. vai ao cinema ver «Duna» · C. fica em casa", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "Zo., 20: hij steekt de 4e Adventskaars aan.",
     "No domingo, 20, Rafael... A. acende a quarta vela do Advento · B. faz o Enem · C. viaja", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Zinnen vormen", "O 13º chega na sexta.", "onderwerp + werkwoord + de tijd",
     "o 13º / chega / na sexta → ___", instr="Zinnen vormen", size=14.5, gap=0)
f.ex("B1", "Zinnen vormen", "O Palmeiras venceu por 2 a 1.", "onderwerp + werkwoord + het resultaat",
     "o palmeiras / venceu / por 2 a 1 → ___", instr="Zinnen vormen", size=14.5, gap=0)
f.ex("B1", "Zinnen vormen", "A Mega tem mais de R$ 1 bilhão.", "onderwerp + werkwoord + de maat",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="Zinnen vormen", size=14.5, gap=0)
f.ex("B1", "Zinnen vormen", "O Natal é na sexta, 25.", "onderwerp + werkwoord + de tijd",
     "o natal / é / na sexta, 25 → ___", instr="Zinnen vormen", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Herschrijven", "O Palmeiras venceu o Grêmio.", "In de verleden tijd wordt «vence» «venceu».",
     "O Palmeiras vence o Grêmio. → No passado: ___", instr="Herschrijf", size=14.5, gap=0)
f.ex("B1", "Herschrijven", "«Duna» vai estrear na quinta.", "In de toekomende tijd: «vai + infinitief».",
     "«Duna» estreia na quinta. → No futuro: ___", instr="Herschrijf", size=14.5, gap=0)
f.ex("B1", "Herschrijven", "A covid subiu em dez estados.", "In de verleden tijd wordt «sobe» «subiu».",
     "A covid sobe em dez estados. → No passado: ___", instr="Herschrijf", size=14.5, gap=0)
f.ex("B2", "Herschrijven", "O verão começará na segunda, 21.", "In de toekomende tijd wordt «começa» «começará».",
     "O verão começa na segunda, 21. → No futuro: ___", instr="Herschrijf", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Woorden combineren",
            ["a estreia", "o 13º salário", "a vela", "o penta"],
            ["o salário extra de dezembro",
             "a primeira exibição de um filme",
             "a luz que se acende no Advento",
             "cinco vezes campeão"],
            ["b", "a", "c", "d"],
            ["estreia = de eerste vertoning van een film (b)", "13º = het extra decemberloon (a)", "vela = het licht dat in de Advent wordt aangestoken (c)", "penta = vijf keer kampioen (d)"],
            instr="Combineer de woorden")
f.head("G　NO CINEMA", 22, OLIVE, 5)
f.ex("B1", "Zinnen aanvullen", "A", "«Vingadores» op wo., 16.",
     "— «Vingadores» estreia na ___? (A. quarta, 16 · B. quinta, 17)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "«Duna» op do., 17.",
     "— «Duna» estreia na ___? (A. quinta, 17 · B. sexta, 18)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Trekking van de Mega: 1 jan.",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Een enkel lot: R$ 6,00.",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "«Obrigado» = dank je wel.",
     "— Bom filme! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querido amigo, o fim de ano chegou no Brasil. "
          "No domingo, 6, assisti à final da Copa com a família: Palmeiras 2 × 1 Grêmio, no Mané Garrincha. "
          "Foi uma festa. "
          "Na segunda, 7, conferi o resultado da Unesp na internet. "
          "Na quarta, 16, vou ao cinema ver «Vingadores: Doutor Destino». "
          "Na quinta, 17, é a vez de «Duna: Parte Três». "
          "Na sexta, 18, chega a segunda parcela do 13º. "
          "No domingo, 20, acendo a quarta vela do Advento com a família. "
          "O Natal está chegando — e eu te desejo um Feliz Natal, com luz, música e notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])  # strict word count: the standalone em dash is not a word
f.bridge(f"Open vraag (zonder één juist antwoord); de modeltekst hieronder heeft {NWORDS} woorden.")
f.ex("B1", "Schrijven", "Texto modelo abaixo", f"Modeltekst hieronder ({NWORDS} woorden)",
     "«O fim de ano no Brasil» Escreva 80–100 palavras: um cartão de Natal para um amigo, contando o que aconteceu nesta semana (o cinema, o 13º, a final da Copa).", instr="Schrijven", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

# ---- P8 image: Copacabana, c. 1927-1933 (col 3, below the exercises flow) ----
iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "De wijk Copacabana in Rio tussen 1927 en 1933: op zaterdag 26 vindt op het Palco Rio het Encontro de Natal plaats.",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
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
    af.para(f"— Pagina {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schrijven":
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
