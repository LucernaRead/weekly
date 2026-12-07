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

f.head("WORDS　A2　verdict", 28)
f.gloss("verdict = de beslissing van een rechtbank; guilty = de rechtbank zegt dat je het gedaan hebt.")
f.para("verdict = the decision of a court or a commission. “The commission found City guilty.” = the commission decided City did it.", 23.5)
f.para("A2: “The verdict is 958 pages long.” A verdict ends the argument — or starts the appeal.", 23.5)
f.para("Try it: verdict / guilty / appeal — “City say the verdict is unsafe. They will appeal.”", 23.5)

f.head("WORDS　B1　breach", 28)
f.gloss("breach = een inbraak in een computersysteem; to breach = inbreken.")
f.para("breach = a break-in to a computer system. “Hackers breached the database.” = hackers broke into the database.", 23.5)
f.para("B1: “About 14 million records were in the database.” With computers, use breach: a data breach, to breach a system.", 23.5)
f.para("Try it: “Change your password after a breach.”", 23.5)

f.head("GRAMMAR　A2　have done", 28)
f.gloss("present perfect = has/have + voltooid deelwoord. Gebruik het voor nieuws dat er nu toe doet.")
f.para("Meta has removed 1,536,000 accounts. Littler has won two titles. The shortlist has come out. (Present perfect — it happened, and it matters now.)", 23.5)
f.para("Rule: has/have + past participle. “Meta has removed the accounts.” “The shortlist has come out.” Question: “Has the winner been announced?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("past simple = wanneer het gebeurde; present perfect = het is gebeurd en het is nu nog belangrijk.")
f.para("Buffett died on December 1. (Past simple — finished, with a date.) Buffett has died. (Present perfect — the news, no date.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “Woolworths disclosed the breach on December 4.” “Woolworths has disclosed a breach.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive = be + voltooid deelwoord. Gebruik het als de dader er niet toe doet.")
f.para("City were found guilty of 114 charges. The winner will be announced on Sunday. The accounts were removed by Meta. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “The commission found City guilty.” → “City were found guilty.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional = if + past simple, would + werkwoord. Gebruik het voor ingebeelde dingen.")
f.para("If England won in Adelaide, the series would stay alive. If the Bank raised rates, mortgages would cost more. If = imagine this, then that.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("Gouden zinnen (de eigen woorden van de krant) — leer ze, dan kun je ook zo schrijven.")
gold = [
    ("Guilty on 114 charges — and the verdict is 958 pages long.", "P1"),
    ("Schools break up on Friday — and Christmas begins.", "P2"),
    ("Two films, two days — and one very busy cinema.", "P3"),
    ("England must win in Adelaide — or the Ashes stay in Australia.", "P4"),
    ("A ban can close an account. It cannot close a phone.", "P5"),
    ("Fourteen million names. One database. No passwords.", "P6"),
    ("A rate rise is not only a number. It is a mortgage.", "P6"),
    ("The race is open — and the songs are already playing.", "P3"),
]
for en, src in gold:
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.32, 2)
    f.para(f"—— From page {src.replace('P', '')} of this issue.", 19, "sans", False, GREY, 1.30, 2)
f.head("THE DRILLS", 28)
f.bridge("Vul de gaten in met: verdict / Christmas / films / Adelaide / phone / mortgage / would / were.")
f.ex("A2", "Vul de gouden zin in", "verdict", "verdict = de beslissing van een rechtbank",
     "“The ___ is 958 pages long.”", instr="Invullen")
f.ex("B1", "Vul de gouden zin in", "Christmas", "Christmas = 25 december",
     "“Schools break up on Friday — and ___ begins.”", instr="Invullen")
f.ex("A2", "Vul de gouden zin in", "films", "films = in de bioscoop",
     "“Two ___, two days — and one very busy cinema.”", instr="Invullen")
f.ex("B1", "Vul de gouden zin in", "Adelaide", "Adelaide = de derde Test",
     "“England must win in ___ — or the Ashes stay in Australia.”", instr="Invullen")
f.ex("B1", "Vul de gouden zin in", "phone", "phone = het ding in je zak",
     "“A ban can close an account. It cannot close a ___.”", instr="Invullen")
f.ex("B2", "Vul de gouden zin in", "mortgage", "mortgage = de lening voor een huis",
     "“A rate rise is not only a number. It is a ___.”", instr="Invullen")
f.ex("B2", "Voorwaardelijke wijs", "would", "would + verb",
     "If England won in Adelaide, the series ___ stay alive.", instr="Invullen")
f.ex("B2", "Lijdende vorm", "were", "were found = de lijdende vorm",
     "City ___ found guilty of 114 charges.", instr="Invullen")
f.head("ERROR CLINIC", 28)
f.ex("A2", "Verbeter de fout", "Correct: The verdict is 958 pages long.", "verdict hoort bij is",
     "“The verdict are 958 pages.” (wrong verb)", instr="Verbeter het")
f.ex("A2", "Verbeter de fout", "Correct: City were found guilty.", "City hoort bij were (Brits meervoud)",
     "“City was found guilty.” (wrong verb)", instr="Verbeter het")
f.ex("B1", "Verbeter de fout", "Correct: 14 million records were taken.", "records hoort bij were",
     "“14 million records was taken.” (wrong verb)", instr="Verbeter het")
f.ex("B2", "Verbeter de fout", "Correct: If England won in Adelaide, the series would stay alive.", "ingebeelde dingen staan in de past simple",
     "“If England win in Adelaide, the series would stay alive.” (wrong tense)", instr="Verbeter het")
f.end_report()

# ---- col 3: image + toolbox + drills ----
ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, painted by Sir Joshua Reynolds in 1772. Johnson wrote the first great English dictionary — and this page sorts out your verbs.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX", [
    ("A2 — “The verdict is 958 pages long.”", "serif", False, INK, 21.5, 1.42),
    ("B1 — “14 million records were taken.”", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If England won in Adelaide, the series would stay alive.”", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER", 25)
v7.para("VOL.7 beloofde echte brieven vanaf VOL.8. Tot de deadline zijn er geen brieven binnengekomen. De belofte blijft staan: stuur je brief, je drie zinnen of je filmrecensie van vijf zinnen naar de redactie. Echte brieven verschijnen hier vanaf VOL.9 — met je naam en plaats alleen als je die opgeeft.", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("Deze brief is door de redactie geschreven, alleen om de vorm te laten zien. Het is geen lezersbrief. Er staan geen naam en geen plaats bij, omdat er nog geen echte brief is binnengekomen.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Woolworths story with my class. We talked about the numbers together — 14 million records, 4%, £2,166. My question: if a password is not in the database, is my account safe? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.9", 25)
v7.para("The winter solstice on Monday, Christmas Day on Friday, the Harry Potter series on Christmas Day too — and the darts final on Sunday, January 3. See you in VOL.9.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
