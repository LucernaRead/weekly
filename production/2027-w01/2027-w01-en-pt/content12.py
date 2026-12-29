# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1　FRONT PAGE (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL. 11", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "WEEKLY IN ENGLISH　Uma edição por semana　A vida real, em inglês", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SEMANA DE 4 A 10 DE JANEIRO DE 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "The Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "SEMANÁRIO INGLÊS　VOL.11　A PRIMEIRA SEGUNDA-FEIRA", 36, "serif", True, OLIVE, anchor="middle", spacing=4)
p.text(975, 372, "TEXTOS EM INGLÊS　EXPLICAÇÕES EM PORTUGUÊS — A EDIÇÃO PARA OS LEITORES PORTUGUESES", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "THE FIRST MONDAY!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "School, work, pink cricket and gold medals — January 4 to 10.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "JANUARY 4　Back to it", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "From summer to winter", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "THE BIG STORY　Headline", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "The First Monday", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "By The Lucerna newsroom　Reading level: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("On Monday, January 4, the year gets serious. In most of England and Wales, schools open for the spring term, and offices fill again after the holidays. Back to school, back to work. In Scotland, Monday is still a bank holiday, so children there go back on Tuesday or Wednesday. The holidays are over. The first Monday tells the truth.")
f.para("In Sydney, Monday is summer. The Pink Test begins at 10:30 a.m.: Australia against New Zealand, five days of cricket. On Wednesday the crowd wears pink for Jane McGrath Day. In Edmonton, Monday brings two hockey semi-finals; on Tuesday, gold.")
f.box("FROM VOL.10 — THE RESULTS", [
("Wham! won the Christmas Number One with “Last Christmas”, for the third time. Canada beat Switzerland 7-3 in Edmonton. Tribeca LOYAL took Sydney–Hobart line honours on Monday. The Boxing Day scores are on page 4.", "serif", False, INK, 20.5, 1.35),
], tsize=20.5, gap=8)
f.para("The week has a shape. Twelfth Night is on Tuesday, January 5, and Epiphany on Wednesday, January 6 (page 2). Sydney Festival opens on Thursday (page 3), the FA Cup fills the weekend from Friday (page 4), and the United Cup final is on Sunday in Sydney (page 5).")
f.para("Also this week: the honours list (page 6) and league football on three nights (page 4).")
f.box("DARTS FINAL — THE RESULT", [
("The World Darts Championship final was played on Sunday, January 3, at 8 p.m. in London. The winner was not known at press time; the result is printed here. 【TO-FILL T1】", "serif", False, INK, 20.5, 1.35),
], tsize=20.5, gap=8)
f.para("A resolution is easy on January 1. On the first Monday it meets the alarm clock and the school gate. Dry January and Veganuary are in their first full week: not “Can I start?” but “Can I continue?” Small steps, every day.")
f.para("There is a kinder way to see it. The first Monday is the first page of the term: Sydney in pink, Edmonton with gold in sight, London with a school bag. The first Monday tells the truth: we begin again.")
f.bridge("Nota: a term = o período escolar entre férias; a bank holiday = um feriado; the spring term = o período de janeiro à Páscoa.", gap=6)
f.head("TRY IT NOW", 25, gap=6)
f.ex("A2", "Completar a frase", "Monday", "a primeira segunda-feira é 4 de jan.",
"School starts again on ___, January 4.", size=19.5, gap=4)
f.ex("A2", "Completar a frase", "Sydney", "o Pink Test é em Sydney",
"The Pink Test begins in ___, at 10:30 a.m.", size=19.5, gap=4)
f.ex("A2", "Completar a frase", "Scotland", "a Escócia tem a segunda-feira livre",
"In ___, Monday is still a bank holiday.", size=19.5, gap=4)
f.ex("A2", "Completar a frase", "Tuesday", "o ouro é na terça-feira",
"The young hockey players play for gold on ___.", size=19.5, gap=4)
f.ex("B1", "Completar a frase", "Wednesday", "o Jane McGrath Day é quarta-feira",
"The crowd wears pink on ___, January 6.", size=19.5, gap=4)
f.ex("B1", "Completar a frase", "Thursday", "o Sydney Festival abre na quinta-feira",
"Sydney Festival opens on ___, January 7.", size=19.5, gap=4)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 668, fill=BOX)
p.text(gx + 22, gy + 40, "SEARCHES", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "OF THE WEEK", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Dados de treino: lê as barras", 19, "sans", False, GREY)
gt = [
("pink test sydney", 250),
("fa cup third round", 218),
("back to school", 186),
("twelfth night", 140),
("united cup final", 108),
]
byy = gy + 150
for i, (lab, bw) in enumerate(gt):
    p.text(gx + 22, byy + 22, f"{i+1}. {lab}", 21.5, "serif", True, INK)
    p.rect(gx + 22, byy + 34, bw, 22, fill=OLIVE)
    byy += 86
p.text(gx + 22, byy + 16, "Dados de treino para esta lição:", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "as barras mostram o interesse relativo,", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, "não são contagens reais de pesquisas.", 19, "sans", False, GREY)

sy = 1280
p.rect(gx, sy, gw, 372, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN THIS ISSUE", 24, "sans", True, OLIVE)
som = [
("p.2", "Back to school, tree down", "A2"),
("p.3", "Sydney Festival opens", "A2→B1"),
("p.4", "League nights, then the cup", "B1"),
("p.5", "Gold on Tuesday", "B1"),
("p.6", "Pink: a colour that works", "B2"),
("p.7", "Words of the week", "A2→B2"),
("p.8", "Exercises & answers", "all"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 72, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = 1652
p.text(gx, my + 24, "THE WORD OF THE WEEK", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "“term”", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "o período escolar entre férias. “The spring term begins on Monday.”", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 10, "Um período novo, uma página nova.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1862, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "scg.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
"O Sydney Cricket Ground nos anos 1930, cheio de gente. Esta semana joga-se aqui o Pink Test, a partir de segunda-feira, 4 de janeiro.",
"Unknown author — public domain, via Wikimedia Commons")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-clocks")
f2.head("ONE WEEK, FOUR CITIES", 25)
f2.para("London goes back to school. Sydney wears pink. Edmonton plays for gold. Auckland plays tennis in the sun.", 22.5)
f2.para("One week, four cities — and summer at one end, winter at the other.", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 416, fill=BOX)
p.text(bx + 22, 1914, "IN BRIEF", 24, "sans", True, OLIVE)
brefs = [
("HONOURS", "The New Year Honours 2027 list is printed on page 6."),
("FA CUP", "Thirty-two third-round ties run from Friday, January 8. (p. 4)"),
("TENNIS", "The United Cup final is on Sunday, January 10, in Sydney. (p. 5)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "LIGHTNING QUIZ", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lê a primeira página e escolhe a resposta certa. Respostas na página 8.", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Escolha múltipla", "C", "a escola começa seg., 4 de jan.",
"School starts again on... A. Jan 1　B. Jan 7　C. Mon, Jan 4", size=21)
qf.ex("A2", "Escolha múltipla", "B", "o Pink Test é em Sydney",
"The Pink Test is in... A. London　B. Sydney　C. Toronto", size=21)
qf.ex("A2", "Escolha múltipla", "A", "a Escócia fica com a segunda-feira",
"Monday is a bank holiday in... A. Scotland　B. Wales　C. England", size=21)
qf.ex("B1", "Escolha múltipla", "D", "a final da United Cup é a 10 de jan.",
"The United Cup final is on... A. Jan 4　B. Jan 6　C. Jan 8　D. Jan 10", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-front.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2　LIFE (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LIFE", "The Lucerna", "LEVEL A2　Back to school, tree down")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1500, tag="P2-feature")
f.title("Back to School, Tree Down", 32)
f.byline("By The Lucerna newsroom　Reading level: A2")
f.para("On Monday, January 4, most schools in England and Wales open for the spring term. The holidays are over: alarm clocks, school bags, and dark mornings. In Scotland, Monday is a bank holiday, and children go back on Tuesday, January 5, or Wednesday, January 6, depending on the town. A term begins, and so do we.")
f.para("At home, the tree comes down. Twelfth Night is the evening of Tuesday, January 5 — the end of the twelve days of Christmas. Old custom says it is bad luck to take the decorations down before Twelfth Night, and bad luck to leave them up after it. Some families wait for Wednesday, January 6, Epiphany, the feast of the wise men. Either day is traditional. The tree comes down, the year goes on.")
f.para("Resolutions meet real life this week. Dry January and Veganuary began on January 1 and run for 31 days; now work and school are back, with parties, canteens and cold evenings. The trick is the same as last week: small steps, a friend who knows, and a calendar on the wall. Week one was the promise. This week is the practice.")
f.para("Not everywhere is it back to school. In Australia and New Zealand, January is the summer holidays: beaches, cricket, and tennis in the sun. In Canada, it is deep winter and ice hockey. Same Monday, different seasons — the calendar is one, but January is many.")
f.box("THE CALENDAR", [
("Jan 4 — spring term begins; Scotland's bank holiday　Jan 5 — Twelfth Night", "serif", False, INK, 21.5, 1.4),
("Jan 6 — Epiphany　Jan 7 — Sydney Festival opens　Jan 10 — United Cup final", "serif", False, INK, 21.5, 1.4),
])
f.head("WHAT IS ON THIS WEEK?", 25)
f.para("On Monday: school in England and Wales, cricket in Sydney, hockey in Edmonton. On Tuesday evening: Twelfth Night, and the tree comes down. On Friday: the FA Cup begins (page 4).", 23.5)
f.para("How do you say it? “Back to school!” and “Back to work!” are the sentences of the week. Then try the phrases below: three things to say this week.", 23.5)
f.para("The first week back is always the hardest, and everybody knows it. Teachers are tired, children are slow, and the office coffee machine works very hard. Be kind, sleep early, and do one small thing well each day. By Friday, the term feels normal again — it always does.")
f.para("And the decorations? Pack them slowly, with music. The lights, the cards, the one decoration you love most. Next December they will come out again, and the year will have turned once more. Putting Christmas away is also a way of saying: see you next year.")
f.box("FIRST WEEK, SMALL STEPS", [
("Monday: bag ready, early night. Tuesday: tree down. Wednesday: one good lunch. Thursday: phone a friend. Friday: you did the first week.", "serif", False, INK, 21.5, 1.4),
])
f.para("A new term is a clean page with dates on it. Write your English times in the calendar now — ten minutes a day, same time, same place. A term begins, and so do we: the sentence is the plan.")
f.gloss("a term = o período escolar entre férias; decorations = luzes e enfeites de Natal; Epiphany = a festa dos Reis Magos, 6 de janeiro.")
f.end_report()

ix = COLX[3]
image(p, "edinburgh.jpg", ix, 200, CW, 440)
cy3 = caption(p, ix, 640, CW, "O Castelo de Edimburgo sobre o Grassmarket, numa fotografia antiga. A Escócia mantém segunda-feira, 4 de janeiro, como feriado.",
"George Washington Wilson — public domain, via Wikimedia Commons")
sav = ["Twelfth Night is Tuesday, January 5; Epiphany is Wednesday, January 6.",
"Dry January and Veganuary run for 31 days, from January 1.",
"In Scotland, children go back to school on January 5 or 6 this year."]
sy3 = cy3 + 24
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in sav) + 14
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "DID YOU KNOW?", 24, "sans", True, OLIVE)
yy3 += 52
for t in sav:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "Como está a tua primeira semana de regresso? Escreve três frases em inglês para o VOL.12: escola, trabalho ou a tua resolução."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "AND YOU?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P2 col3 ends", ey3 + eh)

dy = 1540
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "SAY IT: BACK TO SCHOOL!", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Três frases para esta semana", 20, "sans", False, GREY, anchor="end")

def phrase_panel(cx, label, sub, w=280):
    p.rect(cx - w // 2, dy + 66, w, 132, fill="#f0eee5")
    p.text(cx, dy + 126, label, 20, "serif", True, INK, anchor="middle")
    p.text(cx, dy + 168, sub, 20, "sans", False, GREY, anchor="middle")

phrase_panel(299, "Back to school!", "diz isto a 4 de janeiro")
phrase_panel(750, "Happy New Year!", "ainda serve esta semana", w=380)
phrase_panel(1200, "See you in class!", "para o período novo")
lx = 1370
ly = dy + 66
for line in [
    ("a term", "= período escolar"),
    ("decorations", "= luzes de Natal"),
    ("Epiphany", "= 6 de janeiro"),
    ("a resolution", "= uma promessa a ti próprio"),
]:
    p.text(lx, ly + 24, line[0], 24, "serif", True, OLIVE)
    p.text(lx + 190, ly + 24, line[1], 21, "sans", False, GREY)
    ly += 36

ey = dy + 265
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "EXERCISES", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8. Encontra-as pelo número da pergunta.", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2560, tag="P2-ex")
e.head("A　THE DATE", 25, gap=11)
e.bridge("Completa as frases com o dia da semana.", gap=7)
e.ex("A2", "Completar a frase", "Monday", "o período começa na segunda-feira",
"The spring term begins on ___, January 4.", instr="Completar", size=20.5, gap=9)
e.ex("A2", "Completar a frase", "Tuesday", "a Twelfth Night é terça-feira",
"Twelfth Night is on ___, January 5.", instr="Completar", size=20.5, gap=9)
e.ex("A2", "Completar a frase", "Wednesday", "a Epiphany é quarta-feira",
"Epiphany is on ___, January 6.", instr="Completar", size=20.5, gap=9)
e.ex("A2", "Completar a frase", "Thursday", "o festival abre na quinta-feira",
"Sydney Festival opens on ___, January 7.", instr="Completar", size=20.5, gap=9)
e.ex("A2", "Completar a frase", "Sunday", "a final é no domingo",
"The United Cup final is on ___, January 10.", instr="Completar", size=20.5, gap=9)
e.head("B　WILL", 25, gap=11)
e.bridge("Reescreve com will + verbo (promessas e coisas que vão acontecer).", gap=7)
e.ex("A2", "Reescrever", "I will read English every day.", "read → will read",
"I (read) English every day. → ___", instr="Reescrever", size=21.5, gap=9)
e.ex("A2", "Reescrever", "The tree will come down on Tuesday.", "come → will come",
"The tree (come) down on Tuesday. → ___", instr="Reescrever", size=21.5, gap=9)
e.ex("A2", "Reescrever", "We will wear pink on Wednesday.", "wear → will wear",
"We (wear) pink on Wednesday. → ___", instr="Reescrever", size=21.5, gap=9)
e.ex("B1", "Reescrever", "Will you keep your resolution?", "pergunta: will vem primeiro",
"You (keep) your resolution? → ___", instr="Reescrever", size=21.5, gap=9)
e.head("C　COMPREHENSION", 25, gap=11)
e.bridge("Lê o artigo da página 2 e escolhe a resposta certa.", gap=7)
e.ex("A2", "Escolha múltipla", "B", "o período começa a 4 de jan.",
"The spring term begins on... A. Jan 1　B. Mon, Jan 4　C. Jan 10", size=20.5, gap=9)
e.ex("A2", "Escolha múltipla", "A", "a Twelfth Night é a 5 de jan.",
"Twelfth Night is on... A. Tue, Jan 5　B. Jan 4　C. Jan 7", size=20.5, gap=9)
e.ex("A2", "Escolha múltipla", "C", "a Escócia regressa a 5 ou 6 de jan.",
"In Scotland, children go back on... A. Jan 1　B. Jan 4　C. Jan 5 or 6", size=20.5, gap=9)
e.ex("A2", "Escolha múltipla", "B", "os dois desafios duram 31 dias",
"Dry January and Veganuary run for... A. 7 days　B. 31 days　C. 12 days", size=20.5, gap=9)
e.head("D　THE WORDS", 25, gap=11)
e.match_set("A2", "Ligar as palavras",
["a term", "decorations", "Epiphany", "a resolution"],
["the feast of the wise men, January 6",
"a promise to yourself",
"the school season between holidays",
"lights and pretty things for Christmas"],
["c", "d", "a", "b"],
["term c", "decorations d", "Epiphany a", "resolution b"],
instr="Ligar as palavras", gap=10)
e.box("YOUR TURN", [
("Escreve o teu plano da primeira semana numa frase em inglês: “This week, I will ___ every day.” Di-la em voz alta. Depois escreve três frases para o VOL.12 (página 2, “And you?”).", "serif", False, INK, 20.5, 1.4),
], tsize=20.5)
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-life.svg")
print("P2 saved, exercises so far:", len(REG))
