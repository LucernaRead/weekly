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
p.text(MX, 92, "VOL. 7", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "WEEKLY IN ENGLISH　Una vez por semana　La vida real, en inglés", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WEEK OF DECEMBER 7 TO DECEMBER 13, 2026", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "The Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SEMANARIO INGLÉS · VOL.7 · SPOTY · STRICTLY · THE JUNGLE", 36, "serif", True, OLIVE, anchor="middle", spacing=9.5)
p.text(975, 372, "TEXTOS EN INGLÉS　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

# dark band: SPOTY
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "SUNDAY NIGHT, BRITAIN VOTES!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Sports Personality of the Year, live from Salford — and the shortlist comes out on Monday.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "SPOTY　Domingo, 13 de diciembre", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "El ganador se indicará antes de la impresión", 18, "sans", False, GOOSE, anchor="end")

# ---- headline (span cols 0-2) ----
hy = 590
p.text(MX, hy + 26, "THE BIG STORY　Titular", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Sunday Night, Britain Votes", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "By The Lucerna newsroom　Reading level: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("On Sunday, December 13, at 5:45 p.m., Britain votes for its Sports Personality of the Year. The show is live from Salford, on BBC One and iPlayer. Five of the nine awards are decided by the public — including the big one, Sports Personality of the Year itself. On Sunday night, Britain votes — and the whole country watches.")
f.para("The shortlist comes out on Monday, December 7 — the first day of this week. The names are not known yet at press time. But the contenders are already talked about: Harry Kane, who won the Ballon d'Or this year; Amy Hunt, a four-gold European champion; Josh Kerr, the 3:42.66 world-record miler; Matt Weston, a double Winter Olympic champion; Luke Littler, the darts star; and Rory McIlroy, who won the Masters for the second year in a row.")
f.para("There is a new award this year: BBC Men's Footballer of the Year. The five names are already out: Jude Bellingham, Harry Kane, Kylian Mbappé, Rodri and Lamine Yamal. Voting closed on Friday, November 27, at 9 a.m. The winner is announced at the ceremony.")
f.box("THE WINNER — TO BE FILLED IN", [
("The SPOTY shortlist is revealed on Monday, December 7; the winner is announced on Sunday, December 13. Both will be filled in here before printing. 【TO-FILL T1】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5, gap=8)
f.para("Also this week: on Saturday, December 12, at 6:30 p.m., Strictly Come Dancing has its semi-final — two dances for every couple. The semi-final list comes out on Sunday night, December 6. Page 5 has the dancers.")
f.para("And on Monday, December 7, the jungle ends — or does it? The listings say the final of I'm a Celebrity is on Monday night at 9 p.m., but ITV has not confirmed the date.")
f.box("THE JUNGLE — TO BE FILLED IN", [
("The final is listed for Monday, December 7, at 9 p.m. on ITV1, but ITV has not confirmed the date. The date and the winner will be filled in here before printing. 【TO-FILL T3】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5, gap=8)
f.bridge("Nota: to vote = elegir; a shortlist = la lista de finalistas.")
f.head("TRY IT NOW", 25, gap=8)
f.ex("A2", "Completar la frase", "Sunday", "SPOTY es el domingo",
"The SPOTY show is on ___, December 13.", size=20.5, gap=9)
f.ex("A2", "Completar la frase", "Salford", "el programa es en directo desde Salford",
"The show is live from ___.", size=20.5, gap=9)
f.ex("A2", "Completar la frase", "Monday", "la lista final sale el lunes",
"The shortlist comes out on ___, December 7.", size=20.5, gap=9)
f.ex("A2", "Completar la frase", "Saturday", "la semifinal es el sábado",
"The Strictly semi-final is on ___, December 12.", size=20.5, gap=9)
f.ex("B1", "Completar la frase", "five", "5 de 9 premios los decide el público",
"___ of the nine SPOTY awards are public votes.", size=20.5, gap=9)
f.ex("B1", "Completar la frase", "votes", "el público vota",
"The public ___ for Sports Personality of the Year.", size=20.5, gap=9)
f.end_report()

# ---- searches chart (col 3) ----
gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 668, fill=BOX)
p.text(gx + 22, gy + 40, "SEARCHES", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "OF THE WEEK", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Lo que busca el mundo", 19, "sans", False, GREY)
gt = [
("sports personality", 250),
("strictly semi-final", 218),
("i'm a celebrity final", 186),
("christmas number one", 140),
("world darts", 108),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 86
p.text(gx + 22, byy + 16, "Instantáneas, finales de noviembre:", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "El interés de búsqueda cambia durante el día.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, "Interés relativo, no cifras exactas.", 19, "sans", False, GREY)

# ---- sommaire (col 3) ----
sy = 1280
p.rect(gx, sy, gw, 372, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN THIS ISSUE", 24, "sans", True, OLIVE)
som = [
("p.2", "More trains, more seats", "A2"),
("p.3", "Christmas Number One", "A2→B1"),
("p.4", "France 40, South Africa 34", "B1"),
("p.5", "Ally Pally lights up", "B1"),
("p.6", "The winter bills", "B2"),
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
p.text(gx, my + 76, "“shortlist”", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "the list of names for the final vote. “The shortlist comes out on Monday.”", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "Shortlist. A shortlist is short: only the final names are on it.", 19, "sans", False, GREY, gw, 1.35)

# ---- row B ----
p.hline(MX, RIGHT, 1862, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "spoty.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
"The SPOTY trophy — a silver television camera on a tripod. On Sunday night, one sports star lifts it in Salford.",
"Parrot of Doom — public domain, via Wikimedia Commons")
# col 2 mini feature
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-countries")
f2.head("ONE WEEK, THREE FINALS", 25)
f2.para("Sunday night is SPOTY. Saturday night is Strictly. Monday night is the jungle — if the listings are right. Three finals, seven days, one week.", 22.5)
f2.para("And the shortlist? It comes out on Monday, December 7 — the first day of the week. The names will be filled in before printing.", 22.5)
f2.end_report()
# col 3 IN BRIEF
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "IN BRIEF", 24, "sans", True, OLIVE)
brefs = [
("RUGBY", "France beat South Africa 40–34 in the first Nations Championship final. (p. 4)"),
("WORLD CUP", "The UK will host the Women's World Cup in 2035 — the first in Britain since 1966. (p. 4)"),
("DARTS", "Fri, Dec 11: the World Darts Championship starts at Alexandra Palace. (p. 5)"),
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
qf.ex("A2", "Opción múltiple", "D", "SPOTY es el 13 de dic.",
"SPOTY is on... A. Dec 7 · B. Dec 12 · C. Dec 6 · D. Dec 13", size=21)
qf.ex("A2", "Opción múltiple", "C", "el programa es en directo desde Salford",
"The SPOTY show is live from... A. London · B. Birmingham · C. Salford", size=21)
qf.ex("A2", "Opción múltiple", "C", "la semifinal es el 12 de dic.",
"The Strictly semi-final is on... A. Dec 13 · B. Dec 7 · C. Dec 12", size=21)
qf.ex("B1", "Opción múltiple", "A", "la final de la jungla está anunciada para el lun. 7 de dic.",
"The jungle final is listed for... A. Mon, Dec 7 · B. Sun, Dec 6 · C. Sat, Dec 12", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LIFE (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LIFE", "The Lucerna", "LEVEL A2　Trains, post and frost")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("More Trains, More Seats — and Post It by Friday", 32)
f.byline("By The Lucerna newsroom　Reading level: A2")
f.para("From Sunday, December 13, there are more trains — and more seats. A new timetable starts that day, with more than 700,000 extra seats every week on 2,000 extra services. Southeastern adds 1,100 services a week. Northern adds about 70, mostly on Sundays — 16,000 more seats between Manchester, Liverpool and Sheffield. Chiltern adds about 60,000 seats a week, with two trains an hour between London and the West Midlands. A timetable is a promise: more trains, more seats, more Sundays.")
f.para("Christmas is coming — and so are the parcels. Royal Mail's last posting dates are here. Second Class: post by Friday, December 18. First Class and Tracked 24: post by Monday, December 21. Special Delivery Guaranteed: post by Wednesday, December 23. There are no collections or deliveries from December 25 to December 28. Post it early — and the present arrives on time.")
f.para("What will the weather do? After a cold, snowy end to November, December starts mild, wet and windy — with temperatures several degrees above average, and heavy rain in the west. Snow is very unlikely, except on the highest Scottish mountains. By the middle of the week, high pressure may bring night frost and fog. A white Christmas? The Met Office says it is too early to say — a white Christmas means one snowflake seen falling on Christmas Day.")
f.para("And the schools break up soon. Most schools in England and Wales break up on Friday, December 18, and go back on Monday, January 4. In Northern Ireland, the Christmas holiday runs from Monday, December 21, to Friday, January 1. Scotland goes back on Tuesday, January 5, or Wednesday, January 6. Check your own school — the dates change from place to place. The shops are already there: the Christmas markets are open, Winter Wonderland is running in Hyde Park, and the John Lewis advert — “Gloria and Pickles”, with a Sam Fender song — is the year's most-talked-about advert.")
f.box("THE CALENDAR", [
("Dec 13 — new train timetable: 700,000 extra seats a week · Dec 18 — Second Class last posting day", "serif", False, INK, 21.5, 1.4),
("Dec 21 — First Class last posting day · Dec 18 — schools break up · Dec 25 — Christmas Day, Friday", "serif", False, INK, 21.5, 1.4),
])
f.head("WHAT IS ON THIS WEEK?", 25)
f.para("Second story of the week — and it is on your screen. On Friday, December 11, the darts start at Alexandra Palace. On Saturday, the Strictly semi-final dances. On Sunday, Britain votes for SPOTY. Page 5 has the darts, page 1 has the votes.", 23.5)
f.para("How do you say the date of the last posting day? “Post it by Friday, December 18.” is the sentence of the week. The phrase box below shows three ways to say it.", 23.5)
f.gloss("a timetable = la lista de horarios de tren; a seat = un asiento; frost = hielo en el suelo por la mañana.")
f.end_report()

# col 3: image + facts (sequential, measured)
ix = COLX[3]
image(p, "scotsman.jpg", ix, 200, CW, 440)
cy3 = caption(p, ix, 640, CW, "The Flying Scotsman, the famous green steam train, at a station in 2005. Today's trains are faster — and from Sunday, there are more of them.",
"Mjirlam — public domain, via Wikimedia Commons")
sav = ["700,000 extra seats a week — about 100,000 extra seats a day.",
"The timetable changes twice a year: in May and in December.",
"A white Christmas means one snowflake seen falling on Christmas Day."]
sy3 = cy3 + 24
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in sav) + 14
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DID YOU KNOW?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "¿Qué harás en la última semana del trimestre? ¿Irás a un mercado, verás los dardos o enviarás una tarjeta de Navidad? Escribe tres frases en inglés para VOL.8."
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
p.text(MX, dy + 28, "SAY IT: SEE YOU ON THE TRAIN!", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Tres formas de decir la fecha", 20, "sans", False, GREY, anchor="end")

def phrase_panel(cx, label, sub, w=280):
    p.rect(cx - w // 2, dy + 66, w, 132, fill="#f0eee5")
    p.text(cx, dy + 126, label, 20, "serif", True, INK, anchor="middle")
    p.text(cx, dy + 168, sub, 20, "sans", False, GREY, anchor="middle")

phrase_panel(299, "Post it by Friday!", "by Friday = not later than Friday")
phrase_panel(750, "See you on the train!", "on the train = inside it", w=380)
phrase_panel(1200, "Merry Christmas!", "say it from December 1")
lx = 1370
ly = dy + 66
for line in [
    ("a timetable", "= the list of train times"),
    ("a seat", "= a place to sit"),
    ("frost", "= ice on the ground in the morning"),
    ("a parcel", "= a box in the post"),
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
e.ex("A2", "Completar la frase", "Sunday", "el nuevo horario empieza el domingo",
"The new timetable starts on ___, December 13.", instr="Completa", size=20.5, gap=9)
e.ex("A2", "Completar la frase", "Friday", "Second Class antes del viernes",
"Second Class post goes by ___, December 18.", instr="Completa", size=20.5, gap=9)
e.ex("A2", "Completar la frase", "Monday", "First Class antes del lunes",
"First Class post goes by ___, December 21.", instr="Completa", size=20.5, gap=9)
e.ex("A2", "Completar la frase", "Friday", "las clases terminan el viernes",
"Schools break up on ___, December 18.", instr="Completa", size=20.5, gap=9)
e.ex("A2", "Completar la frase", "Monday", "las clases vuelven el lunes",
"Schools go back on ___, January 4.", instr="Completa", size=20.5, gap=9)
e.head("B　WILL", 25, gap=11)
e.bridge("Reescribe con will + verbo (promesas y cosas que van a pasar).", gap=7)
e.ex("A2", "Reescribir", "More trains will run from Sunday.", "run → will run",
"More trains (run) from Sunday. → ___", instr="Reescribir", size=21.5, gap=9)
e.ex("A2", "Reescribir", "The shops will stay open until Christmas.", "stay → will stay",
"The shops (stay) open until Christmas. → ___", instr="Reescribir", size=21.5, gap=9)
e.ex("A2", "Reescribir", "We will post the card on Friday.", "post → will post",
"We (post) the card on Friday. → ___", instr="Reescribir", size=21.5, gap=9)
e.ex("B1", "Reescribir", "Will it snow on Christmas Day?", "pregunta: will primero",
"It (snow) on Christmas Day? → ___", instr="Reescribir", size=21.5, gap=9)
e.head("C　COMPREHENSION", 25, gap=11)
e.bridge("Lee el artículo de la página 2 y elige la respuesta correcta.", gap=7)
e.ex("A2", "Opción múltiple", "B", "Southeastern añade 1.100 servicios",
"Southeastern adds... A. 70 services a week · B. 1,100 services a week · C. 25 services a week", size=20.5, gap=9)
e.ex("A2", "Opción múltiple", "A", "Second Class antes del vie. 18 de dic.",
"Second Class post goes by... A. Fri, Dec 18 · B. Mon, Dec 21 · C. Wed, Dec 23", size=20.5, gap=9)
e.ex("A2", "Opción múltiple", "C", "sin reparto del 25 al 28 de dic.",
"There are no deliveries from... A. Dec 18 to Dec 21 · B. Dec 21 to Dec 23 · C. Dec 25 to Dec 28", size=20.5, gap=9)
e.ex("A2", "Opción múltiple", "B", "las clases terminan el vie. 18 de dic.",
"Most schools break up on... A. Mon, Dec 21 · B. Fri, Dec 18 · C. Mon, Jan 4", size=20.5, gap=9)
e.head("D　THE WORDS", 25, gap=11)
e.match_set("A2", "Relacionar las palabras",
["a timetable", "a seat", "frost", "a parcel"],
["a place to sit on a train",
"ice on the ground in the morning",
"the list of train times",
"a box sent in the post"],
["c", "a", "b", "d"],
["horario c", "asiento a", "escarcha b", "paquete d"],
instr="Relacionar las palabras", gap=10)
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
