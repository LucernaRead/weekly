# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURE　Culture", "The Lucerna", "A2 → B1　A record price　Un tableau à prix record")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P3-main")
f.title("A Van Gogh Sells for £145 Million", 32)
f.byline("By The Lucerna newsroom　Reading level: A2 → B1")
f.para("On Thursday, November 19, a painting sold for $190.4 million — £145 million — at Sotheby's in New York. It is “Blossoming Chestnut Trees”, by Vincent van Gogh. It is the highest price ever paid for a Van Gogh, and the second-highest price ever at Sotheby's. The painting had never been sold at auction before. It came from the Blaquier-Arrieta collection.")
f.para("That night, Sotheby's sold impressionist and modern art for $777.8 million — £591 million — in one evening. It is the highest single-evening total in the auction house's history. A painting can cost £145 million — and still be a tree in spring.")
f.para("At the cinema, the witches are still winning. “Wicked: For Good” opened on Saturday, November 21, and took £17.8 million in its first three days in Britain and Ireland — the biggest opening since “Barbie” took £18.5 million in 2023. With previews, the total is £18.9 million. The opening is 30% bigger than the first film's.")
f.para("The fox opens this week. “Zootropolis 2” opens on Thursday, November 26, in 618 cinemas. Judy Hopps, the rabbit police officer, and Nick Wilde, the fox, are back — and they chase a snake, Gary De'Snake, voiced by Ke Huy Quan. The first film, in 2016, took more than $1 billion around the world and won the Oscar for Best Animated Feature.")
f.box("OPENING NUMBERS — TO FILL IN", [
("“Zootropolis 2” opens on Thursday, November 26. The first weekend is November 27–29, after this issue goes to press. The opening numbers will be filled in here before printing. 【TO-FILL T5】", "serif", False, INK, 20.5, 1.35),
("« Zootropolis 2 » sort jeudi 26 novembre; le premier week-end est du 27 au 29 novembre, après la clôture. Les chiffres d'ouverture seront ajoutés avant l'impression.", "sans", False, GREY, 20.5, 1.35),
], tsize=20.5)
f.para("The Christmas Number One is not a song. It is a race. The counting week is Friday, December 18, to Thursday, December 24. The result comes out on Christmas Day, Friday, December 25, on BBC Radio 1's Official Chart show. The runners are already in: Sam Fender, with his cover of the Rolling Stones' “You Can't Always Get What You Want” — the song from this year's John Lewis Christmas advert; Olivia Rodrigo, with her first Christmas single, “take me home (4 christmas)”, out on November 6; Wham!, with “Last Christmas” — Number One in 2023 and 2024; Elton John and CMAT, with “Step Into Christmas”; and Queen, with “Thank God It's Christmas… Again!”")
f.para("Who will win? Nobody knows — and this paper does not print betting odds. The odds change every day, and they are not the story. The story is the songs — and the race is still open.")
f.box("COMING SOON　Bientôt", [
("Nov 21 — “Wicked: For Good” opens. £17.8 million in three days — the biggest opening since “Barbie”.", "serif", False, INK, 21.5, 1.4),
("Nov 26 — “Zootropolis 2” opens in 618 cinemas. Judy and Nick chase a snake.", "serif", False, INK, 21.5, 1.4),
("Dec 25 — Christmas Number One is announced on BBC Radio 1. The counting week is Dec 18–24.", "serif", False, INK, 21.5, 1.4),
])
f.para("A film is not only a story — it is also English practice. Listen for three things: the catchphrase (the line everybody repeats), the joke (why does the room laugh?), and the ending (happy, sad, or open?). After the film, try to tell the story in five English sentences.", 23.5)
f.para("And if you stay at home, the same rule works for a series: one episode, five sentences, in English. The best five-sentence reviews will be printed in VOL.7 — send yours to the newsroom.", 23.5)
f.gloss("Explication | an auction = enchères · a record = record · a preview = avant-première · a single = single.")
f.head("A　COMPREHENSION", 25)
f.bridge("Lisez l'article de la page 3 et choisissez la bonne réponse.")
f.ex("A2", "Choix multiple", "D", "Tableau de Van Gogh: 145 M £",
"The Van Gogh painting sold for... A. £17.8 million · B. £591 million · C. £18.5 million · D. £145 million", size=22)
f.ex("A2", "Choix multiple", "A", "Titre du tableau: « Blossoming Chestnut Trees »",
"The painting is called... A. “Blossoming Chestnut Trees” · B. “The Christmas Tree” · C. “Last Christmas”", size=22)
f.ex("A2", "Choix multiple", "D", "Sotheby's: 777,8 M $ en une soirée",
"The Sotheby's evening total was... A. $190.4 million · B. $1 billion · C. $591 million · D. $777.8 million", size=22)
f.ex("B1", "Choix multiple", "C", "« Wicked: For Good »: 17,8 M £ en trois jours",
"“Wicked: For Good” took £17.8 million in... A. one day · B. one month · C. three days", size=22)
f.ex("B1", "Choix multiple", "D", "« Zootropolis 2 » sort le 26 novembre",
"“Zootropolis 2” opens on... A. Nov 21 · B. Dec 25 · C. Nov 19 · D. Nov 26", size=22)
f.ex("B1", "Choix multiple", "C", "Le numéro un de Noël sera connu le 25 décembre",
"The Christmas Number One is announced on... A. Dec 18 · B. Dec 24 · C. Dec 25", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Complète les phrases d'après le texte.")
f.ex("A2", "Compléter", "opens", "open, 3e personne : opens",
"The film ___ on November 26.", instr="Complétez")
f.ex("A2", "Compléter", "painted", "paint → painted",
"Van Gogh ___ the trees in 1890.", instr="Complétez")
f.ex("B1", "Compléter", "won", "win → won",
"The first film ___ an Oscar in 2016.", instr="Complétez")
f.ex("B1", "Compléter", "covers", "cover, 3e pers.: covers",
"Sam Fender ___ the Rolling Stones song.", instr="Complétez")
f.head("C　THE WORDS", 25)
f.match_set("A2", "Appariement",
["an auction", "a record", "a preview", "a single"],
["a song released on its own",
"a sale where the highest price wins",
"the best result ever",
"a showing before the opening day"],
["b", "c", "d", "a"],
["auction=enchères b", "record=record c", "preview=avant-première d", "single=single a"],
instr="Associez")
f.head("D　PAST SIMPLE", 25)
f.bridge("Réécrivez au prétérit (choses déjà arrivées).")
f.ex("A2", "Transformation", "The painting sold for £145 million.", "sell → sold",
"The painting (sell) for £145 million. → ___", instr="Réécrivez")
f.ex("A2", "Transformation", "Sotheby's sold art for £591 million in one evening.", "sell → sold",
"Sotheby's (sell) art for £591 million in one evening. → ___", instr="Réécrivez")
f.ex("B1", "Transformation", "“Wicked: For Good” opened on November 21.", "open → opened",
"“Wicked: For Good” (open) on November 21. → ___", instr="Réécrivez")
f.ex("B1", "Transformation", "The first Zootropolis film won an Oscar.", "win → won",
"The first Zootropolis film (win) an Oscar. → ___", instr="Réécrivez")
f.end_report()

# col 3: image + side flow
ix = COLX[3]
image(p, "vangogh.jpg", ix, 200, CW, 470)
cy3 = caption(p, ix, 670, CW, "“Blossoming Chestnut Trees”, by Vincent van Gogh, painted in 1890. On November 19, it sold for £145 million — the highest price ever for a Van Gogh.",
"Vincent van Gogh — public domain, via Wikimedia Commons")
v3 = Flow(p, [(ix, CW)], int(cy3) + 18, 2560, tag="P3-col3")
v3.box("THE PAINTING　Le tableau", [
("Van Gogh painted the chestnut trees in blossom in 1890, the last year of his life. The painting had never been sold at auction before November 19.", "serif", False, INK, 21.5, 1.42),
])
v3.head("FIVE SENTENCES", 25)
v3.para("After any film or episode, tell the story in five English sentences: who, where, what happened, the surprise, the ending. Five sentences are enough — and they are excellent practice.", 22)
v3.para("Example: “A witch leaves home. She meets a friend and loses her. She learns a hard truth. She flies away — free. Then the story starts again.” Now it is your turn.", 22)
v3.bridge("Critique en cinq phrases | who, where, ce qui se passe, le tournant, la fin — cinq phrases suffisent.")
v3.end_report()
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　Sport", "The Lucerna", "LEVEL B1　Final weekend　Week-end de la finale")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P4-main")
f.title("Final Weekend at Twickenham — and Two Derbies", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("Sunday, November 29, is final day. At 4:40 p.m., France play South Africa in the first Nations Championship final, at Twickenham. France finished first in the north, South Africa first in the south. The final weekend has six games, and all six are at Twickenham.")
f.para("Friday, November 27: Italy play Fiji, and Ireland play Australia. Saturday, November 28: England play New Zealand for third place, at 4:40 p.m., and Wales play Japan. Sunday, November 29: Scotland play Argentina at 1:10 p.m. for seventh place — and then, at 4:40 p.m., the final.")
f.box("THE FINAL — TO BE FILLED IN", [
("The final is played on Sunday, November 29, after this issue goes to press. The score and the first champion will be filled in here before printing. 【TO-FILL T1】", "serif", False, INK, 20.5, 1.35),
("La finale se joue dimanche 29 novembre, après la clôture. Le score et le premier champion seront ajoutés avant l'impression.", "sans", False, GREY, 20.5, 1.35),
], tsize=20.5)
f.para("The league does not stop. The Premier League's thirteenth week is Tuesday, December 1, to Thursday, December 3: on Tuesday, Coventry play Ipswich; on Wednesday, Newcastle play Manchester United, Brentford play Arsenal, Manchester City play Leeds, Liverpool play Sunderland, and Chelsea play Crystal Palace; on Thursday, Tottenham play Fulham.")
f.para("Then comes the fourteenth week — and two derbies. On Saturday, December 5, Chelsea play Liverpool at 12:30, Nottingham Forest play Brighton at 5:30, and Brentford play Manchester City at 8 p.m. On Sunday, December 6, Newcastle play Sunderland at 2 p.m. — the Tyne–Wear derby — and at 4:30, Tottenham play Arsenal, the North London derby. Sunday, December 6, is derby day — twice. The results will be in VOL.7.")
f.para("Darts has a new champion. Gerwyn Price won the Grand Slam of Darts on Sunday, November 22, beating Gian van Veen 16–11 in the final. It ends a four-year wait. The next date is Monday, November 30: the draw for the World Championship, at 5:30 p.m. Central European Time. The World Championship runs from Friday, December 11, to Sunday, January 3, at Alexandra Palace in London. There are 128 players, £5 million in prize money, and £1 million for the champion.")
f.para("And snooker ends its year in York. The UK Championship runs from Saturday, November 28, to Sunday, December 6, at the Barbican. The semi-finals are on Saturday, December 5. The final is on Sunday, December 6, at 1 p.m. and 7 p.m. The defending champion is Mark Selby. The champion will be in VOL.7.")
f.para("One more date: BBC Sports Personality of the Year is on Sunday, December 13, at 5:45 p.m., in Salford, on BBC One and iPlayer. Clare Balding, Gabby Logan and Alex Scott present it. There is a new award this year: BBC Men's Footballer of the Year. The five names are Jude Bellingham, Harry Kane, Kylian Mbappé, Rodri and Lamine Yamal. Voting closed on Friday, November 27, at 9 a.m. The winner is announced at the ceremony. Kane is the first Englishman in 25 years to win the Ballon d'Or.")
f.para("One result from last weekend, for the record: on Sunday, November 22, Liverpool beat Manchester United 4–0. It was Mauricio Pochettino's first game as Manchester United's manager. The game was played before this issue's week — but the story goes on in December.", 23.5)
f.box("WHY TWICKENHAM?", [
("Twickenham, in south-west London, is the home of English rugby. The first Nations Championship final is played there — and the third-place game too. Six games, one stadium, three days.", "serif", False, INK, 21.5, 1.4),
])
f.gloss("Explication | a final = finale · a derby = derby · a draw = tirage au sort · to defend = défendre le titre.")
f.head("A　COMPREHENSION", 25)
f.bridge("Lisez l'article de la page 4 et choisissez la bonne réponse.")
f.ex("B1", "Choix multiple", "D", "La finale de la Nations Championship à Twickenham",
"The Nations Championship final is at... A. Wembley · B. Alexandra Palace · C. Hyde Park · D. Twickenham", size=22)
f.ex("B1", "Choix multiple", "B", "L'Angleterre contre la Nouvelle-Zélande pour la troisième place",
"England play New Zealand for... A. first place · B. third place · C. seventh place", size=22)
f.ex("B1", "Choix multiple", "A", "Derby Tyne–Wear: Newcastle contre Sunderland",
"The Tyne–Wear derby is... A. Newcastle v Sunderland · B. Spurs v Arsenal · C. Chelsea v Liverpool", size=22)
f.ex("B1", "Choix multiple", "D", "Derby du nord de Londres, 6 décembre à 16 h 30",
"The North London derby is on... A. Sat, Dec 5 · B. Wed, Dec 2 · C. Sun, Dec 6, 14:00 · D. Sun, Dec 6, 16:30", size=22)
f.ex("B1", "Choix multiple", "A", "Price remporte le Grand Slam de fléchettes 16–11",
"Gerwyn Price won the Grand Slam... A. 16–11 · B. 11–16 · C. 4–0", size=22)
f.ex("B1", "Choix multiple", "D", "Finale de snooker, 6 décembre",
"The snooker final is on... A. Dec 5 · B. Dec 13 · C. Dec 12 · D. Dec 6", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Complète les phrases d'après le texte.")
f.ex("B1", "Compléter", "final", "final = finale",
"France play South Africa in the ___.", instr="Complétez")
f.ex("B1", "Compléter", "derby", "derby = derby",
"Newcastle v Sunderland is a ___.", instr="Complétez")
f.ex("B1", "Compléter", "draw", "draw = tirage au sort",
"The World Championship ___ is on November 30.", instr="Complétez")
f.ex("A2", "Compléter", "defending", "defend = défendre le titre",
"Mark Selby is the ___ champion.", instr="Complétez")
f.head("C　THE WORDS", 25)
f.match_set("B1", "Appariement",
["a final", "a derby", "a draw", "to defend"],
["the last game of a competition",
"a game between two teams from the same city",
"to keep a title you already hold",
"the act of picking names to decide who plays whom"],
["a", "b", "d", "c"],
["final=finale", "derby=derby b", "draw=tirage au sort d", "defend=défendre le titre c"],
instr="Associez")
f.head("D　PAST SIMPLE", 25)
f.bridge("Réécrivez au prétérit (pour parler d'un match terminé).")
f.ex("B1", "Transformation", "Price beat van Veen 16–11.", "beat → beat (verbe irrégulier)",
"Price (beat) van Veen 16–11. → ___", instr="Réécrivez")
f.ex("B1", "Transformation", "Liverpool beat Manchester United 4–0.", "beat → beat (verbe irrégulier)",
"Liverpool (beat) Manchester United 4–0. → ___", instr="Réécrivez")
f.ex("B1", "Transformation", "France finished first in the north.", "finish → finished",
"France (finish) first in the north. → ___", instr="Réécrivez")
f.ex("B1", "Transformation", "Kane won the Ballon d'Or.", "win → won",
"Kane (win) the Ballon d'Or. → ___", instr="Réécrivez")
f.end_report()

# col 3: image + fixtures
ix = COLX[3]
image(p, "whitehorse1923.jpg", ix, 200, CW, 470)
cy4 = caption(p, ix, 670, CW, "The crowd at Wembley for the 1923 FA Cup final — the “White Horse Final”. A hundred years later, the derbies still fill the stadiums.",
"Unknown author — public domain, via Wikimedia Commons")
v4 = Flow(p, [(ix, CW)], int(cy4) + 18, 2560, tag="P4-col3")
v4.box("DERBY WEEKEND　Week-end", [
("Sat Dec 5: Chelsea–Liverpool 12:30, Forest–Brighton 17:30, Brentford–Man City 20:00.", "serif", False, INK, 21.5, 1.42),
("Sun Dec 6: Newcastle–Sunderland 14:00, Everton–Fulham, Spurs–Arsenal 16:30.", "serif", False, INK, 21.5, 1.42),
("Rugby finals weekend: Fri Nov 27–Sun Nov 29, Twickenham.", "serif", False, INK, 21.5, 1.42),
])
v4.head("ONE SCREEN, TWO SCREENS", 25)
v4.para("The modern fan watches one game fully and follows the others on a phone. Try it in English: “The score is 1–0.” “Who scored?” “Liverpool are winning!” — short sentences, live English.", 22)
v4.bridge("Anglais du match : le score, qui a marqué, qui mène — des phrases courtes, c'est l'anglais en direct.")
v4.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
