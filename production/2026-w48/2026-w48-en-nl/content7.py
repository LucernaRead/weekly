# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · LANGUAGE (A2→B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("LANGUAGE IN HAND　Taal in handen", "The Lucerna", "A2 → B2　Phrases of the week　Zinnen van de week")

f = Flow(p, [(COLX[i], CW) for i in range(3)], 200, 2560, tag="P7-main")

f.head("WORDS　A2　bargain", 28)
f.gloss("bargain betekent «koopje»: een goede prijs, niet per se slechte spullen.")
f.para("bargain = a thing bought for less than its usual price. “A real bargain!” = a very good price.", 23.5)
f.para("A2: “I bought a book for £5 — a real bargain!” The price is low, and the book is good. A bargain is a good price, not a cheap thing.", 23.5)
f.para("Try it: sale / bargain — the sale is the event, the bargain is the thing you buy. “The sale is on. I found a bargain.”", 23.5)

f.head("WORDS　B1　more / less", 28)
f.gloss("comparative = de vergrotende trap: met more than / less than praten we over aantal en grootte.")
f.para("more than = a bigger number than. less than = a smaller number than. £100 is more than £5. £5 is less than £100.", 23.5)
f.para("B1: “£100 is more than the £5 I spent.” With numbers, use more than and less than: more people, less money, more seats, less time.", 23.5)
f.para("Try it: “The film is longer than the trailer.” “The book is cheaper than the film.”", 23.5)

f.head("GRAMMAR　A2　will + verb", 28)
f.gloss("will + hele werkwoord: voor wat er gaat gebeuren; in vragen staat will vooraan.")
f.para("The sales will end on November 30. Advent will begin on Sunday. Will the price fall again? Nobody knows.", 23.5)
f.para("Rule: will + verb, no -s, no -ed. “She will buy.” “They will watch.” Question: “Will they shop on Friday?”", 23.5)

f.head("GRAMMAR　B1　have done", 28)
f.gloss("present perfect = de present perfect: have/has + voltooid deelwoord, voor wat begon en nog geldt.")
f.para("The sales have started already. The shops have opened early. “Have started” = they started, and they are still on.", 23.5)
f.para("Rule: have/has + past participle. “I have bought a book.” “She has lit the candle.” Question: “Have you bought a bargain?”", 23.5)

f.head("GRAMMAR　B2　headlines", 28)
f.gloss("headline present = de tegenwoordige tijd van koppen: kranten vertellen in de tegenwoordige tijd wat al gebeurd is.")
f.para("Newspapers often use the present in headlines for what already happened: “Shops Open Early for Black Friday” — the shops opened, but the headline says Open. The present makes the news feel fresh. This issue's headline does the opposite on purpose: “Black Friday Week: The Sales Started Early” uses Started, the past — because the news is the early start, not the day itself.", 23.5)

f.head("GRAMMAR　B2　if + will", 28)
f.gloss("first conditional = de eerste voorwaardelijke zin: if + tegenwoordige tijd, will + werkwoord, voor wat mogelijk is.")
f.para("If you buy early, you will save money. If the price falls, I will buy two. If = when this happens, that happens.", 23.5)

f.head("GOLDEN SENTENCES", 28)
f.bridge("Gouden zinnen (originele zinnen uit dit nummer): leer ze uit je hoofd en de volgende keer kun jij zo schrijven.")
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
f.head("THE DRILLS　Oefeningen", 28)
f.bridge("Vul aan met deze woorden: bargain / more / less / will / started / whether / chose / opens.")
f.ex("A2", "Gouden zinnen", "bargain", "bargain = een koopje",
     "“A ___ is a thing bought for less than usual.”", instr="Vul in")
f.ex("B1", "Vergelijkingen", "more", "more than = meer dan",
     "£100 is ___ than £5.", instr="Vul in")
f.ex("B1", "Vergelijkingen", "less", "less than = minder dan",
     "£5 is ___ than £100.", instr="Vul in")
f.ex("A2", "Toekomst", "will", "will + hele werkwoord",
     "The sales ___ end on November 30.", instr="Vul in")
f.ex("B1", "Present perfect", "started", "have started = zijn al begonnen",
     "The sales have ___ already.", instr="Vul in")
