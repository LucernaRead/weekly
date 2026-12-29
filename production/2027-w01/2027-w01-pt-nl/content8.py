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
f.ex("B1", "Zinnen aanvullen", "A", "De lessen hervatten op maandag 4 januari in Portugal.",
     "As aulas voltam na segunda, ___ de janeiro. (A. 4 · B. 1º)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De beëdiging van de president is op dinsdag 5 januari.",
     "A posse do presidente é na terça, ___ de janeiro. (A. 5 · B. 1º)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Driekoningen is op woensdag 6 januari.",
     "O Dia de Reis é na quarta, ___ . (A. 6 · B. 25)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Het tweede trimester loopt tot 19 maart.",
     "O segundo período vai até ___ de março. (A. 19 · B. 4)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De nationale deadline van de transferperiode is 1 februari.",
     "O prazo nacional da janela fecha em ___ de fevereiro. (A. 1º · B. 19)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Er zijn vijf Glazen Huizen, één per regio.",
     "As Casas de Vidro são ___ . (A. cinco · B. uma)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De Copinha telt 128 teams onder 20.",
     "A Copinha tem ___ times sub-20. (A. 128 · B. 32)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De finale van de Ligabeker is om 20.15 uur op zaterdag de 9e.",
     "A final da Taça é às ___ de sábado, 9. (A. 20h15 · B. 11h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Meerkeuze", "A", "BBB 27 gaat op maandag 11 januari in première.",
     "O BBB 27 estreia... A. na segunda, 11 · B. na sexta, 8 · C. no dia 18", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "B", "Wie de boon vindt, brengt volgend jaar de bolo-rei.",
     "Quem encontra a fava... A. ganha um prêmio · B. traz o bolo no ano seguinte · C. canta", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "B", "De uitverkoop heeft in Portugal geen officiële datum.",
     "Os saldos, em Portugal... A. começam no dia 4 · B. não têm data oficial · C. são proibidos", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "A", "FC Porto en Benfica spelen op dinsdag de 5e in Leiria.",
     "FC Porto × Benfica é... A. na terça, 5 · B. no sábado, 9 · C. na segunda, 4", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "A", "Famalicão schakelde Braga uit na strafschoppen.",
     "Quem eliminou o Braga nos penáltis? A. o Famalicão · B. o Sporting · C. o Benfica", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "Het nieuwe minimumloon is R$ 1.743.",
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=14.5, gap=0)
f.ex("B2", "Meerkeuze", "A", "51,79% van de geldige stemmen voor de herkozen president.",
     "O número 51,79%, na página 6, mede... A. os votos válidos · B. o salário · C. os saldos", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "C", "Dirk Stoop is de schilder van het Terreiro do Paço in 1662.",
     "Dirk Stoop, na imagem da página 1, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na segunda, 4, ela voltou ao trabalho depois das festas e viu a Copinha na televisão. Na terça, 5, ela acompanhou a posse do presidente de manhã e, à noite, o Porto × Benfica de Leiria. Na quarta, 6, ela desmontou a árvore de Natal e comeu bolo de reis com a família. Na sexta, 8, ela votou nas Casas de Vidro do BBB. No sábado, 9, ela vai ver a final da Taça da Liga.", 15.5, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "B", "Marina woont in Recife.",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "B", "Op dinsdag de 5e zag ze de beëdiging en de wedstrijd.",
     "Na terça, 5, Marina... A. viajou de avião · B. viu a posse e o jogo · C. foi à escola", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "Op woensdag de 6e haalde ze de kerstboom weg.",
     "Na quarta, 6, Marina... A. desmontou a árvore · B. foi ao cinema · C. correu uma maratona", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "Op vrijdag de 8e stemde ze mee in de Glazen Huizen van BBB.",
     "Na sexta, 8, Marina... A. votou nas Casas de Vidro · B. foi a Leiria · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Zinnen bouwen", "As aulas voltam na segunda.", "onderwerp + werkwoord + tijd",
     "as aulas / voltam / na segunda → ___", instr="Maak de zin", size=14.5, gap=0)
