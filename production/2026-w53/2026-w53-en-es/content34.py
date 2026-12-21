# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3　CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURE", "The Lucerna", "A2 → B1　Hogmanay: four days of fire")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P3-main")
f.title("Hogmanay: Four Days of Fire in Edinburgh", 32)
f.byline("By The Lucerna newsroom　Reading level: A2 → B1")
f.para("In Scotland, New Year has its own name: Hogmanay. In Edinburgh it is not one night but four days, from Tuesday, December 29, to Friday, January 1. It begins with fire. On Tuesday evening, the entertainment begins at the Meadows at 6:30, and at 7:30 the Torchlight Procession walks from there through the Old Town, with thousands of people carrying fire through the dark streets.")
f.para("On Wednesday, December 30, the Night Afore Party brings music to West Princes Street Gardens from 6 p.m., with the Fratellis playing under the castle. On Thursday, December 31, the Street Party fills Princes Street from 8 p.m. At midnight — the bells — fireworks light the castle, and everybody sings Auld Lang Syne, the old song for the end of the year.")
f.box("NUMBER ONE — FROM VOL.9", [
("The winner was announced on Friday, December 25, from 1 to 3 p.m. The song was not known at press time; it is printed here. 【TO-FILL T2】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("On Friday, January 1, the city slows down. First Footin' is a free music route through Edinburgh, named for first footing: the first visitor to cross your door after midnight brings luck for the year. Traditionally the visitor carries gifts — coal, shortbread, or a drink — and dark hair is said to be luckiest. A ceilidh, a Scottish dance party, is the other way to start the year: music, dancing, and everybody in the dance.")
f.para("London answers with a parade. On January 1 at 1 p.m., the New Year's Day parade walks from Piccadilly through Trafalgar Square to Westminster, and watching from the street is free. Edinburgh has fire and bells; London has bands and dancers. Two capitals, two ways to say the same thing: the year has turned.")
f.para("A festival is English practice, like a film. Listen for three things: the name of the day, the time it starts, and the song everybody sings. After the bells, tell the night in five English sentences: where, who, what happened, the surprise, the ending.", 23.5)
f.para("The best five-sentence reviews will be printed in VOL.11 — send yours to the newsroom. And if you sing Auld Lang Syne, sing in English: the words are old, but the feeling is this year's.", 23.5)
f.para("Why does Scotland celebrate New Year so hard? For centuries, Christmas was a quiet working day in Scotland, and Hogmanay was the great winter festival. The fire, the bells and the first visitor all say the same thing: the dark part of winter is ending, and the house is open to friends. Four days of fire, then the light comes back.")
f.para("Television has its own Hogmanay. Families watch the bells at home, phone friends at midnight, and sing along. The next morning there are walks, swims and quiet streets — and in Scotland, January 2 is a holiday too, moved this year to Monday, January 4. The festival ends slowly, the way it should.")
f.box("HOGMANAY CLOCK", [
("Tue, Dec 29 — 6:30 p.m. entertainment at the Meadows; 7:30 p.m. the Torchlight Procession leaves.", "serif", False, INK, 21.5, 1.4),
("Wed, Dec 30, 6 p.m. — the Night Afore Party in the Gardens.", "serif", False, INK, 21.5, 1.4),
("Thu, Dec 31, 8 p.m. — the Street Party. Fri, Jan 1 — First Footin'.", "serif", False, INK, 21.5, 1.4),
])
f.para("Auld Lang Syne means, roughly, “times long past”. The words ask whether old friends should be forgotten — and the answer, sung with crossed arms and held hands, is no. It is a song about memory at the exact moment the calendar forgets the old year. That is why it works in Edinburgh, in London, and in Toronto: everybody has somebody to remember.")
f.gloss("Hogmanay = el Año Nuevo en Escocia; the bells = la medianoche de Nochevieja; first footing = el primer visitante después de medianoche; a ceilidh = una fiesta escocesa con baile.")
f.head("A　COMPREHENSION", 25)
f.bridge("Lee el artículo de la página 3 y elige la respuesta correcta.")
f.ex("A2", "Opción múltiple", "D", "Hogmanay: del 29 de dic. al 1 de ene.",
"Hogmanay in Edinburgh runs from... A. Dec 25　B. Dec 31　C. Jan 1　D. Tue, Dec 29", size=22)
f.ex("A2", "Opción múltiple", "A", "la procesión de antorchas es el 29 de dic.",
"The Torchlight Procession is on... A. Tue, Dec 29　B. Wed, Dec 30　C. Fri, Jan 1", size=22)
f.ex("A2", "Opción múltiple", "D", "the bells = medianoche",
"The bells are... A. a church　B. a song　C. a dance　D. midnight", size=22)
f.ex("B1", "Opción múltiple", "C", "la Night Afore Party es el 30 de dic.",
"The Night Afore Party is on... A. Dec 29　B. Dec 31　C. Wed, Dec 30", size=22)
f.ex("B1", "Opción múltiple", "D", "el first footing trae suerte",
"The first visitor after midnight brings... A. coal only　B. fireworks　C. a parade　D. luck", size=22)
f.ex("B1", "Opción múltiple", "C", "el desfile de Londres empieza a las 13:00",
"The London parade starts at... A. 8 p.m.　B. 6:30 p.m.　C. 1 p.m.", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Completa las frases con las palabras del artículo.")
f.ex("A2", "Completar la frase", "begins", "begin → begins",
"Hogmanay ___ with fire.", instr="Completa")
f.ex("A2", "Completar la frase", "fills", "fill → fills",
"The Street Party ___ Princes Street.", instr="Completa")
f.ex("B1", "Completar la frase", "carries", "carry → carries",
"The visitor ___ gifts for the house.", instr="Completa")
f.ex("B1", "Completar la frase", "is", "be → is",
"January 2 ___ a holiday in Scotland.", instr="Completa")
f.head("C　THE WORDS", 25)
f.match_set("A2", "Relacionar las palabras",
["Hogmanay", "the bells", "first footing", "a ceilidh"],
["midnight on New Year's Eve",
"a Scottish dance party",
"New Year in Scotland",
"the first visitor after midnight"],
["c", "a", "d", "b"],
["Hogmanay c", "bells a", "first footing d", "ceilidh b"],
instr="Relacionar las palabras")
f.head("D　PAST SIMPLE", 25)
f.bridge("Reescribe en past simple (cosas que ya pasaron).")
f.ex("A2", "Reescribir", "Last year, the procession walked through the Old Town.", "walk → walked",
"Last year, the procession (walk) through the Old Town. → ___", instr="Reescribir")
f.ex("A2", "Reescribir", "The fireworks lit the castle at midnight.", "light → lit",
"The fireworks (light) the castle at midnight. → ___", instr="Reescribir")
f.ex("B1", "Reescribir", "Everybody sang Auld Lang Syne.", "sing → sang",
"Everybody (sing) Auld Lang Syne. → ___", instr="Reescribir")
f.ex("B1", "Reescribir", "The visitor brought coal and shortbread.", "bring → brought",
"The visitor (bring) coal and shortbread. → ___", instr="Reescribir")
f.end_report()

ix = COLX[3]
image(p, "edinburgh.jpg", ix, 200, CW, 470)
cy3 = caption(p, ix, 670, CW, "El castillo de Edimburgo sobre el Grassmarket, en una foto antigua. En Hogmanay, los fuegos artificiales iluminan el castillo a medianoche.",
"George Washington Wilson — public domain, via Wikimedia Commons")
v3 = Flow(p, [(ix, CW)], int(cy3) + 18, 2560, tag="P3-col3")
v3.box("THE BELLS", [
("“The bells” is midnight. People say “See you at the bells!” and “Happy New Year when the bells come.” Learn the words, and you are in the street party.", "serif", False, INK, 21.5, 1.42),
])
v3.head("FIVE SENTENCES", 25)
v3.para("After any festival, tell the night in five English sentences: where, who, what happened, the surprise, the ending. Five sentences are enough — and they are excellent practice.", 22)
v3.para("Example: “We walked with torches through the old streets. The castle was above us. At midnight the fireworks started. Everybody sang together. The year turned.” Now it is your turn.", 22)
v3.head("FIRST FOOTING, SLOWLY", 25)
v3.para("The first visitor brings coal for warmth, shortbread for food, and a drink for friendship. Three gifts, three wishes. If you visit a Scottish friend on January 1, bring something small — and you are the luck.", 22)
v3.box("SAY IT AT THE BELLS", [
("“Happy New Year!” “See you at the bells!” “Same to you!” Three sentences, and Edinburgh is yours.", "serif", False, INK, 21.5, 1.42),
])
v3.bridge("Nota: cinco frases — dónde, quién, qué pasó, la sorpresa, el final.")
v3.end_report()
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4　SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT", "The Lucerna", "LEVEL B1　Football, darts and cricket")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P4-main")
f.title("Three Rounds in Six Days", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("The festive fixtures do not stop. On Tuesday, December 29, three Premier League matches are played in the evening; on Wednesday, December 30, seven more follow. On Friday, January 1, there is only one match — Leeds against Everton at 8 p.m. — then seven matches on Saturday, January 2, and two on Sunday, January 3, Chelsea against Newcastle and Manchester City against Tottenham. Three rounds in six days.")
f.para("The league promises every team at least 60 hours of rest between matches in the festive period. Players feel every hour of it. And on January 1 the transfer window opens: for one month, clubs can buy and sell players, and every fan becomes an expert. The window, the fixtures and the cold — January football in England.")
f.box("BOXING DAY SCORES — FROM VOL.9", [
("The seven Boxing Day matches were played on Saturday, December 26. The scores were not known at press time; they are printed here. 【TO-FILL T1】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("In London, the darts reach their final days. At Alexandra Palace, the quarter-finals are played on Friday, January 1, the semi-finals on Saturday, January 2, and the final on Sunday, January 3, at 8 p.m. — the best of thirteen sets. The total prize money is £5 million, and the winner takes £1 million. Luke Littler, the defending champion, is the player everybody watches.")
f.box("DARTS — THE LAST DAYS", [
("The third-round results and the final are not known at press time. The third round is printed here; VOL.11 will report the final. 【TO-FILL T6/T7】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("In Australia, summer sport rolls on. The Melbourne Test between Australia and New Zealand reaches its last days from Monday, December 28, to Wednesday, December 30. The Big Bash plays every night, including a New Year's Eve match in Adelaide on Thursday, December 31, and two matches on January 1. And the Sydney to Hobart yachts are finishing their 628-nautical-mile race.")
f.box("TEST AND RACE — FROM VOL.9", [
("The Melbourne Test score and the leading yacht were not known at press time; they are printed here. 【TO-FILL T3/T4】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("Getting there is still the hard part. Fans travel in the cold to evening matches, and the stadiums fill under the lights. In Melbourne and Adelaide, fans travel in summer clothes. The same fixture list, a different sky — and a new year in the middle of it.")
f.para("Why so much football at New Year? Because everybody is home. The festive fixtures began when workers had rare days off and stadiums were the warmest crowded place in town. Television changed the money, but not the habit: cold air, bright lights, and a crowd that has eaten too much and sings anyway.")
f.para("The darts tell the same story in a hall. Fancy dress, singing, and a perfect visit of 180 — the crowd is half the show. The players need silence for three seconds and noise for the rest. On Sunday night, one player lifts the trophy and £1 million; the others go home to practice for next December.")
f.para("Cricket in Australia is the mirror image: long hot days, slow games, and a crowd in summer clothes. A Test match can last five days, and the Melbourne crowd treats it as a holiday inside the holiday. Football in the cold, darts in a hall, cricket in the sun — the festive season has a sport for every sky.")
f.para("For the players, the week is work; for fans, it is the best week of the year. Both things are true at the same time.")
f.gloss("a fixture = un partido de la lista; the transfer window = el mes en que los clubes pueden comprar jugadores; a quarter-final = la ronda anterior a la semifinal.")
f.head("A　COMPREHENSION", 25)
f.bridge("Lee el artículo de la página 4 y elige la respuesta correcta.")
f.ex("B1", "Opción múltiple", "B", "siete partidos el 30 de dic.",
"Premier League matches on Wednesday, December 30: ... A. three　B. seven　C. one", size=22)
f.ex("B1", "Opción múltiple", "A", "Leeds contra Everton el 1 de ene.",
"The only match on January 1 is... A. Leeds v Everton　B. Chelsea v Newcastle　C. Hull v Liverpool", size=22)
f.ex("B1", "Opción múltiple", "D", "60 horas de descanso",
"Every team gets at least... A. 24 hours　B. 48 hours　C. 72 hours　D. 60 hours of rest", size=22)
f.ex("B1", "Opción múltiple", "C", "la final de dardos es el 3 de ene.",
"The darts final is on... A. Jan 1　B. Jan 2　C. Sun, Jan 3", size=22)
f.ex("B1", "Opción múltiple", "A", "el ganador se lleva 1 millón de libras",
"The darts winner takes... A. £1 million　B. £5 million　C. £60,000", size=22)
f.ex("B1", "Opción múltiple", "D", "el mercado de fichajes abre el 1 de ene.",
"The transfer window opens on... A. Dec 26　B. Dec 29　C. Jan 3　D. Jan 1", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Completa las frases con las palabras del artículo.")
f.ex("B1", "Completar la frase", "follow", "follow = venir después",
"Seven more matches ___ on December 30.", instr="Completa")
f.ex("B1", "Completar la frase", "opens", "open → opens",
"The transfer window ___ on January 1.", instr="Completa")
f.ex("B1", "Completar la frase", "takes", "take → takes",
"The winner ___ £1 million.", instr="Completa")
f.ex("A2", "Completar la frase", "summer", "summer = la estación calurosa",
"In Melbourne, fans travel in ___ clothes.", instr="Completa")
f.head("C　THE WORDS", 25)
f.match_set("B1", "Relacionar las palabras",
["a fixture", "the transfer window", "a quarter-final", "a countdown"],
["the last seconds before midnight",
"the round before the semi-final",
"a match in the list",
"the month when clubs can buy players"],
["c", "d", "b", "a"],
["fixture c", "window d", "quarter-final b", "countdown a"],
instr="Relacionar las palabras")
f.head("D　PAST SIMPLE", 25)
f.bridge("Reescribe en past simple (cosas que ya pasaron).")
f.ex("B1", "Reescribir", "Last year, only one match was played on January 1.", "be → was",
"Last year, only one match (be) played on January 1. → ___", instr="Reescribir")
f.ex("B1", "Reescribir", "The fans travelled in the cold.", "travel → travelled",
"The fans (travel) in the cold. → ___", instr="Reescribir")
f.ex("B1", "Reescribir", "Littler became the champion.", "become → became",
"Littler (become) the champion. → ___", instr="Reescribir")
f.ex("B1", "Reescribir", "The yachts finished the race.", "finish → finished",
"The yachts (finish) the race. → ___", instr="Reescribir")
f.end_report()

ix = COLX[3]
image(p, "allypally.jpg", ix, 200, CW, 470)
cy4 = caption(p, ix, 670, CW, "Alexandra Palace en Londres — «Ally Pally». Los cuartos de final de dardos son el 1 de enero y la final, el domingo 3 de enero.",
"Robert-brook — CC0, via Wikimedia Commons")
v4 = Flow(p, [(ix, CW)], int(cy4) + 18, 2560, tag="P4-col3")
v4.box("THE FESTIVE FIXTURES", [
("Tue, Dec 29: three evening matches. Wed, Dec 30: seven matches.", "serif", False, INK, 21.5, 1.42),
("Fri, Jan 1, 20:00 Leeds v Everton — the only match of the day.", "serif", False, INK, 21.5, 1.42),
("Sat, Jan 2: seven matches. Sun, Jan 3: Chelsea v Newcastle, Man City v Tottenham.", "serif", False, INK, 21.5, 1.42),
])
v4.head("ONE SCREEN, TWO SCREENS", 25)
v4.para("The modern fan watches one match fully and follows the others on a phone. Try it in English: “The score is 1–0.” “Who scored?” “We are winning!” — short sentences, live English.", 22)
v4.head("THE TRANSFER WINDOW", 25)
v4.para("For one month, clubs can buy and sell players. Every rumour is news, every signing is hope. Learn the words: “They have signed a striker.” “He is not for sale.” January in English starts here.", 22)
v4.box("SAY IT AT THE DARTS", [
("“One hundred and eighty!” “Game on!” “He needs 32.” Three sentences, and Ally Pally is yours.", "serif", False, INK, 21.5, 1.42),
])
v4.bridge("Nota: las frases cortas son inglés vivo — “The score is 1–0.” “Who scored?”")
v4.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
