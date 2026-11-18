# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE (A2→B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LANGUAGE IN HAND　Sprache griffbereit", "The Lucerna", "A2 → B2　Phrases of the week　Wendungen der Woche")

f = Flow(p, [(COLX[i], CW) for i in range(3)], 200, 2560, tag="P7-main")

f.head("WORDS　A2　bargain", 28)
f.gloss("Erklärung | bargain heißt „Schnäppchen“: Der Preis ist gut, die Ware muss nicht schlecht sein.")
f.para("bargain = a thing bought for less than its usual price. “A real bargain!” = a very good price.", 23.5)
f.para("A2: “I bought a book for £5 — a real bargain!” The price is low, and the book is good. A bargain is a good price, not a cheap thing.", 23.5)
f.para("Try it: sale / bargain — the sale is the event, the bargain is the thing you buy. “The sale is on. I found a bargain.”", 23.5)

f.head("WORDS　B1　more / less", 28)
f.gloss("Erklärung | comparative, die Steigerung: more than / less than drücken Menge und Größe aus.")
f.para("more than = a bigger number than. less than = a smaller number than. £100 is more than £5. £5 is less than £100.", 23.5)
f.para("B1: “£100 is more than the £5 I spent.” With numbers, use more than and less than: more people, less money, more seats, less time.", 23.5)
f.para("Try it: “The film is longer than the trailer.” “The book is cheaper than the film.”", 23.5)

f.head("GRAMMAR　A2　will + verb", 28)
f.gloss("Erklärung | will + Grundform: für das, was geschehen wird; Fragen mit will am Anfang.")
f.para("The sales will end on November 30. Advent will begin on Sunday. Will the price fall again? Nobody knows.", 23.5)
f.para("Rule: will + verb, no -s, no -ed. “She will buy.” “They will watch.” Question: “Will they shop on Friday?”", 23.5)

f.head("GRAMMAR　B1　have done", 28)
f.gloss("Erklärung | present perfect: have/has + Partizip Perfekt — für Dinge, die begonnen haben und noch gelten.")
f.para("The sales have started already. The shops have opened early. “Have started” = they started, and they are still on.", 23.5)
f.para("Rule: have/has + past participle. “I have bought a book.” “She has lit the candle.” Question: “Have you bought a bargain?”", 23.5)

f.head("GRAMMAR　B2　headlines", 28)
f.gloss("Erklärung | headline present = Präsens in Schlagzeilen: Zeitungen schreiben im Präsens über Geschehenes.")
f.para("Newspapers often use the present in headlines for what already happened: “Shops Open Early for Black Friday” — the shops opened, but the headline says Open. The present makes the news feel fresh. This issue's headline does the opposite on purpose: “Black Friday Week: The Sales Started Early” uses Started, the past — because the news is the early start, not the day itself.", 23.5)

