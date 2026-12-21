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
f.ex("B1", "Sentence completion", "A", "The Réveillon is on Thursday, 31 December.",
     "O Réveillon é na quinta, ___ de dezembro. (A. 31 · B. 25)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The holiday falls on Friday, 1 January.",
     "O feriado cai na sexta, ___ de janeiro. (A. 1º · B. 4)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The São Silvestre is on Thursday, 31, in the morning.",
     "A São Silvestre é na quinta, ___ . (A. 31 · B. 29)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The long holiday has three days: Friday, Saturday and Sunday.",
     "O feriado prolongado tem ___ dias. (A. três · B. sete)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The Mega da Virada prize is estimated at over R$ 1 billion.",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The Festival Virada Salvador lasts five nights.",
     "O Festival Virada Salvador dura ___ noites. (A. cinco · B. uma)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The São Silvestre has 15 kilometres.",
     "A Corrida de São Silvestre tem ___ quilômetros. (A. 15 · B. 42)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The Mega draw is at 11h on Friday, 1 January.",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Multiple choice", "A", "The Copinha starts on Saturday, 2 January.",
     "A Copinha começa... A. no sábado, 2 · B. no dia 31 · C. no dia 11", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "B", "In Portugal, the party is the passagem de ano.",
     "Em Portugal, a festa da meia-noite é a... A. virada · B. passagem de ano · C. ceia", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "B", "If nobody gets all six, the prize goes down to the quina.",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "A", "The Benfica × Sporting derby is on Tuesday, 29 December.",
     "O dérbi de Lisboa é... A. na terça, 29 · B. no dia 25 · C. na segunda, 21", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "A", "Ivete Sangalo does the countdown in Salvador.",
     "Quem faz a contagem regressiva em Salvador? A. Ivete Sangalo · B. Daniela Mercury · C. Ludmilla", size=14.5, gap=0)
f.ex("A2", "Multiple choice", "A", "The new minimum wage is R$ 1,743.",
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=14.5, gap=0)
f.ex("B2", "Multiple choice", "A", "49% is the probability of a «strong» El Niño.",
     "O número 49%, na página 6, mede... A. a chance de El Niño «forte» · B. o salário novo · C. a chance da sena", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "C", "Dirk Stoop is the painter of the Terreiro do Paço in 1662.",
     "Dirk Stoop, na imagem da página 3, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na terça, 29, ela viu o dérbi de Lisboa na televisão. Na quinta, 31, de manhã, ela correu 5 quilômetros no bairro — a São Silvestre era em São Paulo, longe demais. À noite, de branco, ela foi à praia com os amigos, pulou sete ondas e fez um desejo. Na sexta, 1º, ela descansou e viu o sorteio da Mega às 11h, com um bolão da família. Na segunda, 4, ela volta ao trabalho.", 15.5, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "B", "Marina lives in Recife.",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "Multiple choice", "B", "On Tuesday, 29, she watched the Lisbon derby on television.",
     "Na terça, 29, Marina... A. trabalhou · B. viu o dérbi na televisão · C. viajou de avião", size=14.5, gap=0)
f.ex("A2", "Multiple choice", "A", "On Thursday, 31, at night, she went to the beach in white.",
     "Na quinta, 31, à noite, Marina... A. foi à praia de branco · B. foi ao cinema · C. correu a São Silvestre", size=14.5, gap=0)
f.ex("A2", "Multiple choice", "A", "On Friday, 1st, she watched the Mega draw at 11h.",
     "Na sexta, 1º, Marina... A. viu o sorteio da Mega · B. foi a Copacabana · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Sentence building", "A Copinha começa no sábado.", "subject + verb + time",
     "a copinha / começa / no sábado → ___", instr="Build the sentence", size=14.5, gap=0)
f.ex("B1", "Sentence building", "O feriado é na sexta, 1º.", "subject + verb + time",
     "o feriado / é / na sexta, 1º → ___", instr="Build the sentence", size=14.5, gap=0)
f.ex("B1", "Sentence building", "A Mega tem mais de R$ 1 bilhão.", "subject + verb + measure",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="Build the sentence", size=14.5, gap=0)
f.ex("B1", "Sentence building", "Ivete faz a contagem regressiva.", "subject + verb + object",
     "ivete / faz / a contagem regressiva → ___", instr="Build the sentence", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Sentence transformation", "A Copinha começou no sábado.", "In the past, «começa» becomes «começou».",
     "A Copinha começa no sábado. → No passado: ___", instr="Rewrite", size=14.5, gap=0)
f.ex("B1", "Sentence transformation", "«Jumanji» vai estrear na quinta.", "In the near future, use «vai + infinitivo».",
     "«Jumanji» estreia na quinta. → No futuro: ___", instr="Rewrite", size=14.5, gap=0)
f.ex("B1", "Sentence transformation", "Ivete fez a contagem regressiva.", "In the past, «faz» becomes «fez».",
     "Ivete faz a contagem regressiva. → No passado: ___", instr="Rewrite", size=14.5, gap=0)
f.ex("B2", "Sentence transformation", "As aulas voltarão em fevereiro.", "In the future, «voltam» becomes «voltarão».",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="Rewrite", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Vocabulary matching",
            ["a virada", "o feriado", "o desejo", "o bolão"],
            ["o dia de folga por lei",
             "a passagem do ano, à meia-noite",
             "a aposta em grupo",
             "o que a gente pede para o ano novo"],
            ["b", "a", "d", "c"],
            ["virada = the turn of the year, at midnight (b)", "feriado = a day off by law (a)", "desejo = what we wish for the new year (d)", "bolão = a group bet (c)"],
            instr="Match word to definition")
f.head("G　NA VIRADA", 22, OLIVE, 5)
f.ex("B1", "Sentence completion", "A", "«Feliz Ano Novo» is the greeting of the turn of the year.",
     "— Feliz ___ Novo! (A. Ano · B. Dia)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The holiday is on Friday, 1st.",
     "— O feriado é na ___? (A. sexta, 1º · B. quinta, 31)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The Mega draw is on 1 January.",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "A single bet costs R$ 6.00.",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "«Obrigado» = thanking.",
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
f.bridge(f"Open question (no single answer); the model text has {NWORDS} words, see below.")
f.ex("B1", "Writing", "Texto modelo acima", f"Model text above ({NWORDS} words)",
     "«A minha virada de ano» ou «O meu Ano Novo em Lisboa». Escreva 80–100 palavras: um cartão de Ano Novo para um amigo, contando a sua semana (a praia ou o rio, a festa, os planos).", instr="Write", size=14.5, gap=0)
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
