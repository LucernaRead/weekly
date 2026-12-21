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
f.ex("B1", "Zinnen aanvullen", "A", "De Réveillon is op donderdag 31 december.",
     "O Réveillon é na quinta, ___ de dezembro. (A. 31 · B. 25)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De feestdag valt op vrijdag 1 januari.",
     "O feriado cai na sexta, ___ de janeiro. (A. 1º · B. 4)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De São Silvestre is op donderdagochtend de 31e.",
     "A São Silvestre é na quinta, ___ . (A. 31 · B. 29)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Drie dagen: vrijdag, zaterdag en zondag.",
     "O feriado prolongado tem ___ dias. (A. três · B. sete)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De Mega-prijs: geschat meer dan R$ 1 miljard.",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Het Festival Virada Salvador duurt vijf nachten.",
     "O Festival Virada Salvador dura ___ noites. (A. cinco · B. uma)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De São Silvestre is 15 kilometer lang.",
     "A Corrida de São Silvestre tem ___ quilômetros. (A. 15 · B. 42)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De Mega-trekking is op vrijdag 1 januari om 11.00 uur.",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Meerkeuze", "A", "De Copinha begint op zaterdag 2 januari.",
     "A Copinha começa... A. no sábado, 2 · B. no dia 31 · C. no dia 11", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "B", "In Portugal is het feest de passagem de ano.",
     "Em Portugal, a festa da meia-noite é a... A. virada · B. passagem de ano · C. ceia", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "B", "Zonder zes goed gaat de prijs naar de quina.",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "A", "De derby Benfica × Sporting is op dinsdag 29 december.",
     "O dérbi de Lisboa é... A. na terça, 29 · B. no dia 25 · C. na segunda, 21", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "A", "Ivete Sangalo doet het aftellen in Salvador.",
     "Quem faz a contagem regressiva em Salvador? A. Ivete Sangalo · B. Daniela Mercury · C. Ludmilla", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "Het nieuwe minimumloon is R$ 1.743.",
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=14.5, gap=0)
f.ex("B2", "Meerkeuze", "A", "49% is de kans op een «sterke» El Niño.",
     "O número 49%, na página 6, mede... A. a chance de El Niño «forte» · B. o salário novo · C. a chance da sena", size=14.5, gap=0)
f.ex("B1", "Meerkeuze", "C", "Dirk Stoop is de schilder van het Terreiro do Paço in 1662.",
     "Dirk Stoop, na imagem da página 3, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na terça, 29, ela viu o dérbi de Lisboa na televisão. Na quinta, 31, de manhã, ela correu 5 quilômetros no bairro — a São Silvestre era em São Paulo, longe demais. À noite, de branco, ela foi à praia com os amigos, pulou sete ondas e fez um desejo. Na sexta, 1º, ela descansou e viu o sorteio da Mega às 11h, com um bolão da família. Na segunda, 4, ela volta ao trabalho.", 15.5, lh=1.3, split=False)
f.ex("A2", "Meerkeuze", "B", "Marina woont in Recife.",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "B", "Dinsdag de 29e: de derby van Lissabon op televisie.",
     "Na terça, 29, Marina... A. trabalhou · B. viu o dérbi na televisão · C. viajou de avião", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "Donderdagavond de 31e: in het wit naar het strand.",
     "Na quinta, 31, à noite, Marina... A. foi à praia de branco · B. foi ao cinema · C. correu a São Silvestre", size=14.5, gap=0)
f.ex("A2", "Meerkeuze", "A", "Vrijdag de 1e, 11.00 uur: de Mega-trekking.",
     "Na sexta, 1º, Marina... A. viu o sorteio da Mega · B. foi a Copacabana · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Zinnen bouwen", "A Copinha começa no sábado.", "onderwerp + werkwoord + tijd",
     "a copinha / começa / no sábado → ___", instr="Maak de zin", size=14.5, gap=0)
f.ex("B1", "Zinnen bouwen", "O feriado é na sexta, 1º.", "onderwerp + werkwoord + tijd",
     "o feriado / é / na sexta, 1º → ___", instr="Maak de zin", size=14.5, gap=0)
