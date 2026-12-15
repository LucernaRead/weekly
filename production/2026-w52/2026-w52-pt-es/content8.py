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
f.ex("B1", "Completar la frase", "A", "El verano empieza el lunes 21 de diciembre.",
     "O verão começa na segunda, ___ de dezembro. (A. 21 · B. 25)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "La Navidad cae el viernes 25 de diciembre.",
     "O Natal cai na sexta, ___ de dezembro. (A. 25 · B. 24)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "La ceia es en la víspera, el jueves 24.",
     "A ceia de Natal é na quinta, ___ . (A. 24 · B. 26)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "El feriado prolongado: viernes, sábado y domingo.",
     "O feriado prolongado tem ___ dias. (A. três · B. sete)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "Mega da Virada: premio de más de R$ 1.000 millones.",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "El Natal Luz de Gramado dura 88 días.",
     "O Natal Luz de Gramado dura ___ dias. (A. 88 · B. 8)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "La São Silvestre tiene 15 kilómetros.",
     "A Corrida de São Silvestre tem ___ quilômetros. (A. 15 · B. 42)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "Sorteo de la Mega: viernes 1 de enero, a las 11 h.",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Opción múltiple", "A", "El Encontro de Natal es el sábado 26, en Copacabana.",
     "O Encontro de Natal, em Copacabana, é... A. no sábado, 26 · B. no dia 31 · C. no dia 25", size=14.5, gap=0)
f.ex("B1", "Opción múltiple", "B", "En Portugal, Papá Noel es Pai Natal.",
     "Em Portugal, o bom velhinho é o... A. Papai Noel · B. Pai Natal · C. Papai do Céu", size=14.5, gap=0)
f.ex("B1", "Opción múltiple", "B", "Si nadie acierta los seis, el premio baja a la quina.",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "Opción múltiple", "A", "El dérbi Benfica × Sporting es el martes 29 de diciembre.",
     "O dérbi de Lisboa é... A. na terça, 29 · B. no dia 25 · C. na segunda, 21", size=14.5, gap=0)
f.ex("B1", "Opción múltiple", "A", "Anitta ganó cinco trofeos en el Prêmio Multishow 2026.",
     "Anitta ganhou, no Multishow, ... A. cinco troféus · B. um troféu · C. dez troféus", size=14.5, gap=0)
f.ex("A2", "Opción múltiple", "A", "El panetone de frutas lidera las ventas, con el 44,6 %.",
     "O panetone que mais vende é... A. o de frutas · B. o recheado · C. o de chocolate", size=14.5, gap=0)
f.ex("B2", "Opción múltiple", "A", "El 79 % es la probabilidad de un El Niño «muito forte».",
     "O número 79%, na página 6, mede... A. a chance de El Niño «muito forte» · B. as vendas de Natal · C. a chance da sena", size=14.5, gap=0)
