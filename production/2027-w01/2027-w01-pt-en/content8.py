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
f.ex("B1", "Sentence completion", "A", "Lessons resume on Monday 4 January, in Portugal.",
     "As aulas voltam na segunda, ___ de janeiro. (A. 4 · B. 1º)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The president's inauguration is on Tuesday 5 January.",
     "A posse do presidente é na terça, ___ de janeiro. (A. 5 · B. 1º)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "Epiphany is on Wednesday 6 January.",
     "O Dia de Reis é na quarta, ___ . (A. 6 · B. 25)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The second term runs until 19 March.",
     "O segundo período vai até ___ de março. (A. 19 · B. 4)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The national window deadline is 1 February.",
     "O prazo nacional da janela fecha em ___ de fevereiro. (A. 1º · B. 19)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "There are five Glass Houses, one per region.",
     "As Casas de Vidro são ___ . (A. cinco · B. uma)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The Copinha has 128 under-20 teams.",
     "A Copinha tem ___ times sub-20. (A. 128 · B. 32)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The League Cup final is at 20:15 on Saturday the 9th.",
     "A final da Taça é às ___ de sábado, 9. (A. 20h15 · B. 11h)", size=14.5, gap=0)
f.head("B　PERGUNTAS GERAIS", 22, OLIVE, 5)
f.ex("A2", "Multiple choice", "A", "BBB 27 premieres on Monday 11 January.",
     "O BBB 27 estreia... A. na segunda, 11 · B. na sexta, 8 · C. no dia 18", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "B", "Who finds the bean brings next year's bolo-rei.",
     "Quem encontra a fava... A. ganha um prêmio · B. traz o bolo no ano seguinte · C. canta", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "B", "The sales have no official date in Portugal.",
     "Os saldos, em Portugal... A. começam no dia 4 · B. não têm data oficial · C. são proibidos", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "A", "FC Porto and Benfica play on Tuesday the 5th, in Leiria.",
     "FC Porto × Benfica é... A. na terça, 5 · B. no sábado, 9 · C. na segunda, 4", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "A", "Famalicão knocked out Braga on penalties.",
     "Quem eliminou o Braga nos penáltis? A. o Famalicão · B. o Sporting · C. o Benfica", size=14.5, gap=0)
f.ex("A2", "Multiple choice", "A", "The new minimum wage is R$ 1,743.",
     "O salário mínimo novo é de... A. R$ 1.743 · B. R$ 1.621 · C. R$ 122", size=14.5, gap=0)
f.ex("B2", "Multiple choice", "A", "51.79% of valid votes went to the re-elected president.",
     "O número 51,79%, na página 6, mede... A. os votos válidos · B. o salário · C. os saldos", size=14.5, gap=0)
f.ex("B1", "Multiple choice", "C", "Dirk Stoop is the painter of the Terreiro do Paço in 1662.",
     "Dirk Stoop, na imagem da página 1, é... A. um jogador · B. um compositor · C. um pintor", size=14.5, gap=0)
f.head("C　LEIA E RESPONDA", 22, OLIVE, 5)
f.para("Marina mora em Recife. Na segunda, 4, ela voltou ao trabalho depois das festas e viu a Copinha na televisão. Na terça, 5, ela acompanhou a posse do presidente de manhã e, à noite, o Porto × Benfica de Leiria. Na quarta, 6, ela desmontou a árvore de Natal e comeu bolo de reis com a família. Na sexta, 8, ela votou nas Casas de Vidro do BBB. No sábado, 9, ela vai ver a final da Taça da Liga.", 15.5, lh=1.3, split=False)
f.ex("A2", "Multiple choice", "B", "Marina lives in Recife.",
     "Onde mora Marina? A. no Rio de Janeiro · B. em Recife · C. em Lisboa", size=14.5, gap=0)
f.ex("A2", "Multiple choice", "B", "On Tuesday 5th she saw the inauguration and the match.",
     "Na terça, 5, Marina... A. viajou de avião · B. viu a posse e o jogo · C. foi à escola", size=14.5, gap=0)
f.ex("A2", "Multiple choice", "A", "On Wednesday the 6th, she took down the Christmas tree.",
     "Na quarta, 6, Marina... A. desmontou a árvore · B. foi ao cinema · C. correu uma maratona", size=14.5, gap=0)
f.ex("A2", "Multiple choice", "A", "On Friday the 8th, she voted in the BBB Glass Houses.",
     "Na sexta, 8, Marina... A. votou nas Casas de Vidro · B. foi a Leiria · C. fez a ceia", size=14.5, gap=0)
