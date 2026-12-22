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
f.ex("B1", "Satz vervollständigen", "A", "Der Réveillon ist am Donnerstag, 31. Dezember.",
     "O Réveillon é na quinta, ___ de dezembro. (A. 31 · B. 25)", size=14.5, gap=0)
f.ex("B1", "Satz vervollständigen", "A", "Der Feiertag fällt auf Freitag, 1. Januar.",
     "O feriado cai na sexta, ___ de janeiro. (A. 1º · B. 4)", size=14.5, gap=0)
f.ex("B1", "Satz vervollständigen", "A", "Die São Silvestre ist am Donnerstag, 31., morgens.",
     "A São Silvestre é na quinta, ___ . (A. 31 · B. 29)", size=14.5, gap=0)
f.ex("B1", "Satz vervollständigen", "A", "Verlängertes Wochenende: Freitag, Samstag, Sonntag.",
     "O feriado prolongado tem ___ dias. (A. três · B. sete)", size=14.5, gap=0)
f.ex("B1", "Satz vervollständigen", "A", "Mega-Gewinn: auf über R$ 1 Milliarde geschätzt.",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "Satz vervollständigen", "A", "Festival Virada Salvador: fünf Nächte.",
     "O Festival Virada Salvador dura ___ noites. (A. cinco · B. uma)", size=14.5, gap=0)
f.ex("B1", "Satz vervollständigen", "A", "Die São Silvestre hat 15 Kilometer.",
     "A Corrida de São Silvestre tem ___ quilômetros. (A. 15 · B. 42)", size=14.5, gap=0)
f.ex("B1", "Satz vervollständigen", "A", "Mega-Ziehung: Freitag, 1. Januar, 11 Uhr.",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Mehrfachauswahl", "A", "Die Copinha beginnt am Samstag, dem 2. Januar.",
     "A Copinha começa... A. no sábado, 2 · B. no dia 31 · C. no dia 11", size=14.5, gap=0)
f.ex("B1", "Mehrfachauswahl", "B", "In Portugal heißt das Fest passagem de ano.",
     "Em Portugal, a festa da meia-noite é a... A. virada · B. passagem de ano · C. ceia", size=14.5, gap=0)
f.ex("B1", "Mehrfachauswahl", "B", "Trifft niemand alle sechs, geht der Gewinn an die Quina.",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "Mehrfachauswahl", "A", "Derby Benfica × Sporting: Dienstag, 29. Dezember.",
     "O dérbi de Lisboa é... A. na terça, 29 · B. no dia 25 · C. na segunda, 21", size=14.5, gap=0)
f.ex("B1", "Mehrfachauswahl", "A", "Ivete Sangalo zählt in Salvador rückwärts.",
     "Quem faz a contagem regressiva em Salvador? A. Ivete Sangalo · B. Daniela Mercury · C. Ludmilla", size=14.5, gap=0)
f.ex("A2", "Mehrfachauswahl", "A", "Der neue Mindestlohn beträgt R$ 1.743.",
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=14.5, gap=0)
f.ex("B2", "Mehrfachauswahl", "A", "49 %: Wahrscheinlichkeit eines «starken» El Niño.",
     "O número 49%, na página 6, mede... A. a chance de El Niño «forte» · B. o salário novo · C. a chance da sena", size=14.5, gap=0)
f.ex("B1", "Mehrfachauswahl", "C", "Dirk Stoop malte den Terreiro do Paço 1662.",
     "Dirk Stoop, na imagem da página 3, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na terça, 29, ela viu o dérbi de Lisboa na televisão. Na quinta, 31, de manhã, ela correu 5 quilômetros no bairro — a São Silvestre era em São Paulo, longe demais. À noite, de branco, ela foi à praia com os amigos, pulou sete ondas e fez um desejo. Na sexta, 1º, ela descansou e viu o sorteio da Mega às 11h, com um bolão da família. Na segunda, 4, ela volta ao trabalho.", 15.5, lh=1.3, split=False)
f.ex("A2", "Mehrfachauswahl", "B", "Marina wohnt in Recife.",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "Mehrfachauswahl", "B", "Am Dienstag, 29., sah sie Lissabons Derby im Fernsehen.",
     "Na terça, 29, Marina... A. trabalhou · B. viu o dérbi na televisão · C. viajou de avião", size=14.5, gap=0)
