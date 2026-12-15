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
f.gloss("fixture = ein Spiel auf der Liste; Boxing Day = der 26. Dezember.")
f.para("fixture = a match in the list. “Seven fixtures fill Boxing Day.” = seven matches are played on December 26.", 23.5)
f.para("A2: “The first fixture is at 12:30.” A fixture is a date with a game on it.", 23.5)
f.para("Try it: fixture / match / game — “Our next fixture is on Sunday.”", 23.5)

f.head("WORDS　B1　blackout", 28)
f.gloss("blackout = kein Live-Fußball im britischen Fernsehen am Samstagnachmittag.")
f.para("blackout = a time with no live football on television. “The 3 p.m. matches are under the blackout.”", 23.5)
f.para("B1: “The blackout protects the stadiums.” The word also means a time with no electric light — but in football, it means no live television.", 23.5)
f.para("Try it: “The evening match is not under the blackout.”", 23.5)

f.head("GRAMMAR　A2　will", 28)
f.gloss("will + Verb = die Zukunft: Versprechen, Pläne und Dinge, die passieren werden.")
f.para("The days will get longer. The winner will be announced on Christmas Day. The yachts will sail to Hobart. (Will — it has not happened yet.)", 23.5)
f.para("Rule: will + verb. “The sun will rise at 8:09.” Question: “Will it snow on Christmas Day?”", 23.5)

f.head("GRAMMAR　B1　two tenses", 28)
f.gloss("past simple = wann es passiert ist; present perfect = es ist passiert, und es ist jetzt wichtig.")
f.para("Wham! were Christmas Number One in 2024. (Past simple — finished, with a date.) The songs have come back. (Present perfect — the news, no date.)", 23.5)
f.para("Rule: past simple = when it happened. Present perfect = it happened, and it matters now. “The team was named on December 7.” “The team has been named.”", 23.5)

f.head("GRAMMAR　B2　the passive", 28)
f.gloss("the passive = be + Partizip Perfekt. Nimm es, wenn der Handelnde nicht wichtig ist.")
f.para("Seven matches are played on Boxing Day. The winner will be announced at lunchtime. The holiday is moved to Monday. The passive puts the thing first — not the person who did it.", 23.5)
f.para("Rule: be + past participle. “They play seven matches.” → “Seven matches are played.” Use the passive when the doer does not matter.", 23.5)

f.head("GRAMMAR　B2　if + would", 28)
f.gloss("second conditional = if + einfache Vergangenheit, would + Verb. Für vorgestellte Dinge.")
f.para("If Boxing Day were in summer, the stadiums would be warm. If every match were on television, the seats would empty. If = imagine this, then that.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("Goldene Sätze (die eigenen Worte der Zeitung) — lerne sie, dann kannst du auch so schreiben.")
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
    f.para(f"—— Von Seite {src.replace('P', '')} dieser Ausgabe.", 19, "sans", False, GREY, 1.4, 2)
f.head("THE DRILLS", 28)
f.bridge("Setze ein: countries / light / episodes / song / Saturday / country / summer / leftovers.")
f.ex("A2", "Goldenen Satz vervollständigen", "countries", "countries = Länder",
     "“One day, four ___, four sports.”", instr="Einsetzen")
f.ex("B1", "Goldenen Satz vervollständigen", "light", "light = das Gegenteil von dunkel",
     "“The shortest day is not the end of the ___.”", instr="Einsetzen")
f.ex("A2", "Goldenen Satz vervollständigen", "episodes", "episodes = Teile einer Serie",
     "“Two ___ arrive with Christmas morning.”", instr="Einsetzen")
f.ex("B1", "Goldenen Satz vervollständigen", "song", "song = Musik mit Worten",
     "“A Christmas ___ can come back every year.”", instr="Einsetzen")
f.ex("B1", "Goldenen Satz vervollständigen", "Saturday", "Saturday = der 26. Dezember",
     "“Seven matches. One ___. A full house.”", instr="Einsetzen")
f.ex("B2", "Goldenen Satz vervollständigen", "summer", "summer = die heiße Jahreszeit",
     "“In December, the same date can mean winter and ___.”", instr="Einsetzen")
f.ex("A2", "Goldenen Satz vervollständigen", "country", "dein Land",
     "“Young players, far from home, play for their ___.”", instr="Einsetzen")
f.ex("A2", "Goldenen Satz vervollständigen", "leftovers", "leftovers = Reste vom Essen",
     "“___ for lunch, sport all afternoon.”", instr="Einsetzen")
f.head("ERROR CLINIC", 28)
f.ex("A2", "Fehler korrigieren", "Correct: Seven matches are played on Boxing Day.", "matches steht mit are",
     "“Seven matches is played on Boxing Day.” (wrong verb)", instr="Korrigieren")
f.ex("A2", "Fehler korrigieren", "Correct: Boxing Day is on Saturday.", "Boxing Day steht mit is",
     "“Boxing Day are on Saturday.” (wrong verb)", instr="Korrigieren")
f.ex("B1", "Fehler korrigieren", "Correct: The yachts sail to Hobart.", "yachts steht mit sail",
     "“The yachts sails to Hobart.” (wrong verb)", instr="Korrigieren")
f.ex("B2", "Fehler korrigieren", "Correct: If Boxing Day were in summer, the stadiums would be warm.", "Vorgestelltes: einfache Vergangenheit",
     "“If Boxing Day is in summer, the stadiums would be warm.” (wrong tense)", instr="Korrigieren")
f.end_report()

ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, gemalt von Sir Joshua Reynolds im Jahr 1772. Johnson schrieb das erste große englische Wörterbuch — und diese Seite bringt deine Verben in Ordnung.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX", [
    ("A2 — “Seven fixtures fill Boxing Day.”", "serif", False, INK, 21.5, 1.42),
    ("B1 — “The blackout protects the stadiums.”", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If Boxing Day were in summer, the stadiums would be warm.”", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER", 25)
v7.para("VOL.8 hat echte Leserbriefe ab VOL.9 versprochen. Bis zum Redaktionsschluss ist kein Brief angekommen. Diese Seite hält das Versprechen offen: Schicke deinen Brief, deine drei Sätze oder deine Fünf-Sätze-Kritik an die Redaktion. Echte Briefe, nur mit deinem Namen und deiner Stadt, wenn du sie angibst, erscheinen hier ab VOL.10.", 22)
v7.head("AN EXAMPLE LETTER", 25)
v7.para("Diesen Brief hat die Redaktion geschrieben, nur um die Form zu zeigen. Es ist kein Leserbrief. Es stehen kein Name und keine Stadt dabei, weil noch kein echter Brief angekommen ist.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Boxing Day story with my class. We talked about the numbers together — seven matches, 628 nautical miles, 7 hours 49 minutes of daylight. My question: why is December 26 called Boxing Day? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.head("NEXT WEEK　VOL.10", 25)
v7.para("New Year's Eve on Thursday, December 31, the darts final on Sunday, January 3, the Boxing Day results in full — and your letters. See you in VOL.10.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
