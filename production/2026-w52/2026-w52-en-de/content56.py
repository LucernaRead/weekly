# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5　YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("YOUTH", "The Lucerna", "LEVEL B1　Young players, big ice")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P5-main")
f.title("Young Players, Big Ice — and the Darts Come Back", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("On Boxing Day, Canada's young ice hockey players open their home championship. The World Junior Championship runs from December 26 to January 5 in Edmonton and Red Deer, in Alberta. Canada play Switzerland first, on Saturday, December 26, at 5 p.m. local time. In their group are Czechia, Latvia and Norway. Young players, far from home, play for their country. It is Christmas week.")
f.para("For Canadian families, this championship is a Christmas tradition on television. Canada named a roster of twenty-two players on December 7, with no long selection camp this year. Before the championship, Canada play a warm-up match against Sweden on Tuesday, December 22. Then the real games begin — on the day after Christmas.")
f.box("CANADA — THE SCORE", [
("Canada won the opening match on Saturday, December 26, in Edmonton, beating Switzerland 7–3. Braeden Cootes scored three goals — a hat trick.", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("In London, the darts rest — and then come back. The World Darts Championship at Alexandra Palace has 128 players this year, in the Great Hall for the first time. The second round runs until Wednesday, December 23. Then the championship stops for Christmas, from December 24 to December 26, and the third round starts again on Sunday, December 27. Luke Littler, the champion, wants a third title in a row. The final is on Sunday, January 3 — read it in VOL.10.")
f.box("DARTS — THIRD ROUND", [
("The third round was played from Sunday, December 27 to Tuesday, December 29. Sun, Dec 27: Wattimena 4–2 Gawlas; Dekker 4–1 Doets; Cross 4–0 Rydz; Schindler 4–2 Ratajski; Greaves 4–2 Drayton; Littler 4–2 Williams. Mon, Dec 28: Soutar 4–1 Springer; Gilding 4–2 Self; Anderson 4–1 Hood; Ross Smith 4–1 Zonneveld; Humphries 4–0 Edhouse; Gurney 4–3 van Veen. Tue, Dec 29: Crabtree 4–2 Leung; Chisnall 4–2 Hopp; Bunting 4–1 van Barneveld; Joyce 4–2 van Gerwen.", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("The cinemas are busy too. Two big films opened last week, and the family films run all through the school holidays, with new ones on December 23 and 24. Book early, go with friends, and tell the story afterwards in five English sentences — page 3 shows you how.", 23.5)
f.para("The darts crowd is part of the show. Fans wear fancy dress, sing together, and shout “One hundred and eighty!” for a perfect visit. At Alexandra Palace, the championship is a party and a sport at the same time — which is why young fans love it, and why the Christmas break feels so long.")
f.para("And if you are not at the ice or the darts, there is the cinema. The school holidays make this a very busy week for family films. Choose a film, buy popcorn, and afterwards tell the story in five English sentences. Young players, young fans, young English — Christmas week is for all of them.")
f.gloss("a roster = die Liste der Spieler einer Mannschaft; a warm-up = ein Übungsspiel; fancy dress = lustige Kleidung für eine Feier.")
f.head("A　COMPREHENSION", 25)
f.bridge("Lies den Artikel auf Seite 5 und wähle die richtige Antwort.")
f.ex("B1", "Mehrfachauswahl", "A", "Kanada eröffnet am 26. Dez.",
"Canada open the championship on... A. Sat, Dec 26　B. Tue, Dec 22　C. Sun, Jan 3", size=22)
f.ex("B1", "Mehrfachauswahl", "D", "Kanada zuerst gegen die Schweiz",
"Canada play first against... A. Sweden　B. Norway　C. Latvia　D. Switzerland", size=22)
f.ex("B1", "Mehrfachauswahl", "B", "in Edmonton und Red Deer",
"The championship is in... A. Toronto　B. Edmonton and Red Deer　C. Vancouver", size=22)
f.ex("B1", "Mehrfachauswahl", "C", "128 Darts-Spieler",
"Players at the darts championship: ... A. 22　B. 64　C. 128", size=22)
f.ex("B1", "Mehrfachauswahl", "A", "Darts-Pause 24.–26. Dez.",
"The darts stop for Christmas from... A. Dec 24 to Dec 26　B. Dec 21 to Dec 23　C. Dec 27 to Jan 3", size=22)
f.ex("B1", "Mehrfachauswahl", "D", "das Darts-Finale ist am 3. Jan.",
"The darts final is on... A. Dec 23　B. Dec 26　C. Dec 27　D. Sun, Jan 3", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Vervollständige die Sätze mit den Wörtern aus dem Artikel.")
f.ex("B1", "Satz vervollständigen", "play", "play = an einem Spiel teilnehmen",
"Canada ___ Switzerland first.", instr="Einsetzen")
f.ex("B1", "Satz vervollständigen", "runs", "run → runs",
"The championship ___ from December 26 to January 5.", instr="Einsetzen")
f.ex("B1", "Satz vervollständigen", "starts", "start → starts",
"The third round ___ again on December 27.", instr="Einsetzen")
f.ex("A2", "Satz vervollständigen", "home", "home = wo du wohnst",
"Young players, far from ___, play for their country.", instr="Einsetzen")
f.head("C　THE WORDS", 25)
f.match_set("B1", "Wörter zuordnen",
["a roster", "a warm-up", "fancy dress", "a treble"],
["funny clothes for a party",
"three times the number on the board",
"the list of players in a team",
"a practice match"],
["c", "d", "a", "b"],
["roster c", "warm-up d", "fancy dress a", "treble b"],
instr="Wörter zuordnen")
f.head("D　PRESENT CONTINUOUS", 25)
f.bridge("Schreibe im Present Continuous um (Dinge, die gerade passieren).")
f.ex("B1", "Umschreiben", "The fans are watching in Edmonton.", "watch → are watching",
"The fans (watch) in Edmonton. → ___", instr="Umschreiben")
f.ex("B1", "Umschreiben", "Littler is defending his title.", "defend → is defending",
"Littler (defend) his title. → ___", instr="Umschreiben")
f.ex("B1", "Umschreiben", "Young players are playing for their country.", "play → are playing",
"Young players (play) for their country. → ___", instr="Umschreiben")
f.ex("B1", "Umschreiben", "The crowd is singing at Alexandra Palace.", "sing → is singing",
"The crowd (sing) at Alexandra Palace. → ___", instr="Umschreiben")
f.end_report()

ix = COLX[3]
image(p, "allypally.jpg", ix, 200, CW, 470)
cy5 = caption(p, ix, 670, CW, "Der Alexandra Palace in London — „Ally Pally“. Die Darts ruhen zu Weihnachten, dann beginnt die dritte Runde wieder am 27. Dezember.",
"Robert-brook — CC0, via Wikimedia Commons")
v5 = Flow(p, [(ix, CW)], int(cy5) + 18, 2560, tag="P5-col3")
v5.box("SPEAK UP AT ALLY PALLY", [
("“One hundred and eighty!” — the crowd shouts it every time. Learn three sentences: “Game on!” “He needs 32.” “He wins!” Sunday night in English starts here.", "serif", False, INK, 21.5, 1.42),
])
v5.head("THE TREBLE", 25)
v5.para("A treble is three times the number. Treble 20 is 60 — the biggest score with one dart. Three treble 20s make 180. The last darts are the checkout — the darts that win the game.", 22)
v5.bridge("Hinweis: Treble 20 = 60 Punkte; drei Treble 20 = 180, der perfekte Besuch.")
v5.head("AFTER THE DARTS", 25)
v5.para("After the final on Sunday, January 3, one player lifts the trophy. The others go home — to practice, to rest, and to next year. Ally Pally stays in London. The darts come back every December.", 22)
v5.end_report()
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6　DEEP READ (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("DEEP READ", "The Lucerna", "LEVEL B2　Winter here, summer there")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P6-main")
f.title("Winter Here, Summer There", 32)
f.byline("By The Lucerna newsroom　Reading level: B2")
f.para("In December, the same date can mean winter and summer. On Monday, December 21, London has seven hours and forty-nine minutes of daylight, and the sun sets before four in the afternoon. On the same day in Melbourne and Sydney, it is high summer: long evenings, hot days, and sport played outside in the sun. The English-speaking world does not share a season. It shares a calendar.")
f.para("That is why Boxing Day looks so different in different places. In England, seven football matches are played in the cold, four of them at 3 p.m. under a television blackout that protects the stadiums. In Melbourne, a Test match begins in summer heat. In Sydney, yachts sail 628 nautical miles to Hobart. In Edmonton, young Canadians play ice hockey indoors, in a Canadian winter. One holiday, winter and summer.")
f.para("The calendar bends, too. Because Boxing Day falls on a Saturday this year, Britain takes its bank holiday on Monday, December 28. New Zealand does the same for workers who do not usually work on Saturday; Saturday workers keep Saturday. The roads tell the other half of the story: about 24.9 million cars on Friday, December 18, more than 23 million a day from December 21 to 23, no trains on Christmas Day, and only a few on Boxing Day. A country stops — and then it plays.")
f.para("Even the songs follow the season. A Christmas song can come back every year because December comes back every year: the same shops, the same films, the same fixtures. Wham! were Christmas Number One in 2023 and 2024 and are running again. Streaming has made the past permanent — every December, the old songs are new again.")
f.para("This issue went to press on Monday, December 14, 2026. The results of Christmas week — the song, the scores, the race — are not known yet; VOL.10 will carry them, and what changed.")
f.para("The engineering works tell the same story from the other side. With fewer people travelling, Britain repairs its railways at Christmas: Birmingham New Street has no trains from December 24 to 28, and Paddington loses its Great Western trains from December 27 into January. The country uses the quiet week to fix the lines that the busy weeks wear out.")
f.para("There is an economy of leftovers, too. The food bought for one day feeds three: cold turkey on Boxing Day, sandwiches on December 27, soup after that. The sport, the songs and the films all run on the same fuel — people at home, with time. Christmas week is the one week when the calendar, not the clock, decides the day.")
f.gloss("daylight = das Licht des Tages; a blackout = kein Live-Fußball im britischen Fernsehen am Samstagnachmittag; permanent = für immer bleibend.")
f.head("READ THE CHART", 25)
f.para("The numbers of Christmas week, published or estimated in December 2026. The car numbers are AA estimates, not counts.", 22)
for lab in ["London daylight, Dec 21: 7 hours 49 minutes",
    "Edinburgh daylight, Dec 21: 6 hours 58 minutes",
    "Cars on British roads, Dec 18: about 24.9 million (AA estimate)",
    "Cars each day, Dec 21–23: more than 23 million",
    "Premier League matches, Dec 26: seven (four at 3 p.m.)",
    "Sydney to Hobart: 628 nautical miles, 81st race",
    "World Junior Championship: Dec 26 to Jan 5, Edmonton"]:
    f.para(lab, 22, "serif", True, OLIVE, 1.3, 2)
f.head("A　CHART READING", 25)
f.bridge("Lies die Dezember-Tabelle oben und wähle die richtige Antwort.")
f.ex("B2", "Diagramm lesen", "D", "London: 7 Std. 49 Min. Tageslicht",
"London daylight on December 21 is... A. 6 hours 58 minutes　B. 12 hours　C. 5 hours 49 minutes　D. 7 hours 49 minutes", size=22)
f.ex("B2", "Diagramm lesen", "B", "ca. 24,9 Mio. Autos am 18. Dez.",
"Cars on December 18: about... A. 23 million　B. 24.9 million　C. 7 million", size=22)
f.ex("B2", "Diagramm lesen", "C", "sieben Spiele, vier um 15 Uhr",
"Matches at 3 p.m. on Boxing Day: ... A. seven　B. three　C. four", size=22)
f.ex("B2", "Diagramm lesen", "D", "628 Seemeilen",
"The Sydney to Hobart race is... A. 81 nautical miles　B. 100 nautical miles　C. 26 nautical miles　D. 628 nautical miles", size=22)
f.ex("B2", "Diagramm lesen", "A", "Ende der Meisterschaft: 5. Jan.",
"The World Junior Championship ends on... A. Jan 5　B. Dec 26　C. Jan 3", size=22)
f.ex("B2", "Diagramm lesen", "D", "Edinburgh: 6 Std. 58 Min. Tageslicht",
"Edinburgh daylight is... A. 7 hours 49 minutes　B. 24.9 million　C. 628 minutes　D. 6 hours 58 minutes", size=22)
f.head("B　COMPREHENSION", 25)
f.bridge("Lies den Artikel auf Seite 6 und wähle die richtige Antwort.")
f.ex("B2", "Mehrfachauswahl", "A", "dasselbe Datum: Winter und Sommer",
"In December, the same date can mean... A. winter and summer　B. two winters　C. no season", size=22)
f.ex("B2", "Mehrfachauswahl", "B", "der Blackout schützt die Stadien",
"The 3 p.m. blackout protects... A. television　B. the stadiums　C. the shops", size=22)
f.ex("B2", "Mehrfachauswahl", "C", "der Feiertag ist am 28. Dez.",
"Britain takes its bank holiday on... A. Dec 25　B. Dec 26　C. Mon, Dec 28", size=22)
f.ex("B2", "Mehrfachauswahl", "B", "Wham! waren 2023 und 2024 Nummer eins",
"Wham! were Christmas Number One in... A. 2025　B. 2023 and 2024　C. 2020", size=22)
f.ex("B2", "Mehrfachauswahl", "B", "keine Züge zu Weihnachten",
"On Christmas Day there are... A. many trains　B. no trains　C. night trains", size=22)
f.ex("B2", "Mehrfachauswahl", "A", "VOL.10 bringt, was sich änderte",
"What will VOL.10 carry? A. what changed after press time　B. the 2024 news　C. the 2023 news", size=22)
f.head("C　SENTENCES", 25)
f.bridge("Vervollständige die Sätze mit den Wörtern aus dem Artikel.")
f.ex("B2", "Satz vervollständigen", "means", "mean → means",
"The same date ___ winter and summer.", instr="Einsetzen")
f.ex("B2", "Satz vervollständigen", "protects", "protect → protects",
"The blackout ___ the stadiums.", instr="Einsetzen")
f.ex("B2", "Satz vervollständigen", "falls", "fall → falls",
"Boxing Day ___ on a Saturday this year.", instr="Einsetzen")
f.ex("B2", "Satz vervollständigen", "sail", "sail = mit dem Boot reisen",
"The yachts ___ 628 nautical miles to Hobart.", instr="Einsetzen")
f.ex("B1", "Satz vervollständigen", "begins", "begin → begins",
"The Test ___ in summer heat.", instr="Einsetzen")
f.ex("B1", "Satz vervollständigen", "stops", "stop → stops",
"A country ___ — and then it plays.", instr="Einsetzen")
f.end_report()

ix = COLX[3]
v6 = Flow(p, [(ix, CW)], 200, 2560, tag="P6-col3")
v6.box("WHY A BLACKOUT?", [
("The Saturday 3 p.m. blackout is an old British rule: if every match were live on television, small stadiums would empty. So the 3 p.m. matches belong to the people in the seats — and the television matches come before and after.", "serif", False, INK, 21.5, 1.4),
])
v6.box("THREE DECEMBER NUMBERS", [
("7 hours 49 minutes of daylight　24.9 million cars　628 nautical miles. Three numbers, one December.", "serif", False, INK, 21.5, 1.42),
])
v6.head("A CALENDAR, NOT A SEASON", 25)
v6.para("The English-speaking world does not share a season. It shares a calendar — and on December 26, the calendar is full.", 22)
v6.bridge("Hinweis: ein Kalender, keine Jahreszeit — der 26. Dezember in Winter und Sommer.")
v6.head("WHAT IS A BANK HOLIDAY?", 25)
v6.para("A bank holiday is a public holiday in Britain. When Christmas Day or Boxing Day falls on a weekend, the holiday moves to the next weekday — this year, Monday, December 28.", 22)
v6.bridge("Hinweis: Der Feiertag wandert, das Datum nicht.")
v6.end_report()
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
