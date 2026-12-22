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
f.ex("B1", "Completare frasi", "A", "Il Réveillon è giovedì 31 dicembre.",
     "O Réveillon é na quinta, ___ de dezembro. (A. 31 · B. 25)", size=14.5, gap=0)
f.ex("B1", "Completare frasi", "A", "La festa cade venerdì 1º gennaio.",
     "O feriado cai na sexta, ___ de janeiro. (A. 1º · B. 4)", size=14.5, gap=0)
f.ex("B1", "Completare frasi", "A", "La São Silvestre è giovedì 31, la mattina.",
     "A São Silvestre é na quinta, ___ . (A. 31 · B. 29)", size=14.5, gap=0)
f.ex("B1", "Completare frasi", "A", "Il ponte ha tre giorni: venerdì, sabato e domenica.",
     "O feriado prolongado tem ___ dias. (A. três · B. sete)", size=14.5, gap=0)
f.ex("B1", "Completare frasi", "A", "Il premio stimato della Mega da Virada supera R$ 1 miliardo.",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "Completare frasi", "A", "Il Festival Virada Salvador dura cinque notti.",
     "O Festival Virada Salvador dura ___ noites. (A. cinco · B. uma)", size=14.5, gap=0)
f.ex("B1", "Completare frasi", "A", "La São Silvestre ha 15 chilometri.",
     "A Corrida de São Silvestre tem ___ quilômetros. (A. 15 · B. 42)", size=14.5, gap=0)
f.ex("B1", "Completare frasi", "A", "L'estrazione della Mega è alle 11 di venerdì 1º gennaio.",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Scelta multipla", "A", "La Copinha comincia sabato 2 gennaio.",
     "A Copinha começa... A. no sábado, 2 · B. no dia 31 · C. no dia 11", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "B", "In Portogallo la festa è la passagem de ano.",
     "Em Portugal, a festa da meia-noite é a... A. virada · B. passagem de ano · C. ceia", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "B", "Se nessuno indovina tutti e sei i numeri, il premio scende alla quina.",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "A", "Il derby Benfica × Sporting è martedì 29 dicembre.",
     "O dérbi de Lisboa é... A. na terça, 29 · B. no dia 25 · C. na segunda, 21", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "A", "Ivete Sangalo fa il conto alla rovescia a Salvador.",
     "Quem faz a contagem regressiva em Salvador? A. Ivete Sangalo · B. Daniela Mercury · C. Ludmilla", size=14.5, gap=0)
f.ex("A2", "Scelta multipla", "A", "Il nuovo salario minimo è R$ 1.743.",
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=14.5, gap=0)
f.ex("B2", "Scelta multipla", "A", "49% è la probabilità di un El Niño «forte».",
     "O número 49%, na página 6, mede... A. a chance de El Niño «forte» · B. o salário novo · C. a chance da sena", size=14.5, gap=0)
f.ex("B1", "Scelta multipla", "C", "Dirk Stoop è il pittore del Terreiro do Paço nel 1662.",
     "Dirk Stoop, na imagem da página 3, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na terça, 29, ela viu o dérbi de Lisboa na televisão. Na quinta, 31, de manhã, ela correu 5 quilômetros no bairro — a São Silvestre era em São Paulo, longe demais. À noite, de branco, ela foi à praia com os amigos, pulou sete ondas e fez um desejo. Na sexta, 1º, ela descansou e viu o sorteio da Mega às 11h, com um bolão da família. Na segunda, 4, ela volta ao trabalho.", 15.5, lh=1.3, split=False)
f.ex("A2", "Scelta multipla", "B", "Marina vive a Recife.",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "Scelta multipla", "B", "Martedì 29 ha guardato il derby di Lisbona in televisione.",
     "Na terça, 29, Marina... A. trabalhou · B. viu o dérbi na televisão · C. viajou de avião", size=14.5, gap=0)
f.ex("A2", "Scelta multipla", "A", "Giovedì 31, la sera, è andata in spiaggia vestita di bianco.",
     "Na quinta, 31, à noite, Marina... A. foi à praia de branco · B. foi ao cinema · C. correu a São Silvestre", size=14.5, gap=0)
