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
f.gloss("countdown = les dernières secondes avant minuit ; New Year’s Eve = le 31 décembre.")
f.para("countdown = the last seconds before midnight. “Ten, nine, eight... the countdown begins.”", 23.5)
f.para("A2: “Four cities count down to midnight.” A countdown ends at zero — and the year turns.", 23.5)
f.para("Try it: countdown / midnight / fireworks — “The countdown ends with fireworks.”", 23.5)

f.head("WORDS　B1　resolution", 28)
f.gloss("resolution = une promesse que tu te fais pour la nouvelle année.")
f.para("resolution = a promise to yourself. “My resolution is to read English every day.”", 23.5)
f.para("B1: “Will you keep your resolution?” Keep a resolution = do what you promised. Break it = stop.", 23.5)
f.para("Try it: “A small resolution is a good resolution.”", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will + verbe = le futur : promesses, projets et choses qui vont arriver.")
f.para("The fireworks will light the castle. The parade will start at 1 p.m. I will read English every day. (Will — it has not happened yet.)", 23.5)
f.para("Rule: will + verb. “In Gisborne on January 1, the sun will rise at 5:46.” Question: “Will you keep your resolution?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("past simple = quand c’est arrivé ; present perfect = c’est arrivé, et c’est important maintenant.")
f.para("On 29 December, the procession walked through the Old Town. (Past simple — finished, with a date.) English has changed. (Present perfect — it matters now.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “The swim began in 1920.” “The swim has run since 1920.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive = be + participe passé. Utilise-le quand celui qui agit n’a pas d’importance.")
f.para("Three matches are played on Tuesday. The list is published in The Gazette. The holiday is moved to Monday. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “They play three matches.” → “Three matches are played.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional = if + past simple, would + verbe. Pour les choses imaginées.")
f.para("If New Year were in summer everywhere, the swimmers would be warm. If every match were on television, the seats would empty. If = imagine this, then that.", 23.5)

f.para("Try it: “If the parade were in summer, the dancers would be warm.” “If I were in Edinburgh, I would carry a torch.” Imagined things, real English.")
f.head("WORDS　B2　service", 28)
f.gloss("service = le travail pour les autres, pendant longtemps.")
f.para("service = work for other people. “Twenty years of service” is the honours list in four words. The word also means help in a shop or restaurant — but on page 6, it means a life of small work, thanked in public.", 23.5)
f.para("Try it: “Her service to the town lasted thirty years.” Duration is the point: service is measured in years, not moments.", 23.5)
f.head("GOLDEN SENTENCES", 28)
f.bridge("Phrases en or (les propres mots du journal) — apprends-les, et tu pourras écrire comme ça aussi.")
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
    f.para(f"—— De la page {src.replace('P', '')} de ce numéro.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("Complète avec : midnights / page / fire / rounds / year / code / times / capitals.")
f.ex("A2", "Compléter la phrase en or", "midnights", "midnights = minuit",
     "“One night, four ___.”", instr="Complète")
f.ex("B1", "Compléter la phrase en or", "page", "page = un côté de papier",
     "“A new year, a clean ___.”", instr="Complète")
f.ex("A2", "Compléter la phrase en or", "fire", "fire = flammes et lumière",
     "“Four days of ___, then the light comes back.”", instr="Complète")
f.ex("B1", "Compléter la phrase en or", "rounds", "rounds = des tours de matches",
     "“Three ___ in six days.”", instr="Complète")
f.ex("B1", "Compléter la phrase en or", "year", "year = douze mois",
     "“The ___ turns, and all of them start again.”", instr="Complète")
f.ex("B2", "Compléter la phrase en or", "code", "code = des lettres avec un sens",
     "“The ___ is not hard. The country is in the details.”", instr="Complète")
f.ex("A2", "Compléter la phrase en or", "times", "times = quatre minuits",
     "“Happy New Year — four ___.”", instr="Complète")
f.ex("A2", "Compléter la phrase en or", "capitals", "capitals = les villes principales",
     "“Two ___, two ways to say the same thing.”", instr="Complète")
f.head("ERROR CLINIC", 28)
f.ex("A2", "Corriger l’erreur", "Correct: Three matches are played on Tuesday.", "matches va avec are",
     "“Three matches is played on Tuesday.” (wrong verb)", instr="Corrige")
f.ex("A2", "Corriger l’erreur", "Correct: New Year's Eve is on Thursday.", "New Year’s Eve va avec is",
     "“New Year's Eve are on Thursday.” (wrong verb)", instr="Corrige")
f.ex("B1", "Corriger l’erreur", "Correct: The fireworks light the castle.", "fireworks va avec light",
     "“The fireworks lights the castle.” (wrong verb)", instr="Corrige")
f.ex("B2", "Corriger l’erreur", "Correct: If New Year were in summer, the swimmers would be warm.", "l’imaginé : past simple",
     "“If New Year is in summer, the swimmers would be warm.” (wrong tense)", instr="Corrige")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, peint par Sir Joshua Reynolds, vers 1772. Johnson a écrit le premier grand dictionnaire anglais — et cette page met tes verbes en ordre.",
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
v7.para("VOL.9 avait promis de vraies lettres dès VOL.10. Aucune lettre n’est arrivée avant la mise sous presse. Cette page garde la promesse ouverte : envoie ta lettre, tes trois phrases ou ta critique en cinq phrases à la rédaction. De vraies lettres, avec ton nom et ta ville seulement si tu les donnes, paraîtront ici dès VOL.11.", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("Cette lettre est écrite par la rédaction, seulement pour montrer la forme. Ce n’est pas une lettre de lecteur. Aucun nom et aucune ville ne sont donnés, parce qu’aucune vraie lettre n’est encore arrivée.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the four midnights story with my class. We talked about the numbers together — four cities, 31 days, 60 hours of rest. My question: why is January 2 a holiday in Scotland? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.11", 25)
v7.para("The Sydney Pink Test from Monday, January 4, the World Junior medal games on Tuesday, January 5, the darts final result — and your letters. See you in VOL.11.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
