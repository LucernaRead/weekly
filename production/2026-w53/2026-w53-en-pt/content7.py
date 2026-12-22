# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7　LANGUAGE (A2→B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LANGUAGE IN HAND", "The Lucerna", "A2 → B2　Words of the week")

f = Flow(p, [(COLX[i], CW) for i in range(3)], 200, 2560, tag="P7-main")

f.head("WORDS　A2　countdown", 28)
f.gloss("countdown = os últimos segundos antes da meia-noite; New Year's Eve = 31 de dezembro.")
f.para("countdown = the last seconds before midnight. “Ten, nine, eight... the countdown begins.”", 23.5)
f.para("A2: “Four cities count down to midnight.” A countdown ends at zero — and the year turns.", 23.5)
f.para("Try it: countdown / midnight / fireworks — “The countdown ends with fireworks.”", 23.5)

f.head("WORDS　B1　resolution", 28)
f.gloss("resolution = uma promessa que fazes a ti mesmo para o ano novo.")
f.para("resolution = a promise to yourself. “My resolution is to read English every day.”", 23.5)
f.para("B1: “Will you keep your resolution?” Keep a resolution = do what you promised. Break it = stop.", 23.5)
f.para("Try it: “A small resolution is a good resolution.”", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will + verbo = o futuro: promessas, planos e coisas que vão acontecer.")
f.para("The fireworks will light the castle. The parade will start at 1 p.m. I will read English every day. (Will — it has not happened yet.)", 23.5)
f.para("Rule: will + verb. “In Gisborne on January 1, the sun will rise at 5:46.” Question: “Will you keep your resolution?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("past simple = quando aconteceu; present perfect = aconteceu e importa agora.")
f.para("On 29 December, the procession walked through the Old Town. (Past simple — finished, with a date.) English has changed. (Present perfect — it matters now.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “The swim began in 1920.” “The swim has run since 1920.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive = be + particípio passado. Usa-a quando quem faz não importa.")
f.para("Three matches are played on Tuesday. The list is published in The Gazette. The holiday is moved to Monday. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “They play three matches.” → “Three matches are played.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional = if + past simple, would + verbo. Para coisas imaginadas.")
f.para("If New Year were in summer everywhere, the swimmers would be warm. If every match were on television, the seats would empty. If = imagine this, then that.", 23.5)

f.para("Try it: “If the parade were in summer, the dancers would be warm.” “If I were in Edinburgh, I would carry a torch.” Imagined things, real English.")
f.head("WORDS　B2　service", 28)
f.gloss("service = trabalho para os outros, durante muito tempo.")
f.para("service = work for other people. “Twenty years of service” is the honours list in four words. The word also means help in a shop or restaurant — but on page 6, it means a life of small work, thanked in public.", 23.5)
f.para("Try it: “Her service to the town lasted thirty years.” Duration is the point: service is measured in years, not moments.", 23.5)
f.head("GOLDEN SENTENCES", 28)
f.bridge("Frases de ouro (as palavras do próprio jornal) — aprende-as e também consegues escrever assim.")
gold = [
    ("One night, four midnights.", "P1"),
    ("A new year, a clean page.", "P2"),
    ("Four days of fire, then the light comes back.", "P3"),
    ("Three rounds in six days.", "P4"),
    ("The year turns, and all of them start again.", "P5"),
    ("The code is not hard. The country is in the details.", "P6"),
    ("Happy New Year — four times.", "P1"),
    ("Two capitals, two ways to say the same thing: the year has turned.", "P3"),
]
for en, src in gold:
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.42, 2)
    f.para(f"—— Da página {src.replace('P', '')} deste número.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("Completa com: midnights / page / fire / rounds / year / code / times / capitals.")
f.ex("A2", "Completar a frase de ouro", "midnights", "midnights = a meia-noite",
     "“One night, four ___.”", instr="Preencher")
f.ex("B1", "Completar a frase de ouro", "page", "page = um lado do papel",
     "“A new year, a clean ___.”", instr="Preencher")
f.ex("A2", "Completar a frase de ouro", "fire", "fire = chamas e luz",
     "“Four days of ___, then the light comes back.”", instr="Preencher")
f.ex("B1", "Completar a frase de ouro", "rounds", "rounds = séries de jogos",
     "“Three ___ in six days.”", instr="Preencher")
f.ex("B1", "Completar a frase de ouro", "year", "year = doze meses",
     "“The ___ turns, and all of them start again.”", instr="Preencher")
f.ex("B2", "Completar a frase de ouro", "code", "code = letras com significado",
     "“The ___ is not hard. The country is in the details.”", instr="Preencher")
f.ex("A2", "Completar a frase de ouro", "times", "times = quatro meias-noites",
     "“Happy New Year — four ___.”", instr="Preencher")
f.ex("A2", "Completar a frase de ouro", "capitals", "capitals = as cidades principais",
     "“Two ___, two ways to say the same thing.”", instr="Preencher")
f.head("ERROR CLINIC", 28)
f.ex("A2", "Corrigir o erro", "Correct: Three matches are played on Tuesday.", "matches leva are",
     "“Three matches is played on Tuesday.” (wrong verb)", instr="Corrigir")
f.ex("A2", "Corrigir o erro", "Correct: New Year's Eve is on Thursday.", "New Year's Eve leva is",
     "“New Year's Eve are on Thursday.” (wrong verb)", instr="Corrigir")
f.ex("B1", "Corrigir o erro", "Correct: The fireworks light the castle.", "fireworks leva light",
     "“The fireworks lights the castle.” (wrong verb)", instr="Corrigir")
f.ex("B2", "Corrigir o erro", "Correct: If New Year were in summer, the swimmers would be warm.", "o imaginado leva o past simple",
     "“If New Year is in summer, the swimmers would be warm.” (wrong tense)", instr="Corrigir")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, pintado por Sir Joshua Reynolds, por volta de 1772. Johnson escreveu o primeiro grande dicionário de inglês — e esta página põe os teus verbos em ordem.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX", [
    ("A2 — “Four cities count down to midnight.”", "serif", False, INK, 21.5, 1.42),
    ("B1 — “Will you keep your resolution?”", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If New Year were in summer, the swimmers would be warm.”", "serif", False, INK, 21.5, 1.42),
])
v7.box("SAY IT THIS WEEK", [
("“Happy New Year!” “See you at the bells!” “My resolution is small.” Three sentences, and the week is yours.", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER", 25)
v7.para("O VOL.9 prometeu cartas verdadeiras a partir do VOL.10. Não chegou nenhuma carta até à hora de fechar. Esta página mantém a promessa aberta: envia a tua carta, as tuas três frases ou a tua crítica de cinco frases para a redação. As cartas verdadeiras, com o teu nome e a tua cidade só se os deres, vão aparecer aqui a partir do VOL.11.", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("Esta carta foi escrita pela redação, só para mostrar a forma. Não é uma carta de um leitor. Não se dá nome nem cidade, porque ainda não chegou nenhuma carta verdadeira.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the four midnights story with my class. We talked about the numbers together — four cities, 31 days, 60 hours of rest. My question: why is January 2 a holiday in Scotland? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.11", 25)
v7.para("The Sydney Pink Test from Monday, January 4, the World Junior medal games on Tuesday, January 5, the darts final result — and your letters. See you in VOL.11.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