f.ex("B2", "Bijzinnen", "whether", "whether = of (voor wat je niet weet)",
     "Nobody knows ___ the price will fall again.", instr="Vul in")
f.ex("B2", "Verleden tijd", "chose", "choose → chose",
     "ITV ___ Monday for the launch.", instr="Vul in")
f.ex("A2", "Zinnen aanvullen", "opens", "open, derde persoon: opens",
     "“Zootropolis 2” ___ on November 26.", instr="Vul in")
f.head("ERROR CLINIC　Fouten", 28)
f.ex("A2", "Correctie", "Correct: The sales are starting early.", "sales, meervoud: are",
     "“The sales is starting early.” (wrong verb)", instr="Corrigeer")
f.ex("A2", "Correctie", "Correct: A bargain is a good price.", "enkelvoud: is",
     "“A bargain are a good price.” (wrong verb)", instr="Corrigeer")
f.ex("B1", "Correctie", "Correct: £100 is more than £5.", "more than, de structuur",
     "“£100 is less then £5.” (wrong word)", instr="Corrigeer")
f.ex("B2", "Correctie", "Correct: Nobody knows whether the sales will end.", "whether leidt een bijzin in",
     "“Nobody knows if the sales will end or not whether.” (wrong structure)", instr="Corrigeer")
f.end_report()

# ---- col 3: image + toolbox + drills ----
ix = COLX[3]
image(p, "johnson.jpg", ix, 200, CW, 290)
cy7 = caption(p, ix, 490, CW, "Samuel Johnson, painted by Sir Joshua Reynolds in 1772. Johnson's dictionary fixed English words — and this page fixes yours.",
              "Sir Joshua Reynolds — public domain, via Wikimedia Commons")
v7 = Flow(p, [(ix, CW)], int(cy7) + 18, 2560, tag="P7-col3")
v7.box("THE TOOLBOX　Gereedschap", [
    ("A2 — “A bargain is a good price.” Een koopje is een goede prijs.", "serif", False, INK, 21.5, 1.42),
    ("B1 — “£100 is more than £5.” 100 pond is meer dan 5 pond.", "serif", False, INK, 21.5, 1.42),
    ("B2 — “If you buy early, you will save money.” Wie vroeg koopt, bespaart geld.", "serif", False, INK, 21.5, 1.42),
])
v7.head("READERS' CORNER　Brieven", 25)
v7.para("VOL.4 promised real letters from VOL.5. No letters arrived by press time. This page keeps the promise open: send your letter, your three sentences, or your five-sentence film review to the newsroom. Real letters, with your name and city only if you give them, will appear here from VOL.6.", 22)
v7.para("VOL.4 beloofde: vanaf VOL.5 publiceren we echte lezersbrieven. Toen dit nummer ter perse ging, was er nog geen brief binnen — de belofte blijft staan: stuur je brief, je drie zinnen of je filmrecensie van vijf zinnen naar de redactie. Echte brieven verschijnen vanaf VOL.6, met je naam en je stad alleen als je dat wilt.", 20, "sans", False, GREY, 1.4, 2)
v7.head("AN EXAMPLE LETTER　Voorbeeld", 23)
v7.para("This letter is written by the editor, only to show the shape. It is not a reader's letter. No name and no city are given, because no real letter has arrived yet.", 20, "sans", False, GREY, 1.4, 2)
v7.para("“Dear Lucerna, I read the Black Friday story with my class. We checked the prices together — £100, 5p, 88%. My question: is a bargain still a bargain if I buy two? Thank you for the numbers.” — A reader, somewhere in the world.", 22)
v7.para("Deze brief is door de redactie geschreven, alleen om de vorm te laten zien. Het is geen lezersbrief. Er staat geen naam en geen woonplaats bij, omdat er nog geen echte brief is binnengekomen.", 20, "sans", False, GREY, 1.4, 2)
v7.head("NEXT WEEK　Vooruitblik VOL.6", 25)
v7.para("Cyber Monday and the first week of December: the jungle final, the Strictly semi-final, the first Nations Championship final — and your letters, the first real ones.", 22)
v7.end_report()
p.foot(7)
p.save(f"{OUT}/p7-lang.svg")
print("P7 saved, exercises so far:", len(REG))
