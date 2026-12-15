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

f.head("WORDS　A2　fixture", 28)
f.gloss("fixture = een wedstrijd in de lijst; Boxing Day = 26 december.")
f.para("fixture = a match in the list. “Seven fixtures fill Boxing Day.” = seven matches are played on December 26.", 23.5)
f.para("A2: “The first fixture is at 12:30.” A fixture is a date with a game on it.", 23.5)
f.para("Try it: fixture / match / game — “Our next fixture is on Sunday.”", 23.5)

f.head("WORDS　B1　blackout", 28)
f.gloss("blackout = geen live voetbal op de Britse televisie op zaterdagmiddag.")
f.para("blackout = a time with no live football on television. “The 3 p.m. matches are under the blackout.”", 23.5)
f.para("B1: “The blackout protects the stadiums.” The word also means a time with no electric light — but in football, it means no live television.", 23.5)
f.para("Try it: “The evening match is not under the blackout.”", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will + werkwoord = de toekomst: beloften, plannen en dingen die zullen gebeuren.")
f.para("The days will get longer. The winner will be announced on Christmas Day. The yachts will sail to Hobart. (Will — it has not happened yet.)", 23.5)
f.para("Rule: will + verb. “The sun will rise at 8:09.” Question: “Will it snow on Christmas Day?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("past simple = wanneer het gebeurde; present perfect = het is gebeurd en het is nu belangrijk.")
f.para("Wham! were Christmas Number One in 2024. (Past simple — finished, with a date.) The songs have come back. (Present perfect — the news, no date.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “The team was named on December 7.” “The team has been named.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive = be + voltooid deelwoord. Gebruik het als het er niet toe doet wie het doet.")
f.para("Seven matches are played on Boxing Day. The winner will be announced at lunchtime. The holiday is moved to Monday. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “They play seven matches.” → “Seven matches are played.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional = if + past simple, would + werkwoord. Gebruik het voor denkbeeldige dingen.")
f.para("If Boxing Day were in summer, the stadiums would be warm. If every match were on television, the seats would empty. If = imagine this, then that.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("Gouden zinnen (de eigen woorden van het blad) \u2014 leer ze, dan kun jij ook zo schrijven.")
gold = [
    ("One day, four countries, four sports.", "P1"),
    ("The shortest day is not the end of the light.", "P2"),
    ("Two episodes arrive with Christmas morning.", "P3"),
    ("A Christmas song can come back every year.", "P3"),
    ("Seven matches. One Saturday. A full house.", "P4"),
    ("Young players, far from home, play for their country.", "P5"),
    ("In December, the same date can mean winter and summer.", "P6"),
    ("Leftovers for lunch, sport all afternoon.", "P1"),
]
for en, src in gold:
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.42, 2)
    f.para(f"\u2014\u2014 Van pagina {src.replace('P', '')} van dit nummer.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("Vul de gaten in met: countries / light / episodes / song / Saturday / country / summer / leftovers.")
f.ex("A2", "Vul de gouden zin in", "countries", "countries = landen",
     "“One day, four ___, four sports.”", instr="Invullen")
f.ex("B1", "Vul de gouden zin in", "light", "light = het tegenovergestelde van donker",
     "“The shortest day is not the end of the ___.”", instr="Invullen")
f.ex("A2", "Vul de gouden zin in", "episodes", "episodes = delen van een serie",
     "“Two ___ arrive with Christmas morning.”", instr="Invullen")
f.ex("B1", "Vul de gouden zin in", "song", "song = muziek met woorden",
     "“A Christmas ___ can come back every year.”", instr="Invullen")
f.ex("B1", "Vul de gouden zin in", "Saturday", "Saturday = 26 december",
     "“Seven matches. One ___. A full house.”", instr="Invullen")
f.ex("B2", "Vul de gouden zin in", "summer", "summer = het warme seizoen",
     "“In December, the same date can mean winter and ___.”", instr="Invullen")
f.ex("A2", "Vul de gouden zin in", "country", "je land",
     "“Young players, far from home, play for their ___.”", instr="Invullen")
f.ex("A2", "Vul de gouden zin in", "leftovers", "leftovers = eten dat over is van het diner",
     "“___ for lunch, sport all afternoon.”", instr="Invullen")
f.head("ERROR CLINIC", 28)
f.ex("A2", "Verbeter de fout", "Correct: Seven matches are played on Boxing Day.", "matches hoort bij are",
     "“Seven matches is played on Boxing Day.” (verkeerd werkwoord)", instr="Verbeter het")
f.ex("A2", "Verbeter de fout", "Correct: Boxing Day is on Saturday.", "Boxing Day hoort bij is",
     "“Boxing Day are on Saturday.” (verkeerd werkwoord)", instr="Verbeter het")
f.ex("B1", "Verbeter de fout", "Correct: The yachts sail to Hobart.", "yachts hoort bij sail",
     "“The yachts sails to Hobart.” (verkeerd werkwoord)", instr="Verbeter het")
f.ex("B2", "Verbeter de fout", "Correct: If Boxing Day were in summer, the stadiums would be warm.", "denkbeeldige dingen: past simple",
     "“If Boxing Day is in summer, the stadiums would be warm.” (verkeerde tijd)", instr="Verbeter het")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, geschilderd door Sir Joshua Reynolds in 1772. Johnson schreef het eerste grote Engelse woordenboek \u2014 en deze pagina zet je werkwoorden op orde.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX", [
    ("A2 — “Seven fixtures fill Boxing Day.”", "serif", False, INK, 21.5, 1.42),
    ("B1 — “The blackout protects the stadiums.”", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If Boxing Day were in summer, the stadiums would be warm.”", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER", 25)
v7.para("VOL.8 beloofde echte brieven vanaf VOL.9. Er kwamen geen brieven binnen voor het ter perse gaan. Deze pagina houdt de belofte open: stuur je brief, je drie zinnen of je recensie van vijf zinnen naar de redactie. Echte brieven, met je naam en stad alleen als je die geeft, verschijnen hier vanaf VOL.10.", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("Deze brief is door de redactie geschreven, alleen om de vorm te laten zien. Het is geen brief van een lezer. Er staan geen naam en geen stad bij, omdat er nog geen echte brief is binnengekomen.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Boxing Day story with my class. We talked about the numbers together — seven matches, 628 nautical miles, 7 hours 49 minutes of daylight. My question: why is December 26 called Boxing Day? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.10", 25)
v7.para("New Year's Eve on Thursday, December 31, the darts final on Sunday, January 3, the Boxing Day results in full — and your letters. See you in VOL.10.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
