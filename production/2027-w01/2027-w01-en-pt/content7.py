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

f.head("WORDS　A2　term", 28)
f.gloss("term = o período escolar entre férias; the spring term = de janeiro à Páscoa.")
f.para("term = the school season between holidays. “The spring term begins on Monday.”", 23.5)
f.para("A2: “Back to school!” A term begins, and so do we — the sentence is the plan.", 23.5)
f.para("Try it: term / school / Monday — “The term begins on Monday.”", 23.5)

f.head("WORDS　B1　tie", 28)
f.gloss("tie = um jogo da taça no futebol; um encontro por equipas no ténis.")
f.para("tie = one match that decides who goes on. “Bradford play Arsenal in a cup tie.”", 23.5)
f.para("B1: “Win two matches, win the tie.” In tennis, a tie is three matches together.", 23.5)
f.para("Try it: “Thirty-two ties, one cup.”", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will + verbo = o futuro: promessas, planos e coisas que vão acontecer.")
f.para("The tree will come down on Tuesday. The crowd will wear pink on Wednesday. I will read English every day. (Will — it has not happened yet.)", 23.5)
f.para("Rule: will + verb. “On Sunday, January 10, the final will begin at 5:30.” Question: “Will you keep your resolution?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("past simple = quando aconteceu; present perfect = aconteceu e importa agora.")
f.para("On 26 December, Canada beat Switzerland 7-3. (Past simple — finished, with a date.) Wham! has won three times. (Present perfect — it matters now.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “The song won in 2026.” “The song has won three times.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive = be + particípio passado. Usa-a quando quem faz não importa.")
f.para("Thirty-two ties are played this weekend. The list is published in The Gazette. Gold is won on Tuesday. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “They play thirty-two ties.” → “Thirty-two ties are played.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional = if + past simple, would + verbo. Para coisas imaginadas.")
f.para("If January were summer everywhere, the schoolchildren would be warm. If every cup tie were on television, the seats would empty. If = imagine this, then that.", 23.5)

f.para("Try it: “If the festival were in winter, the dancers would be cold.” “If I were in Sydney, I would wear pink.” Imagined things, real English.")
f.head("WORDS　B2　service", 28)
f.gloss("service = trabalho para outras pessoas, durante muito tempo.")
f.para("service = work for other people. “Twenty years of service” is the honours list in four words, and a cancer nurse's work is service too. The word also means help in a shop — but this week, it means care, thanked in public.", 23.5)
f.para("Try it: “Her service to the town lasted thirty years.” Duration is the point: service is measured in years, not moments.", 23.5)
f.head("GOLDEN SENTENCES", 28)
f.bridge("Frases de ouro (as palavras do próprio jornal) — aprende-as e também consegues escrever assim.")
gold = [
    ("The first Monday tells the truth.", "P1"),
    ("A term begins, and so do we.", "P2"),
    ("Summer is a stage in Sydney.", "P3"),
    ("League nights first, then the cup.", "P4"),
    ("Gold is won on Tuesday.", "P5"),
    ("Pink is a colour that works.", "P6"),
    ("Back to school, back to work.", "P1"),
    ("The tree comes down, the year goes on.", "P2"),
]
for en, src in gold:
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.42, 2)
    f.para(f"—— Da página {src.replace('P', '')} desta edição.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("Completa os espaços com: Monday / term / stage / cup / Tuesday / colour / school / tree.")
f.ex("A2", "Completar a frase de ouro", "Monday", "Monday = o primeiro dia de aulas",
     "“The first ___ tells the truth.”", instr="Completar")
f.ex("B1", "Completar a frase de ouro", "term", "term = período escolar",
     "“A ___ begins, and so do we.”", instr="Completar")
f.ex("A2", "Completar a frase de ouro", "stage", "stage = onde os atores representam",
     "“Summer is a ___ in Sydney.”", instr="Completar")
f.ex("B1", "Completar a frase de ouro", "cup", "cup = a FA Cup",
     "“League nights first, then the ___.”", instr="Completar")
f.ex("B1", "Completar a frase de ouro", "Tuesday", "Tuesday = dia do ouro",
     "“Gold is won on ___.”", instr="Completar")
f.ex("B2", "Completar a frase de ouro", "colour", "colour = rosa",
     "“Pink is a ___ that works.”", instr="Completar")
f.ex("A2", "Completar a frase de ouro", "school", "school = onde as crianças aprendem",
     "“Back to ___, back to work.”", instr="Completar")
f.ex("A2", "Completar a frase de ouro", "tree", "tree = a árvore de Natal",
     "“The ___ comes down, the year goes on.”", instr="Completar")
f.head("ERROR CLINIC", 28)
f.ex("A2", "Corrigir o erro", "Correct: Thirty-two ties are played this weekend.", "ties usa are",
     "“Thirty-two ties is played this weekend.” (wrong verb)", instr="Corrigir")
f.ex("A2", "Corrigir o erro", "Correct: Twelfth Night is on Tuesday.", "Twelfth Night usa is",
     "“Twelfth Night are on Tuesday.” (wrong verb)", instr="Corrigir")
f.ex("B1", "Corrigir o erro", "Correct: The crowd wears pink on Wednesday.", "crowd usa wears",
     "“The crowd wear pink on Wednesday.” (wrong verb)", instr="Corrigir")
f.ex("B2", "Corrigir o erro", "Correct: If January were summer, the children would be warm.", "coisas imaginadas: past simple",
     "“If January is summer, the children would be warm.” (wrong tense)", instr="Corrigir")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, pintado por Sir Joshua Reynolds, cerca de 1772. Johnson escreveu o primeiro grande dicionário de inglês — e esta página põe os teus verbos em ordem.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX", [
    ("A2 — “The spring term begins on Monday.”", "serif", False, INK, 21.5, 1.42),
    ("B1 — “Win two matches, win the tie.”", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If January were summer, the children would be warm.”", "serif", False, INK, 21.5, 1.42),
])
v7.box("SAY IT THIS WEEK", [
("“Back to school!” “Is it free?” “My resolution is small.” Three sentences, and the week is yours.", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER", 25)
v7.para("O VOL.10 prometeu cartas verdadeiras a partir do VOL.11. Não chegou nenhuma carta até ao fecho da edição. Esta página mantém a promessa aberta: envia a tua carta, as tuas três frases ou a tua crítica em cinco frases para a redação. As cartas verdadeiras, só com o teu nome e a tua cidade se os deres, aparecem aqui a partir do VOL.12.", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("Esta carta foi escrita pela redação, só para mostrar a forma. Não é uma carta de leitor. Não tem nome nem cidade, porque ainda não chegou nenhuma carta verdadeira.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the first Monday story with my class. We talked about the numbers together — 32 ties, 18 countries, 118 runs. My question: why is the Sydney crowd pink? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.12", 25)
v7.para("The Australian Open from Sunday, January 17, the Masters snooker final the same day, the honours names in full — and your letters. See you in VOL.12.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
