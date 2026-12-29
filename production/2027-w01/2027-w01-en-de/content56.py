# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5　YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("YOUTH", "The Lucerna", "LEVEL B1　Gold on Tuesday, tennis on Sunday")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P5-main")
f.title("Gold on Tuesday, Tennis on Sunday", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("In Edmonton, Canada, the World Junior ice hockey championship reaches its last two days. The semi-finals are on Monday, January 4, at 3:30 and 7:30 p.m. Alberta time, at Rogers Place. On Tuesday, January 5, the bronze medal game starts at 3:30 p.m. and the gold medal game at 7:30 p.m. Gold is won on Tuesday — and for the young players, it is the biggest night of their lives so far.")
f.para("Canada opened the championship at home on Saturday, December 26, and beat Switzerland 7-3, with a hat-trick — three goals — from Braeden Cootes. For Canadian families, this championship is a Christmas tradition on television. The players are far from home at New Year, playing for their country in front of a home crowd.")
f.box("THE MEDAL GAMES — RESULTS", [
("The semi-finals are on Monday, January 4, and the medal games on Tuesday, January 5, in Edmonton. The results were not known at press time; they are printed here. 【TO-FILL T3】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("In Australia, the tennis summer reaches its first final. The United Cup, a mixed team championship of 18 countries, plays its quarter-finals in Perth on Wednesday, January 6, and in Sydney on Thursday and Friday. The semi-finals are in Sydney on Saturday, January 9, and the final on Sunday, January 10, at 5:30 p.m. Each tie is a men's singles, a women's singles and a mixed doubles — men and women, one team.")
f.para("Tennis is everywhere this week. The Brisbane International runs until Sunday, January 10, and the women's ASB Classic in Auckland runs from Monday, January 4, to Sunday, January 10. All of it points one way: the Australian Open in Melbourne, from Sunday, January 17. January in tennis is a road, and every road leads to Melbourne.")
f.para("Three kinds of young: players on ice, players on hard courts, and fans learning the words. The year turns, and all of them start again.", 23.5)
f.para("The darts crowd was part of the show too (page 4). Beau Greaves became the first woman to reach the last sixteen of the World Championship, beating Jack Drayton 4-2 on Sunday, December 27. Young fans notice things like that: a door that was closed is open, and somebody their age walked through it.")
f.para("And if you are not at the ice or the tennis, there is the first week of term. Stand at the school gate on Monday, watch everybody arrive, and tell the morning in five English sentences. Young players, young fans, young English — the new year is for all of them.")
f.para("A hat-trick is the hockey version of a perfect day: three goals, one player, one night. Cootes scored after 73 seconds and twice in the third period, and the home crowd knew his name by the end. Youth sport makes names quickly — that is its gift and its pressure.")
f.para("The tennis road works the same way. Brisbane, Auckland, Perth, Sydney — then Melbourne. A young player can play four cities in three weeks and arrive at the Australian Open a different player. The calendar is a teacher, if you can keep up with it.")
f.gloss("a hat-trick = drei Tore von einem Spieler; a semi-final = die Runde vor dem Finale; a tie = ein Mannschaftsspiel im Tennis; a medal = eine runde Auszeichnung aus Metall.")
f.head("A　COMPREHENSION", 25)
f.bridge("Lies den Artikel auf Seite 5 und wähle die richtige Antwort.")
f.ex("B1", "Mehrfachauswahl", "A", "die Halbfinals sind am 4. Jan.",
"The hockey semi-finals are on... A. Mon, Jan 4　B. Tue, Jan 5　C. Thu, Dec 31", size=22)
f.ex("B1", "Mehrfachauswahl", "D", "Gold ist am 5. Jan.",
"The gold medal game is on... A. Jan 2　B. Jan 4　C. Jan 10　D. Tue, Jan 5", size=22)
f.ex("B1", "Mehrfachauswahl", "B", "Kanada schlug die Schweiz 7:3",
"Canada opened by beating Switzerland... A. 3-1　B. 7-3　C. 5-2", size=22)
f.ex("B1", "Mehrfachauswahl", "C", "18 Länder beim United Cup",
"Countries in the United Cup: ... A. 8　B. 12　C. 18", size=22)
f.ex("B1", "Mehrfachauswahl", "A", "das Finale ist in Sydney",
"The United Cup final is in... A. Sydney　B. Perth　C. Auckland", size=22)
f.ex("B1", "Mehrfachauswahl", "D", "Greaves erreichte das Achtelfinale",
"Beau Greaves was the first woman to reach... A. the final　B. the semi-final　C. the quarter-final　D. the last sixteen", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Vervollständige die Sätze mit den Wörtern aus dem Artikel.")
f.ex("B1", "Satz vervollständigen", "play", "play = an einem Spiel teilnehmen",
"The young players ___ for gold on Tuesday.", instr="Einsetzen")
f.ex("B1", "Satz vervollständigen", "runs", "run → runs",
"The Brisbane International ___ until January 10.", instr="Einsetzen")
f.ex("B1", "Satz vervollständigen", "starts", "start → starts",
"The gold medal game ___ at 7:30 p.m.", instr="Einsetzen")
f.ex("A2", "Satz vervollständigen", "home", "home = wo du wohnst",
"Young players, far from ___, play for their country.", instr="Einsetzen")
f.head("C　THE WORDS", 25)
f.match_set("B1", "Wörter zuordnen",
["a hat-trick", "a semi-final", "a tie", "a medal"],
["a round metal award",
"one team match in tennis",
"three goals by one player",
"the round before the final"],
["c", "d", "b", "a"],
["hat-trick c", "semi-final d", "tie b", "medal a"],
instr="Wörter zuordnen")
f.head("D　PRESENT CONTINUOUS", 25)
f.bridge("Schreibe im Present Continuous um (Dinge, die gerade passieren).")
f.ex("B1", "Umschreiben", "The fans are watching in Edmonton.", "watch → are watching",
"The fans (watch) in Edmonton. → ___", instr="Umschreiben")
f.ex("B1", "Umschreiben", "The players are playing for gold.", "play → are playing",
"The players (play) for gold. → ___", instr="Umschreiben")
f.ex("B1", "Umschreiben", "Young players are playing for their country.", "play → are playing",
"Young players (play) for their country. → ___", instr="Umschreiben")
f.ex("B1", "Umschreiben", "The crowd is wearing pink in Sydney.", "wear → is wearing",
"The crowd (wear) pink in Sydney. → ___", instr="Umschreiben")
f.end_report()

ix = COLX[3]
image(p, "skytower.jpg", ix, 200, CW, 470)
cy5 = caption(p, ix, 670, CW, "Der Sky Tower in Auckland, Neuseeland, über den Bäumen. Das Damenturnier ASB Classic wird diese Woche in Auckland gespielt.",
"August Dominus — CC0, via Wikimedia Commons")
v5 = Flow(p, [(ix, CW)], int(cy5) + 18, 2560, tag="P5-col3")
v5.box("SPEAK UP AT THE TENNIS", [
("“Come on!” — the crowd shouts it every game. Learn three sentences: “What a shot!” “She needs one more game.” “She wins!” Sunday in English starts here.", "serif", False, INK, 21.5, 1.42),
])
v5.head("THE TIE", 25)
v5.para("A United Cup tie is three matches: a men's singles, a women's singles and a mixed doubles. Win two, and your country wins the tie. Men and women, one team — that is the idea.", 22)
v5.head("THREE GOALS", 25)
v5.para("A hat-trick is three goals by one player in one game. Cootes scored his three against Switzerland on December 26 — and hats rained down onto the ice, as hockey crowds do.", 22)
v5.box("SAY IT AT THE ICE", [
("“What a save!” “One more goal!” “We are winning!” Three sentences, and Edmonton is yours.", "serif", False, INK, 21.5, 1.42),
])
v5.bridge("Hinweis: a tie = drei Matches; zwei gewinnen, das Tie gewinnen.")
v5.head("AFTER THE GOLD", 25)
v5.para("After Tuesday, January 5, the young players go back to their clubs, and the tennis road leads to Melbourne. The Australian Open begins on Sunday, January 17 — read it in VOL.12.", 22)
v5.end_report()
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6　DEEP READ (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("DEEP READ", "The Lucerna", "LEVEL B2　Pink: a colour that works")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P6-main")
f.title("Pink: How a Colour Raises Money", 32)
f.byline("By The Lucerna newsroom　Reading level: B2")
f.para("Every January, one cricket ground in Sydney turns pink. The New Year Test at the Sydney Cricket Ground is the Pink Test, played for the McGrath Foundation, the breast cancer charity founded by the cricketer Glenn McGrath and his late wife Jane. This year Australia play New Zealand from Monday, January 4, to Friday, January 8, and on Wednesday, January 6 — Jane McGrath Day — the crowd wears pink, and the money raised pays for cancer nurses across Australia.")
f.para("The idea is simple, and that is its strength. A colour costs nothing to wear and everything to ignore: ten thousand people in pink shirts are a photograph, a broadcast, a conversation in every home watching. The foundation's nurses support people through cancer treatment, in cities and in small towns, free of charge. Pink is a colour that works. It turns a cricket match into a national collection.")
f.box("HONOURS 2027 — AS PROMISED", [
("VOL.10 promised the New Year Honours 2027 list here. The Gazette publishes it in late December; the names and the total were not known at press time, so they are printed here from the official list. 【TO-FILL T4】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("At press time, the series is alive. In Melbourne, New Zealand closed the third day on 346 for 7, leading Australia's 228 by 118 runs, with Tom Blundell unbeaten on 111. New Zealand lead the four-Test series 1-0. Sydney is the last Test: whatever happens in Melbourne, the Pink Test decides how the summer is remembered.")
f.box("THE MELBOURNE RESULT", [
("The Melbourne Test ends by Wednesday, December 30. The result was not known at press time; it is printed here. 【TO-FILL T5】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("This issue went to press on Monday, December 28, 2026. The results of the week — the honours list, the darts final, the medal games, the Pink Test — are not known yet; VOL.12 will carry them, and what changed.")
f.para("There is an economy of colour, too. A charity that owns a colour owns a day: sponsors pay to be pink, broadcasters plan for pink, and families keep the shirt for next year. The risk is that the colour becomes the story and the nurses are forgotten. The foundation guards against it by naming the day for Jane herself — a person, not a brand.")
f.para("For the language learner, the Pink Test is a reading exercise with real stakes. The reports use the same words every year — foundation, nurse, treatment, support — until the words are yours. Read one match report a day for five days and you have read a small book about care, in the middle of a cricket match.")
f.para("Other sports borrow the idea, and the comparison is instructive. A colour, a day, a cause: the formula travels because it asks so little of each person and collects so much from the crowd. One shirt is nothing. A ground full of shirts is a hospital ward of nurses. That is the arithmetic of pink.")
f.gloss("a foundation = eine Wohltätigkeitsorganisation; a nurse = eine Person, die Kranke pflegt; treatment = medizinische Versorgung; support = Hilfe über lange Zeit.")
f.head("READ THE CHART", 25)
f.para("The numbers for this week. The honours numbers are from the 2026 list, published in December 2025.", 22)
for lab in ["Pink Test: Monday, January 4, to Friday, January 8, in Sydney",
    "Jane McGrath Day: Wednesday, January 6, day three",
    "Melbourne at press: New Zealand 346-7, leading by 118 runs",
    "FA Cup third round: 32 ties, from Friday, January 8",
    "United Cup: 18 countries, final Sunday, January 10",
    "People on the 2026 honours list: 1,157",
    "Dry January and Veganuary: 31 days each"]:
    f.para(lab, 22, "serif", True, OLIVE, 1.3, 2)
f.head("A　CHART READING", 25)
f.bridge("Lies die Tabelle oben und wähle die richtige Antwort.")
f.ex("B2", "Diagramm lesen", "D", "Jane McGrath Day: 6. Jan.",
"Jane McGrath Day is on... A. Jan 4　B. Jan 8　C. Jan 10　D. Wed, Jan 6", size=22)
f.ex("B2", "Diagramm lesen", "B", "eine Führung von 118 Runs",
"At press time, New Zealand led by... A. 18 runs　B. 118 runs　C. 228 runs", size=22)
f.ex("B2", "Diagramm lesen", "C", "32 Pokalsp.",
"FA Cup third-round ties: ... A. 16　B. 18　C. 32", size=22)
f.ex("B2", "Diagramm lesen", "D", "18 Länder",
"United Cup countries: ... A. 31　B. 32　C. 16　D. 18", size=22)
f.ex("B2", "Diagramm lesen", "A", "je 31 Tage",
"Dry January and Veganuary run for... A. 31 days　B. 18 days　C. 32 days", size=22)
f.ex("B2", "Diagramm lesen", "D", "1.157 Menschen auf der Liste 2026",
"People on the 2026 honours list: ... A. 157　B. 1,057　C. 157,000　D. 1,157", size=22)
f.head("B　COMPREHENSION", 25)
f.bridge("Lies den Artikel auf Seite 6 und wähle die richtige Antwort.")
f.ex("B2", "Mehrfachauswahl", "A", "das Geld zahlt Krebspflegekräfte",
"The Pink Test money pays for... A. cancer nurses　B. new stadiums　C. pink shirts", size=22)
f.ex("B2", "Mehrfachauswahl", "B", "Jane McGrath Day ist Tag drei",
"Jane McGrath Day is... A. day one　B. day three　C. day five", size=22)
f.ex("B2", "Mehrfachauswahl", "C", "Blundell: 111, nicht ausgeschieden",
"At press time, Blundell was unbeaten on... A. 18　B. 118　C. 111", size=22)
f.ex("B2", "Mehrfachauswahl", "B", "die Liste steht in The Gazette",
"The honours list is published in... A. a song　B. The Gazette　C. the fixture list", size=22)
f.ex("B2", "Mehrfachauswahl", "B", "Sydney ist der letzte Test",
"The Sydney match is... A. the first Test　B. the last Test　C. a friendly", size=22)
f.ex("B2", "Mehrfachauswahl", "A", "VOL.12 bringt, was sich änderte",
"What will VOL.12 carry? A. what changed after press time　B. the 2025 news　C. the 2024 news", size=22)
f.head("C　SENTENCES", 25)
f.bridge("Vervollständige die Sätze mit den Wörtern aus dem Artikel.")
f.ex("B2", "Satz vervollständigen", "means", "mean → means",
"Pink ___ support for cancer nurses.", instr="Einsetzen")
f.ex("B2", "Satz vervollständigen", "protects", "protect → protects",
"A nurse ___ a family through treatment.", instr="Einsetzen")
f.ex("B2", "Satz vervollständigen", "falls", "fall → falls",
"Jane McGrath Day ___ on a Wednesday this year.", instr="Einsetzen")
f.ex("B2", "Satz vervollständigen", "stands", "stand → stands",
"The crowd ___ in pink for the photograph.", instr="Einsetzen")
f.ex("B1", "Satz vervollständigen", "begins", "begin → begins",
"The Pink Test ___ on Monday, January 4.", instr="Einsetzen")
f.ex("B1", "Satz vervollständigen", "keeps", "keep → keeps",
"The family ___ the pink shirt for next year.", instr="Einsetzen")
f.end_report()

ix = COLX[3]
v6 = Flow(p, [(ix, CW)], 200, 2560, tag="P6-col3")
v6.box("HOW TO READ THE LETTERS", [
("BEM — British Empire Medal. MBE — Member. OBE — Officer. CBE — Commander. Then Sir or Dame. Most honours are BEM, MBE or OBE, for local work — read the 2027 list in the box on this page.", "serif", False, INK, 21.5, 1.4),
])
v6.box("THREE NUMBERS", [
("118 runs of lead　32 cup ties　31 days of challenge. Three numbers, one week.", "serif", False, INK, 21.5, 1.42),
])
v6.head("A COLOUR, NOT A RACE", 25)
v6.para("Nobody wins the Pink Test's colour. There is a match, and there is a collection, and the second matters longer. That is why the ground turns pink slowly, shirt by shirt.", 22)
v6.head("READ FIVE REPORTS", 25)
v6.para("Try it in English: read one Pink Test report a day. Who? How many runs? What did the nurses' day raise? Five short texts, one summer — and excellent B2 reading.", 22)
v6.bridge("Hinweis: eine Farbe, kein Rennen — Pflege, öffentlich gedankt.")
v6.head("WHAT IS THE GAZETTE?", 25)
v6.para("The Gazette is Britain's official record. Honours, and other state notices, are published there first — the list is official because The Gazette prints it.", 22)
v6.box("SAY IT ABOUT CARE", [
("“She is a cancer nurse.” “The town raised money.” “Pink is for Jane.” Three sentences, and the day is yours.", "serif", False, INK, 21.5, 1.42),
])
v6.head("THE SLOW STORY", 25)
v6.para("Finals end in hours; treatment takes months, and the nurses stay. The Pink Test is where the slow story wears a bright colour. Read it slowly. That is the point.", 22)
v6.bridge("Hinweis: Die Liste ist offiziell, weil The Gazette sie druckt.")
v6.end_report()
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
