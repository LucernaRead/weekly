# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE (A2→B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LANGUAGE IN HAND　La langue en main", "The Lucerna", "A2 → B2　Phrases of the week　Phrases de la semaine")

f = Flow(p, [(COLX[i], CW) for i in range(3)], 200, 2560, tag="P7-main")

f.head("WORDS　A2　bargain", 28)
f.gloss("Explication | bargain veut dire « bonne affaire » : le prix est bon, l'objet n'est pas forcément mauvais.")
f.para("bargain = a thing bought for less than its usual price. “A real bargain!” = a very good price.", 23.5)
f.para("A2: “I bought a book for £5 — a real bargain!” The price is low, and the book is good. A bargain is a good price, not a cheap thing.", 23.5)
f.para("Try it: sale / bargain — the sale is the event, the bargain is the thing you buy. “The sale is on. I found a bargain.”", 23.5)

f.head("WORDS　B1　more / less", 28)
f.gloss("Explication | comparative, le comparatif : more than / less than pour parler de quantité et de taille.")
f.para("more than = a bigger number than. less than = a smaller number than. £100 is more than £5. £5 is less than £100.", 23.5)
f.para("B1: “£100 is more than the £5 I spent.” With numbers, use more than and less than: more people, less money, more seats, less time.", 23.5)
f.para("Try it: “The film is longer than the trailer.” “The book is cheaper than the film.”", 23.5)

f.head("GRAMMAR　A2　will + verb", 28)
f.gloss("Explication | will + infinitif : pour ce qui va se passer ; dans les questions, will se met au début.")
f.para("The sales will end on November 30. Advent will begin on Sunday. Will the price fall again? Nobody knows.", 23.5)
f.para("Rule: will + verb, no -s, no -ed. “She will buy.” “They will watch.” Question: “Will they shop on Friday?”", 23.5)

f.head("GRAMMAR　B1　have done", 28)
f.gloss("Explication | present perfect : have/has + participe passé — pour ce qui a commencé et vaut encore.")
f.para("The sales have started already. The shops have opened early. “Have started” = they started, and they are still on.", 23.5)
f.para("Rule: have/has + past participle. “I have bought a book.” “She has lit the candle.” Question: “Have you bought a bargain?”", 23.5)

f.head("GRAMMAR　B2　headlines", 28)
f.gloss("Explication | headline present = le présent des titres : les journaux racontent au présent ce qui s'est déjà passé.")
f.para("Newspapers often use the present in headlines for what already happened: “Shops Open Early for Black Friday” — the shops opened, but the headline says Open. The present makes the news feel fresh. This issue's headline does the opposite on purpose: “Black Friday Week: The Sales Started Early” uses Started, the past — because the news is the early start, not the day itself.", 23.5)

f.head("GRAMMAR　B2　if + will", 28)
f.gloss("Explication | first conditional, la première forme du conditionnel : if + présent, will + verbe — pour ce qui peut arriver.")
f.para("If you buy early, you will save money. If the price falls, I will buy two. If = when this happens, that happens.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("Phrases d'or (phrases originales de ce numéro) — apprenez-les par cœur, et vous pourrez écrire comme ça.")
gold = [
    ("Black Friday is one day. The sales last all month.", "P1"),
    ("A bargain is not a bargain if you did not need it.", "P1"),
    ("The tree stood on a table, not on the floor.", "P2"),
    ("Two witches, one fox — and a ballroom in Blackpool.", "P3"),
    ("The first international ended 0–0 — and football has never stopped since.", "P4"),
    ("In the jungle, a star is a meal.", "P5"),
    ("A budget is a plan, not a present.", "P6"),
    ("A hundred pounds does not buy a winter — but it buys a warmer one.", "P6"),
]
for en, src in gold:
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.42, 2)
    f.para(f"—— From page {src.replace('P', '')} of this issue.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS　Exercices", 28)
f.bridge("Complète avec : bargain / more / less / will / started / whether / chose / opens.")
f.ex("A2", "Phrases d'or", "bargain", "bargain = bonne affaire",
     "“A ___ is a thing bought for less than usual.”", instr="Complétez")
