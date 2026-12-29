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
f.gloss("term = die Schulzeit zwischen den Ferien; the spring term = Januar bis Ostern.")
f.para("term = the school season between holidays. “The spring term begins on Monday.”", 23.5)
f.para("A2: “Back to school!” A term begins, and so do we — the sentence is the plan.", 23.5)
f.para("Try it: term / school / Monday — “The term begins on Monday.”", 23.5)

f.head("WORDS　B1　tie", 28)
f.gloss("tie = ein Pokalspiel im Fußball; ein Mannschaftsspiel im Tennis.")
f.para("tie = one match that decides who goes on. “Bradford play Arsenal in a cup tie.”", 23.5)
f.para("B1: “Win two matches, win the tie.” In tennis, a tie is three matches together.", 23.5)
f.para("Try it: “Thirty-two ties, one cup.”", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will + Verb = die Zukunft: Versprechen, Pläne und Dinge, die passieren werden.")
f.para("The tree will come down on Tuesday. The crowd will wear pink on Wednesday. I will read English every day. (Will — it has not happened yet.)", 23.5)
f.para("Rule: will + verb. “On Sunday, January 10, the final will begin at 5:30.” Question: “Will you keep your resolution?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("past simple = wann es passiert ist; present perfect = es ist passiert, und es ist jetzt wichtig.")
f.para("On 26 December, Canada beat Switzerland 7-3. (Past simple — finished, with a date.) Wham! has won three times. (Present perfect — it matters now.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “The song won in 2026.” “The song has won three times.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive = be + Partizip Perfekt. Nimm es, wenn der Handelnde nicht wichtig ist.")
f.para("Thirty-two ties are played this weekend. The list is published in The Gazette. Gold is won on Tuesday. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “They play thirty-two ties.” → “Thirty-two ties are played.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional = if + einfache Vergangenheit, would + Verb. Für vorgestellte Dinge.")
f.para("If January were summer everywhere, the schoolchildren would be warm. If every cup tie were on television, the seats would empty. If = imagine this, then that.", 23.5)

f.para("Try it: “If the festival were in winter, the dancers would be cold.” “If I were in Sydney, I would wear pink.” Imagined things, real English.")
f.head("WORDS　B2　service", 28)
f.gloss("service = Arbeit für andere Menschen, über lange Zeit.")
f.para("service = work for other people. “Twenty years of service” is the honours list in four words, and a cancer nurse's work is service too. The word also means help in a shop — but this week, it means care, thanked in public.", 23.5)
f.para("Try it: “Her service to the town lasted thirty years.” Duration is the point: service is measured in years, not moments.", 23.5)
f.head("GOLDEN SENTENCES", 28)
f.bridge("Goldene Sätze (die eigenen Worte der Zeitung) — lerne sie, dann kannst du auch so schreiben.")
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
    f.para(f"—— Von Seite {src.replace('P', '')} dieser Ausgabe.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("Setze ein: Monday / term / stage / cup / Tuesday / colour / school / tree.")
f.ex("A2", "Goldenen Satz vervollständigen", "Monday", "Monday = der erste Schultag",
     "“The first ___ tells the truth.”", instr="Einsetzen")
f.ex("B1", "Goldenen Satz vervollständigen", "term", "term = Schulzeit",
     "“A ___ begins, and so do we.”", instr="Einsetzen")
f.ex("A2", "Goldenen Satz vervollständigen", "stage", "stage = wo Schauspieler spielen",
     "“Summer is a ___ in Sydney.”", instr="Einsetzen")
f.ex("B1", "Goldenen Satz vervollständigen", "cup", "cup = der FA Cup",
     "“League nights first, then the ___.”", instr="Einsetzen")
f.ex("B1", "Goldenen Satz vervollständigen", "Tuesday", "Tuesday = Goldtag",
     "“Gold is won on ___.”", instr="Einsetzen")
f.ex("B2", "Goldenen Satz vervollständigen", "colour", "colour = Rosa",
     "“Pink is a ___ that works.”", instr="Einsetzen")
f.ex("A2", "Goldenen Satz vervollständigen", "school", "school = wo Kinder lernen",
     "“Back to ___, back to work.”", instr="Einsetzen")
f.ex("A2", "Goldenen Satz vervollständigen", "tree", "tree = der Weihnachtsbaum",
     "“The ___ comes down, the year goes on.”", instr="Einsetzen")
f.head("ERROR CLINIC", 28)
f.ex("A2", "Fehler korrigieren", "Correct: Thirty-two ties are played this weekend.", "ties steht mit are",
     "“Thirty-two ties is played this weekend.” (wrong verb)", instr="Korrigieren")
f.ex("A2", "Fehler korrigieren", "Correct: Twelfth Night is on Tuesday.", "Twelfth Night steht mit is",
     "“Twelfth Night are on Tuesday.” (wrong verb)", instr="Korrigieren")
f.ex("B1", "Fehler korrigieren", "Correct: The crowd wears pink on Wednesday.", "crowd steht mit wears",
     "“The crowd wear pink on Wednesday.” (wrong verb)", instr="Korrigieren")
f.ex("B2", "Fehler korrigieren", "Correct: If January were summer, the children would be warm.", "Vorgestelltes: einfache Vergangenheit",
     "“If January is summer, the children would be warm.” (wrong tense)", instr="Korrigieren")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, gemalt von Sir Joshua Reynolds, um 1772. Johnson schrieb das erste große englische Wörterbuch — und diese Seite bringt deine Verben in Ordnung.",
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
v7.para("VOL.10 hat echte Leserbriefe ab VOL.11 versprochen. Bis zum Redaktionsschluss ist kein Brief angekommen. Diese Seite hält das Versprechen offen: Schicke deinen Brief, deine drei Sätze oder deine Fünf-Sätze-Kritik an die Redaktion. Echte Briefe, nur mit deinem Namen und deiner Stadt, wenn du sie angibst, erscheinen hier ab VOL.12.", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("Diesen Brief hat die Redaktion geschrieben, nur um die Form zu zeigen. Es ist kein Leserbrief. Es stehen kein Name und keine Stadt dabei, weil noch kein echter Brief angekommen ist.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the first Monday story with my class. We talked about the numbers together — 32 ties, 18 countries, 118 runs. My question: why is the Sydney crowd pink? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.12", 25)
v7.para("The Australian Open from Sunday, January 17, the Masters snooker final the same day, the honours names in full — and your letters. See you in VOL.12.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
