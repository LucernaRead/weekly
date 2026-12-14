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
f.ex("B1", "Sentence completion", "A", "Summer starts on Monday, 21 December.",
     "O verão começa na segunda, ___ de dezembro. (A. 21 · B. 25)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "Christmas falls on Friday, 25 December.",
     "O Natal cai na sexta, ___ de dezembro. (A. 25 · B. 24)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The ceia is on Christmas Eve, Thursday, 24.",
     "A ceia de Natal é na quinta, ___ . (A. 24 · B. 26)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The long holiday has three days: Friday, Saturday and Sunday.",
     "O feriado prolongado tem ___ dias. (A. três · B. sete)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The Mega da Virada prize is estimated at over R$ 1 billion.",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "Gramado's Natal Luz lasts 88 days.",
     "O Natal Luz de Gramado dura ___ dias. (A. 88 · B. 8)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The São Silvestre is 15 kilometres.",
     "A Corrida de São Silvestre tem ___ quilômetros. (A. 15 · B. 42)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The Mega draw is at 11h on Friday, 1 January.",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Multiple choice", "A", "The Encontro de Natal is on Saturday, 26, in Copacabana.",
     "O Encontro de Natal, em Copacabana, é... A. no sábado, 26 · B. no dia 31 · C. no dia 25", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "B", "In Portugal, Santa is Pai Natal.",
     "Em Portugal, o bom velhinho é o... A. Papai Noel · B. Pai Natal · C. Papai do Céu", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "B", "If nobody matches all six, the prize drops to the quina.",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "A", "The Benfica × Sporting derby is on Tuesday, 29 December.",
     "O dérbi de Lisboa é... A. na terça, 29 · B. no dia 25 · C. na segunda, 21", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "A", "Anitta won five trophies at the 2026 Multishow Awards.",
     "Anitta ganhou, no Multishow, ... A. cinco troféus · B. um troféu · C. dez troféus", size=14.5, gap=0)
f.ex("A2", "Multiple choice", "A", "The fruit panetone leads sales, with 44.6%.",
     "O panetone que mais vende é... A. o de frutas · B. o recheado · C. o de chocolate", size=14.5, gap=0)
f.ex("B2", "Multiple choice", "A", "79% is the probability of a «very strong» El Niño.",
     "O número 79%, na página 6, mede... A. a chance de El Niño «muito forte» · B. as vendas de Natal · C. a chance da sena", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "C", "Thomas Nast is the cartoonist of «Merry Old Santa Claus» (1881).",
     "Thomas Nast, no desenho da página 7, é... A. um jogador · B. um compositor · C. um desenhista", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na segunda, 21, ela foi à praia no primeiro dia de verão. Na quinta, 24, ela fez a ceia com a família: peru, farofa e panetone de frutas. Na sexta, 25, ela descansou em casa. No sábado, 26, ela viu o Encontro de Natal na televisão — o show era em Copacabana, no Rio. Na quinta, 31, ela vai apostar na Mega da Virada com os amigos, num bolão.", 15.5, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "B", "Marina lives in Recife.",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "Multiple choice", "B", "On Monday, 21, she went to the beach on the first day of summer.",
     "Na segunda, 21, Marina... A. trabalhou · B. foi à praia · C. viajou de avião", size=14.5, gap=0)
f.ex("A2", "Multiple choice", "A", "On Thursday, 24, she had the ceia with her family.",
     "Na quinta, 24, Marina... A. fez a ceia com a família · B. foi ao cinema · C. correu a São Silvestre", size=14.5, gap=0)
f.ex("A2", "Multiple choice", "A", "On Saturday, 26, she saw the Copacabana show on television.",
     "No sábado, 26, Marina... A. viu o show na televisão · B. foi a Copacabana · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Sentence building", "O verão começa na segunda.", "subject + verb + time",
     "o verão / começa / na segunda → ___", instr="Build the sentence", size=14.5, gap=0)
f.ex("B1", "Sentence building", "O Natal é na sexta, 25.", "subject + verb + time",
     "o natal / é / na sexta, 25 → ___", instr="Build the sentence", size=14.5, gap=0)
f.ex("B1", "Sentence building", "A Mega tem mais de R$ 1 bilhão.", "subject + verb + measure",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="Build the sentence", size=14.5, gap=0)
f.ex("B1", "Sentence building", "Anitta ganhou cinco troféus.", "subject + verb + object",
     "anitta / ganhou / cinco troféus → ___", instr="Build the sentence", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Sentence transformation", "O verão começou na segunda.", "In the past, «começa» becomes «começou».",
     "O verão começa na segunda. → No passado: ___", instr="Rewrite", size=14.5, gap=0)
f.ex("B1", "Sentence transformation", "«Duna» vai estrear na quinta.", "In the near future, use «vai + infinitive».",
     "«Duna» estreia na quinta. → No futuro: ___", instr="Rewrite", size=14.5, gap=0)
f.ex("B1", "Sentence transformation", "Anitta ganhou cinco troféus.", "In the past, «ganha» becomes «ganhou».",
     "Anitta ganha cinco troféus. → No passado: ___", instr="Rewrite", size=14.5, gap=0)
f.ex("B2", "Sentence transformation", "As aulas voltarão em fevereiro.", "In the future, «voltam» becomes «voltarão».",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="Rewrite", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Vocabulary matching",
            ["o chinelo", "a ceia", "a véspera", "o bolão"],
            ["a refeição da véspera de Natal",
             "o calçado leve da praia",
             "a aposta em grupo",
             "o dia antes da festa"],
            ["b", "a", "d", "c"],
            ["chinelo = light beach footwear (b)", "ceia = the Christmas Eve meal (a)", "véspera = the day before the party (d)", "bolão = a group bet (c)"],
            instr="Match word to definition")
f.head("G　NO FERIADO", 22, OLIVE, 5)
f.ex("B1", "Sentence completion", "A", "«Feliz Natal» is the greeting in Brazil.",
     "— ___ Natal! (A. Feliz · B. Bom dia)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "Christmas is on Friday, 25.",
     "— O Natal é na ___? (A. sexta, 25 · B. quinta, 24)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The Mega draw is on 1 January.",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "A single bet costs R$ 6.00.",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "«Obrigado» = thanks.",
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
f.bridge(f"Open question (no single answer); the model text has {NWORDS} words, see below.")
f.ex("B1", "Writing", "Texto modelo abaixo", f"Model text below ({NWORDS} words)",
     "«O meu Natal de verão» ou «O meu Natal de inverno». Escreva 80–100 palavras: um cartão de Natal para um amigo, contando a sua semana (o verão ou o inverno, a ceia, os planos).", instr="Write", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "Copacabana, in Rio, between 1927 and 1933: on Thursday, 31, the same beach hosts the Réveillon.",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　All the answers, by page — find the question number", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Each question has a short note. The ✓ marks the open question.", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Page {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Writing":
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
