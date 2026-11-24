# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("YOUTH　Jugend", "The Lucerna", "LEVEL B1　Musicals Week　Musicalwoche")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P5-main")
f.title("Musicals Week — and the Jungle Final", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("On Saturday, December 5, at 7:05 p.m., Strictly Come Dancing has Musicals Week. The couples dance to songs from the musicals — and on Sunday, December 6, at 7:15 p.m., the results show decides who goes through to the semi-final.")
f.box("SEMI-FINAL LIST — TO BE FILLED IN", [
("Musicals Week ends on Sunday, December 6, after this issue goes to press. The names of the semi-finalists will be filled in here before printing. The semi-final is on Saturday, December 12 — in VOL.7. 【TO-FILL T3】", "serif", False, INK, 20.5, 1.35),
("Die Musicalwoche endet am Sonntag, dem 6. Dezember, nach Redaktionsschluss. Die Halbfinal-Liste wird vor Drucklegung ergänzt. Das Halbfinale selbst ist am Samstag, dem 12. Dezember, in VOL.7.", "sans", False, GREY, 20.5, 1.35),
], tsize=20.5)
f.para("Last week, the dancers were in Blackpool. On Saturday, November 21, eight couples danced in the Tower Ballroom. At the top of the leaderboard — shared with two other couples — are Cach Mercer and Maddie Ingoldsby, with 39 points out of 40 for their Jive to “Mambo No. 5”.")
f.para("In the jungle, the last week is the hardest week. “I'm a Celebrity... Get Me Out of Here!” started on Monday, November 16, at 9 p.m., on ITV1. Eleven campmates went into the camp near Murwillumbah, in New South Wales, Australia. A twelfth, Leigh Francis, joined in episode 3, on Wednesday, November 18. Ant and Dec present the show. Episode 21 is on Sunday, December 6, at 9 p.m. — and the final is this week or next.")
f.box("THE FINAL DATE — TO BE FILLED IN", [
("ITV has not yet confirmed the final date: Sunday, December 6, or Monday, December 7. The date will be filled in here before printing. The winner will be announced in VOL.7. 【TO-FILL T4】", "serif", False, INK, 20.5, 1.35),
("ITV hat das Finaldatum noch nicht bestätigt: Sonntag, 6. Dezember, oder Montag, 7. Dezember. Das Datum wird vor Drucklegung ergänzt. Die Gewinnerin oder der Gewinner steht in VOL.7.", "sans", False, GREY, 20.5, 1.35),
], tsize=20.5)
f.para("What do they do in the final week? They live together, cook together, and take Bushtucker Trials — the challenges that win food for the camp. Each star is a meal: win ten stars, and the camp eats ten meals. The public votes, and the last one standing is the King or Queen of the Jungle.")
f.para("And the songs go on. This year's John Lewis Christmas advert uses Sam Fender's cover of the Rolling Stones' “You Can't Always Get What You Want” — and the song is now in the race for Christmas Number One. The M&S Christmas advert is sung by Katherine Jenkins. The adverts are on television every night — and the songs are in the charts.")
f.box("THE CAMP IN NUMBERS", [
("11 — campmates on the first night (12 after episode 3). 3 — weeks in the jungle, about. 1 — King or Queen at the end.", "serif", False, INK, 21.5, 1.4),
])
f.para("If you want to practise jungle English, try this: watch one trial, and say what happened in three English sentences. “He ate the bug. He won five stars. The camp eats tonight.” Three sentences — and a whole evening of practice.", 23.5)
f.gloss("Erklärung | a musical Musical · a semi-final Halbfinale · a trial Prüfung · the public die Öffentlichkeit")
f.head("A　COMPREHENSION", 25)
f.bridge("Lies Seite 5, wähle die richtige Antwort.")
f.ex("B1", "Multiple Choice", "A", "Musicalwoche am Samstag, dem 5. Dezember",
"Musicals Week is on... A. Sat, Dec 5 · B. Sun, Dec 6 · C. Sat, Nov 21", size=22)
f.ex("B1", "Multiple Choice", "D", "Die Halbfinal-Liste kommt am Sonntagabend",
"The semi-final list comes out on... A. Saturday night · B. Monday · C. Friday night · D. Sunday night", size=22)
f.ex("B1", "Multiple Choice", "A", "Blackpool-Spitze: 39/40 Punkte",
"The Blackpool leaders scored... A. 39/40 · B. 40/40 · C. 30/40", size=22)
f.ex("B1", "Multiple Choice", "A", "Dschungelshow startet am 16. November",
"“I'm a Celebrity” started on... A. Mon, Nov 16 · B. Sun, Nov 15 · C. Fri, Nov 20", size=22)
f.ex("B1", "Multiple Choice", "C", "Das Camp liegt in New South Wales",
"The camp is near... A. Sydney · B. Perth · C. Murwillumbah, New South Wales", size=22)
f.ex("B1", "Multiple Choice", "D", "John-Lewis-Werbesong, gesungen von Sam Fender",
"The John Lewis song is sung by... A. Katherine Jenkins · B. Ant and Dec · C. Elton John · D. Sam Fender", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Vervollständige die Sätze nach dem Text.")
f.ex("B1", "Satzergänzung", "musicals", "musical = Musical",
"The couples dance to songs from the ___.", instr="Ergänze")
f.ex("B1", "Satzergänzung", "Saturday", "Halbfinale am Samstag, dem 12. Dezember",
"The semi-final is on ___, December 12.", instr="Ergänze")
f.ex("B1", "Satzergänzung", "Eleven campmates", "campmate = Campbewohner",
"___ went into the jungle on the first night.", instr="Ergänze")
f.ex("A2", "Satzergänzung", "votes", "vote, 3. Person: votes",
"The public ___ for the King or Queen.", instr="Ergänze")
f.head("C　THE WORDS", 25)
f.match_set("B1", "Zuordnung",
["a musical", "a semi-final", "a trial", "the public"],
["the people who watch and vote",
"a show with songs and dancing",
"a challenge that wins food",
"the game before the final"],
["b", "d", "c", "a"],
["musical=Musical b", "semi-final=Halbfinale d", "trial = Prüfung c", "public = Publikum a"],
instr="Ordne zu")
f.head("D　PRESENT CONTINUOUS", 25)
f.bridge("Schreibe im Present Continuous um (was gerade geschieht).")
f.ex("B1", "Umformung", "The campmates are living in the jungle.", "live → are living",
"The campmates (live) in the jungle. → ___", instr="Schreibe um")
f.ex("B1", "Umformung", "Ant and Dec are presenting the show.", "present → are presenting",
"Ant and Dec (present) the show. → ___", instr="Schreibe um")
f.ex("B1", "Umformung", "The couples are dancing to songs from the musicals.", "dance → are dancing",
"The couples (dance) to songs from the musicals. → ___", instr="Schreibe um")
f.ex("B1", "Umformung", "The public is voting every night.", "vote → is voting",
"The public (vote) every night. → ___", instr="Schreibe um")
f.end_report()

# col 3: image + side flow
ix = COLX[3]
image(p, "ballroom1920s.jpg", ix, 200, CW, 470)
cy5 = caption(p, ix, 670, CW, "A ballroom in London in the 1920s — the Empress Rooms at the Royal Palace Hotel, Kensington. A hundred years later, the ballroom is on television every Saturday night.",
"Morey for Topical Press Agency — public domain, via Wikimedia Commons")
v5 = Flow(p, [(ix, CW)], int(cy5) + 18, 2560, tag="P5-col3")
v5.box("SPEAK UP IN THE JUNGLE", [
("“I'm a Celebrity — get me out of here!” “Ten stars!” “The camp eats tonight!” — three sentences for three weeks. Learn them, and Monday night in English is yours.", "serif", False, INK, 21.5, 1.42),
])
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
p.band("DEEP READ　Vertiefung", "The Lucerna", "LEVEL B2　The winter bills　Die Winterrechnungen")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P6-main")
f.title("The Winter Bills: What the Numbers Say", 32)
f.byline("By The Lucerna newsroom　Reading level: B2")
f.para("How much does winter cost? In October, prices in Britain rose by 3.6% in a year — the highest inflation in a year. Diesel hit a record 199.5p a litre. Petrol was 174.7p a litre. And the energy bill is going up again: Cornwall Insight, the energy analysts, expect the typical household bill to rise by 26% from January, to £2,166 a year.")
f.para("Energy is not only a bill. It is heat, light, and winter. The boss of Centrica, the company that owns British Gas, says he is “hugely concerned” about the rise. For many homes, winter is the most expensive season — and this winter will be more expensive than the last.")
f.para("The government's books tell the same story. In October, the public sector borrowed £17 billion. The interest on the debt was £11.2 billion — the highest October figure on record. The net debt is £3.1 trillion, or 95.8% of GDP. A bill is a number — until you have to pay it.")
f.para("There is good news in the laboratories. The NHS has started the world's largest trial of AI in breast screening. The trial is called EDITH — Early Detection using Information Technology in Health. Nearly 700,000 women will take part, at 30 sites across the UK. The trial is funded with £10 million from the NIHR, the National Institute for Health and Care Research, and led by the University of Warwick, the University of Cambridge and Cambridge University Hospitals. Recruitment has started at Addenbrooke's Hospital in Cambridge, the first site.")
f.para("What does the trial test? Today, two specialists check every mammogram — the X-ray picture used in breast screening. The trial tests whether AI can help specialists detect cancers earlier, so that most pictures need only one specialist. The trial will run for about three years. The NHS says it will change how screening works only if the evidence shows AI is as safe as the care women get now.")
f.para("A note on numbers in this issue: this paper prints the figures as they were published in November 2026, and says so. The Nations Championship final (November 29), the FIFA vote (November 23), the Strictly semi-final list (December 6) and the I'm a Celebrity final date are filled in before printing. VOL.7 will carry what changed.")
f.box("A PRACTICE BILL　Testrechnung", [
("Your winter bill: electricity £80 a month · gas £63 a month — £143 a month, or about £1,716 a year. A 26% rise adds about £37 a month, to £180 a month. The numbers are practice numbers — they teach how to read a bill, not what you will pay.", "serif", False, INK, 21.5, 1.4),
])
f.para("This issue went to press on Monday, November 23, 2026. The results that come after press time will be in VOL.7.", 23.5)
f.gloss("Erklärung | inflation Inflation · a bill Rechnung · debt Schulden · screening Vorsorgeuntersuchung.")
# practice chart
f.head("READ THE CHART　Diagramm", 25)
f.para("How big was the rise? The chart is the published figures of November 2026 — not a prediction.", 22)
for lab in ["Inflation in October: 3.6% in a year",
    "Energy bill from January: £2,166 a year, up 26%",
    "Diesel: 199.5p a litre (a record) · Petrol: 174.7p",
    "Borrowing in October: £17 billion",
    "Debt interest in October: £11.2 billion (a record)",
    "Net debt: £3.1 trillion, 95.8% of GDP",
    "EDITH trial: nearly 700,000 women, 30 sites, £10 million"]:
    f.para(lab, 22, "serif", True, OLIVE, 1.3, 2)
f.head("A　CHART READING", 25)
f.bridge("Lies das Winterrechnungs-Diagramm oben und wähle die richtige Antwort.")
f.ex("B2", "Diagrammlesen", "D", "Inflation im Oktober: 3,6 %",
"Inflation in October was... A. 2.6% · B. 26% · C. 95.8% · D. 3.6%", size=22)
f.ex("B2", "Diagrammlesen", "B", "Energierechnung: 2.166 £",
"The energy bill from January is... A. £1,716 · B. £2,166 · C. £3,100", size=22)
f.ex("B2", "Diagrammlesen", "C", "Diesel auf Rekordhoch: 199,5 Pence",
"Diesel hit a record of... A. £17 · B. 174.7p · C. 199.5p", size=22)
f.ex("B2", "Diagrammlesen", "D", "Oktober-Kreditaufnahme: 17 Mrd. £",
"Borrowing in October was... A. £11.2 billion · B. £3.1 trillion · C. £10 million · D. £17 billion", size=22)
f.ex("B2", "Diagrammlesen", "A", "Nettoverschuldung: 95,8 % des BIP",
"Net debt is... A. 95.8% of GDP · B. 26% of GDP · C. 3.6% of GDP", size=22)
f.ex("B2", "Diagrammlesen", "D", "EDITH-Studie: fast 700.000 Frauen",
"The EDITH trial will take... A. 30 women · B. 10 million women · C. nearly 70,000 women · D. nearly 700,000 women", size=22)
f.head("B　COMPREHENSION", 25)
f.bridge("Lies Seite 6, wähle die richtige Antwort.")
f.ex("B2", "Multiple Choice", "A", "Der Winter ist teuer, weil die Energierechnungen steigen",
"Winter is expensive because... A. energy bills rise · B. films cost more · C. markets close", size=22)
f.ex("B2", "Multiple Choice", "B", "Centrica-Chef sehr besorgt",
"The Centrica boss is... A. happy · B. hugely concerned · C. on holiday", size=22)
f.ex("B2", "Multiple Choice", "C", "EDITH testet KI beim Lesen von Mammografien",
"EDITH tests whether AI can help... A. count votes · B. sell paintings · C. read mammograms", size=22)
f.ex("B2", "Multiple Choice", "B", "Derzeit lesen zwei Fachleute jede Mammografie",
"Today, a mammogram is checked by... A. one specialist · B. two specialists · C. a computer only", size=22)
f.ex("B2", "Multiple Choice", "B", "Die Studie wird vom NIHR finanziert",
"The trial is funded by... A. Sotheby's · B. the NIHR · C. FIFA", size=22)
f.ex("B2", "Multiple Choice", "A", "VOL.7 berichtet, was sich nach Redaktionsschluss geändert hat",
"What will VOL.7 carry? A. what changed after press time · B. the 2024 news · C. the 2023 news", size=22)
f.head("C　SENTENCES", 25)
f.bridge("Vervollständige die Sätze nach dem Text.")
f.ex("B2", "Satzergänzung", "rose", "rise → rose",
"Prices ___ by 3.6% in a year.", instr="Ergänze")
f.ex("B2", "Satzergänzung", "rise", "rise = steigen",
"The energy bill will ___ by 26% from January.", instr="Ergänze")
f.ex("B2", "Satzergänzung", "borrowed", "borrow → borrowed",
"The government ___ £17 billion in October.", instr="Ergänze")
f.ex("B2", "Satzergänzung", "detect", "detect = entdecken",
"AI may help specialists ___ cancers earlier.", instr="Ergänze")
f.ex("B1", "Satzergänzung", "started", "start → started",
"Recruitment has ___ at Addenbrooke's Hospital.", instr="Ergänze")
f.ex("B1", "Satzergänzung", "shows", "show, 3. Person: shows",
"The NHS will change screening only if the evidence ___ it is safe.", instr="Ergänze")
f.end_report()

# col 3: terms box (no photo on this page; the chart carries it)
ix = COLX[3]
v6 = Flow(p, [(ix, CW)], 200, 2560, tag="P6-col3")
v6.box("THREE WINTER NUMBERS", [
("3.6% inflation · £2,166 energy bill · 199.5p diesel. Three numbers, one winter.", "serif", False, INK, 21.5, 1.42),
])
v6.head("A BILL IS A NUMBER", 25)
v6.para("A bill is a number — until you have to pay it. Learn the numbers, and the winter makes sense.", 22)
v6.bridge("Rechnungen sind Zahlen | Eine Rechnung ist eine Zahl — bis man sie bezahlen muss. Wer die Zahlen versteht, versteht den Winter.")
v6.head("WHAT IS EDITH?", 25)
v6.para("EDITH is a trial, not a treatment. It tests whether AI can help specialists read mammograms — so that most pictures need only one specialist, and the NHS can spend its time where it matters.", 22)
v6.bridge("EDITH ist eine Studie | EDITH ist eine Studie, keine Behandlung — sie testet, ob KI Fachleuten beim Lesen der Aufnahmen helfen kann.")
v6.end_report()
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
