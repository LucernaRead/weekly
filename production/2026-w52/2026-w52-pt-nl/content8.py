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
f.ex("B1", "Zinnen aanvullen", "A", "De zomer begint op maandag 21 december.",
     "O verão começa na segunda, ___ de dezembro. (A. 21 · B. 25)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Kerst valt op vrijdag 25 december.",
     "O Natal cai na sexta, ___ de dezembro. (A. 25 · B. 24)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De ceia is op kerstavond, donderdag 24.",
     "A ceia de Natal é na quinta, ___ . (A. 24 · B. 26)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Lang weekend: vrijdag, zaterdag en zondag — drie dagen.",
     "O feriado prolongado tem ___ dias. (A. três · B. sete)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Mega da Virada: prijs geschat op meer dan R$ 1 miljard.",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Het Natal Luz van Gramado duurt 88 dagen.",
     "O Natal Luz de Gramado dura ___ dias. (A. 88 · B. 8)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De São Silvestre is 15 kilometer lang.",
     "A Corrida de São Silvestre tem ___ quilômetros. (A. 15 · B. 42)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De trekking van de Mega is om 11 uur op vrijdag 1 januari.",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Meerkeuze", "A", "Encontro de Natal: zaterdag 26, Copacabana.",
     "O Encontro de Natal, em Copacabana, é... A. no sábado, 26 · B. no dia 31 · C. no dia 25", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "B", "In Portugal is de kerstman de Pai Natal.",
     "Em Portugal, o bom velhinho é o... A. Papai Noel · B. Pai Natal · C. Papai do Céu", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "B", "Niemand alle zes goed? De prijs gaat naar de quina.",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "A", "Derby Benfica × Sporting: dinsdag 29 december.",
     "O dérbi de Lisboa é... A. na terça, 29 · B. no dia 25 · C. na segunda, 21", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "A", "Anitta won vijf trofeeën bij de Prêmio Multishow 2026.",
     "Anitta ganhou, no Multishow, ... A. cinco troféus · B. um troféu · C. dez troféus", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "De vruchtenpanetone leidt de verkoop, met 44,6%.",
     "O panetone que mais vende é... A. o de frutas · B. o recheado · C. o de chocolate", size=14.5, gap=0)
f.ex("B2", "Meerkeuze", "A", "79%: de kans op een «muito forte» El Niño.",
     "O número 79%, na página 6, mede... A. a chance de El Niño «muito forte» · B. as vendas de Natal · C. a chance da sena", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "C", "Thomas Nast tekende «Merry Old Santa Claus» (1881).",
     "Thomas Nast, no desenho da página 7, é... A. um jogador · B. um compositor · C. um desenhista", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na segunda, 21, ela foi à praia no primeiro dia de verão. Na quinta, 24, ela fez a ceia com a família: peru, farofa e panetone de frutas. Na sexta, 25, ela descansou em casa. No sábado, 26, ela viu o Encontro de Natal na televisão — o show era em Copacabana, no Rio. Na quinta, 31, ela vai apostar na Mega da Virada com os amigos, num bolão.", 15.5, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "B", "Marina woont in Recife.",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "B", "Maandag 21: naar het strand, op de eerste zomerdag.",
     "Na segunda, 21, Marina... A. trabalhou · B. foi à praia · C. viajou de avião", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "Donderdag 24: de ceia met haar familie.",
     "Na quinta, 24, Marina... A. fez a ceia com a família · B. foi ao cinema · C. correu a São Silvestre", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "Zaterdag 26: de Copacabana-show op televisie.",
     "No sábado, 26, Marina... A. viu o show na televisão · B. foi a Copacabana · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Zinnen bouwen", "O verão começa na segunda.", "onderwerp + werkwoord + tijd",
     "o verão / começa / na segunda → ___", instr="Bouw de zin", size=14.5, gap=0)
f.ex("B1", "Zinnen bouwen", "O Natal é na sexta, 25.", "onderwerp + werkwoord + tijd",
     "o natal / é / na sexta, 25 → ___", instr="Bouw de zin", size=14.5, gap=0)
