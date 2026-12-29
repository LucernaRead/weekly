# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3　CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURE", "The Lucerna", "A2 → B1　Sydney Festival opens")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P3-main")
f.title("Sydney Festival: Summer Is a Stage", 32)
f.byline("By The Lucerna newsroom　Reading level: A2 → B1")
f.para("In Sydney, January is not back to school. It is the summer holidays, and on Thursday, January 7, Sydney Festival opens: more than ninety events of theatre, music, dance and comedy, across the city, until Monday, January 25. Summer is a stage in Sydney. The whole city is the theatre.")
f.para("The first weekend is made for the city. From Thursday to Sunday, a Kite Choir flies over the Opera House: handmade kites carrying young people's voices, free to watch. On Friday, January 8, a free late-night party (18+, 10 p.m.–5 a.m.) fills The Cutaway at Barangaroo — no ticket, no seat; adults, just turn up and dance. The comedian Hannah Gadsby plays from Thursday to Sunday, January 10.")
f.box("NUMBER ONE — FROM VOL.10", [
("Wham! won the Christmas Number One on Friday, December 25, with “Last Christmas” — the third time for the same song, after 2023 and 2024. People in Britain streamed it 19.8 million times in the week.", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("A festival in summer is a different animal from a festival in winter. In Edinburgh at Hogmanay, people dance to stay warm. In Sydney, the evenings are long and warm, shows start after dinner, and the harbour is behind the stage. The art is the same; the sky does half the work.")
f.para("Britain answers quietly this week. The decorations come down on Twelfth Night, Tuesday, January 5, and the old Twelfth Night cake once hid a bean and a pea: find the bean, and you were king for the night. Wassail — hot spiced drink, sung to the apple trees — is the other old custom. No stage, no tickets: a kitchen, a cake, a song.")
f.para("A festival is English practice, like a film. Listen for three things: the name of the show, the day it starts, and whether it is free. After the show, tell the evening in five English sentences: where, who, what happened, the surprise, the ending.", 23.5)
f.para("The best five-sentence reviews will be printed in VOL.12 — send yours to the newsroom. And if you sing this week, sing “Last Christmas”: the song of December is still the song of January.", 23.5)
f.para("Why does a city hold a festival in January? Because January is when Sydney is most itself: long light, warm water, everybody outside. The festival does not fight the season; it uses it. Theatre by the harbour, kites over the Opera House, dancing at Barangaroo — summer is a stage, and the city knows its lines.")
f.para("Television has its own January. Families in Britain watch the snooker from Alexandra Palace from Sunday, January 10 (page 4), and the football fills the weekend. Two kinds of January culture: one in the sun, one on the sofa. Both are real, and both are worth five English sentences.")
f.box("FESTIVAL CLOCK", [
("Thu, Jan 7 — Sydney Festival opens; Kite Choir at the Opera House.", "serif", False, INK, 21.5, 1.4),
("Fri, Jan 8 — the free party at The Cutaway, Barangaroo.", "serif", False, INK, 21.5, 1.4),
("Sun, Jan 10 — Hannah Gadsby's last night. Mon, Jan 25 — the festival ends.", "serif", False, INK, 21.5, 1.4),
])
f.para("“Last Christmas” is a song about memory, and memory is why it wins. The same recording won in 2023, in 2024, and again in 2026 — the first song ever to take the Christmas crown three times. New songs come every year; the old song is the tradition. That is culture too: not only what is new, but what everybody still sings.")
f.gloss("a festival = muchos espectáculos en una ciudad; a kite = una cometa que vuela con un hilo; wassail = una bebida caliente con especias, cantada a los árboles.")
f.head("A　COMPREHENSION", 25)
f.bridge("Lee el artículo de la página 3 y elige la respuesta correcta.")
f.ex("A2", "Opción múltiple", "D", "el festival abre el 7 de ene.",
"Sydney Festival opens on... A. Jan 4　B. Jan 5　C. Jan 25　D. Thu, Jan 7", size=22)
f.ex("A2", "Opción múltiple", "A", "la fiesta es el 8 de ene.",
"The free party at The Cutaway is on... A. Fri, Jan 8　B. Jan 7　C. Jan 10", size=22)
f.ex("A2", "Opción múltiple", "D", "las cometas están en la Opera House",
"The Kite Choir flies over... A. a school　B. a stadium　C. a castle　D. the Opera House", size=22)
f.ex("B1", "Opción múltiple", "C", "Wham! ganó tres veces",
"“Last Christmas” has won the Christmas crown... A. once　B. twice　C. three times", size=22)
f.ex("B1", "Opción múltiple", "D", "el haba te hacía rey",
"In the Twelfth Night cake, the bean made you... A. rich　B. tired　C. a singer　D. king for the night", size=22)
f.ex("B1", "Opción múltiple", "C", "el festival termina el 25 de ene.",
"Sydney Festival ends on... A. Jan 10　B. Jan 7　C. Mon, Jan 25", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Completa las frases con las palabras del artículo.")
f.ex("A2", "Completar la frase", "opens", "open → opens",
"Sydney Festival ___ on January 7.", instr="Completa")
f.ex("A2", "Completar la frase", "fills", "fill → fills",
"The free party ___ The Cutaway.", instr="Completa")
f.ex("B1", "Completar la frase", "carries", "carry → carries",
"Each kite ___ young people's voices.", instr="Completa")
f.ex("B1", "Completar la frase", "is", "be → is",
"January ___ summer in Sydney.", instr="Completa")
f.head("C　THE WORDS", 25)
f.match_set("A2", "Relacionar las palabras",
["a festival", "a kite", "wassail", "a term"],
["the school season between holidays",
"a hot spiced drink, sung to trees",
"many shows in one city",
"a light frame that flies on a string"],
["c", "d", "b", "a"],
["festival c", "kite d", "wassail b", "term a"],
instr="Relacionar las palabras")
f.head("D　PAST SIMPLE", 25)
f.bridge("Reescribe en past simple (cosas que ya pasaron).")
f.ex("A2", "Reescribir", "Last year, the festival opened in January.", "open → opened",
"Last year, the festival (open) in January. → ___", instr="Reescribir")
f.ex("A2", "Reescribir", "Wham! won the Christmas crown again.", "win → won",
"Wham! (win) the Christmas crown again. → ___", instr="Reescribir")
f.ex("B1", "Reescribir", "Everybody sang “Last Christmas”.", "sing → sang",
"Everybody (sing) “Last Christmas”. → ___", instr="Reescribir")
f.ex("B1", "Reescribir", "The visitor found the bean in the cake.", "find → found",
"The visitor (find) the bean in the cake. → ___", instr="Reescribir")
f.end_report()

ix = COLX[3]
image(p, "sydney.jpg", ix, 200, CW, 470)
cy3 = caption(p, ix, 670, CW, "Cielo de verano sobre el puerto de Sídney, Australia, con el puente al borde. El Sydney Festival abre el jueves 7 de enero.",
"Dinkum — CC0, via Wikimedia Commons")
v3 = Flow(p, [(ix, CW)], int(cy3) + 18, 2560, tag="P3-col3")
v3.box("FREE IS A WORD", [
("“Free” is the best word at a festival. The Kite Choir is free. The Barangaroo party is free. Learn the word, ask the question — “Is it free?” — and the city opens.", "serif", False, INK, 21.5, 1.42),
])
v3.head("FIVE SENTENCES", 25)
v3.para("After any show, tell the evening in five English sentences: where, who, what happened, the surprise, the ending. Five sentences are enough — and they are excellent practice.", 22)
v3.para("Example: “We watched kites over the Opera House. The harbour was blue. Young voices sang from the sky. Everybody looked up. Summer began.” Now it is your turn.", 22)
v3.head("THE CAKE, SLOWLY", 25)
v3.para("The Twelfth Night cake hid a bean and a pea. Find the bean and you were king; find the pea and you were queen — for one night only. A small cake, a whole court.", 22)
v3.box("SAY IT AT THE FESTIVAL", [
("“Is it free?” “What time does it start?” “That was wonderful!” Three sentences, and Sydney is yours.", "serif", False, INK, 21.5, 1.42),
])
v3.bridge("Nota: cinco frases — dónde, quién, qué pasó, la sorpresa, el final.")
v3.end_report()
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4　SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT", "The Lucerna", "LEVEL B1　League nights, then the cup")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P4-main")
f.title("League Nights, Then the Cup", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("English football does not rest in January. On Tuesday, January 5, five Premier League matches are played in the evening, including Sunderland against Liverpool at 8:15 p.m. On Wednesday, January 6, four more follow, including Leeds against Manchester City at 8:15 p.m. On Thursday, January 7, Manchester United play Newcastle at 8 p.m. Ten league matches in three nights — and then the cup.")
f.para("On Friday, January 8, the FA Cup third round begins: thirty-two ties from Friday to Monday, when the big clubs join the cup. Bradford City play Arsenal on Friday at 7:45 p.m. On Saturday, Nottingham Forest play Liverpool at 5:15 p.m. and Exeter City play Manchester City at 8 p.m. On Sunday, Mansfield Town play Tottenham at 1:30 p.m. and Chelsea play Manchester United at 4:30 p.m. League nights first, then the cup.")
f.box("BOXING DAY SCORES", [
("Sat, Dec 26: Aston Villa 2-0 Leeds; Everton 0-2 Sunderland; Fulham 0-4 Brighton; Ipswich 0-0 Brentford; Tottenham 1-0 Bournemouth; Hull 1-1 Liverpool; Newcastle 1-2 Man City.", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("At Alexandra Palace in London, one championship ends and another begins. The darts final was played on Sunday, January 3 (page 1). A week later, on Sunday, January 10, the Masters snooker opens in the same building: Wu Yize against Ali Carter at 1 p.m. and John Higgins against Chang Bingyu at 7 p.m. The Masters invites only the top sixteen players in the world, and it runs until Sunday, January 17.")
f.box("DARTS — THE THIRD ROUND SO FAR", [
("Sun, Dec 27: Wattimena 4-2 Gawlas; Dekker 4-1 Doets; Cross 4-0 Rydz; Schindler 4-2 Ratajski; Greaves 4-2 Drayton; Littler 4-2 Williams. The final result is on page 1. 【TO-FILL T1】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("In Australia, the Pink Test fills the week in Sydney (page 6), and the Big Bash plays on in the summer sun. On Sunday, January 10, the Sydney Sixers play the Perth Scorchers at the Sydney Cricket Ground at 2:10 p.m. — the same ground, a shorter game, the same summer crowd.")
f.box("THE CUP WEEKEND — RESULTS", [
("The FA Cup third-round ties are played from Friday, January 8, to Monday, January 11. The results were not known at press time; they are printed here. 【TO-FILL T2】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("Getting there is still the hard part. Fans travel in the cold to evening matches, and the stadiums fill under the lights. In Sydney, fans travel in summer clothes. The same fixture list, a different sky — and a cup weekend in the middle of it.")
f.para("Why does the cup matter? Because for one weekend, the smallest club can beat the biggest. Exeter against Manchester City, Mansfield against Tottenham, Bradford against Arsenal: the third round is where giants travel to small grounds and everybody hopes. League nights are about points. The cup is about a story.")
f.para("Snooker tells the opposite story in the same hall. No singing, no fancy dress — silence, green cloth, and sixteen of the best players alive. The darts crowd shouts; the snooker crowd whispers. Alexandra Palace holds both, one week apart, and London loves the contrast.")
f.para("For the players, the week is work; for fans, it is the best week of the year. Both things are true at the same time.")
f.gloss("a tie = un partido de copa; the third round = la ronda en que entran los clubes grandes; a fixture = un partido de la lista.")
f.head("A　COMPREHENSION", 25)
f.bridge("Lee el artículo de la página 4 y elige la respuesta correcta.")
f.ex("B1", "Opción múltiple", "B", "cinco partidos el 5 de ene.",
"Premier League matches on Tuesday, January 5: ... A. four　B. five　C. ten", size=22)
f.ex("B1", "Opción múltiple", "A", "el Bradford juega contra el Arsenal el viernes",
"On Friday, January 8, Arsenal play at... A. Bradford City　B. Exeter City　C. Chelsea", size=22)
f.ex("B1", "Opción múltiple", "D", "32 partidos",
"FA Cup third-round ties: ... A. 16　B. 10　C. 64　D. 32", size=22)
f.ex("B1", "Opción múltiple", "C", "el Chelsea juega contra el Man United el domingo",
"Chelsea play Manchester United on... A. Friday　B. Saturday　C. Sun, Jan 10", size=22)
f.ex("B1", "Opción múltiple", "A", "el Masters invita a dieciséis",
"The Masters snooker invites... A. the top sixteen　B. 32 players　C. everybody", size=22)
f.ex("B1", "Opción múltiple", "D", "el Brighton ganó 4-0 en Fulham",
"On Boxing Day, Brighton won at Fulham by... A. 1-0　B. 2-0　C. 2-1　D. 4-0", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Completa las frases con las palabras del artículo.")
f.ex("B1", "Completar la frase", "follow", "follow = venir después",
"Four more matches ___ on January 6.", instr="Completa")
f.ex("B1", "Completar la frase", "begins", "begin → begins",
"The FA Cup third round ___ on January 8.", instr="Completa")
f.ex("B1", "Completar la frase", "invites", "invite → invites",
"The Masters ___ only sixteen players.", instr="Completa")
f.ex("A2", "Completar la frase", "summer", "summer = la estación calurosa",
"In Sydney, fans travel in ___ clothes.", instr="Completa")
f.head("C　THE WORDS", 25)
f.match_set("B1", "Relacionar las palabras",
["a tie", "the third round", "a fixture", "a term"],
["the school season between holidays",
"a match in the list",
"one cup match",
"the round where the big clubs join"],
["c", "d", "b", "a"],
["tie c", "third round d", "fixture b", "term a"],
instr="Relacionar las palabras")
f.head("D　PAST SIMPLE", 25)
f.bridge("Reescribe en past simple (cosas que ya pasaron).")
f.ex("B1", "Reescribir", "On Boxing Day, Brighton won 4-0 at Fulham.", "win → won",
"On Boxing Day, Brighton (win) 4-0 at Fulham. → ___", instr="Reescribir")
f.ex("B1", "Reescribir", "The fans travelled in the cold.", "travel → travelled",
"The fans (travel) in the cold. → ___", instr="Reescribir")
f.ex("B1", "Reescribir", "Littler beat Williams 4-2.", "beat → beat",
"Littler (beat) Williams 4-2. → ___", instr="Reescribir")
f.ex("B1", "Reescribir", "Greaves reached the last sixteen.", "reach → reached",
"Greaves (reach) the last sixteen. → ___", instr="Reescribir")
f.end_report()

ix = COLX[3]
image(p, "allypally.jpg", ix, 200, CW, 470)
cy4 = caption(p, ix, 670, CW, "Alexandra Palace en Londres — «Ally Pally». El Masters de snooker abre aquí el domingo 10 de enero.",
"Robert-brook — CC0, via Wikimedia Commons")
v4 = Flow(p, [(ix, CW)], int(cy4) + 18, 2560, tag="P4-col3")
v4.box("THE WEEK IN FOOTBALL", [
("Tue, Jan 5: five league matches. Wed, Jan 6: four. Thu, Jan 7: Man United v Newcastle.", "serif", False, INK, 21.5, 1.42),
("Fri, Jan 8, 19:45 Bradford v Arsenal — the cup begins.", "serif", False, INK, 21.5, 1.42),
("Sat, Jan 9: Forest v Liverpool, Exeter v Man City. Sun, Jan 10: Chelsea v Man United.", "serif", False, INK, 21.5, 1.42),
])
v4.head("ONE SCREEN, TWO SCREENS", 25)
v4.para("The modern fan watches one match fully and follows the others on a phone. Try it in English: “The score is 1–0.” “Who scored?” “We are winning!” — short sentences, live English.", 22)
v4.head("THE TRANSFER WINDOW", 25)
v4.para("The window opened on January 1 and runs for one month. Every rumour is news, every signing is hope. Learn the words: “They have signed a striker.” “He is not for sale.” January in English starts here.", 22)
v4.box("SAY IT AT THE SNOOKER", [
("“What a break!” “He needs the black.” “Silence, please.” Three sentences, and Ally Pally is yours.", "serif", False, INK, 21.5, 1.42),
])
v4.bridge("Nota: las frases cortas son inglés vivo — “The score is 1–0.” “Who scored?”")
v4.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
