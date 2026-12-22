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
f.ex("B1", "Complétez la phrase", "A", "Le réveillon a lieu le jeudi 31 décembre.",
     "O Réveillon é na quinta, ___ de dezembro. (A. 31 · B. 25)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "Le jour férié tombe le vendredi 1er janvier.",
     "O feriado cai na sexta, ___ de janeiro. (A. 1º · B. 4)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "La São Silvestre a lieu le jeudi 31 au matin.",
     "A São Silvestre é na quinta, ___ . (A. 31 · B. 29)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "Trois jours : vendredi, samedi et dimanche.",
     "O feriado prolongado tem ___ dias. (A. três · B. sete)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "Prix de la Mega estimé à plus d'un milliard de reais.",
     "A Mega da Virada tem prêmio estimado de mais de R$ ___ . (A. 1 bilhão · B. 1 milhão)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "Le Festival Virada Salvador dure cinq nuits.",
     "O Festival Virada Salvador dura ___ noites. (A. cinco · B. uma)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "La São Silvestre fait 15 kilomètres.",
     "A Corrida de São Silvestre tem ___ quilômetros. (A. 15 · B. 42)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "Le tirage de la Mega a lieu à 11 h le vendredi 1er janvier.",
     "O sorteio da Mega da Virada é às ___ da sexta, 1º de janeiro. (A. 11h · B. 22h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Choix multiple", "A", "La Copinha commence le samedi 2 janvier.",
     "A Copinha começa... A. no sábado, 2 · B. no dia 31 · C. no dia 11", size=14.5, gap=0)
f.ex("B1", "Choix multiple", "B", "Au Portugal, la fête s'appelle passagem de ano.",
     "Em Portugal, a festa da meia-noite é a... A. virada · B. passagem de ano · C. ceia", size=14.5, gap=0)
f.ex("B1", "Choix multiple", "B", "Sans les six numéros, le prix descend à la quina.",
     "Se ninguém acertar os seis números, o prêmio vai para... A. a quadra · B. a quina · C. ninguém", size=14.5, gap=0)
f.ex("B1", "Choix multiple", "A", "Le derby Benfica × Sporting a lieu le mardi 29 décembre.",
     "O dérbi de Lisboa é... A. na terça, 29 · B. no dia 25 · C. na segunda, 21", size=14.5, gap=0)
f.ex("B1", "Choix multiple", "A", "Ivete Sangalo fait le compte à rebours à Salvador.",
     "Quem faz a contagem regressiva em Salvador? A. Ivete Sangalo · B. Daniela Mercury · C. Ludmilla", size=14.5, gap=0)
f.ex("A2", "Choix multiple", "A", "Le nouveau salaire minimum est de R$ 1 743.",
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=14.5, gap=0)
f.ex("B2", "Choix multiple", "A", "49 % est la probabilité d'un El Niño « fort ».",
     "O número 49%, na página 6, mede... A. a chance de El Niño «forte» · B. o salário novo · C. a chance da sena", size=14.5, gap=0)
f.ex("B1", "Choix multiple", "C", "Dirk Stoop est le peintre du Terreiro do Paço en 1662.",
     "Dirk Stoop, na imagem da página 3, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na terça, 29, ela viu o dérbi de Lisboa na televisão. Na quinta, 31, de manhã, ela correu 5 quilômetros no bairro — a São Silvestre era em São Paulo, longe demais. À noite, de branco, ela foi à praia com os amigos, pulou sete ondas e fez um desejo. Na sexta, 1º, ela descansou e viu o sorteio da Mega às 11h, com um bolão da família. Na segunda, 4, ela volta ao trabalho.", 15.5, lh=1.3, split=False)
f.ex("A2", "Choix multiple", "B", "Marina habite à Recife.",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "Choix multiple", "B", "Le mardi 29, elle a regardé le derby à la télévision.",
     "Na terça, 29, Marina... A. trabalhou · B. viu o dérbi na televisão · C. viajou de avião", size=14.5, gap=0)
f.ex("A2", "Choix multiple", "A", "Le jeudi 31 au soir, elle est allée à la plage en blanc.",
     "Na quinta, 31, à noite, Marina... A. foi à praia de branco · B. foi ao cinema · C. correu a São Silvestre", size=14.5, gap=0)