f.ex("A2", "Scelta multipla", "A", "Venerdì 1º ha guardato l'estrazione della Mega alle 11.",
     "Na sexta, 1º, Marina... A. viu o sorteio da Mega · B. foi a Copacabana · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Formare frasi", "A Copinha começa no sábado.", "soggetto + verbo + tempo",
     "a copinha / começa / no sábado → ___", instr="Forma la frase", size=14.5, gap=0)
f.ex("B1", "Formare frasi", "O feriado é na sexta, 1º.", "soggetto + verbo + tempo",
     "o feriado / é / na sexta, 1º → ___", instr="Forma la frase", size=14.5, gap=0)
f.ex("B1", "Formare frasi", "A Mega tem mais de R$ 1 bilhão.", "soggetto + verbo + misura",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="Forma la frase", size=14.5, gap=0)
f.ex("B1", "Formare frasi", "Ivete faz a contagem regressiva.", "soggetto + verbo + oggetto",
     "ivete / faz / a contagem regressiva → ___", instr="Forma la frase", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Trasformare frasi", "A Copinha começou no sábado.", "Al passato, «começa» diventa «começou».",
     "A Copinha começa no sábado. → No passado: ___", instr="Riscrivi", size=14.5, gap=0)
f.ex("B1", "Trasformare frasi", "«Jumanji» vai estrear na quinta.", "Nel futuro prossimo usa «vai + infinitivo».",
     "«Jumanji» estreia na quinta. → No futuro: ___", instr="Riscrivi", size=14.5, gap=0)
f.ex("B1", "Trasformare frasi", "Ivete fez a contagem regressiva.", "Al passato, «faz» diventa «fez».",
     "Ivete faz a contagem regressiva. → No passado: ___", instr="Riscrivi", size=14.5, gap=0)
f.ex("B2", "Trasformare frasi", "As aulas voltarão em fevereiro.", "Al futuro, «voltam» diventa «voltarão».",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="Riscrivi", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Abbinare parole",
            ["a virada", "o feriado", "o desejo", "o bolão"],
            ["o dia de folga por lei",
             "a passagem do ano, à meia-noite",
             "a aposta em grupo",
             "o que a gente pede para o ano novo"],
            ["b", "a", "d", "c"],
            ["virada = il passaggio dell'anno, a mezzanotte (b)", "feriado = il giorno di riposo per legge (a)", "desejo = ciò che si chiede per l'anno nuovo (d)", "bolão = la giocata di gruppo (c)"],
            instr="Abbina alla definizione")
f.head("G　NA VIRADA", 22, OLIVE, 5)
f.ex("B1", "Completare frasi", "A", "«Feliz Ano Novo» è l'augurio del passaggio dell'anno.",
     "— Feliz ___ Novo! (A. Ano · B. Dia)", size=14.5, gap=0)
f.ex("B1", "Completare frasi", "A", "La festa è venerdì 1º.",
     "— O feriado é na ___? (A. sexta, 1º · B. quinta, 31)", size=14.5, gap=0)
f.ex("B1", "Completare frasi", "A", "L'estrazione della Mega è il 1º gennaio.",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "Completare frasi", "A", "La giocata semplice costa R$ 6,00.",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "Completare frasi", "A", "«Obrigado» = il ringraziamento.",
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
f.bridge(f"Domanda aperta (senza un'unica risposta); il testo modello ha {NWORDS} parole, vedi sotto.")
f.ex("B1", "Scrivi", "Texto modelo acima", f"Testo modello qui sopra ({NWORDS} parole)",
     "«A minha virada de ano» ou «O meu Ano Novo em Lisboa». Escreva 80–100 palavras: um cartão de Ano Novo para um amigo, contando a sua semana (a praia ou o rio, a festa, os planos).", instr="Scrivi", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "Copacabana, a Rio, tra il 1927 e il 1933: giovedì 31 la stessa spiaggia accoglie il Réveillon.",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　Tutte le risposte, pagina per pagina: cerca il numero della domanda", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Ogni domanda ha una breve nota. Il ✓ segna la domanda aperta.", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Scrivi":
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
