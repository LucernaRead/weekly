# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("YOUTH　Jugend", "The Lucerna", "LEVEL B1　Into the jungle　In den Dschungel")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P5-main")
f.title("Into the Jungle: Eleven Campmates, Three Weeks", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("On Monday, November 16, at 9 p.m., eleven famous faces walk into the Australian jungle. “I'm a Celebrity... Get Me Out of Here!” is back on ITV1 — and it will be on every night for about three weeks. Ant and Dec are back too, live from the camp near Murwillumbah in New South Wales.")
f.para("Who is in the camp? Wayne Rooney, the former England captain, leads the line-up. Joanna Page, who plays Stacey in “Gavin & Stacey”, is there. So is Ade Adepitan, the Paralympic medallist and television presenter — the first wheelchair user ever to take part in the show. ITV has changed the camp for him: the paths and the trials are built so a wheelchair can use them.")
f.para("The other eight are AJ Odudu, the Big Brother presenter; Ricky Wilson, the Kaiser Chiefs singer; Sharky, the YouTuber from the Beta Squad; Chloe Burrows, from Love Island; Claire Sweeney, the actress; Jack Skipper, the comedian; Leomie Anderson, the model; and Mariella Frostrup, the broadcaster. Eleven campmates — and more may arrive later. Late arrivals are a tradition on this show.")
f.para("What do they do in the jungle? They live together, cook together, and take Bushtucker Trials — the challenges that win food for the camp. Each star is a meal: win ten stars, and the camp eats ten meals. The public votes, and the last one standing is the King or Queen of the Jungle.")
f.para("In the jungle, a star is a meal. That is the sentence to remember — and the reason the trials matter. A star is not a prize for the wall. It is dinner.")
f.para("Why does Britain watch? Because the jungle is honest television: famous people, no make-up, no phones, and rice and beans for dinner. And because the launch is a national moment: the show usually starts on a Sunday, but this year it starts on a Monday — because England played Spain in the Nations League on Sunday, November 15.")
f.box("THE CAMP IN NUMBERS　Das Camp", [  # tsize 20.5 below: title 439.7px at 23 ended 996.2, clipped by the B1 badge at 989 (crop-verified); 20.5pt = 391.9px, ends 948.4
    ("11 — campmates on the first night. 3 — weeks in the jungle, about. 1 — first wheelchair user in the show's history.", "serif", False, INK, 21.5, 1.4),
], tsize=20.5)
f.para("If you want to practise jungle English, try this: watch one trial, and say what happened in three English sentences. “He ate the bug. He won five stars. The camp eats tonight.” Three sentences — and a whole evening of practice.", 23.5)
f.gloss("Erklärung | a campmate = Campbewohner · a trial = Prüfung · a star = Stern (= eine Mahlzeit) · the public = Publikum")
f.head("A　COMPREHENSION", 25)
f.bridge("Lies Seite 5, wähle die richtige Antwort.")
f.ex("B1", "Multiple Choice", "B", "Dschungelshow: 16. November, 21 Uhr",
     "“I'm a Celebrity” starts on... A. Sun, Nov 15 · B. Mon, Nov 16, 9 p.m. · C. Fri, Nov 20", size=22)
f.ex("B1", "Multiple Choice", "A", "Der erste Rollstuhlfahrer der Show ist Ade Adepitan",
     "The first wheelchair user in the show is... A. Ade Adepitan · B. Wayne Rooney · C. Ricky Wilson", size=22)
f.ex("B1", "Multiple Choice", "C", "Das Camp liegt in New South Wales",
     "The camp is near... A. Sydney · B. Perth · C. Murwillumbah, New South Wales", size=22)
f.ex("B1", "Multiple Choice", "B", "Elf Campbewohner in der ersten Nacht",
     "How many campmates on the first night? A. 8 · B. 11 · C. 12", size=22)
f.ex("B1", "Multiple Choice", "A", "Ein Stern ist eine Mahlzeit",
     "A star in a trial means... A. one meal for the camp · B. one vote · C. one night", size=22)
f.ex("B1", "Multiple Choice", "C", "Einen Tag später wegen des England-Spiels",
     "The show starts a day late because... A. of the rain · B. of the film · C. England played Spain on Sunday", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Ergänze die Sätze mit den Wörtern.")
f.ex("B1", "Satzergänzung", "jungle", "jungle = Dschungel",
     "Eleven famous faces walk into the ___.", instr="Ergänze")
f.ex("B1", "Satzergänzung", "stars", "star = Stern",
     "Win ten ___, and the camp eats ten meals.", instr="Ergänze")
f.ex("A2", "Satzergänzung", "vote", "vote = abstimmen",
     "The public ___ for the King or Queen of the Jungle.", instr="Ergänze")
f.ex("A2", "Satzergänzung", "arrive", "arrive = ankommen",
     "More campmates may ___ later.", instr="Ergänze")
f.head("C　THE WORDS", 25)
f.match_set("B1", "Zuordnung",
            ["a campmate", "a trial", "a star", "the public"],
            ["the people who watch and vote",
             "a person who lives with you in the jungle camp",
             "a challenge that wins food",
             "one meal, won in a trial"],
            ["b", "c", "d", "a"],
            ["campmate = Campbewohner b", "trial = Prüfung c", "star = Stern d", "public = Publikum a"],
            instr="Ordne zu")
f.head("D　PRESENT CONTINUOUS", 25)
f.bridge("Schreibe im Present Continuous um (was gerade geschieht).")
f.ex("B1", "Umformung", "The campmates are living in the jungle.", "live → are living",
     "The campmates (live) in the jungle. → ___", instr="Schreibe um")
f.ex("B1", "Umformung", "Ant and Dec are presenting the show.", "present → are presenting",
     "Ant and Dec (present) the show. → ___", instr="Schreibe um")
f.ex("B1", "Umformung", "The public is voting every night.", "vote → is voting",
     "The public (vote) every night. → ___", instr="Schreibe um")
f.ex("B1", "Umformung", "They are cooking rice for the camp.", "cook → are cooking",
     "They (cook) rice for the camp. → ___", instr="Schreibe um")
f.end_report()

# col 3: image + side flow
ix = COLX[3]
image(p, "tiger.jpg", ix, 200, CW, 470)
cy5 = caption(p, ix, 670, CW, "A tiger in a painted jungle: Henri Rousseau's “Surprised!” (1891). The real jungle is on television every night — and the campmates are in it.",
              "Henri Rousseau — public domain, via Wikimedia Commons")
v5 = Flow(p, [(ix, CW)], int(cy5) + 18, 2560, tag="P5-col3")
v5.box("SPEAK UP IN THE JUNGLE　Dschungel", [  # tsize 19 below: title 469.1px at 19 ran past the box edge 1862 (ends 1926.6); short gloss = 382.3px
    ("“I'm a Celebrity — get me out of here!” “Ten stars!” “The camp eats tonight!” — three sentences for three weeks. Learn them, and Monday night in English is yours.", "serif", False, INK, 21.5, 1.42),
], tsize=19)
v5.head("THE TRIALS", 25)
v5.para("A trial is a test: eat it, hold it, find it. The stars are counted in public, and the camp watches every one. The worst trial is the one with no stars at all.", 22)
v5.bridge("Die Prüfungen | Essen, halten, finden — die Sterne werden vor allen gezählt, das Camp schaut zu.")
v5.head("AFTER THE JUNGLE", 25)
v5.para("After three weeks, one campmate is crowned King or Queen of the Jungle. The others go home — to showers, to phones, and to real food. The jungle stays in Australia. The stories come home with them.", 22)
v5.end_report()
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · DEEP READ (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("DEEP READ　Vertiefung", "The Lucerna", "LEVEL B2　The Budget　Der Haushalt")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P6-main")
f.title("The Budget and Your Winter Bills", 32)
f.byline("By The Lucerna newsroom　Reading level: B2")
f.para("On Wednesday, October 28, the Chancellor of the Exchequer, John Healey, stood up in the House of Commons and read the Budget. It was his first Budget — and the first Budget of the new Prime Minister, Andy Burnham. The slogan was “Breathing Space now, Hope for the Future”. In plain English: help now, hope later.")
f.para("What is a budget? It is the government's plan for the year: how much money it will take in tax, and how much it will spend. A budget is a plan, not a present. The money has to come from somewhere — and this Budget says it will not come from higher taxes on working people. That promise was in the government's 2024 manifesto, and the Chancellor says he will keep it.")
f.para("So what changes for you? Three things this winter. First, £100 for energy: households in Council Tax bands A to D in England get a £100 Household Energy Payment this winter. Second, the 5p cut in fuel duty — the tax on petrol and diesel — runs until July 2027. Third, the VAT cut on electricity at home runs until July 2027 too. A hundred pounds does not buy a winter — but it buys a warmer one.")
f.para("What else? The Budget also raises money in other places: a temporary 3% rise in the tax on the profits of banks and building societies, for fifteen months from January 2027. And the Finance Bill — the law that turns the Budget into rules — was introduced in Parliament on November 3.")
f.para("What happens next? The Budget is not one day. The Welsh Government publishes its draft budget on November 17. The Scottish Parliament sets its tax rates on December 3. Parliament debates the Finance Bill, line by line. And the help arrives in the winter — when the bills arrive too.")
f.para("A note on numbers in this issue: this paper prints the Budget of October 28, and says so. The numbers are the ones the Chancellor read to the House of Commons. When the Finance Bill becomes law, VOL.6 will report what changed.")
f.box("A PRACTICE BILL　Übungsrechnung", [  # tsize 20.5 below + short: 487.8px spilled into next column (TEXTX vs COMPREHENSION)
    ("Your winter bill: electricity £120 a month · gas £90 a month. The £100 payment covers most of one month of electricity. The numbers are practice numbers — they teach how to read a bill, not what you will pay.", "serif", False, INK, 21.5, 1.4),
], tsize=20.5)
f.para("This issue went to press on Monday, November 16, 2026. The Welsh draft budget comes out on Tuesday, November 17 — one day after press time. VOL.6 will carry the Welsh numbers.", 23.5)
f.gloss("Erklärung | a budget = Haushalt · a manifesto = Wahlprogramm · fuel duty = Kraftstoffsteuer · a bill = Rechnung; Gesetzentwurf.")
# practice chart
f.head("READ THE CHART　Diagramm", 25)
f.para("How big was the help? The chart is the Budget of October 28 — not a prediction.", 22)
for lab in ["Budget day: Wednesday, October 28, 2026",
            "Energy payment: £100, Council Tax bands A–D, England",
            "Fuel duty cut: 5p a litre, until July 2027",
            "VAT cut on home electricity: until July 2027",
            "Bank tax rise: 3%, fifteen months from January 2027",
            "Next dates: Wales November 17 · Scotland December 3"]:
    f.para(lab, 22, "serif", True, OLIVE, 1.3, 2)
f.head("A　CHART READING", 25)
f.bridge("Lies die Haushaltstabelle oben und wähle die richtige Antwort.")
f.ex("B2", "Diagrammlesen", "B", "Der Haushalt wurde am 28. Oktober vorgelegt",
     "The Budget was read on... A. Nov 16 · B. Wed, Oct 28 · C. Dec 3", size=22)
f.ex("B2", "Diagrammlesen", "A", "Energiehilfe: 100 Pfund",
     "The energy payment is... A. £100 · B. £5 · C. £1,000", size=22)
f.ex("B2", "Diagrammlesen", "C", "Die Kraftstoffsteuer-Senkung läuft bis Juli 2027",
     "The fuel duty cut runs until... A. Nov 2026 · B. Jan 2027 · C. July 2027", size=22)
f.ex("B2", "Diagrammlesen", "B", "Die Bankensteuer gilt 15 Monate",
     "The bank tax rise lasts... A. 3 months · B. 15 months · C. 3 years", size=22)
f.ex("B2", "Diagrammlesen", "A", "Der walisische Haushaltsentwurf am 17. November",
     "Wales publishes its draft budget on... A. November 17 · B. November 3 · C. December 3", size=22)
f.ex("B2", "Diagrammlesen", "C", "Schottland legt die Steuersätze am 3. Dezember fest",
     "Scotland sets its tax rates on... A. Nov 17 · B. Oct 28 · C. Dec 3", size=22)
f.head("B　COMPREHENSION", 25)
f.bridge("Lies Seite 6, wähle die richtige Antwort.")
f.ex("B2", "Multiple Choice", "B", "Ein Haushalt ist ein Plan für das Jahr",
     "A budget is... A. a present · B. a plan for the year · C. a bank", size=22)
f.ex("B2", "Multiple Choice", "A", "Keine Steuererhöhung für Arbeitnehmer",
     "The Chancellor says taxes on working people will... A. not rise · B. rise a lot · C. fall to zero", size=22)
f.ex("B2", "Multiple Choice", "C", "Hilfe nur für England, Steuerklassen A–D",
     "The £100 payment is for... A. shops · B. every home in the UK · C. homes in bands A–D in England", size=22)
f.ex("B2", "Multiple Choice", "B", "Der Gesetzentwurf wurde am 3. November eingebracht",
     "The Finance Bill was introduced on... A. Oct 28 · B. Nov 3 · C. Dec 3", size=22)
f.ex("B2", "Multiple Choice", "A", "Motto: Luft zum Atmen jetzt, Hoffnung für die Zukunft",
     "The Budget's slogan is... A. “Breathing Space now, Hope for the Future” · B. “Black November” · C. “Don't give up on giving”", size=22)
f.ex("B2", "Multiple Choice", "C", "VOL.6 berichtet, was sich ändert, wenn der Gesetzentwurf Gesetz wird",
     "What will VOL.6 report? A. the 2024 sales · B. the jungle final · C. what changed when the Bill becomes law", size=22)
f.head("C　SENTENCES", 25)
f.bridge("Ergänze die Sätze mit den Wörtern.")
f.ex("B2", "Satzergänzung", "budget", "budget = Haushalt",
     "The ___ is the government's plan for the year.", instr="Ergänze")
f.ex("B2", "Satzergänzung", "keep", "keep = einhalten",
     "The Chancellor says he will ___ his promise.", instr="Ergänze")
f.ex("B2", "Satzergänzung", "until", "until = bis",
     "The fuel duty cut runs ___ July 2027.", instr="Ergänze")
f.ex("B1", "Satzergänzung", "debates", "debate, 3. Person: debates",
     "Parliament ___ the Finance Bill, line by line.", instr="Ergänze")
f.ex("B1", "Satzergänzung", "arrives", "arrive, 3. Person: arrives",
     "The help ___ in the winter.", instr="Ergänze")
f.ex("B1", "Satzergänzung", "raises", "raise, 3. Person: raises",
     "The Budget ___ money from the banks.", instr="Ergänze")
f.end_report()

# col 3: terms box (no photo on this page; the chart carries it)
ix = COLX[3]
v6 = Flow(p, [(ix, CW)], 200, 2560, tag="P6-col3")
v6.box("THREE WINTER HELPS　Drei Hilfen", [  # tsize 20.5 below: title 435.6px at 23 ran past the box edge 1862 (ends 1893.1); 20.5pt = 388.3px
    ("£100 energy payment · 5p fuel duty cut · VAT cut on home electricity. All three run this winter.", "serif", False, INK, 21.5, 1.42),
], tsize=20.5)
v6.head("A PLAN, NOT A PRESENT", 25)
v6.para("A budget is a plan, not a present. Learn the plan, and the winter makes sense.", 22)
v6.bridge("Ein Plan ist kein Geschenk | Ein Haushalt ist ein Plan, kein Geschenk — wer den Plan versteht, versteht den Winter.")
v6.head("WHO PAYS?", 25)
v6.para("Every budget has two sides: who gets help, and who pays. This Budget helps homes with their bills — and asks the banks to pay a little more, for fifteen months.", 22)
v6.bridge("Wer bekommt Hilfe, wer zahlt? | Jeder Haushalt hat zwei Seiten: Wer bekommt Hilfe, und wer zahlt.")
v6.end_report()
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
