# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE (A2→B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LANGUAGE IN HAND", "The Lucerna", "A2 → B2　Words of the week")

f = Flow(p, [(COLX[i], CW) for i in range(3)], 200, 2560, tag="P7-main")

f.head("WORDS　A2　vote", 28)
f.gloss("vote = escolher; a vote = uma escolha; a voter = a pessoa que vota.")
f.para("vote = to choose by voting. “The public votes for the winner.” = the public chooses the winner.", 23.5)
f.para("A2: “Five of the nine awards are public votes.” A vote is one choice. A voter is the person who votes.", 23.5)
f.para("Try it: vote / voter / shortlist — “The shortlist is out. The voters vote on Sunday.”", 23.5)

f.head("WORDS　B1　chart", 28)
f.gloss("chart = a lista das canções mais vendidas; to top the charts = estar em primeiro lugar.")
f.para("chart = the list of best-selling songs. “To top the charts” = to be Number One. “A chart hit” = a song in the charts.", 23.5)
f.para("B1: “Wham! topped the charts in 2023 and 2024.” With music, use chart: a chart hit, the charts, to top the charts.", 23.5)
f.para("Try it: “Olivia Rodrigo's single started at Number 8 in the charts.”", 23.5)

f.head("GRAMMAR　A2　present", 28)
f.gloss("horários, filmes e espetáculos usam o present simple — mesmo para o futuro.")
f.para("The final starts at 5:45 p.m. The film opens on Saturday. The darts start on Friday. For timetables, English uses the present simple — even for the future.", 23.5)
f.para("Rule: the present simple for fixed times. “The train leaves at 6.” “The show starts at 9.” Question: “What time does the final start?”", 23.5)

f.head("GRAMMAR　B1　have done", 28)
f.gloss("past simple = quando aconteceu; present perfect = aconteceu e ainda importa agora.")
f.para("Moyin won Bake Off on November 24. (Past simple — finished.) Moyin has won Bake Off. (Present perfect — he won, and it matters now.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “Littler won in 2025.” “Littler has won two titles.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive = be + past participle. Usa-se quando não importa quem faz a ação.")
f.para("The winner will be announced at the ceremony. The final is played at Twickenham. The bid was passed by acclamation. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “FIFA confirmed the bid.” → “The bid was confirmed by FIFA.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional = if + past simple, would + verbo. Usa-se para coisas imaginadas.")
f.para("If I had £2,166, I would pay the bill. If the final were today, I would watch it. If = imagine this, then that.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("Frases de ouro (as próprias palavras do jornal) — aprende-as e também consegues escrever assim.")
gold = [
    ("On Sunday night, Britain votes — and the whole country watches.", "P1"),
    ("A timetable is a promise: more trains, more seats, more Sundays.", "P2"),
    ("The Christmas Number One is not a song. It is a race.", "P3"),
    ("France led 20–3 at half-time — and still had to win it in the 85th minute.", "P4"),
    ("At Ally Pally, Christmas starts with a dartboard.", "P5"),
    ("£2,166 is not only a number. It is a winter.", "P6"),
    ("A school that reads together learns together.", "P6"),
    ("A cake can be a landscape — and a student can be a champion.", "P3"),
]
for en, src in gold:
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.42, 2)
    f.para(f"—— From page {src.replace('P', '')} of this issue.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("Preenche os espaços com: vote / charts / starts / shortlist / was / would / whether / streams.")
f.ex("A2", "Completar a frase de ouro", "vote", "vote = escolher",
     "“The public ___ for the winner.”", instr="Preencher")
f.ex("B1", "Completar a frase de ouro", "charts", "charts = a lista dos mais vendidos",
     "“Last Christmas” topped the ___ in 2023 and 2024.", instr="Preencher")
f.ex("A2", "Futuro com present simple", "starts", "start → starts",
     "The final ___ at 5:45 p.m.", instr="Preencher")
f.ex("B1", "Completar a frase de ouro", "shortlist", "shortlist = os nomes finais",
     "The ___ comes out on Monday, December 7.", instr="Preencher")
f.ex("B2", "Voz passiva", "was", "was passed = a voz passiva",
     "The bid ___ passed by acclamation.", instr="Preencher")
f.ex("B2", "Condicional", "would", "would+ verbo",
     "If I had £2,166, I ___ pay the bill.", instr="Preencher")
f.ex("B2", "Oração", "whether", "whether = if (para coisas que não sabemos)",
     "Nobody knows ___ Wham! will win again.", instr="Preencher")
f.ex("A2", "Completar a frase", "streams", "stream = uma reprodução na internet",
     "Sales and ___ count until December 24.", instr="Preencher")
f.head("ERROR CLINIC", 28)
f.ex("A2", "Corrigir o erro", "Correct: The final is on Sunday.", "final usa is",
     "“The final are on Sunday.” (wrong verb)", instr="Corrigir")
f.ex("A2", "Corrigir o erro", "Correct: The winner will be announced on Sunday.", "a voz passiva",
     "“The winner will announce on Sunday.” (wrong form)", instr="Corrigir")
f.ex("B1", "Corrigir o erro", "Correct: £2,166 is a lot of money.", "uma quantia de dinheiro usa is",
     "“£2,166 are a lot of money.” (wrong verb)", instr="Corrigir")
f.ex("B2", "Corrigir o erro", "Correct: If I had £2,166, I would pay the bill.", "coisas imaginadas usam o past simple",
     "“If I have £2,166, I would pay the bill.” (wrong tense)", instr="Corrigir")
f.end_report()

# ---- col 3: image + toolbox + drills ----
ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, painted by Sir Joshua Reynolds in 1772. Johnson's dictionary fixed English words — and this page fixes yours.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX", [
    ("A2 — “The final is on Sunday.”", "serif", False, INK, 21.5, 1.42),
    ("B1 — “£2,166 is a lot of money.”", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If I had £2,166, I would pay the bill.”", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER", 25)
v7.para("O VOL.6 prometeu cartas reais a partir do VOL.7. Até ao fecho da edição, não chegou nenhuma carta. A promessa continua: envia a tua carta, as tuas três frases ou a tua crítica de cinema de cinco frases para a redação. Cartas reais, com o teu nome e a tua cidade só se os deres, vão aparecer aqui a partir do VOL.8.", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("Esta carta foi escrita pelo editor, só para mostrar o formato. Não é uma carta de um leitor. Não traz nome nem cidade, porque ainda não chegou nenhuma carta real.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the darts story with my class. We talked about the numbers together — 128 players, £1 million, 26%. My question: is a record still a record if nobody can beat it? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.8", 25)
v7.para("The Strictly final dances on Saturday, the Christmas Number One counting week opens on Friday, the schools break up on Friday — and your letters, the first real ones.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