f.ex("B1", "Zinnen bouwen", "A Mega tem mais de R$ 1 bilhão.", "onderwerp + werkwoord + maat",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="Bouw de zin", size=14.5, gap=0)
f.ex("B1", "Zinnen bouwen", "Anitta ganhou cinco troféus.", "onderwerp + werkwoord + lijdend voorwerp",
     "anitta / ganhou / cinco troféus → ___", instr="Bouw de zin", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Zinnen omvormen", "O verão começou na segunda.", "In de verleden tijd wordt «começa» «começou».",
     "O verão começa na segunda. → No passado: ___", instr="Herschrijf", size=14.5, gap=0)
f.ex("B1", "Zinnen omvormen", "«Duna» vai estrear na quinta.", "In de nabije toekomst gebruik je «vai + infinitief».",
     "«Duna» estreia na quinta. → No futuro: ___", instr="Herschrijf", size=14.5, gap=0)
f.ex("B1", "Zinnen omvormen", "Anitta ganhou cinco troféus.", "In de verleden tijd wordt «ganha» «ganhou».",
     "Anitta ganha cinco troféus. → No passado: ___", instr="Herschrijf", size=14.5, gap=0)
f.ex("B2", "Zinnen omvormen", "As aulas voltarão em fevereiro.", "In de toekomst wordt «voltam» «voltarão».",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="Herschrijf", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Woordenschat",
            ["o chinelo", "a ceia", "a véspera", "o bolão"],
            ["a refeição da véspera de Natal",
             "o calçado leve da praia",
             "a aposta em grupo",
             "o dia antes da festa"],
            ["b", "a", "d", "c"],
            ["chinelo = licht strandschoeisel (b)", "ceia = de maaltijd op kerstavond (a)", "véspera = de dag vóór het feest (d)", "bolão = een groepsweddenschap (c)"],
            instr="Verbind woord–betekenis")
f.head("G　NO FERIADO", 22, OLIVE, 5)
f.ex("B1", "Zinnen aanvullen", "A", "«Feliz Natal» is de kerstgroet in Brazilië.",
     "— ___ Natal! (A. Feliz · B. Bom dia)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Kerst is op vrijdag 25.",
     "— O Natal é na ___? (A. sexta, 25 · B. quinta, 24)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De trekking van de Mega is op 1 januari.",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Een enkelvoudige inzet kost R$ 6,00.",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "«Obrigado» = dank je wel.",
     "— Feliz Natal! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querida amiga, o meu Natal é de verão. "
          "Na segunda, 21, o verão começou e eu fui à praia de chinelo. "
          "Na quinta, 24, fizemos a ceia em família: peru, farofa e panetone de frutas. "
          "Na sexta, 25, descansamos em casa, sem pressa. "
          "No sábado, 26, vi o show de Copacabana na televisão e cantei junto. "
          "Agora espero a virada do ano com os amigos — e um bolão da Mega, só pela festa. "
          "Te desejo um Feliz Natal, com sol, música e boas notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])
f.bridge(f"Open vraag (geen enkel juist antwoord); de voorbeeldtekst telt {NWORDS} woorden, zie hieronder.")
f.ex("B1", "Schrijven", "Texto modelo abaixo", f"Voorbeeldtekst hieronder ({NWORDS} woorden)",
     "«O meu Natal de verão» ou «O meu Natal de inverno». Escreva 80–100 palavras: um cartão de Natal para um amigo, contando a sua semana (o verão ou o inverno, a ceia, os planos).", instr="Schrijf", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "Copacabana, in Rio, tussen 1927 en 1933: op donderdag 31 ontvangt hetzelfde strand de Réveillon.",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　Alle antwoorden, per pagina — zoek het vraagnummer", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Elke vraag heeft een korte uitleg. De ✓ markeert de open vraag.", 19.5, "sans", False, GREY, anchor="end")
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