f.ex("B1", "Zinnen bouwen", "A Mega tem mais de R$ 1 bilhão.", "onderwerp + werkwoord + maat",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="Maak de zin", size=14.5, gap=0)
f.ex("B1", "Zinnen bouwen", "Ivete faz a contagem regressiva.", "onderwerp + werkwoord + lijdend voorwerp",
     "ivete / faz / a contagem regressiva → ___", instr="Maak de zin", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Zinnen omvormen", "A Copinha começou no sábado.", "In de verleden tijd wordt «começa» «começou».",
     "A Copinha começa no sábado. → No passado: ___", instr="Herschrijf", size=14.5, gap=0)
f.ex("B1", "Zinnen omvormen", "«Jumanji» vai estrear na quinta.", "In de nabije toekomst gebruik je «vai + infinitivo».",
     "«Jumanji» estreia na quinta. → No futuro: ___", instr="Herschrijf", size=14.5, gap=0)
f.ex("B1", "Zinnen omvormen", "Ivete fez a contagem regressiva.", "In de verleden tijd wordt «faz» «fez».",
     "Ivete faz a contagem regressiva. → No passado: ___", instr="Herschrijf", size=14.5, gap=0)
f.ex("B2", "Zinnen omvormen", "As aulas voltarão em fevereiro.", "In de toekomst wordt «voltam» «voltarão».",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="Herschrijf", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Woorden koppelen",
            ["a virada", "o feriado", "o desejo", "o bolão"],
            ["o dia de folga por lei",
             "a passagem do ano, à meia-noite",
             "a aposta em grupo",
             "o que a gente pede para o ano novo"],
            ["b", "a", "d", "c"],
            ["virada = de jaarwisseling, om middernacht (b)", "feriado = vrij bij wet (a)", "desejo = wat we voor het nieuwe jaar wensen (d)", "bolão = een groepsinzet (c)"],
            instr="Koppel aan de definitie")
f.head("G　NA VIRADA", 22, OLIVE, 5)
f.ex("B1", "Zinnen aanvullen", "A", "«Feliz Ano Novo» is de wens bij de jaarwisseling.",
     "— Feliz ___ Novo! (A. Ano · B. Dia)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De feestdag is op vrijdag de 1e.",
     "— O feriado é na ___? (A. sexta, 1º · B. quinta, 31)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "De trekking van de Mega is op 1 januari.",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "Een enkele inzet kost R$ 6,00.",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "Zinnen aanvullen", "A", "«Obrigado» = bedanken.",
     "— Feliz Ano Novo! — Muito ___! (A. obrigado · B. tarde)", size=14.5, gap=0)
f.head("H　ESCREVA VOCÊ", 22, OLIVE, 5)
MODELO = ("Querida amiga, a minha virada é na praia. "
          "Na quinta, 31, de manhã, vi a São Silvestre na televisão e corri no meu bairro. "
          "À noite, de branco, fui à praia com os amigos e pulei sete ondas. "
          "Fiz um desejo para 2027 e vi os fogos silenciosos no céu. "
          "Na sexta, 1º, descansei em casa e vi o sorteio da Mega com a família. "
          "No sábado, a Copinha começa e eu vou torcer pelos jovens. "
          "Te desejo um Feliz Ano Novo, com saúde, música e boas notícias. "
          "Até breve!")
NWORDS = len([w for w in MODELO.split() if w != "—"])
f.bridge(f"Open vraag (geen eenduidig antwoord); modeltekst: {NWORDS} woorden.")
f.ex("B1", "Schrijven", "Texto modelo acima", f"Modeltekst hierboven ({NWORDS} woorden)",
     "«A minha virada de ano» ou «O meu Ano Novo em Lisboa». Escreva 80–100 palavras: um cartão de Ano Novo para um amigo, contando a sua semana (a praia ou o rio, a festa, os planos).", instr="Schrijf", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "Copacabana in Rio, tussen 1927 en 1933: op donderdag de 31e ontvangt hetzelfde strand de Réveillon.",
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
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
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