f.ex("B1", "Comparatifs", "more", "more than = plus que",
     "£100 is ___ than £5.", instr="Complétez")
f.ex("B1", "Comparatifs", "less", "less than = moins que",
     "£5 is ___ than £100.", instr="Complétez")
f.ex("A2", "Futur", "will", "will + verbe à l'infinitif",
     "The sales ___ end on November 30.", instr="Complétez")
f.ex("B1", "Present perfect", "started", "have started = a déjà commencé",
     "The sales have ___ already.", instr="Complétez")
f.ex("B2", "Subordonnées", "whether", "whether = si (pour ce qu'on ne sait pas)",
     "Nobody knows ___ the price will fall again.", instr="Complétez")
f.ex("B2", "Passé", "chose", "choose → chose",
     "ITV ___ Monday for the launch.", instr="Complétez")
f.ex("A2", "Compléter", "opens", "open, 3e personne : opens",
     "“Zootropolis 2” ___ on November 26.", instr="Complétez")
f.head("ERROR CLINIC　Les erreurs", 28)
f.ex("A2", "Correction", "Correct: The sales are starting early.", "sales est pluriel : are",
     "“The sales is starting early.” (wrong verb)", instr="Corrigez")
f.ex("A2", "Correction", "Correct: A bargain is a good price.", "Singulier : is",
     "“A bargain are a good price.” (wrong verb)", instr="Corrigez")
f.ex("B1", "Correction", "Correct: £100 is more than £5.", "more than, structure",
     "“£100 is less then £5.” (wrong word)", instr="Corrigez")
f.ex("B2", "Correction", "Correct: Nobody knows whether the sales will end.", "whether introduit une subordonnée",
     "“Nobody knows if the sales will end or not whether.” (wrong structure)", instr="Corrigez")
f.end_report()

# ---- col 3: image + toolbox + drills ----
ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, painted by Sir Joshua Reynolds in 1772. Johnson's dictionary fixed English words — and this page fixes yours.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX　Boîte à outils", [
    ("A2 — “A bargain is a good price.” Une bonne affaire, c'est un bon prix.", "serif", False, INK, 21.5, 1.42),
    ("B1 — “£100 is more than £5.” 100 livres, c'est plus que 5 livres.", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If you buy early, you will save money.” Acheter tôt, c'est économiser.", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER　Courrier", 25)
v7.para("VOL.4 promised real letters from VOL.5. No letters arrived by press time. This page keeps the promise open: send your letter, your three sentences, or your five-sentence film review to the newsroom. Real letters, with your name and city only if you give them, will appear here from VOL.6.", 22)
v7.para("Le VOL.4 l'avait promis : à partir du VOL.5, nous publions les vraies lettres des lecteurs. Aucune lettre n'était arrivée au moment de mettre sous presse — la promesse reste valable : envoyez votre lettre, vos trois phrases ou votre critique de film en cinq phrases à la rédaction. Les vraies lettres paraîtront à partir du VOL.6, avec votre nom et votre ville seulement si vous l'acceptez.", 20, "sans", False, GREY, 1.4, 2)
v7.head("AN EXAMPLE LETTER　Exemple", 24)  # W47 fr precedent: 25->24, HEAD TOO WIDE at 25
v7.para("This letter is written by the editor, only to show the shape. It is not a reader's letter. No name and no city are given, because no real letter has arrived yet.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Black Friday story with my class. We checked the prices together — £100, 5p, 88%. My question: is a bargain still a bargain if I buy two? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.para("Cette lettre a été écrite par la rédaction, seulement pour montrer la forme. Ce n'est pas une lettre de lecteur. Ni nom ni ville n'y figurent, car aucune vraie lettre n'est encore arrivée.", 20, "sans", False, GREY, 1.4, 2)
v7.head("NEXT WEEK　Aperçu du VOL.6", 25)
v7.para("Cyber Monday and the first week of December: the jungle final, the Strictly semi-final, the first Nations Championship final — and your letters, the first real ones.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