f.ex("A2", "Mehrfachauswahl", "A", "Am Donnerstag, 31., ging sie abends in Weiß an den Strand.",
     "Na quinta, 31, à noite, Marina... A. foi à praia de branco · B. foi ao cinema · C. correu a São Silvestre", size=14.5, gap=0)
f.ex("A2", "Mehrfachauswahl", "A", "Am Freitag, 1., sah sie die Mega-Ziehung um 11 Uhr.",
     "Na sexta, 1º, Marina... A. viu o sorteio da Mega · B. foi a Copacabana · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Sätze bilden", "A Copinha começa no sábado.", "Subjekt + Verb + Zeit",
     "a copinha / começa / no sábado → ___", instr="Bilden", size=14.5, gap=0)
f.ex("B1", "Sätze bilden", "O feriado é na sexta, 1º.", "Subjekt + Verb + Zeit",
     "o feriado / é / na sexta, 1º → ___", instr="Bilden", size=14.5, gap=0)
f.ex("B1", "Sätze bilden", "A Mega tem mais de R$ 1 bilhão.", "Subjekt + Verb + Maßangabe",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="Bilden", size=14.5, gap=0)
f.ex("B1", "Sätze bilden", "Ivete faz a contagem regressiva.", "Subjekt + Verb + Objekt",
     "ivete / faz / a contagem regressiva → ___", instr="Bilden", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Umschreiben", "A Copinha começou no sábado.", "Vergangenheit: aus «começa» wird «começou».",
     "A Copinha começa no sábado. → No passado: ___", instr="Umschreiben", size=14.5, gap=0)
f.ex("B1", "Umschreiben", "«Jumanji» vai estrear na quinta.", "Nahe Zukunft: «vai + Infinitiv».",
     "«Jumanji» estreia na quinta. → No futuro: ___", instr="Umschreiben", size=14.5, gap=0)
f.ex("B1", "Umschreiben", "Ivete fez a contagem regressiva.", "Vergangenheit: aus «faz» wird «fez».",
     "Ivete faz a contagem regressiva. → No passado: ___", instr="Umschreiben", size=14.5, gap=0)
f.ex("B2", "Umschreiben", "As aulas voltarão em fevereiro.", "Zukunft: aus «voltam» wird «voltarão».",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="Umschreiben", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Wörter zuordnen",
            ["a virada", "o feriado", "o desejo", "o bolão"],
            ["o dia de folga por lei",
             "a passagem do ano, à meia-noite",
             "a aposta em grupo",
             "o que a gente pede para o ano novo"],
            ["b", "a", "d", "c"],
            ["virada = Jahreswechsel um Mitternacht (b)", "feriado = gesetzlicher Feiertag (a)", "desejo = Wunsch fürs neue Jahr (d)", "bolão = Gruppenwette (c)"],
            instr="Wörter zuordnen")
f.head("G　NA VIRADA", 22, OLIVE, 5)
f.ex("B1", "Satz vervollständigen", "A", "«Feliz Ano Novo»: Gruß zum Jahreswechsel.",
     "— Feliz ___ Novo! (A. Ano · B. Dia)", size=14.5, gap=0)
f.ex("B1", "Satz vervollständigen", "A", "Der Feiertag ist am Freitag, 1.",
     "— O feriado é na ___? (A. sexta, 1º · B. quinta, 31)", size=14.5, gap=0)
f.ex("B1", "Satz vervollständigen", "A", "Die Mega-Ziehung ist am 1. Januar.",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "Satz vervollständigen", "A", "Ein einfacher Tipp kostet R$ 6,00.",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "Satz vervollständigen", "A", "«Obrigado» = Danken.",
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
f.bridge(f"Offene Frage (ohne eine einzige Antwort); der Modelltext hat {NWORDS} Wörter, siehe unten.")
f.ex("B1", "Schreiben", "Texto modelo acima", f"Modelltext oben ({NWORDS} Wörter)",
     "«A minha virada de ano» ou «O meu Ano Novo em Lisboa». Escreva 80–100 palavras: um cartão de Ano Novo para um amigo, contando a sua semana (a praia ou o rio, a festa, os planos).", instr="Schreiben", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "Copacabana in Rio, 1927–1933: Am Donnerstag, 31., empfängt derselbe Strand den Réveillon.",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　Alle Antworten, nach Seiten — suche die Nummer der Frage", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Jede Frage hat eine kurze Anmerkung. Das ✓ kennzeichnet die offene Frage.", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Seite {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Schreiben":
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