f.ex("A2", "Choix multiple", "A", "Le vendredi 1er, elle a regardé le tirage de la Mega à 11 h.",
     "Na sexta, 1º, Marina... A. viu o sorteio da Mega · B. foi a Copacabana · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Construction de phrases", "A Copinha começa no sábado.", "sujet + verbe + temps",
     "a copinha / começa / no sábado → ___", instr="Construisez", size=14.5, gap=0)
f.ex("B1", "Construction de phrases", "O feriado é na sexta, 1º.", "sujet + verbe + temps",
     "o feriado / é / na sexta, 1º → ___", instr="Construisez", size=14.5, gap=0)
f.ex("B1", "Construction de phrases", "A Mega tem mais de R$ 1 bilhão.", "sujet + verbe + mesure",
     "a mega / tem / mais de r$ 1 bilhão → ___", instr="Construisez", size=14.5, gap=0)
f.ex("B1", "Construction de phrases", "Ivete faz a contagem regressiva.", "sujet + verbe + objet",
     "ivete / faz / a contagem regressiva → ___", instr="Construisez", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Réécrivez", "A Copinha começou no sábado.", "Au passé, « começa » devient « começou ».",
     "A Copinha começa no sábado. → No passado: ___", instr="Réécrivez", size=14.5, gap=0)
f.ex("B1", "Réécrivez", "«Jumanji» vai estrear na quinta.", "Au futur proche, utilisez « vai + infinitif ».",
     "«Jumanji» estreia na quinta. → No futuro: ___", instr="Réécrivez", size=14.5, gap=0)
f.ex("B1", "Réécrivez", "Ivete fez a contagem regressiva.", "Au passé, « faz » devient « fez ».",
     "Ivete faz a contagem regressiva. → No passado: ___", instr="Réécrivez", size=14.5, gap=0)
f.ex("B2", "Réécrivez", "As aulas voltarão em fevereiro.", "Au futur, « voltam » devient « voltarão ».",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="Réécrivez", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Vocabulaire",
            ["a virada", "o feriado", "o desejo", "o bolão"],
            ["o dia de folga por lei",
             "a passagem do ano, à meia-noite",
             "a aposta em grupo",
             "o que a gente pede para o ano novo"],
            ["b", "a", "d", "c"],
            ["virada = le passage à la nouvelle année, à minuit (b)", "feriado = le jour férié prévu par la loi (a)", "desejo = ce que l'on souhaite pour la nouvelle année (d)", "bolão = le pari en groupe (c)"],
            instr="Associez les mots")
f.head("G　NA VIRADA", 22, OLIVE, 5)
f.ex("B1", "Complétez la phrase", "A", "« Feliz Ano Novo » est le souhait du réveillon.",
     "— Feliz ___ Novo! (A. Ano · B. Dia)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "Le jour férié est le vendredi 1er.",
     "— O feriado é na ___? (A. sexta, 1º · B. quinta, 31)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "Le tirage de la Mega a lieu le 1er janvier.",
     "— O sorteio da Mega é no dia ___? (A. 1º de janeiro · B. 31 de dezembro)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "Un pari simple coûte R$ 6,00.",
     "— A aposta simples custa R$ ___? (A. 6,00 · B. 60,00)", size=14.5, gap=0)
f.ex("B1", "Complétez la phrase", "A", "« Obrigado » = merci.",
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
f.bridge(f"Question ouverte (pas de réponse unique) ; texte modèle : {NWORDS} mots, ci-dessous.")
f.ex("B1", "Écriture", "Texto modelo acima", f"Texte modèle ci-dessus ({NWORDS} mots)",
     "«A minha virada de ano» ou «O meu Ano Novo em Lisboa». Escreva 80–100 palavras: um cartão de Ano Novo para um amigo, contando a sua semana (a praia ou o rio, a festa, os planos).", instr="Écrivez", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "Copacabana, à Rio, entre 1927 et 1933 : le jeudi 31, la même plage accueille le réveillon.",
        "Foto: Instituto Moreira Salles / Wikimedia Commons — Domínio público")
print("P8 image ends ~", cap_end)

p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "RESPOSTAS　Toutes les réponses, page par page — cherchez le numéro de la question", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Chaque question a une note courte. Le ✓ marque la question ouverte.", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— Page {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Écriture":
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
