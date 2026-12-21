# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5　YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("YOUTH", "The Lucerna", "LEVEL B1　Young players, summer tennis")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P5-main")
f.title("Young Players, a Last Dance, a Comeback", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("In Edmonton, Canada's young ice hockey players are in the hard part of their home championship. The group games run all week at Rogers Place: Latvia on Monday, December 28, Norway on Tuesday, December 29, and Czechia on Thursday, December 31, all at 5 p.m. Alberta time. New Year's Day is a rest day. Then, on Saturday, January 2, come four quarter-finals in one day — win, and you play for a medal; lose, and you go home.")
f.para("For Canadian families, this championship is a Christmas tradition on television, and the young players feel it. They are far from home at New Year, playing for their country in front of a home crowd. Young players, far from home, play for their country — and this week, home is watching.")
f.box("CANADA — FROM VOL.9", [
("Canada opened against Switzerland on Saturday, December 26, in Edmonton. The score was not known at press time; it is printed here. 【TO-FILL T5】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("In New Zealand, young fans are saying goodbye to a festival. Rhythm and Vines, at a vineyard near Gisborne, runs from December 28 to December 31 — the last time in Gisborne before it moves in 2027. The theme is “The Final Dance in Gisborne”: John Summit plays on December 29, KI/KI on December 30, and Netsky and Sir Dave Dobbyn close the year on December 31. Gisborne is one of the first cities in the world to see the New Year sunrise, at about 5:46 a.m. on January 1.")
f.para("In Australia, the tennis season opens. The United Cup, a mixed team championship of 18 countries, starts on Friday, January 1, in Perth, and in Sydney on Saturday, January 2, France play Great Britain. For Emma Raducanu it is a comeback: her first match in more than six months, against Diane Parry. On Sunday, January 3, Australia play Great Britain in Sydney and Canada play Italy in Perth. Each tie is a men's singles, a women's singles and a mixed doubles.")
f.para("Three kinds of young: players on ice, dancers in a vineyard, a tennis player coming back. The year turns, and all of them start again.", 23.5)
f.para("The darts crowd is part of the show too (page 4). Fans wear fancy dress, sing together, and shout “One hundred and eighty!” for a perfect visit. At Alexandra Palace, the championship is a party and a sport at the same time — which is why young fans love it, and why the final on Sunday feels so big.")
f.para("And if you are not at the ice, the festival or the tennis, there is the first sunrise. Stand somewhere high on January 1, watch the light come, and tell the morning in five English sentences. Young players, young fans, young English — the new year is for all of them.")
f.para("Relegation is the shadow side of Saturday: the weakest teams play to stay in the top group, and losing hurts for a year. Youth sport is honest that way. The same day holds medal dreams and relegation fear, sometimes in the same building.")
f.para("The first sunrise works the same way. In Gisborne the dancers watch the light come up over the sea; in Edinburgh the streets are still dark at breakfast. The new year does not arrive everywhere at once, and it does not look the same. That is the lesson of the week: one calendar, many mornings.")
f.para("A comeback is a story everybody understands. Raducanu has been away for more than six months; on Saturday she walks back onto a court in Sydney, in summer, with a crowd watching. Win or lose, the first match back is the hard one. The year turns, and she starts again.")
f.gloss("a quarter-final = die Runde vor dem Halbfinale; a comeback = eine Rückkehr nach einer Pause; a tie = ein Mannschaftsspiel im Tennis; a vineyard = ein Hof, auf dem Trauben wachsen.")
f.head("A　COMPREHENSION", 25)
f.bridge("Lies den Artikel auf Seite 5 und wähle die richtige Antwort.")
f.ex("B1", "Mehrfachauswahl", "A", "Kanada gegen Lettland am 28. Dez.",
"Canada play Latvia on... A. Mon, Dec 28　B. Tue, Dec 29　C. Thu, Dec 31", size=22)
f.ex("B1", "Mehrfachauswahl", "D", "vier Viertelfinals am 2. Jan.",
"The quarter-finals are on... A. Dec 31　B. Jan 1　C. Jan 3　D. Sat, Jan 2", size=22)
f.ex("B1", "Mehrfachauswahl", "B", "Rhythm and Vines bei Gisborne",
"Rhythm and Vines is near... A. Auckland　B. Gisborne　C. Sydney", size=22)
f.ex("B1", "Mehrfachauswahl", "C", "18 Länder beim United Cup",
"Countries in the United Cup: ... A. 8　B. 12　C. 18", size=22)
f.ex("B1", "Mehrfachauswahl", "A", "Raducanu spielt gegen Parry",
"Raducanu's comeback match is against... A. Diane Parry　B. a Canadian　C. an Australian", size=22)
f.ex("B1", "Mehrfachauswahl", "D", "Sonnenaufgang ca. 5:46 Uhr",
"The Gisborne sunrise on January 1 is at about... A. 9 p.m.　B. midnight　C. 1 p.m.　D. 5:46 a.m.", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Vervollständige die Sätze mit den Wörtern aus dem Artikel.")
f.ex("B1", "Satz vervollständigen", "play", "play = an einem Spiel teilnehmen",
"Canada ___ Czechia on December 31.", instr="Einsetzen")
f.ex("B1", "Satz vervollständigen", "runs", "run → runs",
"The festival ___ from December 28 to December 31.", instr="Einsetzen")
f.ex("B1", "Satz vervollständigen", "starts", "start → starts",
"The United Cup ___ on January 1.", instr="Einsetzen")
f.ex("A2", "Satz vervollständigen", "home", "home = wo du wohnst",
"Young players, far from ___, play for their country.", instr="Einsetzen")
f.head("C　THE WORDS", 25)
f.match_set("B1", "Wörter zuordnen",
["a quarter-final", "a comeback", "a tie", "a vineyard"],
["a farm where grapes grow",
"one team match in tennis",
"the round before the semi-final",
"a return after time away"],
["c", "d", "b", "a"],
["quarter-final c", "comeback d", "tie b", "vineyard a"],
instr="Wörter zuordnen")
f.head("D　PRESENT CONTINUOUS", 25)
f.bridge("Schreibe im Present Continuous um (Dinge, die gerade passieren).")
f.ex("B1", "Umschreiben", "The fans are watching in Edmonton.", "watch → are watching",
"The fans (watch) in Edmonton. → ___", instr="Umschreiben")
f.ex("B1", "Umschreiben", "Raducanu is making a comeback.", "make → is making",
"Raducanu (make) a comeback. → ___", instr="Umschreiben")
f.ex("B1", "Umschreiben", "Young players are playing for their country.", "play → are playing",
"Young players (play) for their country. → ___", instr="Umschreiben")
f.ex("B1", "Umschreiben", "The dancers are dancing in Gisborne.", "dance → are dancing",
"The dancers (dance) in Gisborne. → ___", instr="Umschreiben")
f.end_report()

ix = COLX[3]
image(p, "sydney.jpg", ix, 200, CW, 470)
cy5 = caption(p, ix, 670, CW, "Sommerhimmel über dem Hafen von Sydney, Australien, mit der Brücke am Rand. Der United Cup kommt am 2. Januar nach Sydney.",
"Dinkum — CC0, via Wikimedia Commons")
v5 = Flow(p, [(ix, CW)], int(cy5) + 18, 2560, tag="P5-col3")
v5.box("SPEAK UP AT THE TENNIS", [
("“Come on!” — the crowd shouts it every game. Learn three sentences: “What a shot!” “She needs one more game.” “She wins!” Sunday in English starts here.", "serif", False, INK, 21.5, 1.42),
])
v5.head("THE TIE", 25)
v5.para("A United Cup tie is three matches: a men's singles, a women's singles and a mixed doubles. Win two, and your country wins the tie. Men and women, one team — that is the idea.", 22)
v5.head("THE FIRST SUNRISE", 25)
v5.para("Gisborne sees the sun at about 5:46 a.m. on January 1 — one of the first cities on Earth. London waits until after 8 a.m. Same morning, different light.", 22)
v5.box("SAY IT AT THE ICE", [
("“What a save!” “One more goal!” “We are winning!” Three sentences, and Edmonton is yours.", "serif", False, INK, 21.5, 1.42),
])
v5.bridge("Hinweis: a tie = drei Matches; zwei gewinnen, das Tie gewinnen.")
v5.head("AFTER THE QUARTER-FINALS", 25)
v5.para("After Saturday, January 2, four hockey teams are left. The semi-finals are on Monday, January 4, and the medal games on Tuesday, January 5 — read them in VOL.11.", 22)
v5.end_report()
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6　DEEP READ (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("DEEP READ", "The Lucerna", "LEVEL B2　Honours: who gets a medal?")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P6-main")
f.title("Honours: Who Gets a Medal, and Why?", 32)
f.byline("By The Lucerna newsroom　Reading level: B2")
f.para("Every year in late December, Britain publishes a list. The New Year Honours list names people who have done something for their community or their country: teachers, nurses, charity workers, athletes, actors. The list appears in The Gazette, the official record, and on GOV.UK. For most people on it, the honour is a complete surprise — the letter arrives before the list, and the secret must be kept.")
f.para("The letters after a name are a code, and the code can be read. BEM is the British Empire Medal. MBE means Member of the Order of the British Empire; OBE means Officer; CBE means Commander. Above them come knighthoods and damehoods, and the person becomes Sir or Dame. Most honours are at the lower levels, for local work: in the 2026 list, 1,157 people were named, and nearly nine in ten received a BEM, MBE or OBE.")
f.box("THE 2027 LIST — THIS WEEK", [
("The New Year Honours 2027 list is published in late December. The names and the total were not known at press time; they are printed here. 【TO-FILL T8】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("That is the point of the list, and also the argument about it. Supporters say it honours quiet service: the volunteer who ran the food bank for twenty years stands in the same list as the famous singer. Critics ask why an empire that no longer exists is still in the name, and whether famous people need medals at all. Every December, the list starts the same national conversation — which is itself a kind of tradition.")
f.para("This issue went to press on Monday, December 21, 2026. The results of the week — the honours list, the darts final, the quarter-finals — are not known yet; VOL.11 will carry them, and what changed.")
f.para("There is an economy of honour, too. An honour costs the state almost nothing: a medal, a ceremony, a line in The Gazette. What it buys is a story a country tells about itself — that service is seen, and thanked, in public. The list is long because the story needs many names, most of them unknown, all of them local.")
f.para("For the language learner, the list is a reading exercise with real stakes. Each name comes with a short citation: what the person did, and where. Read ten citations and you have read a map of British life — schools, hospitals, sports clubs, lifeboats. The code is not hard. The country is in the details.")
f.para("Read the citations and a pattern appears: years, not moments. Twenty years of volunteering. Thirty years of teaching. A lifetime of one small thing, done well, in one place. The list rewards duration — the opposite of the viral moment. In a week of countdowns and finals, the honours list is the slow story.")
f.para("Other countries do it differently, and the comparison is instructive. Some honour only a few people a year; Britain honours more than a thousand. A long list says that service is ordinary and everywhere. A short list says it is rare. Britain has chosen the long list, and defends it every December.")
f.gloss("an honour = eine öffentliche Auszeichnung für Dienst; a citation = der kurze Text, der sagt, warum; a medal = eine runde Auszeichnung aus Metall; service = Arbeit für andere Menschen.")
f.head("READ THE CHART", 25)
f.para("The numbers for this week. The honours numbers are from the 2026 list, published in December 2025.", 22)
for lab in ["People on the 2026 honours list: 1,157",
    "BEM, MBE or OBE: nearly nine in ten of the list",
    "Darts prize money: £5 million in total, £1 million to the winner",
    "Rest between festive matches: at least 60 hours",
    "Dry January and Veganuary: 31 days each",
    "Vancouver Polar Bear Swim: the 107th, on January 1",
    "United Cup: 18 countries, Perth and Sydney"]:
    f.para(lab, 22, "serif", True, OLIVE, 1.3, 2)
f.head("A　CHART READING", 25)
f.bridge("Lies die Tabelle oben und wähle die richtige Antwort.")
f.ex("B2", "Diagramm lesen", "D", "1.157 Menschen auf der Liste 2026",
"People on the 2026 honours list: ... A. 157　B. 1,057　C. 157,000　D. 1,157", size=22)
f.ex("B2", "Diagramm lesen", "B", "fast neun von zehn",
"BEM, MBE or OBE went to... A. one in ten　B. nearly nine in ten　C. everybody", size=22)
f.ex("B2", "Diagramm lesen", "C", "5 Millionen Pfund insgesamt",
"Darts prize money in total: ... A. £1 million　B. £60,000　C. £5 million", size=22)
f.ex("B2", "Diagramm lesen", "D", "mindestens 60 Stunden",
"Rest between festive matches: at least... A. 24 hours　B. 31 hours　C. 107 hours　D. 60 hours", size=22)
f.ex("B2", "Diagramm lesen", "A", "je 31 Tage",
"Dry January and Veganuary run for... A. 31 days　B. 18 days　C. 60 days", size=22)
f.ex("B2", "Diagramm lesen", "D", "das 107. Schwimmen",
"The Vancouver swim this year is the... A. 18th　B. 31st　C. 60th　D. 107th", size=22)
f.head("B　COMPREHENSION", 25)
f.bridge("Lies den Artikel auf Seite 6 und wähle die richtige Antwort.")
f.ex("B2", "Mehrfachauswahl", "A", "die Liste steht in The Gazette",
"The honours list appears in... A. The Gazette　B. a song　C. the fixture list", size=22)
f.ex("B2", "Mehrfachauswahl", "B", "MBE heißt Member",
"MBE means... A. Medal　B. Member　C. Minister", size=22)
f.ex("B2", "Mehrfachauswahl", "C", "meist für lokale Arbeit",
"Most honours are for... A. famous singers　B. football　C. local work", size=22)
f.ex("B2", "Mehrfachauswahl", "B", "der Brief kommt vor der Liste",
"Before the list, the person receives... A. a medal　B. a letter　C. a song", size=22)
f.ex("B2", "Mehrfachauswahl", "B", "Sir oder Dame über dem CBE",
"Above CBE, a person becomes... A. a member　B. Sir or Dame　C. an officer", size=22)
f.ex("B2", "Mehrfachauswahl", "A", "VOL.11 bringt, was sich änderte",
"What will VOL.11 carry? A. what changed after press time　B. the 2025 news　C. the 2024 news", size=22)
f.head("C　SENTENCES", 25)
f.bridge("Vervollständige die Sätze mit den Wörtern aus dem Artikel.")
f.ex("B2", "Satz vervollständigen", "means", "mean → means",
"MBE ___ Member of the Order of the British Empire.", instr="Einsetzen")
f.ex("B2", "Satz vervollständigen", "protects", "protect → protects",
"A sixty-hour rest ___ the players.", instr="Einsetzen")
f.ex("B2", "Satz vervollständigen", "falls", "fall → falls",
"January 2 ___ on a Saturday this year.", instr="Einsetzen")
f.ex("B2", "Satz vervollständigen", "stands", "stand → stands",
"The volunteer ___ in the same list as the singer.", instr="Einsetzen")
f.ex("B1", "Satz vervollständigen", "begins", "begin → begins",
"The list ___ a national conversation.", instr="Einsetzen")
f.ex("B1", "Satz vervollständigen", "keeps", "keep → keeps",
"The person ___ the secret until the list.", instr="Einsetzen")
f.end_report()

ix = COLX[3]
v6 = Flow(p, [(ix, CW)], 200, 2560, tag="P6-col3")
v6.box("HOW TO READ THE LETTERS", [
("BEM — British Empire Medal. MBE — Member. OBE — Officer. CBE — Commander. Then Sir or Dame. The higher the letters, the rarer the honour — and most honours are BEM, MBE or OBE, for local work.", "serif", False, INK, 21.5, 1.4),
])
v6.box("THREE NUMBERS", [
("1,157 people honoured　60 hours of rest　31 days of challenge. Three numbers, one week.", "serif", False, INK, 21.5, 1.42),
])
v6.head("A LIST, NOT A RACE", 25)
v6.para("Nobody wins the honours list. There is no final, no score, no champion — only names, and the work behind them. That is why the list is read slowly, name by name.", 22)
v6.head("READ TEN CITATIONS", 25)
v6.para("Try it in English: read ten citations from the list. Who? Where? How many years? Ten short texts, one map of a country — and excellent B2 reading.", 22)
v6.bridge("Hinweis: eine Liste, kein Rennen — Dienst, öffentlich gedankt.")
v6.head("WHAT IS THE GAZETTE?", 25)
v6.para("The Gazette is Britain's official record. Honours, and other state notices, are published there first — the list is official because The Gazette prints it.", 22)
v6.box("SAY IT ABOUT SERVICE", [
("“Twenty years of service.” “She ran the food bank.” “The town thanks her.” Three sentences, and the list is yours.", "serif", False, INK, 21.5, 1.42),
])
v6.head("THE SLOW STORY", 25)
v6.para("Countdowns end in seconds; finals end in hours. Service ends in decades, and the honours list is where the slow story is told. Read it slowly. That is the point.", 22)
v6.bridge("Hinweis: Die Liste ist offiziell, weil The Gazette sie druckt.")
v6.end_report()
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
