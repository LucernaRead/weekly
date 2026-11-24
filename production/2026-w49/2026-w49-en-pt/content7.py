# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE (A2→B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LANGUAGE IN HAND　A língua na mão", "The Lucerna", "A2 → B2　Phrases of the week　Frases da semana")

f = Flow(p, [(COLX[i], CW) for i in range(3)], 200, 2560, tag="P7-main")

f.head("WORDS　A2　final", 28)
f.gloss("final significa “final”: a última partida, não a primeira.")
f.para("final = the last game of a competition. “The final is on Sunday.” = the last game is on Sunday.", 23.5)
f.para("A2: “France play South Africa in the final.” The final is the last game — and the first final is history.", 23.5)
f.para("Try it: final / finale — the final is the game, the finale is the last part of a show. “The final is on Sunday. The finale is on Saturday.”", 23.5)

f.head("WORDS　B1　record", 28)
f.gloss("record significa “recorde”: o melhor resultado de todos os tempos.")
f.para("record = the best result ever. “A record price.” = the highest price ever. “A record crowd.” = the biggest crowd ever.", 23.5)
f.para("B1: “£145 million is a record for Van Gogh.” With numbers, use record: a record price, a record crowd, a record year.", 23.5)
f.para("Try it: “Diesel hit a record 199.5p a litre.” “The evening total was a record too.”", 23.5)

f.head("GRAMMAR　A2　present", 28)
f.gloss("Jogos, filmes e programas vão no presente simples quando se fala do horário.")
f.para("The final starts at 4:40 p.m. The film opens on Thursday. Musicals Week is on Saturday. For timetables, English uses the present simple — even for the future.", 23.5)
f.para("Rule: the present simple for fixed times. “The train leaves at 6.” “The show starts at 9.” Question: “What time does the final start?”", 23.5)

f.head("GRAMMAR　B1　have done", 28)
f.gloss("Passado simples vs present perfect: o passado conta o que acabou; o present perfect, o que ainda vale.")
f.para("The painting sold for £145 million. (Past simple — finished.) The sales have started already. (Present perfect — they started, and they are still on.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “Price won on Sunday.” “Price has won the Grand Slam.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("Voz passiva: was/were + particípio — para dizer “ser …”.")
f.para("The painting was sold for £145 million. The final is played at Twickenham. The winner will be announced at the ceremony. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “Van Gogh painted the trees.” → “The trees were painted by Van Gogh.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional, condicional tipo 2: if + passado, would + verbo — para hipóteses.")
f.para("If I had £145 million, I would buy the Van Gogh. If the final were today, I would watch it. If = imagine this, then that.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("Frases de ouro (frases originais deste número): decore-as e da próxima vez você poderá escrever assim.")
gold = [
    ("France against South Africa: the first final of a new tournament.", "P1"),
    ("A market is not only shopping — it is winter, outside, together.", "P2"),
    ("A painting can cost £145 million — and still be a tree in spring.", "P3"),
    ("Sunday, December 6, is derby day — twice.", "P4"),
    ("In the jungle, the last week is the hardest week.", "P5"),
    ("Energy is not only a bill. It is heat, light, and winter.", "P6"),
    ("A bill is a number — until you have to pay it.", "P6"),
    ("The Christmas Number One is not a song. It is a race.", "P3"),
]
for en, src in gold:
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.42, 2)
    f.para(f"—— From page {src.replace('P', '')} of this issue.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS　Exercícios", 28)
f.bridge("Preencha as lacunas com estas palavras: final / record / starts / sold / were / would / whether / opens.")
f.ex("A2", "Frases de ouro", "final", "final = uma final",
     "“France play South Africa in the ___.”", instr="Complete")
f.ex("B1", "Comparativos", "record", "record = recorde",
     "£145 million is a ___ for Van Gogh.", instr="Complete")
f.ex("A2", "Futuro", "starts", "start, 3.ª pessoa: starts",
     "The final ___ at 4:40 p.m.", instr="Complete")
f.ex("B1", "Voz passiva", "sold", "was sold = foi vendido",
     "The painting was ___ for £145 million.", instr="Complete")
f.ex("B2", "Voz passiva", "were", "were painted = foram pintados",
     "The trees ___ painted by Van Gogh.", instr="Complete")
f.ex("B2", "Condicionais", "would", "would + infinitivo",
     "If I had £145 million, I ___ buy the Van Gogh.", instr="Complete")
f.ex("B2", "Subordinadas", "whether", "whether = se (para o que não se sabe)",
     "Nobody knows ___ the price will fall again.", instr="Complete")
f.ex("A2", "Completar frases", "opens", "open, terceira pessoa: opens",
     "“Zootropolis 2” ___ on November 26.", instr="Complete")
f.head("ERROR CLINIC　Erros", 28)
f.ex("A2", "Correção", "Correct: The final is on Sunday.", "final, singular: is",
     "“The final are on Sunday.” (wrong verb)", instr="Corrija")
f.ex("A2", "Correção", "Correct: The painting was sold for £145 million.", "Passiva",
     "“The painting was sell for £145 million.” (wrong form)", instr="Corrija")
f.ex("B1", "Correção", "Correct: £145 million is a record.", "Quantia de dinheiro, singular: is",
     "“£145 million are a record.” (wrong verb)", instr="Corrija")
f.ex("B2", "Correção", "Correct: If I had £145 million, I would buy the Van Gogh.", "Para hipóteses: o passado",
     "“If I have £145 million, I would buy the Van Gogh.” (wrong tense)", instr="Corrija")
f.end_report()

# ---- col 3: image + toolbox + drills ----
ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, painted by Sir Joshua Reynolds in 1772. Johnson's dictionary fixed English words — and this page fixes yours.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX　Ferramentas", [
    ("A2 — “The final is on Sunday.” A final é no domingo.", "serif", False, INK, 21.5, 1.42),
    ("B1 — “£145 million is a record.” 145 milhões de libras é um recorde.", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If I had £145 million, I would buy the Van Gogh.” Se eu tivesse 145 milhões de libras, compraria o Van Gogh.", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER　Cartas", 25)
v7.para("VOL.5 promised real letters from VOL.6. No letters arrived by press time. This page keeps the promise open: send your letter, your three sentences, or your five-sentence film review to the newsroom. Real letters, with your name and city only if you give them, will appear here from VOL.7.", 22)
v7.para("O VOL.5 prometeu: a partir do VOL.6, publicamos cartas de verdade dos leitores. No fechamento, nenhuma carta tinha chegado — a promessa continua valendo: envie sua carta, suas três frases ou sua resenha de filme em cinco frases para a redação. As cartas de verdade sairão a partir do VOL.7, com nome e cidade só se você permitir.", 20, "sans", False, GREY, 1.4, 2)
v7.head("AN EXAMPLE LETTER　Modelo", 25)
v7.para("This letter is written by the editor, only to show the shape. It is not a reader's letter. No name and no city are given, because no real letter has arrived yet.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Van Gogh story with my class. We talked about the price together — £145 million, 48 teams, 26%. My question: is a record still a record if nobody can beat it? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.para("Esta carta foi escrita pela redação, apenas para mostrar o formato. Não é uma carta de leitor. Não traz nome nem cidade, porque nenhuma carta real chegou ainda.", 20, "sans", False, GREY, 1.4, 2)
v7.head("NEXT WEEK　Prévia do VOL.7", 25)
v7.para("The jungle crowns its King or Queen, the Strictly semi-final dances on Saturday, SPOTY names its winners — and your letters, the first real ones.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
