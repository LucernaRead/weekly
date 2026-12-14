# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("YOUTH", "The Lucerna", "LEVEL B1　Ally Pally lights up")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P5-main")
f.title("Ally Pally Lights Up — and Two Dances to the Final", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("Christmas starts at Ally Pally. On Friday, December 11, the PDC World Darts Championship starts at Alexandra Palace in London — and it runs until the final on Sunday, January 3. This year, for the first time, the matches move from the West Hall to the Great Hall — more than 5,000 fans in every session. There are 128 players, £5 million in prize money, and £1 million for the champion. At Ally Pally, Christmas starts with a dartboard.")
f.para("The defending champion is Luke Littler. He is 19, and he has won the last two titles: 7–3 against Michael van Gerwen in 2025, and 7–1 against Gian van Veen in 2026. Now he wants a third title in a row — the first player to do it since Phil Taylor, in 2004 to 2006. The draw was made on Monday, November 30. There is no play on Christmas Eve, Christmas Day, Boxing Day or New Year's Eve. The darts never stop — except when Christmas does.")
f.para("On Saturday, December 12, at 6:30 p.m., Strictly Come Dancing has its semi-final. Each couple dances two brand-new routines — and on Sunday, December 13, the results show decides who goes through to the final. The new hosts are Emma Willis, Josh Widdicombe and Johannes Radebe. The bookmakers' favourite to lift the Glitterball is Lacey Turner, ahead of Tabby Stoecker. Last week, the dancers were in Blackpool. On Saturday, November 21, eight couples danced in the Tower Ballroom. At the top of the leaderboard — shared with two other couples — are Cach Mercer and Maddie Ingoldsby, with 39 points out of 40 for their Jive to “Mambo No. 5”.")
f.box("SEMI-FINAL LIST", [
("Musicals Week ended on Sunday, December 6. The five semi-final couples were Dani Dyer and Nikita Kuzmin, John Nellis and Katya Jones, Delta Goodrem and Kai Widdrington, Lacey Turner and Vito Coppola, and Tabby Stoecker and Mark Karmalita. The semi-final was on Saturday, December 12.", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("And the fox is back. “Zootropolis 2” opened on Saturday, November 28, in 618 cinemas. Judy Hopps, the rabbit police officer, and Nick Wilde, the fox, are back — and they chase a snake, Gary De'Snake, voiced by Ke Huy Quan. The first film, in 2016, took more than $1 billion around the world and won the Oscar for Best Animated Feature. This time, the opening weekend took £6 million in Britain and Ireland — and $497.2 million around the world in three days, the biggest opening ever for an animated film.")
f.box("THE DARTS IN NUMBERS", [
("128 — players. £5m — prize money. £1m — for the champion. 3 — titles in a row, if Littler wins.", "serif", False, INK, 21.5, 1.4),
])
f.para("If you want to practise darts English, try this: watch one match, and say what happened in three English sentences. “He hit the treble 20. He needs 32 to finish. He wins!” Three sentences — and a whole evening of practice.", 23.5)
f.gloss("to defend a title = ihn wieder gewinnen; a treble = das Dreifache der Zahl; a checkout = die letzten Darts, die das Spiel gewinnen.")
f.head("A　COMPREHENSION", 25)
f.bridge("Lies den Artikel auf Seite 5 und wähle die richtige Antwort.")
f.ex("B1", "Mehrfachauswahl", "A", "das Darts beginnt Fr., 11. Dez.",
"The World Darts Championship starts on... A. Fri, Dec 11 · B. Sun, Jan 3 · C. Mon, Nov 30", size=22)
f.ex("B1", "Mehrfachauswahl", "D", "der Sieger gewinnt £1 Million",
"The champion wins... A. £5 million · B. 128 points · C. £6 million · D. £1 million", size=22)
f.ex("B1", "Mehrfachauswahl", "B", "Littler gewann das Finale 2026 mit 7:1",
"Littler won the 2026 final... A. 7–3 · B. 7–1 · C. 16–11", size=22)
f.ex("B1", "Mehrfachauswahl", "C", "das Strictly-Halbfinale ist Sa., 12. Dez.",
"The Strictly semi-final is on... A. Sun, Dec 13 · B. Sat, Dec 5 · C. Sat, Dec 12", size=22)
f.ex("B1", "Mehrfachauswahl", "A", "jedes Paar tanzt zwei neue Tänze",
"Each Strictly couple dances... A. two new routines · B. one new routine · C. three new routines", size=22)
f.ex("B1", "Mehrfachauswahl", "D", "Zootropolis 2 spielte $497,2 Mio. in drei Tagen ein",
"“Zootropolis 2” took $497.2 million in... A. one week · B. one month · C. five days · D. three days", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Vervollständige die Sätze mit Wörtern aus dem Artikel.")
f.ex("B1", "Satz vervollständigen", "Darts", "Darts = das Spiel in Ally Pally",
"The World ___ Championship starts on December 11.", instr="Einsetzen")
f.ex("B1", "Satz vervollständigen", "Saturday", "das Halbfinale ist am Samstag",
"The Strictly semi-final is on ___, December 12.", instr="Einsetzen")
f.ex("B1", "Satz vervollständigen", "treble", "treble = das Dreifache der Zahl",
"He hit the ___ 20.", instr="Einsetzen")
f.ex("A2", "Satz vervollständigen", "chase", "chase = hinterherlaufen",
"Judy and Nick ___ a snake in “Zootropolis 2”.", instr="Einsetzen")
f.head("C　THE WORDS", 25)
f.match_set("B1", "Wörter zuordnen",
["to defend", "a treble", "a checkout", "the Glitterball"],
["the trophy for the Strictly winner",
"three times the number on the board",
"to win a title again",
"the last darts that win the game"],
["c", "b", "d", "a"],
["verteidigen", "Treble b", "Checkout d", "Glitterball a"],
instr="Wörter zuordnen")
f.head("D　PRESENT CONTINUOUS", 25)
f.bridge("Schreibe in der Verlaufsform der Gegenwart um (Dinge, die gerade passieren).")
f.ex("B1", "Umschreiben", "Littler is defending his title.", "defend → is defending",
"Littler (defend) his title. → ___", instr="Umschreiben")
f.ex("B1", "Umschreiben", "The couples are dancing two new routines.", "dance → are dancing",
"The couples (dance) two new routines. → ___", instr="Umschreiben")
f.ex("B1", "Umschreiben", "The fans are watching at Alexandra Palace.", "watch → are watching",
"The fans (watch) at Alexandra Palace. → ___", instr="Umschreiben")
f.ex("B1", "Umschreiben", "The public is voting every night.", "vote → is voting",
"The public (vote) every night. → ___", instr="Umschreiben")
f.end_report()

# col 3: image + side flow
ix = COLX[3]
image(p, "allypally.jpg", ix, 200, CW, 470)
cy5 = caption(p, ix, 670, CW, "Alexandra Palace in London — “Ally Pally”. The darts move into the Great Hall this year, with more than 5,000 fans in every session.",
"Mark Crombie — public domain, via Wikimedia Commons")
v5 = Flow(p, [(ix, CW)], int(cy5) + 18, 2560, tag="P5-col3")
v5.box("SPEAK UP AT ALLY PALLY", [
("“One hundred and eighty!” “Game on!” “He needs 32 to finish!” — three sentences to learn. Learn them, and Friday night in English is yours.", "serif", False, INK, 21.5, 1.42),
])
v5.head("THE TREBLE", 25)
v5.para("A treble is three times the number. Treble 20 is 60 — the biggest score with one dart. Three treble 20s make 180 — the biggest score with three darts. The crowd shouts it every time. The last darts are the checkout — the darts that win the game.", 22)
v5.bridge("Hinweis: Treble 20 = 60 Punkte; drei Treble 20 = 180, der perfekte Besuch.")
v5.head("AFTER THE DARTS", 25)
v5.para("After the final on January 3, one player lifts the trophy and takes £1 million. The others go home — to practice, to rest, and to next year. Ally Pally stays in London. The darts come back every December.", 22)
v5.end_report()
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · DEEP READ (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("DEEP READ", "The Lucerna", "LEVEL B2　The winter bills")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P6-main")
f.title("The Winter Bills — and the Reading Plan", 32)
f.byline("By The Lucerna newsroom　Reading level: B2")
f.para("How much does winter cost? On Wednesday, November 25, Ofgem, the energy regulator, announced the new price cap: from January 1, 2027, the typical household bill rises by 26% — from £1,723 a year to £2,166 a year. That is £443 more. It is the highest quarterly cap since the spring of 2023. About 20 million households are on standard variable tariffs — and they will all feel it.")
f.para("Energy is not only a bill. It is heat, light, and winter. The Government will pay a one-off £100 Household Energy Payment from January to about 20 million households in council tax bands A to D in England, paid through the councils; Scotland and Wales run similar schemes. The cost is £2.6 billion. But £100 is only a small part of the rise: the median household in bands A to D faces a real winter bill rise of £274. £2,166 is not only a number. It is a winter.")
f.para("There is another number to read — in the schools. On Monday, November 30, the Government unveils the biggest change to the National Curriculum in more than a decade. The heart of it is reading: daily reading-for-pleasure time in primary schools, and regular reading time in secondary schools. There will be a new statutory reading check in Year 8. The target is to halve the reading disadvantage gap by 2035, and to raise the pupils who meet the expected reading standard to at least 80% — from 75% in 2026. Today, 81% of pupils who are not disadvantaged meet the standard, but only 63% of disadvantaged pupils do.")
f.para("The plan goes further: citizenship becomes compulsory from primary school, with digital, media and financial literacy, and an oracy assessment at the end of primary school — pupils will learn to “disagree agreeably”. New vocational GCSEs — in robotics, AI and agriculture — start in 2029. The National Year of Reading becomes a permanent National Reading Movement, with £650,000 more. Reading enjoyment rose in 2026 for the first time in five years. A school that reads together learns together.")
f.para("One more number from the high street: Poundland, the discount shop, entered administration on Wednesday, November 25. AlixPartners will look for buyers for the business, in whole or in part. About 600 shops in the UK and Ireland stay open for now, and more than 10,000 jobs are at risk. Administration does not mean the shops close tomorrow — but it does mean the future is uncertain. The shops stay open. The jobs wait.")
f.para("A note on numbers: this paper prints the figures as they were published in November 2026. The SPOTY winner, the Strictly list, the jungle winner and the Matchweek 15 results are now in the boxes on pages 1, 4 and 5. VOL.8 will carry what changed.")
f.para("This issue went to press on Monday, November 30, 2026; the December results above were added before printing.", 23.5)
f.gloss("a price cap = der Höchstpreis; a bill = die Rechnung; a gap = der Unterschied.")
# practice chart
f.head("READ THE CHART", 25)
f.para("How big was the rise? The chart is the published figures of November 2026 — not a prediction.", 22)
for lab in ["Energy bill from January: £2,166 a year, up 26% (£443 more)",
    "Households affected: about 20 million",
    "Household Energy Payment: £100, one-off, from January",
    "Real winter bill rise: £274 for the median household in bands A–D",
    "Reading standard met: 75% in 2026 (target: 80% by 2035)",
    "Reading gap: 81% non-disadvantaged vs 63% disadvantaged",
    "Poundland: about 600 shops, more than 10,000 jobs at risk"]:
    f.para(lab, 22, "serif", True, OLIVE, 1.3, 2)
f.head("A　CHART READING", 25)
f.bridge("Lies das Diagramm oben und wähle die richtige Antwort.")
f.ex("B2", "Diagramm lesen", "D", "die Rechnung ab Januar: £2.166",
"The energy bill from January is... A. £1,723 · B. £1,716 · C. £2,600 · D. £2,166", size=22)
f.ex("B2", "Diagramm lesen", "B", "die Rechnung steigt um £443",
"The bill rises by... A. £100 · B. £443 · C. £274", size=22)
f.ex("B2", "Diagramm lesen", "C", "die Household Energy Payment: £100",
"The Household Energy Payment is... A. £2,166 · B. £443 · C. £100", size=22)
f.ex("B2", "Diagramm lesen", "D", "das Leseziel: 80 %",
"The reading standard target is... A. 75% · B. 63% · C. 81% · D. 80%", size=22)
f.ex("B2", "Diagramm lesen", "A", "benachteiligte Schüler: 63 % im Standard",
"Disadvantaged pupils meeting the standard: ... A. 63% · B. 75% · C. 81%", size=22)
f.ex("B2", "Diagramm lesen", "D", "Poundland: etwa 600 Geschäfte",
"Poundland has about... A. 20 million shops · B. 2,000 shops · C. 100 shops · D. 600 shops", size=22)
f.head("B　COMPREHENSION", 25)
f.bridge("Lies den Artikel auf Seite 6 und wähle die Antwort.")
f.ex("B2", "Mehrfachauswahl", "A", "der Winter ist teuer: Energierechnungen steigen",
"Winter is expensive because... A. energy bills rise · B. films cost more · C. markets close", size=22)
f.ex("B2", "Mehrfachauswahl", "B", "die £100-Zahlung: Steuerklassen A–D in England",
"The £100 payment goes to households in... A. bands A–D in Scotland only · B. council tax bands A–D in England · C. every home in the UK", size=22)
f.ex("B2", "Mehrfachauswahl", "C", "die Lesekontrolle: Klasse 8",
"The reading check will be in... A. Year 11 · B. Year 6 · C. Year 8", size=22)
f.ex("B2", "Mehrfachauswahl", "B", "Poundland ging am 25. Nov. in Verwaltung",
"Poundland entered administration on... A. Nov 23 · B. Nov 25 · C. Dec 13", size=22)
f.ex("B2", "Mehrfachauswahl", "B", "die Geschäfte bleiben geöffnet",
"The shops stay... A. closed from today · B. open for now · C. open only on Sundays", size=22)
f.ex("B2", "Mehrfachauswahl", "A", "VOL.8: was sich nach Redaktionsschluss änderte",
"What will VOL.8 carry? A. what changed after press time · B. the 2024 news · C. the 2023 news", size=22)
f.head("C　SENTENCES", 25)
f.bridge("Vervollständige die Sätze mit Wörtern aus dem Artikel.")
f.ex("B2", "Satz vervollständigen", "rises", "rise → rises",
"The typical bill ___ from £1,723 to £2,166 a year.", instr="Einsetzen")
f.ex("B2", "Satz vervollständigen", "rise", "rise = steigen",
"The bill will ___ by £443 a year.", instr="Einsetzen")
f.ex("B2", "Satz vervollständigen", "halve", "halve = halbieren",
"The plan is to ___ the reading gap by 2035.", instr="Einsetzen")
f.ex("B2", "Satz vervollständigen", "meet", "meet = erreichen",
"At least 80% of pupils should ___ the reading standard.", instr="Einsetzen")
f.ex("B1", "Satz vervollständigen", "entered", "enter → entered",
"Poundland ___ administration on November 25.", instr="Einsetzen")
f.ex("B1", "Satz vervollständigen", "rose", "rise → rose",
"Reading enjoyment ___ in 2026 for the first time in five years.", instr="Einsetzen")
f.end_report()

# col 3: terms box (no photo on this page; the chart carries it)
ix = COLX[3]
v6 = Flow(p, [(ix, CW)], 200, 2560, tag="P6-col3")
v6.box("A PRACTICE BILL", [
("Your winter bill: electricity £80 a month · gas £63 a month — £143 a month, or about £1,716 a year. A 26% rise adds about £37 a month, to £180 a month. The numbers are practice numbers — they teach how to read a bill, not what you will pay.", "serif", False, INK, 21.5, 1.4),
])
v6.box("THREE WINTER NUMBERS", [
("26% rise · £2,166 energy bill · £100 payment. Three numbers, one winter.", "serif", False, INK, 21.5, 1.42),
])
v6.head("A BILL IS A NUMBER", 25)
v6.para("A bill is a number — until you have to pay it. Learn the numbers, and the winter makes sense.", 22)
v6.bridge("Hinweis: Eine Rechnung ist eine Zahl — bis man sie bezahlen muss.")
v6.head("WHAT IS A PRICE CAP?", 25)
v6.para("A price cap is the highest price a company may charge. Ofgem sets it every three months. The cap does not set your bill — it sets the highest price per unit. Use less, pay less.", 22)
v6.bridge("Hinweis: Die Obergrenze begrenzt den Preis, nicht deine Rechnung.")
v6.end_report()
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
