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
f.gloss("countdown = die letzten Sekunden vor Mitternacht; New Year's Eve = der 31. Dezember.")
f.para("countdown = the last seconds before midnight. “Ten, nine, eight... the countdown begins.”", 23.5)
f.para("A2: “Four cities count down to midnight.” A countdown ends at zero — and the year turns.", 23.5)
f.para("Try it: countdown / midnight / fireworks — “The countdown ends with fireworks.”", 23.5)

f.head("WORDS　B1　resolution", 28)
f.gloss("resolution = ein Versprechen an dich selbst für das neue Jahr.")
f.para("resolution = a promise to yourself. “My resolution is to read English every day.”", 23.5)
f.para("B1: “Will you keep your resolution?” Keep a resolution = do what you promised. Break it = stop.", 23.5)
f.para("Try it: “A small resolution is a good resolution.”", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will + Verb = die Zukunft: Versprechen, Pläne und Dinge, die passieren werden.")
f.para("The fireworks will light the castle. The parade will start at 1 p.m. I will read English every day. (Will — it has not happened yet.)", 23.5)
f.para("Rule: will + verb. “In Gisborne on January 1, the sun will rise at 5:46.” Question: “Will you keep your resolution?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("past simple = wann es passiert ist; present perfect = es ist passiert, und es ist jetzt wichtig.")
f.para("On 29 December, the procession walked through the Old Town. (Past simple — finished, with a date.) English has changed. (Present perfect — it matters now.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “The swim began in 1920.” “The swim has run since 1920.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive = be + Partizip Perfekt. Nimm es, wenn der Handelnde nicht wichtig ist.")
f.para("Three matches are played on Tuesday. The list is published in The Gazette. The holiday is moved to Monday. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “They play three matches.” → “Three matches are played.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional = if + einfache Vergangenheit, would + Verb. Für vorgestellte Dinge.")
f.para("If New Year were in summer everywhere, the swimmers would be warm. If every match were on television, the seats would empty. If = imagine this, then that.", 23.5)

f.para("Try it: “If the parade were in summer, the dancers would be warm.” “If I were in Edinburgh, I would carry a torch.” Imagined things, real English.")
f.head("WORDS　B2　service", 28)
f.gloss("service = Arbeit für andere Menschen, über lange Zeit.")
f.para("service = work for other people. “Twenty years of service” is the honours list in four words. The word also means help in a shop or restaurant — but on page 6, it means a life of small work, thanked in public.", 23.5)
f.para("Try it: “Her service to the town lasted thirty years.” Duration is the point: service is measured in years, not moments.", 23.5)
f.head("GOLDEN SENTENCES", 28)
f.bridge("Goldene Sätze (die eigenen Worte der Zeitung) — lerne sie, dann kannst du auch so schreiben.")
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
    f.para(f"—— Von Seite {src.replace('P', '')} dieser Ausgabe.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("Setze ein: midnights / page / fire / rounds / year / code / times / capitals.")
f.ex("A2", "Goldenen Satz vervollständigen", "midnights", "midnights = Mitternacht",
     "“One night, four ___.”", instr="Einsetzen")
f.ex("B1", "Goldenen Satz vervollständigen", "page", "page = eine Seite Papier",
     "“A new year, a clean ___.”", instr="Einsetzen")
f.ex("A2", "Goldenen Satz vervollständigen", "fire", "fire = Flammen und Licht",
     "“Four days of ___, then the light comes back.”", instr="Einsetzen")
f.ex("B1", "Goldenen Satz vervollständigen", "rounds", "rounds = Spielrunden",
     "“Three ___ in six days.”", instr="Einsetzen")
f.ex("B1", "Goldenen Satz vervollständigen", "year", "year = zwölf Monate",
     "“The ___ turns, and all of them start again.”", instr="Einsetzen")
f.ex("B2", "Goldenen Satz vervollständigen", "code", "code = Buchstaben mit Bedeutung",
     "“The ___ is not hard. The country is in the details.”", instr="Einsetzen")
f.ex("A2", "Goldenen Satz vervollständigen", "times", "times = vier Mitternächte",
     "“Happy New Year — four ___.”", instr="Einsetzen")
f.ex("A2", "Goldenen Satz vervollständigen", "capitals", "capitals = Hauptstädte",
     "“Two ___, two ways to say the same thing.”", instr="Einsetzen")
f.head("ERROR CLINIC", 28)
f.ex("A2", "Fehler korrigieren", "Correct: Three matches are played on Tuesday.", "matches steht mit are",
     "“Three matches is played on Tuesday.” (wrong verb)", instr="Korrigieren")
f.ex("A2", "Fehler korrigieren", "Correct: New Year's Eve is on Thursday.", "New Year's Eve steht mit is",
     "“New Year's Eve are on Thursday.” (wrong verb)", instr="Korrigieren")
f.ex("B1", "Fehler korrigieren", "Correct: The fireworks light the castle.", "fireworks steht mit light",
     "“The fireworks lights the castle.” (wrong verb)", instr="Korrigieren")
f.ex("B2", "Fehler korrigieren", "Correct: If New Year were in summer, the swimmers would be warm.", "Vorgestelltes: einfache Vergangenheit",
     "“If New Year is in summer, the swimmers would be warm.” (wrong tense)", instr="Korrigieren")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, gemalt von Sir Joshua Reynolds, um 1772. Johnson schrieb das erste große englische Wörterbuch — und diese Seite bringt deine Verben in Ordnung.",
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
v7.para("VOL.9 hat echte Leserbriefe ab VOL.10 versprochen. Bis zum Redaktionsschluss ist kein Brief angekommen. Diese Seite hält das Versprechen offen: Schicke deinen Brief, deine drei Sätze oder deine Fünf-Sätze-Kritik an die Redaktion. Echte Briefe, nur mit deinem Namen und deiner Stadt, wenn du sie angibst, erscheinen hier ab VOL.11.", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("Diesen Brief hat die Redaktion geschrieben, nur um die Form zu zeigen. Es ist kein Leserbrief. Es stehen kein Name und keine Stadt dabei, weil noch kein echter Brief angekommen ist.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the four midnights story with my class. We talked about the numbers together — four cities, 31 days, 60 hours of rest. My question: why is January 2 a holiday in Scotland? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.11", 25)
v7.para("The Sydney Pink Test from Monday, January 4, the World Junior medal games on Tuesday, January 5, the darts final result — and your letters. See you in VOL.11.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