f.head("D　CONSTRUA AS FRASES", 22, OLIVE, 5)
f.ex("A2", "Sentence building", "As aulas voltam na segunda.", "subject + verb + time",
     "as aulas / voltam / na segunda → ___", instr="Build the sentence", size=14.5, gap=0)
f.ex("B1", "Sentence building", "A posse é na terça, 5.", "subject + verb + time",
     "a posse / é / na terça, 5 → ___", instr="Build the sentence", size=14.5, gap=0)
f.ex("B1", "Sentence building", "O bolo-rei tem uma fava.", "subject + verb + object",
     "o bolo-rei / tem / uma fava → ___", instr="Build the sentence", size=14.5, gap=0)
f.ex("B1", "Sentence building", "O mercado abre na segunda.", "subject + verb + time",
     "o mercado / abre / na segunda → ___", instr="Build the sentence", size=14.5, gap=0)
f.head("E　REESCREVA", 22, OLIVE, 5)
f.ex("A2", "Sentence transformation", "As aulas voltaram na segunda.", "In the past, «voltam» becomes «voltaram».",
     "As aulas voltam na segunda. → No passado: ___", instr="Rewrite", size=14.5, gap=0)
f.ex("B1", "Sentence transformation", "«Jumanji» vai estrear na quinta.", "For the near future, use «vai + infinitive».",
     "«Jumanji» estreia na quinta. → No futuro: ___", instr="Rewrite", size=14.5, gap=0)
f.ex("B1", "Sentence transformation", "O Famalicão eliminou o Braga.", "In the past, «elimina» becomes «eliminou».",
     "O Famalicão elimina o Braga. → No passado: ___", instr="Rewrite", size=14.5, gap=0)
f.ex("B2", "Sentence transformation", "As aulas voltarão em fevereiro.", "In the future, «voltam» becomes «voltarão».",
     "As aulas voltam em fevereiro. → No futuro: ___", instr="Rewrite", size=14.5, gap=0)
f.head("F　AS PALAVRAS DA SEMANA", 22, OLIVE, 5)
f.match_set("B2", "Vocabulary matching",
            ["o recomeço", "a posse", "a fava", "o rumor"],
            ["o início oficial de um cargo",
             "começar outra vez, depois da pausa",
             "a notícia ainda sem confirmação",
             "o feijão seco escondido no bolo-rei"],
            ["b", "a", "d", "c"],
            ["recomeço = starting again, after the break (b)", "posse = the official start of a term of office (a)", "fava = the dried bean hidden in the bolo-rei (d)", "rumor = news not yet confirmed (c)"],
            instr="Match word to definition")
f.head("G　NO RECOMEÇO", 22, OLIVE, 5)
f.ex("B1", "Sentence completion", "A", "«Bom recomeço» is the greeting of the week.",
     "— Bom ___! (A. recomeço · B. feriado)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "Lessons resume on Monday the 4th.",
     "— As aulas voltam na ___? (A. segunda, 4 · B. sexta, 1º)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "The inauguration is on 5 January.",
     "— A posse é no dia ___? (A. 5 de janeiro · B. 1º de janeiro)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "Semi-final tickets: 16–26 euros; final from 21 euros.",
     "— Os bilhetes das meias-finais custam de ___ euros? (A. 16 a 26 · B. 100 a 200)", size=14.5, gap=0)
f.ex("B1", "Sentence completion", "A", "«Obrigado» = thanks.",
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
f.bridge(f"Open question (no single right answer); the model text has {NWORDS} words, see below.")
f.ex("B1", "Writing", "Model text above", f"Model text above ({NWORDS} words)",
     "«O meu recomeço de janeiro» ou «A minha volta às aulas». Escreva 80–100 palavras: um cartão para um amigo, contando a sua semana (a escola ou o trabalho, a festa, os planos).", instr="Write", size=14.5, gap=0)
f.para("Texto modelo: " + MODELO, 15, lh=1.3, split=False, max_w=395)
f.end_report()
print("P8 exercises end y:", f.y, "col:", f.ci)

iy8 = (f.y + 12) if f.ci == 3 else 190
img_h = min(230, 1100 - iy8)
assert img_h >= 130, f"P8 image has no room: f.y={f.y} ci={f.ci}"
image(p, "copacabana-antiga.jpg", COLX[3], iy8, CW, img_h)
cap_end = caption(p, COLX[3], iy8 + img_h, CW,
        "Copacabana, in Rio, between 1927 and 1933: in January, the beach welcomes Brazil's summer holidays.",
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