f.head("GRAMMAR　B2　if + will", 28)
f.gloss("Erklärung | first conditional, der erste Bedingungssatz: if + Gegenwart, will + Verb — für Dinge, die passieren können.")
f.para("If you buy early, you will save money. If the price falls, I will buy two. If = when this happens, that happens.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("Goldene Sätze (Originalsätze aus dieser Ausgabe) — lerne sie, dann kannst du selbst so schreiben.")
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
f.head("THE DRILLS　Übungen", 28)
f.bridge("Setze ein: bargain / more / less / will / started / whether / chose / opens.")
f.ex("A2", "Goldene Sätze", "bargain", "bargain = Schnäppchen",
     "“A ___ is a thing bought for less than usual.”", instr="Ergänze")
f.ex("B1", "Vergleiche", "more", "more than = mehr als",
     "£100 is ___ than £5.", instr="Ergänze")
f.ex("B1", "Vergleiche", "less", "less than = weniger als",
     "£5 is ___ than £100.", instr="Ergänze")
f.ex("A2", "Zukunft", "will", "will + Grundform",
     "The sales ___ end on November 30.", instr="Ergänze")
f.ex("B1", "Present Perfect", "started", "have started = hat schon begonnen",
     "The sales have ___ already.", instr="Ergänze")
f.ex("B2", "Nebensätze", "whether", "whether = ob (was man nicht weiß)",
     "Nobody knows ___ the price will fall again.", instr="Ergänze")
f.ex("B2", "Vergangenheit", "chose", "choose → chose",
     "ITV ___ Monday for the launch.", instr="Ergänze")
f.ex("A2", "Satzergänzung", "opens", "open, 3. Person: opens",
     "“Zootropolis 2” ___ on November 26.", instr="Ergänze")
f.head("ERROR CLINIC　Korrektur", 28)
f.ex("A2", "Fehlerkorrektur", "Correct: The sales are starting early.", "sales ist Plural: are",
     "“The sales is starting early.” (wrong verb)", instr="Fehlerkorrektur")
f.ex("A2", "Fehlerkorrektur", "Correct: A bargain is a good price.", "Singular: is",
     "“A bargain are a good price.” (wrong verb)", instr="Fehlerkorrektur")
f.ex("B1", "Fehlerkorrektur", "Correct: £100 is more than £5.", "Struktur mit more than",
     "“£100 is less then £5.” (wrong word)", instr="Fehlerkorrektur")
f.ex("B2", "Fehlerkorrektur", "Correct: Nobody knows whether the sales will end.", "whether leitet einen Nebensatz ein",
     "“Nobody knows if the sales will end or not whether.” (wrong structure)", instr="Fehlerkorrektur")
f.end_report()

# ---- col 3: image + toolbox + drills ----
ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, painted by Sir Joshua Reynolds in 1772. Johnson's dictionary fixed English words — and this page fixes yours.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX　Werkzeugkasten", [
    ("A2 — “A bargain is a good price.” Ein Schnäppchen ist ein guter Preis.", "serif", False, INK, 21.5, 1.42),
    ("B1 — “£100 is more than £5.” 100 Pfund sind mehr als 5 Pfund.", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If you buy early, you will save money.” Wer früh kauft, spart Geld.", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER　Leserbriefe", 25)
v7.para("VOL.4 promised real letters from VOL.5. No letters arrived by press time. This page keeps the promise open: send your letter, your three sentences, or your five-sentence film review to the newsroom. Real letters, with your name and city only if you give them, will appear here from VOL.6.", 22)
v7.para("VOL.4 versprach: Ab VOL.5 drucken wir echte Leserbriefe. Bis zum Redaktionsschluss ist kein Brief angekommen — das Versprechen gilt weiter: Schick deinen Brief, deine drei Sätze oder deine Fünf-Sätze-Filmkritik an die Redaktion. Echte Briefe erscheinen ab VOL.6, Name und Stadt nur, wenn du es erlaubst.", 20, "sans", False, GREY, 1.4, 2)
v7.head("AN EXAMPLE LETTER　Musterbrief", 22)  # W47 de precedent: 25->22, +51.7px over at 25
v7.para("This letter is written by the editor, only to show the shape. It is not a reader's letter. No name and no city are given, because no real letter has arrived yet.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Black Friday story with my class. We checked the prices together — £100, 5p, 88%. My question: is a bargain still a bargain if I buy two? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.para("Diesen Brief hat die Redaktion geschrieben, nur als Beispiel für die Form. Es ist kein Leserbrief. Name und Stadt fehlen, weil noch kein echter Brief angekommen ist.", 20, "sans", False, GREY, 1.4, 2)
v7.head("NEXT WEEK　VOL.6-Vorschau", 25)  # W47 de style: VOL.5-Vorschau; "Vorschau auf VOL.6" +13.5px over at 25
v7.para("Cyber Monday and the first week of December: the jungle final, the Strictly semi-final, the first Nations Championship final — and your letters, the first real ones.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