f.ex("B1", "Opción múltiple", "C", "Thomas Nast, dibujante de «Merry Old Santa Claus» (1881).",
     "Thomas Nast, no desenho da página 7, é... A. um jogador · B. um compositor · C. um desenhista", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na segunda, 21, ela foi à praia no primeiro dia de verão. Na quinta, 24, ela fez a ceia com a família: peru, farofa e panetone de frutas. Na sexta, 25, ela descansou em casa. No sábado, 26, ela viu o Encontro de Natal na televisão — o show era em Copacabana, no Rio. Na quinta, 31, ela vai apostar na Mega da Virada com os amigos, num bolão.", 15.5, lh=1.3, split=False)
f.ex("A2", "Opción múltiple", "B", "Marina vive en Recife.",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "Opción múltiple", "B", "El lunes 21, fue a la playa el primer día de verano.",
     "Na segunda, 21, Marina... A. trabalhou · B. foi à praia · C. viajou de avião", size=14.5, gap=0)
f.ex("A2", "Opción múltiple", "A", "El jueves 24, hizo la ceia con la familia.",
     "Na quinta, 24, Marina... A. fez a ceia com a família · B. foi ao cinema · C. correu a São Silvestre", size=14.5, gap=0)
f.ex("A2", "Opción múltiple", "A", "El sábado 26 vio el concierto de Copacabana en TV.",
     "No sábado, 26, Marina... A. viu o show na televisão · B. foi a Copacabana · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Construir la frase", "O verão começa na segunda.", "sujeto + verbo + tiempo",
     "o verão / começa / na segunda → ___", instr="Construye", size=14.5, gap=0)
f.ex("B1", "Construir la frase", "O Natal é na sexta, 25.", "sujeto + verbo + tiempo",
     "o natal / é / na sexta, 25 → ___", instr="Construye", size=14.5, gap=0)
f.ex("B1", "Construir la frase", "A Mega tem mais de R$ 1 bilhão.", "sujeto + verbo + medida",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="Construye", size=14.5, gap=0)
f.ex("B1", "Construir la frase", "Anitta ganhou cinco troféus.", "sujeto + verbo + objeto",
     "anitta / ganhou / cinco troféus → ___", instr="Construye", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Reescribe", "O verão começou na segunda.", "En pasado: «começa» → «começou».",
     "O verão começa na segunda. → No passado: ___", instr="Reescribe", size=14.5, gap=0)
f.ex("B1", "Reescribe", "«Duna» vai estrear na quinta.", "Futuro próximo: «vai + infinitivo».",
     "«Duna» estreia na quinta. → No futuro: ___", instr="Reescribe", size=14.5, gap=0)
f.ex("B1", "Reescribe", "Anitta ganhou cinco troféus.", "En pasado: «ganha» → «ganhou».",
     "Anitta ganha cinco troféus. → No passado: ___", instr="Reescribe", size=14.5, gap=0)
f.ex("B2", "Reescribe", "As aulas voltarão em fevereiro.", "En futuro: «voltam» → «voltarão».",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="Reescribe", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Relacionar las palabras",
            ["o chinelo", "a ceia", "a véspera", "o bolão"],
            ["a refeição da véspera de Natal",
             "o calçado leve da praia",
             "a aposta em grupo",
             "o dia antes da festa"],
            ["b", "a", "d", "c"],
            ["chinelo = el calzado ligero de la playa (b)", "ceia = la cena de Nochebuena (a)", "véspera = el día anterior a la fiesta (d)", "bolão = la apuesta en grupo (c)"],
            instr="Relaciona cada palabra")
f.head("G　NO FERIADO", 22, OLIVE, 5)
f.ex("B1", "Completar la frase", "A", "«Feliz Natal» es el saludo en Brasil.",
     "— ___ Natal! (A. Feliz · B. Bom dia)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "La Navidad es el viernes 25.",
     "— O Natal é na ___? (A. sexta, 25 · B. quinta, 24)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "El sorteo de la Mega es el día 1 de enero.",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "La apuesta simple cuesta R$ 6,00.",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "Completar la frase", "A", "«Obrigado» = gracias.",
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
f.bridge(f"Pregunta abierta (sin respuesta única); el texto modelo tiene {NWORDS} palabras, véase abajo.")
f.ex("B1", "Redacción", "Texto modelo abaixo", f"Texto modelo abajo ({NWORDS} palabras)",
     "«O meu Natal de verão» ou «O meu Natal de inverno». Escreva 80–100 palavras: um cartão de Natal para um amigo, contando a sua semana (o verão ou o inverno, a ceia, os planos).", instr="Escribe", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "Copacabana, en Río, entre 1927 y 1933: el jueves 31, la misma playa recibe el Réveillon.",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　Todas las respuestas, por página — busca el número de la pregunta", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Cada pregunta trae una nota breve. El ✓ marca la pregunta abierta.", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Página {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Redacción":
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
