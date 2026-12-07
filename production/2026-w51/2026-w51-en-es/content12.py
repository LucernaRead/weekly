# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · FRONT PAGE (A2) =================
CURPAGE[0] = 1
p = BSPage4()

# top strip
p.text(MX, 92, "VOL. 8", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "WEEKLY IN ENGLISH　Una vez por semana　La vida real, en inglés", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WEEK OF DECEMBER 14 TO DECEMBER 20, 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "The Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SEMANARIO INGLÉS · VOL.8 · CITY · SPOTY · THE JUNGLE", 36, "serif", True, OLIVE, anchor="middle", spacing=9.5)
p.text(975, 372, "TEXTOS EN INGLÉS　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# dark band: City verdict
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "GUILTY ON 114 CHARGES!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "The 958-page verdict on Manchester City — and the questions it leaves.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "CITY　The verdict, December 6", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "No punishment decided yet", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "THE BIG STORY　Titular", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "City Guilty on 114 Charges", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "By The Lucerna newsroom　Reading level: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("On Sunday, December 6, the Premier League published the full verdict in the Manchester City case: 958 pages, largely unredacted. The Independent Commission found City guilty of 114 of the 115 charges. Over nine seasons, from 2009 to 2018, the club inflated its revenues and disguised its costs by more than £900 million. Guilty on 114 charges — and the verdict is 958 pages long.")
f.para("The numbers are big. The commission found that £830.69 million of sponsorship income from Abu Dhabi was really money from the club's owner, disguised as sponsorship. Chairman Khaldoon Al Mubarak was found to have sanctioned the scheme — and to have given evidence he knew to be untrue. Chief executive Ferran Soriano and board member Simon Pearce were found to have misled the commission, or lied to it. But the owner, Sheikh Mansour, was found not to have known about the scheme.")
f.para("What happens now? No punishment has been decided yet. City lodged an appeal on October 1; the hearing is due shortly, and a decision is expected in 2027. Reports talk of a points deduction of 40 to 50 points — but that is only a report, not a decision. City say the ruling contains “clear material errors” and is “unsafe”.")
f.para("Also this week: the SPOTY shortlist is out — six names: Amy Hunt, Harry Kane, Josh Kerr, Luke Littler, Rory McIlroy and Matt Weston. The winner is announced on Sunday, December 13, live from Salford.")
f.box("SPOTY — TO BE FILLED IN", [
("The SPOTY winner is announced on Sunday, December 13. The winner will be filled in here before printing. 【TO-FILL T2】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5, gap=8)
f.para("And tonight, the jungle ends. The final of I'm a Celebrity is on Monday, December 7, at 9 p.m. on ITV1. Wayne Rooney, Chloe Burrows and Leigh Francis are the last three in the camp — and Rooney is the bookmakers' biggest-ever favourite, at 1/10. The winner takes the crown; there is no cash prize.")
f.box("JUNGLE — TO BE FILLED IN", [
("The I'm a Celebrity final is on Monday, December 7, at 9 p.m. on ITV1. The winner will be filled in here before printing. 【TO-FILL T1】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5, gap=8)
f.bridge("Nota: a verdict = la decisión de un tribunal; guilty = el tribunal dice que lo hiciste.")
f.head("TRY IT NOW", 25, gap=8)
f.ex("A2", "Completar la frase", "Sunday", "el veredicto salió el domingo",
"The verdict came out on ___, December 6.", size=20.5, gap=9)
f.ex("A2", "Completar la frase", "114", "culpable de 114 de 115 cargos",
"City were found guilty of ___ charges.", size=20.5, gap=9)
f.ex("A2", "Completar la frase", "958", "el veredicto tiene 958 páginas",
"The verdict is ___ pages long.", size=20.5, gap=9)
f.ex("A2", "Completar la frase", "Monday", "la final de la jungla es el lunes",
"The jungle final is on ___, December 7.", size=20.5, gap=9)
f.ex("B1", "Completar la frase", "six", "seis nombres en la lista final de SPOTY",
"There are ___ names on the SPOTY shortlist.", size=20.5, gap=9)
f.ex("B1", "Completar la frase", "Sunday", "el ganador de SPOTY se anuncia el domingo",
"The SPOTY winner is announced on ___, December 13.", size=20.5, gap=9)
f.end_report()

# ---- searches chart (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 668, fill=BOX)
p.text(gx + 22, gy + 40, "SEARCHES", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "OF THE WEEK", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Lo que busca el mundo", 19, "sans", False, GREY)
gt = [
("manchester city verdict", 250),
("i'm a celebrity final", 218),
("spoty shortlist", 186),
("strictly final", 140),
("christmas number one", 108),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 86
p.text(gx + 22, byy + 16, "Instantáneas, principios de diciembre:", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "El interés de búsqueda cambia durante el día.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, "Interés relativo, no cifras exactas.", 19, "sans", False, GREY)

# ---- sommaire (col 3) ----
sy = 1280
p.rect(gx, sy, gw, 372, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN THIS ISSUE", 24, "sans", True, OLIVE)
som = [
("p.2", "Schools break up", "A2"),
("p.3", "Two films, one final", "A2→B1"),
("p.4", "England must win", "B1"),
("p.5", "A year without social media", "B1"),
("p.6", "Fourteen million names", "B2"),
("p.7", "Words of the week", "A2→B2"),
("p.8", "Exercises & answers", "all"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 72, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

# ---- word of the week (col 3) ----
my = 1652
p.text(gx, my + 24, "THE WORD OF THE WEEK", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "“verdict”", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "the decision of a court or commission. “The verdict is 958 pages long.”", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "Un veredicto pone fin a la discusión, o empieza el recurso.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1862, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "wembley.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
"Wembley Stadium from the air in 1924 — a full house for Newcastle United against Aston Villa. Football's biggest stories still fill the biggest stadiums.",
"Unknown author — public domain, via Wikimedia Commons")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-countries")
f2.head("THREE FINALS, TWELVE DAYS", 25)
f2.para("Monday night is the jungle. Saturday night is Strictly. Sunday night is SPOTY. Three finals, twelve days.", 22.5)
f2.para("And the shortlist? It came out on Monday, December 7 — the day this issue went to press. The winner is announced on Sunday. The name will be filled in before printing.", 22.5)
f2.end_report()
# col 3 IN BRIEF
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "IN BRIEF", 24, "sans", True, OLIVE)
brefs = [
("ASHES", "The third Test starts on Thursday, December 17, in Adelaide. England must win. (p. 4)"),
("DARTS", "The World Darts Championship is under way at Alexandra Palace. (p. 5)"),
("BREACH", "Hackers took the records of about 14 million Woolworths shoppers. (p. 6)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

# ---- lightning quiz ----
qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "LIGHTNING QUIZ", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lee la primera página y elige la respuesta correcta. Respuestas en la página 8.", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Opción múltiple", "C", "el veredicto salió el 6 de dic.",
"The verdict came out on... A. Dec 7 · B. Dec 13 · C. Dec 6", size=21)
qf.ex("A2", "Opción múltiple", "B", "culpable de 114 de 115 cargos",
"City were found guilty of... A. 115 charges · B. 114 charges · C. 958 charges", size=21)
qf.ex("A2", "Opción múltiple", "A", "la final de la jungla es el lun. 7 de dic.",
"The jungle final is on... A. Mon, Dec 7 · B. Sun, Dec 6 · C. Sat, Dec 12", size=21)
qf.ex("B1", "Opción múltiple", "D", "el ganador de SPOTY se anuncia el 13 de dic.",
"The SPOTY winner is announced on... A. Dec 6 · B. Dec 7 · C. Dec 19 · D. Dec 13", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LIFE (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LIFE", "The Lucerna", "LEVEL A2　Schools break up on Friday")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Schools Break Up on Friday — and Christmas Begins", 32)
f.byline("By The Lucerna newsroom　Reading level: A2")
f.para("The schools break up on Friday, December 18. Most schools in England and Wales close that day, and go back on Monday, January 4. In Northern Ireland, the Christmas holiday runs from Monday, December 21, to Friday, January 1. Scotland goes back on Tuesday, January 5, or Wednesday, January 6. Check your own school — the dates change from place to place. Schools break up on Friday — and Christmas begins.")
f.para("The markets are open. In towns and cities across Britain, Christmas markets sell food, gifts and hot drinks — and the lights are on every evening. Winter Wonderland is running in Hyde Park. The shops are full, the streets are busy, and the Christmas songs are everywhere. If you go to a market, go in the evening: the lights are best after dark.")
f.para("Last weekend brought the first cold snap of December — frost, snow in places, and cold nights. The Met Office says December starts mild, wet and windy, with temperatures several degrees above average — but the cold can come back quickly. A white Christmas? It is too early to say — a white Christmas means one snowflake seen falling on Christmas Day.")
f.para("And the shortest day is coming. The winter solstice is on Monday, December 21 — the shortest day of the year. After that, the days get longer again, one minute at a time. Christmas Day is on Friday, December 25. Four days after the solstice, the longest night is over — and the light comes back.")
f.box("THE CALENDAR", [
("Dec 18 — schools break up · Dec 18 — Christmas Number One counting week starts", "serif", False, INK, 21.5, 1.4),
("Dec 21 — winter solstice, the shortest day · Dec 25 — Christmas Day, Friday", "serif", False, INK, 21.5, 1.4),
])
f.head("WHAT IS ON THIS WEEK?", 25)
f.para("The big screen has the story of the week. On Wednesday, December 16, Avengers: Doomsday opens in cinemas. On Friday, December 18, Dune: Part Three opens. Page 3 has the films.", 23.5)
f.para("How do you say the date of the last day of term? “We break up on Friday, December 18.” is the sentence of the week. The phrase box below shows three ways to say it.", 23.5)
f.gloss("to break up = terminar las clases por las vacaciones; a market = un lugar con pequeñas tiendas al aire libre; the solstice = el día más corto del año.")
f.end_report()

# col 3: image + facts (sequential, measured)
ix = COLX[3]
image(p, "millstream.jpg", ix, 200, CW, 440)
cy3 = caption(p, ix, 640, CW, "Mill Stream, Amersham — an old Christmas postcard of an English village. The schools break up on Friday, and the villages light up for Christmas.",
"Unknown author — public domain, via Wikimedia Commons")
sav = ["In London, the shortest day has less than eight hours of daylight.",
"Christmas Day is on a Friday this year — December 25.",
"The Christmas holiday in Northern Ireland runs from December 21 to January 1."]
sy3 = cy3 + 24
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in sav) + 14
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DID YOU KNOW?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Qué harás en las vacaciones de Navidad? ¿Irás a un mercado, verás una película o leerás un libro? Escribe tres frases en inglés para VOL.9."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "AND YOU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P2 col3 ends", ey3 + eh)

# ---- Say it wide box ----
dy = 1540
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "SAY IT: SEE YOU AFTER THE HOLIDAYS!", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Tres formas de decir la fecha", 20, "sans", False, GREY, anchor="end")

def phrase_panel(cx, label, sub, w=280):
    p.rect(cx - w // 2, dy + 66, w, 132, fill="#f0eee5")
    p.text(cx, dy + 126, label, 20, "serif", True, INK, anchor="middle")
    p.text(cx, dy + 168, sub, 20, "sans", False, GREY, anchor="middle")

phrase_panel(299, "Break up on Friday!", "break up = close for the holidays")
phrase_panel(750, "See you in January!", "in January = after the holidays", w=380)
phrase_panel(1200, "Merry Christmas!", "say it from December 1")
lx = 1370
ly = dy + 66
for line in [
    ("to break up", "= to close for the holidays"),
    ("the holidays", "= the days off school"),
    ("frost", "= ice on the ground in the morning"),
    ("a market", "= small shops outside"),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + 150, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 36

# ---- P2 exercises ----
ey = dy + 265
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCISES", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respuestas en la página 8. Búscalas por el número de la pregunta.", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　THE DATE", 25, gap=11)
e.bridge("Completa las frases con el día de la semana.", gap=7)
e.ex("A2", "Completar la frase", "Friday", "las clases terminan el viernes",
"Schools break up on ___, December 18.", instr="Completa", size=20.5, gap=9)
e.ex("A2", "Completar la frase", "Monday", "las clases vuelven el lunes",
"Schools go back on ___, January 4.", instr="Completa", size=20.5, gap=9)
e.ex("A2", "Completar la frase", "Monday", "el solsticio es el lunes",
"The winter solstice is on ___, December 21.", instr="Completa", size=20.5, gap=9)
e.ex("A2", "Completar la frase", "Friday", "Navidad es el viernes",
"Christmas Day is on ___, December 25.", instr="Completa", size=20.5, gap=9)
e.ex("A2", "Completar la frase", "Monday", "las vacaciones en Irlanda del Norte empiezan el lunes",
"In Northern Ireland, the holiday starts on ___, December 21.", instr="Completa", size=20.5, gap=9)
e.head("B　WILL", 25, gap=11)
e.bridge("Reescribe con will + verbo (promesas y cosas que van a pasar).", gap=7)
e.ex("A2", "Reescribir", "The days will get longer after December 21.", "get → will get",
"The days (get) longer after December 21. → ___", instr="Reescribir", size=21.5, gap=9)
e.ex("A2", "Reescribir", "The markets will stay open until Christmas.", "stay → will stay",
"The markets (stay) open until Christmas. → ___", instr="Reescribir", size=21.5, gap=9)
e.ex("A2", "Reescribir", "We will go to the market on Saturday.", "go → will go",
"We (go) to the market on Saturday. → ___", instr="Reescribir", size=21.5, gap=9)
e.ex("B1", "Reescribir", "Will it snow on Christmas Day?", "pregunta: will primero",
"It (snow) on Christmas Day? → ___", instr="Reescribir", size=21.5, gap=9)
e.head("C　COMPREHENSION", 25, gap=11)
e.bridge("Lee el artículo de la página 2 y elige la respuesta correcta.", gap=7)
e.ex("A2", "Opción múltiple", "B", "la mayoría termina el vie. 18 de dic.",
"Most schools break up on... A. Mon, Dec 21 · B. Fri, Dec 18 · C. Mon, Jan 4", size=20.5, gap=9)
e.ex("A2", "Opción múltiple", "A", "el solsticio es el 21 de dic.",
"The winter solstice is on... A. Mon, Dec 21 · B. Fri, Dec 25 · C. Fri, Dec 18", size=20.5, gap=9)
e.ex("A2", "Opción múltiple", "C", "una Navidad blanca es un copo visto caer",
"A white Christmas means... A. snow on every roof · B. a cold night · C. one snowflake seen falling", size=20.5, gap=9)
e.ex("A2", "Opción múltiple", "B", "Escocia vuelve el 5 o el 6 de ene.",
"Scotland goes back on... A. Mon, Jan 4 · B. Tue, Jan 5, or Wed, Jan 6 · C. Fri, Dec 18", size=20.5, gap=9)
e.head("D　THE WORDS", 25, gap=11)
e.match_set("A2", "Relacionar las palabras",
["to break up", "a market", "the solstice", "frost"],
["the shortest day of the year",
"ice on the ground in the morning",
"to close for the holidays",
"a place with small shops outside"],
["c", "d", "a", "b"],
["terminar c", "mercado d", "solsticio a", "escarcha b"],
instr="Relacionar las palabras", gap=10)
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
