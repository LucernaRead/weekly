# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTURE (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTURE", "The Lucerna", "A2 → B1　The Christmas Number One race")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P3-main")
f.title("The Race for Christmas Number One", 32)
f.byline("By The Lucerna newsroom　Reading level: A2 → B1")
f.para("The race is open. The Official Charts Company has named the runners for the 75th Official Christmas Number One. The counting week is Friday, December 18, to Thursday, December 24, at 11:59 p.m. The result comes out on Christmas Day, Friday, December 25, on BBC Radio 1's Official Chart show, from 1 to 3 p.m. — the first Christmas Day reveal since 2020. The Christmas Number One is not a song. It is a race.")
f.para("Who is running? Olivia Rodrigo, with her first Christmas single, “take me home (4 christmas)” — it started at Number 8, her 13th UK Top 10. Elton John and CMAT, with “Step Into Christmas”. Sam Fender, with his cover of the Rolling Stones' “You Can't Always Get What You Want” — the song from this year's John Lewis Christmas advert, “Gloria and Pickles”. James Blunt, with “Another Year”, out on November 27. Jamie Miller. And the Hawkstone Farmers Choir, the winners of Britain's Got Talent.")
f.para("And then there are the old songs — the ones that come back every year. Wham!, with “Last Christmas” — Number One in 2023 and 2024, and the bookmakers' favourite this year. Mariah Carey, with “All I Want for Christmas Is You”. Last year, Kylie Minogue's “XMAS” took the crown from Wham!. Who will win? Nobody knows — and this paper does not print betting odds as facts. The odds change every day, and they are not the story. The story is the songs — and the race is still open.")
f.para("In the tent, there is a new winner. Moyin Odeniran, 22, from Loughton in Essex, won series 17 of The Great British Bake Off in the final on Tuesday, November 24, on Channel 4. He beat Tom Whittaker and Mo Mahir. The final had three challenges: a citrus celebration cake, nine crème brûlée doughnuts each, and a showstopper — a tribute to iconic British landscapes. Moyin is a political economy student at King's College London. He earned a first in his degree while he was filming. A cake can be a landscape — and a student can be a champion.")
f.para("At the cinema, two films are winning. “Wicked: For Good” is still Number One: it took £7.7 million in its second weekend, November 28–30, and £32.1 million in all. “Zootropolis 2” opened at Number Two with £6 million from 618 cinemas — 67% more than the first film's £3.6 million opening in 2016. Around the world, “Zootropolis 2” took $497.2 million in three days — the biggest opening ever for an animated film. Two films, one weekend — and the fox is chasing the witch.")
f.box("COMING SOON", [
("Dec 18 — the Christmas Number One counting week starts. Sales and streams count until Dec 24, 11:59 p.m.", "serif", False, INK, 21.5, 1.4),
("Dec 25 — the Christmas Number One is announced on BBC Radio 1, 1–3 p.m.", "serif", False, INK, 21.5, 1.4),
("Nov 24 — Moyin wins Bake Off. The tent has a new champion.", "serif", False, INK, 21.5, 1.4),
])
f.para("A film is not only a story — it is also English practice. Listen for three things: the catchphrase (the line everybody repeats), the joke (why does the room laugh?), and the ending (happy, sad, or open?). After the film, try to tell the story in five English sentences.", 23.5)
f.para("And if you stay at home, the same rule works for a series: one episode, five sentences, in English. The best five-sentence reviews will be printed in VOL.8 — send yours to the newsroom.", 23.5)
f.gloss("a chart = la lista de canciones más vendidas; a single = una sola canción, vendida por separado; a stream = una reproducción en Internet.")
f.head("A　COMPREHENSION", 25)
f.bridge("Lee el artículo de la página 3 y elige la respuesta correcta.")
f.ex("A2", "Opción múltiple", "D", "la semana de recuento es del 18 al 24 de dic.",
"The counting week is... A. Dec 25 to Jan 1 · B. Dec 13 to Dec 18 · C. Dec 24 to Dec 25 · D. Dec 18 to Dec 24", size=22)
f.ex("A2", "Opción múltiple", "A", "el ganador se anuncia el 25 de dic.",
"The Christmas Number One is announced on... A. Dec 25 · B. Dec 24 · C. Dec 18", size=22)
f.ex("A2", "Opción múltiple", "D", "El sencillo de Rodrigo empezó en el número 8",
"Olivia Rodrigo's single started at... A. Number 1 · B. Number 13 · C. Number 4 · D. Number 8", size=22)
f.ex("B1", "Opción múltiple", "C", "Moyin ganó Bake Off el 24 de nov.",
"Moyin won Bake Off on... A. Nov 21 · B. Dec 25 · C. Nov 24", size=22)
f.ex("B1", "Opción múltiple", "D", "Zootropolis 2 se estrenó en 618 cines",
"“Zootropolis 2” took £6 million from... A. 618 films · B. 67 cinemas · C. £3.6 million · D. 618 cinemas", size=22)
f.ex("B1", "Opción múltiple", "C", "Wicked recaudó 7,7 millones de libras en su segundo fin de semana",
"“Wicked: For Good” took £7.7 million in its... A. first weekend · B. third weekend · C. second weekend", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Completa las frases con las palabras del artículo.")
f.ex("A2", "Completar la frase", "opens", "open → opens",
"The counting week (open) ___ on December 18.", instr="Completa")
f.ex("A2", "Completar la frase", "won", "win → won",
"Moyin ___ Bake Off on November 24.", instr="Completa")
f.ex("B1", "Completar la frase", "took", "take → took",
"“Zootropolis 2” ___ £6 million in its first weekend.", instr="Completa")
f.ex("B1", "Completar la frase", "is", "be → is",
"The song ___ from this year's John Lewis Christmas advert.", instr="Completa")
f.head("C　THE WORDS", 25)
f.match_set("A2", "Relacionar las palabras",
["a chart", "a single", "a stream", "a showstopper"],
["one play of a song on the internet",
"the list of best-selling songs",
"the biggest bake in the final",
"one song, sold on its own"],
["b", "d", "a", "c"],
["lista b", "sencillo d", "stream a", "showstopper c"],
instr="Relacionar las palabras")
f.head("D　PAST SIMPLE", 25)
f.bridge("Reescribe en past simple (cosas que ya pasaron).")
f.ex("A2", "Reescribir", "Olivia Rodrigo released her single on November 6.", "release → released",
"Olivia Rodrigo (release) her single on November 6. → ___", instr="Reescribir")
f.ex("A2", "Reescribir", "Moyin won Bake Off on November 24.", "win → won",
"Moyin (win) Bake Off on November 24. → ___", instr="Reescribir")
f.ex("B1", "Reescribir", "“Wicked: For Good” opened on November 21.", "open → opened",
"“Wicked: For Good” (open) on November 21. → ___", instr="Reescribir")
f.ex("B1", "Reescribir", "Wham! were Number One in 2023 and 2024.", "be → were",
"Wham! (be) Number One in 2023 and 2024. → ___", instr="Reescribir")
f.end_report()

# col 3: image + side flow
ix = COLX[3]
image(p, "xmascake.jpg", ix, 200, CW, 470)
cy3 = caption(p, ix, 670, CW, "A Christmas-tree cake — white icing, red stripes, green sprinkles. In the Bake Off tent, a cake can be a landscape.",
"Sarah Stierch (Missvain) — CC0, via Wikimedia Commons")
v3 = Flow(p, [(ix, CW)], int(cy3) + 18, 2560, tag="P3-col3")
v3.box("THE CAKE", [
("Moyin won with three bakes: a citrus celebration cake, nine crème brûlée doughnuts, and a showstopper of British landscapes. A student, a first in his degree — and now a champion.", "serif", False, INK, 21.5, 1.42),
])
v3.head("FIVE SENTENCES", 25)
v3.para("After any film or episode, tell the story in five English sentences: who, where, what happened, the surprise, the ending. Five sentences are enough — and they are excellent practice.", 22)
v3.para("Example: “A witch leaves home. She meets a friend and loses her. She learns a hard truth. She flies away — free. Then the story starts again.” Now it is your turn.", 22)
v3.bridge("Nota: cinco frases — quién, dónde, qué pasó, la sorpresa, el final.")
v3.end_report()
p.foot(3)
p.save(f"{OUT}/p3-culture.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT", "The Lucerna", "LEVEL B1　France 40, South Africa 34")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P4-main")
f.title("France 40, South Africa 34 — and the Big Games", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("Sunday, November 29, was final day. At Twickenham, France beat South Africa 40–34 in the first Nations Championship final. South Africa fought back — and led late in the game. Then, in the 85th minute, Theo Attissogbe scored the winning try from an uncontested scrum. Four tries each. France led 20–3 at half-time — and still had to win it in the 85th minute.")
f.para("The final weekend had six games, all at Twickenham. On Friday, November 27, Italy beat Fiji 23–21 and Ireland beat Australia 38–14. On Saturday, Wales beat Japan 40–10 — and England played New Zealand for third place, and lost 8–26. On Sunday, Argentina beat Scotland 34–26. France take the world Number One ranking from South Africa — just before the 2027 Rugby World Cup.")
f.para("And there is more football news — for 2035. On Monday, November 23, FIFA confirmed it: England, Northern Ireland, Scotland and Wales will host the 2035 Women's World Cup together. It is the first football World Cup in the UK since 1966. The bid was called “All Together”. It was the only bid, and it passed by acclamation — everybody agreed. FIFA rated the bid 4.3 out of 5. The tournament will have 48 teams, and 19 to 22 stadiums in 16 cities — including Wembley, the Emirates, Tottenham Hotspur Stadium, the Etihad, St James' Park and Old Trafford. 2035 — start counting.")
f.para("The league does not stop. Matchweek 15 is Saturday, December 12, to Monday, December 14. On Saturday: Fulham play Brentford, Ipswich play Newcastle, Liverpool play Leeds at 3 p.m. — and at 5:30 p.m., the big one: Manchester City play Chelsea. On Sunday: Arsenal play Bournemouth, Brighton play Everton, Sunderland play Nottingham Forest at 2 p.m., Coventry play Aston Villa at 4:30 p.m. — and at 7 p.m., Crystal Palace play Manchester United. On Monday, Hull play Spurs at 8 p.m. The Saturday and Sunday results are in the box below.")
f.box("MATCHWEEK 15 RESULTS", [
("Saturday: Fulham 0–2 Brentford, Ipswich 0–3 Newcastle, Liverpool 0–0 Leeds, Manchester City 3–3 Chelsea. Sunday: Arsenal 4–1 Bournemouth, Brighton 2–1 Everton, Sunderland 2–2 Nottingham Forest, Coventry 0–6 Aston Villa, Crystal Palace 2–1 Manchester United. Hull play Tottenham on Monday night, outside this edition's week.", "serif", False, INK, 20.5, 1.35),
], tsize=20.5)
f.para("One more date: the World Darts Championship starts on Friday, December 11, at Alexandra Palace in London. Page 5 has the darts — and the 19-year-old who wants to win it for the third time in a row.")
f.box("WHY TWICKENHAM?", [
("Twickenham, in south-west London, is the home of English rugby. The first Nations Championship final was played there — and the third-place game too. Six games, one stadium, three days.", "serif", False, INK, 21.5, 1.4),
])
f.gloss("a try = cinco puntos en rugby; a scrum = la forma en que el juego se reanuda tras un pequeño error; to host = ser el lugar donde se celebra un torneo.")
f.head("A　COMPREHENSION", 25)
f.bridge("Lee el artículo de la página 4 y elige la respuesta correcta.")
f.ex("B1", "Opción múltiple", "B", "el resultado final fue 40-34",
"The Nations Championship final score was... A. 20–3 · B. 40–34 · C. 34–26", size=22)
f.ex("B1", "Opción múltiple", "A", "el ensayo decisivo fue en el minuto 85",
"The winning try was scored in the... A. 85th minute · B. 40th minute · C. 20th minute", size=22)
f.ex("B1", "Opción múltiple", "D", "Inglaterra perdió el partido por el tercer puesto 8-26",
"England lost the third-place game... A. 40–34 · B. 34–26 · C. 20–3 · D. 8–26", size=22)
f.ex("B1", "Opción múltiple", "C", "el Mundial 2035 tendrá 48 equipos",
"The 2035 Women's World Cup will have... A. 19 teams · B. 22 teams · C. 48 teams", size=22)
f.ex("B1", "Opción múltiple", "A", "el último Mundial en el Reino Unido fue en 1966",
"The last football World Cup in the UK was in... A. 1966 · B. 2035 · C. 2023", size=22)
f.ex("B1", "Opción múltiple", "D", "Man City contra Chelsea a las 17:30",
"Manchester City play Chelsea at... A. 3 p.m. · B. 7 p.m. · C. 2 p.m. · D. 5:30 p.m.", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Completa las frases con las palabras del artículo.")
f.ex("B1", "Completar la frase", "try", "try = cinco puntos en rugby",
"Attissogbe scored the winning ___ in the 85th minute.", instr="Completa")
f.ex("B1", "Completar la frase", "host", "host = ser la sede de un torneo",
"The UK will ___ the Women's World Cup in 2035.", instr="Completa")
f.ex("B1", "Completar la frase", "acclamation", "by acclamation = todos estuvieron de acuerdo",
"The bid passed by ___ — everybody agreed.", instr="Completa")
f.ex("A2", "Completar la frase", "final", "final = el último partido",
"France beat South Africa in the ___.", instr="Completa")
f.head("C　THE WORDS", 25)
f.match_set("B1", "Relacionar las palabras",
["a try", "a scrum", "to host", "a bid"],
["the plan to hold a tournament",
"five points in rugby",
"to be the place of a tournament",
"the way play restarts in rugby"],
["b", "d", "c", "a"],
["ensayo b", "melé d", "acoger c", "candidatura"],
instr="Relacionar las palabras")
f.head("D　PAST SIMPLE", 25)
f.bridge("Reescribe en past simple (partidos que ya se jugaron).")
f.ex("B1", "Reescribir", "France beat South Africa 40–34.", "beat → beat (irregular)",
"France (beat) South Africa 40–34. → ___", instr="Reescribir")
f.ex("B1", "Reescribir", "Argentina beat Scotland 34–26.", "beat → beat (irregular)",
"Argentina (beat) Scotland 34–26. → ___", instr="Reescribir")
f.ex("B1", "Reescribir", "England lost to New Zealand 8–26.", "lose → lost",
"England (lose) to New Zealand 8–26. → ___", instr="Reescribir")
f.ex("B1", "Reescribir", "FIFA confirmed the 2035 hosts on November 23.", "confirm → confirmed",
"FIFA (confirm) the 2035 hosts on November 23. → ___", instr="Reescribir")
f.end_report()

# col 3: image + fixtures
ix = COLX[3]
image(p, "whitehorse1923.jpg", ix, 200, CW, 470)
cy4 = caption(p, ix, 670, CW, "The crowd at Wembley for the 1923 FA Cup final — the “White Horse Final”. Wembley has hosted football's biggest finals for a hundred years — and it is one of the stadiums in the 2035 bid.",
"Unknown author — public domain, via Wikimedia Commons")
v4 = Flow(p, [(ix, CW)], int(cy4) + 18, 2560, tag="P4-col3")
v4.box("MATCHWEEK 15", [
("Sat Dec 12: Liverpool 0–0 Leeds, Man City 3–3 Chelsea.", "serif", False, INK, 21.5, 1.42),
("Sun Dec 13: Sunderland 2–2 Forest, Coventry 0–6 Villa, Palace 2–1 Man Utd.", "serif", False, INK, 21.5, 1.42),
("Mon Dec 14: Hull–Spurs 20:00, Monday night.", "serif", False, INK, 21.5, 1.42),
("Also: Fulham 0–2 Brentford, Ipswich 0–3 Newcastle, Arsenal 4–1 Bournemouth, Brighton 2–1 Everton.", "serif", False, INK, 21.5, 1.42),
])
v4.head("ONE SCREEN, TWO SCREENS", 25)
v4.para("The modern fan watches one game fully and follows the others on a phone. Try it in English: “The score is 1–0.” “Who scored?” “France are winning!” — short sentences, live English.", 22)
v4.bridge("Nota: las frases cortas son inglés vivo — “The score is 1–0.” “Who scored?”")
v4.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
