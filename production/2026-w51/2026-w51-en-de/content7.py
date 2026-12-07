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
f.gloss("verdict = das Urteil eines Gerichts; guilty = das Gericht sagt, du hast es getan.")
f.para("verdict = the decision of a court or a commission. “The commission found City guilty.” = the commission decided City did it.", 23.5)
f.para("A2: “The verdict is 958 pages long.” A verdict ends the argument — or starts the appeal.", 23.5)
f.para("Try it: verdict / guilty / appeal — “City say the verdict is unsafe. They will appeal.”", 23.5)

f.head("WORDS　B1　breach", 28)
f.gloss("breach = ein Einbruch in ein Computersystem; to breach = einbrechen.")
f.para("breach = a break-in to a computer system. “Hackers breached the database.” = hackers broke into the database.", 23.5)
f.para("B1: “About 14 million records were in the database.” With computers, use breach: a data breach, to breach a system.", 23.5)
f.para("Try it: “Change your password after a breach.”", 23.5)

f.head("GRAMMAR　A2　have done", 28)
f.gloss("present perfect = has/have + Partizip Perfekt. Für Nachrichten, die jetzt wichtig sind.")
f.para("Meta has removed 1,536,000 accounts. Littler has won two titles. The shortlist has come out. (Present perfect — it happened, and it matters now.)", 23.5)
f.para("Rule: has/have + past participle. “Meta has removed the accounts.” “The shortlist has come out.” Question: “Has the winner been announced?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("past simple = wann es passiert ist; present perfect = es ist passiert, und es ist jetzt wichtig.")
f.para("Buffett died on December 1. (Past simple — finished, with a date.) Buffett has died. (Present perfect — the news, no date.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “Woolworths disclosed the breach on December 4.” “Woolworths has disclosed a breach.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive = be + Partizip Perfekt. Wenn der Handelnde nicht wichtig ist.")
f.para("City were found guilty of 114 charges. The winner will be announced on Sunday. The accounts were removed by Meta. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “The commission found City guilty.” → “City were found guilty.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional = if + einfache Vergangenheit, would + Verb. Für vorgestellte Dinge.")
f.para("If England won in Adelaide, the series would stay alive. If the Bank raised rates, mortgages would cost more. If = imagine this, then that.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("Goldene Sätze (die eigenen Worte der Zeitung) — lerne sie, dann kannst du auch so schreiben.")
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
    f.para(f"“{en}”", 23.5, "serif", False, INK, 1.22, 2)
    f.para(f"—— From page {src.replace('P', '')} of this issue.", 19, "sans", False, GREY, 1.3, 2)
f.head("THE DRILLS", 28)
f.bridge("Setze ein: verdict / Christmas / films / Adelaide / phone / mortgage / would / were.")
f.ex("A2", "Goldenen Satz vervollständigen", "verdict", "verdict = das Urteil eines Gerichts",
     "“The ___ is 958 pages long.”", instr="Einsetzen")
f.ex("B1", "Goldenen Satz vervollständigen", "Christmas", "Christmas = 25. Dezember",
     "“Schools break up on Friday — and ___ begins.”", instr="Einsetzen")
f.ex("A2", "Goldenen Satz vervollständigen", "films", "films = im Kino",
     "“Two ___, two days — and one very busy cinema.”", instr="Einsetzen")
f.ex("B1", "Goldenen Satz vervollständigen", "Adelaide", "Adelaide = der dritte Test",
     "“England must win in ___ — or the Ashes stay in Australia.”", instr="Einsetzen")
f.ex("B1", "Goldenen Satz vervollständigen", "phone", "phone = das Ding in deiner Tasche",
     "“A ban can close an account. It cannot close a ___.”", instr="Einsetzen")
f.ex("B2", "Goldenen Satz vervollständigen", "mortgage", "mortgage = der Kredit für ein Haus",
     "“A rate rise is not only a number. It is a ___.”", instr="Einsetzen")
f.ex("B2", "Bedingungssatz", "would", "would + verb",
     "If England won in Adelaide, the series ___ stay alive.", instr="Einsetzen")
f.ex("B2", "Passiv", "were", "were found = das Passiv",
     "City ___ found guilty of 114 charges.", instr="Einsetzen")
f.head("ERROR CLINIC", 28)
f.ex("A2", "Fehler korrigieren", "Correct: The verdict is 958 pages long.", "verdict steht mit is",
     "“The verdict are 958 pages.” (wrong verb)", instr="Korrigieren")
f.ex("A2", "Fehler korrigieren", "Correct: City were found guilty.", "City mit were (brit. Plural)",
     "“City was found guilty.” (wrong verb)", instr="Korrigieren")
f.ex("B1", "Fehler korrigieren", "Correct: 14 million records were taken.", "records steht mit were",
     "“14 million records was taken.” (wrong verb)", instr="Korrigieren")
f.ex("B2", "Fehler korrigieren", "Correct: If England won in Adelaide, the series would stay alive.", "Vorgestelltes: einfache Vergangenheit",
     "“If England win in Adelaide, the series would stay alive.” (wrong tense)", instr="Korrigieren")
f.end_report()

# ---- col 3: image + toolbox + drills ----
ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, gemalt von Sir Joshua Reynolds im Jahr 1772. Johnson schrieb das erste große englische Wörterbuch — und diese Seite bringt deine Verben in Ordnung.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX", [
    ("A2 — “The verdict is 958 pages long.”", "serif", False, INK, 21.5, 1.42),
    ("B1 — “14 million records were taken.”", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If England won in Adelaide, the series would stay alive.”", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER", 25)
v7.para("VOL.7 hat echte Leserbriefe ab VOL.8 versprochen. Bis zum Redaktionsschluss ist kein Brief angekommen. Diese Seite hält das Versprechen offen: Schicke deinen Brief, deine drei Sätze oder deine Fünf-Sätze-Filmkritik an die Redaktion. Echte Briefe, nur mit deinem Namen und deiner Stadt, wenn du sie angibst, erscheinen hier ab VOL.9.", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("Diesen Brief hat die Redaktion geschrieben, nur um die Form zu zeigen. Es ist kein Leserbrief. Es stehen kein Name und keine Stadt dabei, weil noch kein echter Brief angekommen ist.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Woolworths story with my class. We talked about the numbers together — 14 million records, 4%, £2,166. My question: if a password is not in the database, is my account safe? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.9", 25)
v7.para("The winter solstice on Monday, Christmas Day on Friday, the Harry Potter series on Christmas Day too — and the darts final on Sunday, January 3. See you in VOL.9.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