f.ex("B1", "Zinnen bouwen", "A posse é na terça, 5.", "onderwerp + werkwoord + tijd",
     "a posse / é / na terça, 5 → ___", instr="Maak de zin", size=14.5, gap=0)
f.ex("B1", "Zinnen bouwen", "O bolo-rei tem uma fava.", "onderwerp + werkwoord + voorwerp",
     "o bolo-rei / tem / uma fava → ___", instr="Maak de zin", size=14.5, gap=0)
f.ex("B1", "Zinnen bouwen", "O mercado abre na segunda.", "onderwerp + werkwoord + tijd",
     "o mercado / abre / na segunda → ___", instr="Maak de zin", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Zinnen omvormen", "As aulas voltaram na segunda.", "In het verleden wordt «voltam» «voltaram».",
     "As aulas voltam na segunda. → No passado: ___", instr="Herschrijf", size=14.5, gap=0)
f.ex("B1", "Zinnen omvormen", "«Jumanji» vai estrear na quinta.", "Gebruik voor de nabije toekomst «vai + infinitief».",
     "«Jumanji» estreia na quinta. → No futuro: ___", instr="Herschrijf", size=14.5, gap=0)
f.ex("B1", "Zinnen omvormen", "O Famalicão eliminou o Braga.", "In het verleden wordt «elimina» «eliminou».",
     "O Famalicão elimina o Braga. → No passado: ___", instr="Herschrijf", size=14.5, gap=0)
f.ex("B2", "Zinnen omvormen", "As aulas voltarão em fevereiro.", "In de toekomst wordt «voltam» «voltarão».",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="Herschrijf", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Woorden koppelen",
            ["o recomeço", "a posse", "a fava", "o rumor"],
            ["o início oficial de um cargo",
             "começar outra vez, depois da pausa",
             "a notícia ainda sem confirmação",
             "o feijão seco escondido no bolo-rei"],
            ["b", "a", "d", "c"],
            ["recomeço = opnieuw beginnen, na de pauze (b)", "posse = het officiële begin van een ambtstermijn (a)", "fava = de gedroogde boon verstopt in de bolo-rei (d)", "rumor = nieuws dat nog niet bevestigd is (c)"],
            instr="Koppel aan de definitie")
f.head("G　NO RECOMEÇO", 22, OLIVE, 5)
f.ex("B1", "Zinnen aanvullen", "A", "«Bom recomeço» is de groet van de week.",
     "— Bom ___! (A. recomeço · B. feriado)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De lessen hervatten op maandag de 4e.",
     "— As aulas voltam na ___? (A. segunda, 4 · B. sexta, 1º)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De beëdiging is op 5 januari.",
     "— A posse é no dia ___? (A. 5 de janeiro · B. 1º de janeiro)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Kaarten halve finales: 16–26 euro; finale vanaf 21 euro.",
     "— Os bilhetes das meias-finais custam de ___ euros? (A. 16 a 26 · B. 100 a 200)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "«Obrigado» = dank je.",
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
f.bridge(f"Open vraag (geen eenduidig antwoord); de modeltekst telt {NWORDS} woorden, zie hieronder.")
f.ex("B1", "Schrijven", "Modeltekst hierboven", f"Modeltekst hierboven ({NWORDS} woorden)",
     "«O meu recomeço de janeiro» ou «A minha volta às aulas». Escreva 80–100 palavras: um cartão para um amigo, contando a sua semana (a escola ou o trabalho, a festa, os planos).", instr="Schrijf", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "Copacabana in Rio, tussen 1927 en 1933: in januari verwelkomt het strand de zomervakantie van Brazilië.",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　Alle antwoorden, per pagina — zoek het vraagnummer", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Elke vraag heeft een korte uitleg. Het ✓ markeert de open vraag.", 19.5, "sans", False, GREY, anchor="end")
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
