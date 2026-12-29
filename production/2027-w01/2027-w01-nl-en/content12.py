# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · VOORPAGINA (A2) =================
CURPAGE[0] = 1
p = BSPage4()

p.text(MX, 92, "VOL.11", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "ELKE WEEK IN HET NEDERLANDS　Every week", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "WEEK VAN 4 TOT EN MET 10 JANUARI 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "De Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "DUTCH WEEKLY　VOL.11　JANUARI", 36, "serif", True, OLIVE, anchor="middle", spacing=4)
p.text(975, 372, "DE WEKELIJKSE KRANT OM NEDERLANDS TE LEREN — HET ECHTE NEDERLAND, IN HET NEDERLANDS", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)

p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "JANUARI BEGINT ECHT: SCHOOL, WERK EN SPORT!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Maandag weer naar school. Vrijdag schaatsen en voetbal. En een klein voornemen.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "January really starts", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "This week: school　skating Europeans　Eredivisie", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "HET NIEUWS　Top story", 17, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "Weer naar school, weer aan het werk", 53, "serif", True, INK, 1323, 1.06)
p.text(MX, hy + 28, "Van de redactie van De Lucerna　Leesniveau: A2", 17, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Maandag 4 januari begint de school weer. Ook het werk begint weer, na twee weken kerstvakantie en feestdagen. En in het weekend wacht sport: schaatsen en voetbal.")
f.para("De kerstvakantie duurde van zaterdag 19 december tot en met zondag 3 januari, in het hele land tegelijk: noord, midden en zuid. Maandag gaan de kinderen weer naar school en de ouders weer aan het werk. De wekker staat weer vroeg.")
f.para("Woensdag 6 januari is het Driekoningen. In Brabant en Limburg zingen kinderen als koningen langs de deuren. Thuis gaat de kerstboom de deur uit: januari is echt begonnen (pagina 3).")
f.para("Vrijdag 8 januari begint het sportweekend. In Thialf in Heerenveen is het EK schaatsen, tot en met zondag 10 januari. En vrijdagavond om 20:00 uur start de Eredivisie weer: FC Twente speelt tegen Fortuna Sittard (pagina 4).")
f.para("En hoe was de eerste oudejaarsavond zonder eigen vuurwerk? Dat lees je hier zodra de gemeenten het melden. 【TO-FILL T1 — verloop eerste oudejaarsavond zonder eigen vuurwerk, 1 januari, gemeenten/politie】")
f.para("Het wordt een volle week: van een klein voornemen tot de cijfers van januari — alles lees je in deze krant.")
f.bridge("Words | de kerstvakantie, Christmas break · weer aan het werk, back at work · de wekker, alarm clock · het voornemen, resolution.")
f.box("DE WEEK IN CIJFERS　Numbers", [
    ("4 — januari: de school begint weer, in het hele land (school restarts nationwide, 4 Jan)", "serif", False, INK, 20, 1.35),
    ("6 — januari: Driekoningen, de kerstboom gaat eruit (Epiphany, 6 Jan)", "serif", False, INK, 20, 1.35),
    ("8 — januari: EK schaatsen en Eredivisie weer van start (both restart, 8 Jan)", "serif", False, INK, 20, 1.35),
    ("9 — januari 20:30 uur: Wie is de Mol?, aflevering 2 (episode 2, 9 Jan evening)", "serif", False, INK, 20, 1.35),
])
f.head("NU JIJ　Now you", 25)
f.ex("A2", "Sentence completion", "4", "school starts Mon 4 Jan",
     "De school begint weer op maandag ___ januari.", size=19.5, gap=6)
f.ex("A2", "Sentence completion", "3", "Christmas break until 3 Jan",
     "De kerstvakantie duurt tot en met zondag ___ januari.", size=19.5, gap=6)
f.ex("A2", "Sentence completion", "6", "Epiphany is Wed 6 Jan",
     "Driekoningen is op woensdag ___ januari.", size=19.5, gap=6)
f.ex("A2", "Sentence completion", "Thialf", "skating Europeans at Thialf",
     "Het EK schaatsen is in ___ in Heerenveen.", size=19.5, gap=6)
f.ex("A2", "Sentence completion", "20:00", "Eredivisie restart Fri 20:00",
     "FC Twente speelt vrijdag om ___ uur tegen Fortuna Sittard.", size=19.5, gap=6)
f.ex("B1", "Sentence completion", "voornemen", "voornemen = resolution",
     "Een klein ___ voor januari: elke dag tien minuten lopen.", size=19.5, gap=6)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "DEZE WEEK", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "　This week", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Agenda van de week　At a glance", 19, "sans", False, GREY)
gt = [
    ("MA 4", "School en werk weer"),
    ("WO 6", "Driekoningen"),
    ("VR 8", "EK schaatsen; voetbal"),
    ("ZA 9", "Wie is de Mol? 20:30"),
    ("ZO 10", "Feyenoord–PSV 14:30"),
]
byy = gy + 150
for i, (lab, vol) in enumerate(gt):
    p.text(gx + 22, byy + 22, lab, 20, "serif", True, OLIVE)
    p.text(gx + 110, byy + 22, vol, 20, "serif", False, INK)
    byy += 62
p.text(gx + 22, byy + 16, "Alle data en tijden staan ook", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 42, "in de artikelen op pagina 2–6.", 18.5, "sans", False, GREY)
p.text(gx + 22, byy + 76, "Dates and times: pages 2–6", 19, "sans", False, GREY)

sy = 1312
p.rect(gx, sy, gw, 340, fill="#f0eee5")
p.text(gx + 22, sy + 40, "IN DEZE EDITIE　In this issue", 24, "sans", True, OLIVE)
som = [
    ("Pag. 2", "Weer in het ritme", "A2"),
    ("Pag. 3", "Driekoningen en licht", "A2→B1"),
    ("Pag. 4", "EK schaatsen en voetbal", "B1"),
    ("Pag. 5", "Wie is de Mol?", "B1"),
    ("Pag. 6", "Januari in cijfers", "B2"),
    ("Pag. 7", "Voornemens zeggen", "A2→B2"),
    ("Pag. 8", "Oefeningen en antwoorden", "alle"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 102, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = 1652
p.text(gx, my + 24, "HET WOORD VAN DE WEEK", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
p.text(gx, my + 76, "«voornemen»", 21.5, "serif", False, INK, italic=True)
wy = p.para(gx, my + 108, "een plan dat je maakt voor jezelf, bijvoorbeeld voor januari.", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, wy + 26, "resolution: a plan you make for yourself, e.g. for January.", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1853, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "gracht-winter.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Een bevroren gracht in Amsterdam (archiefbeeld). In januari brandt het lichtfestival nog tot en met 17 januari. (meer op pagina 3)",
        "Foto: Hans Peters / Anefo, Nationaal Archief — CC0")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2300, tag="P1-extra")
f2.head("EEN KLEIN VOORNEMEN", 25)
f2.para("Goede voornemens werken beter als ze klein zijn: niet «gezonder leven», maar «elke dag tien minuten lopen».", 22.5)
f2.para("Klein beginnen werkt beter dan groot beloven. Kies één voornemen voor januari (pagina 2 en 5).", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN HET KORT　In brief", 24, "sans", True, OLIVE)
brefs = [
    ("VUURWERK · P.6", "Hoe de eerste oudejaarsavond zonder eigen vuurwerk was: 【TO-FILL T1 — 1 januari】"),
    ("SERIOUS REQUEST · P.3", "De eindstand: 18.647.121 euro (NPO 3FM)."),
    ("SCHAATSEN · P.4", "Vrijdag begint het EK in Thialf."),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.36) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "BLIKSEMQUIZ　Lightning quiz", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Read page 1, choose the answer　Answers: page 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2560, tag="P1-quiz")
qf.ex("A2", "Multiple choice", "B", "school starts 4 Jan",
     "De school begint weer op... A. 3 januari · B. 4 januari · C. 8 januari", size=21)
qf.ex("A2", "Multiple choice", "A", "Epiphany on 6 Jan",
     "Driekoningen is op... A. 6 januari · B. 4 januari · C. 10 januari", size=21)
qf.ex("A2", "Multiple choice", "B", "skating Europeans at Thialf, Heerenveen",
     "Het EK schaatsen is in... A. Amsterdam · B. Heerenveen · C. Rotterdam", size=21)
qf.ex("A2", "Multiple choice", "C", "Eredivisie restarts Fri: Twente v Fortuna",
     "De Eredivisie start weer op... A. maandag · B. woensdag · C. vrijdag 8 januari", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-voorpagina.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · LEVEN (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("LEVEN　Life", "De Lucerna", "NIVEAU A2　Weer in het ritme: school, werk en een klein voornemen　Back in rhythm")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Maandag gaat de wekker weer vroeg", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2")
f.para("Maandag 4 januari is een gewone maandag, maar hij voelt bijzonder. De kerstvakantie is voorbij: van zaterdag 19 december tot en met zondag 3 januari waren de scholen dicht, in noord, midden en zuid tegelijk. Nu begint alles weer: school, werk, sportclub en muziekles.")
f.para("Zondag is de laatste vakantiedag. Families eten de laatste oliebollen op, ruimen de kerstversiering een beetje op en leggen de schooltas klaar. Kinderen zoeken hun gymtas en hun broodtrommel. Ouders kijken in de agenda: hoe laat begint de vergadering op maandag?")
f.para("In januari maken veel mensen goede voornemens. Een voornemen is een plan voor jezelf: gezonder eten, meer bewegen, minder op je telefoon kijken. Sommige mensen drinken in januari geen alcohol; dat heet Dry January, in Nederland ook IkPas (pagina 5). Anderen gaan weer naar de sportschool of beginnen met hardlopen.")
f.para("De sportschool is in januari druk. Iedereen wil fit worden na de feestdagen met oliebollen en kerstdiners. Maar een voornemen volhouden is moeilijk. Het helpt als het klein en concreet is: «Ik loop elke dag tien minuten» werkt beter dan «Ik ga gezonder leven».")
f.para("Ook het weer hoort bij januari: het is koud en vroeg donker. Om half vijf is het al donker buiten. Mensen fietsen met licht naar school en werk — dat moet ook, want zonder licht op je fiets krijg je een boete.")
f.para("Woensdag 6 januari gaat bij veel mensen de kerstboom de deur uit, op Driekoningen (pagina 3). De versiering gaat in dozen, tot december. Het huis voelt ineens leeg — en rustig.")
f.para("Kortom: maandag vroeg op, woensdag de boom eruit, en elke dag een klein beetje werken aan je voornemen. Zo wordt januari geen lange maand, maar een nieuwe start.")
f.para("Tip van de redactie: schrijf je voornemen op een briefje en hang het op de koelkast. Dan zie je het elke ochtend bij het ontbijt. En lukt het een dag niet? Morgen is er weer een dag.")
f.para("En vergeet niet: vrijdagavond is er voetbal en schaatsen op tv (pagina 4). Een voornemen en een sportweekend gaan prima samen — met een kop thee erbij.")
f.para("Op school vertellen kinderen over de vakantie: wie was er weg, wie bleef thuis, wie heeft geschaatst? De juf of meester begint rustig, met een verhaal en een plan voor de week. Ook op het werk begint het jaar met vergaderingen en een volle agenda — en met de vraag: wat is jouw voornemen?")
f.para("Eten in januari is eenvoudig: soep, stamppot en veel thee. Na de feestdagen met oliebollen en kerstdiners wil iedereen weer normaal eten. In de supermarkt liggen de mandarijnen en de wintergroenten vooraan.")
f.head("DRIE DINGEN VOOR MAANDAG", 23)
f.para("Eén: leg zondagavond je tas en je kleren klaar. Twee: zet de wekker vroeg genoeg. Drie: kies één klein voornemen en schrijf het op.")
f.box("ZO ONTHOUD JE HET　Say it", [
    ("«Maandag weer naar school, woensdag de boom eruit — en elke dag tien minuten lopen.»", "serif", False, INK, 21.5, 1.4),
])
f.gloss("de wekker, alarm clock · het ritme, rhythm · de schooltas, school bag · de sportschool, gym · volhouden, to keep up")
f.end_report()

ix = COLX[3]
image(p, "oliebollen.jpg", ix, 200, CW, 272)
cy3 = caption(p, ix, 472, CW, "Een bakker met een blad vol oliebollen (archiefbeeld). Zondag eten families de laatste oliebollen op.",
              "Foto: Rob Bogaerts / Anefo, Nationaal Archief — CC0")
facts = ["Kerstvakantie: 19 december tot en met 3 januari, overal tegelijk.",
         "School en werk beginnen weer op maandag 4 januari.",
         "Driekoningen: woensdag 6 januari; de kerstboom gaat eruit.",
         "In januari is het vroeg donker: fiets met licht!"]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 84
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "WIST JE DAT?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Wat is jouw voornemen voor januari? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie: de mooiste komen in VOL.12 (pagina 7, «Brieven van lezers»)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("What is your January resolution? Write two sentences and send them in.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　And you?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "What is your January resolution? Write two sentences and send them in.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P2 col3 ends", ey3 + eh)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "JANUARI IN VIER WOORDEN　Four key words", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Wat hoort bij januari in Nederland?　January in the Netherlands", 20, "sans", False, GREY, anchor="end")
codes = [
    ("START", "de school begint", "School: Mon 4 Jan"),
    ("PLAN", "het voornemen", "Resolution: small, concrete"),
    ("BOOM", "de kerstboom eruit", "Tree out: Wed 6 Jan"),
    ("LICHT", "fiets met licht", "Lights: dark early, required"),
]
for i, (t, lab, cn) in enumerate(codes):
    bx = COLX[i]
    p.rect(bx, dy + 52, CW, 150, fill=BOX)
    p.text(bx + 22, dy + 110, t, 32, "serif", True, OLIVE)
    lx = bx + 22 + text_w(t, "serif", True, 32) + 14
    lw = bx + CW - 22 - lx
    yy = p.para(lx, dy + 92, lab, 21.5, "serif", False, INK, lw, 1.36)
    p.para(lx, yy + 20, cn, 19, "sans", False, GREY, lw, 1.3)
p.para(MX, dy + 234, "Let op: in januari is het vroeg donker. Fiets altijd met licht — zonder licht krijg je een boete. Meer over januari in cijfers lees je op pagina 6.", 20.5, "serif", False, INK, RIGHT - MX, 1.42)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Page 2 exercises", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed; find yours by number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Read the page 2 article and choose the right answer.")
e.ex("A2", "Multiple choice", "B", "school starts Mon 4 Jan",
     "De school begint weer op... A. zondag 3 januari · B. maandag 4 januari · C. vrijdag 8 januari", size=20, gap=8)
e.ex("A2", "Multiple choice", "A", "break nationwide, until 3 Jan",
     "De kerstvakantie duurt tot en met... A. 3 januari · B. 6 januari · C. 10 januari", size=20, gap=8)
e.ex("A2", "Multiple choice", "B", "small, concrete resolutions stick",
     "Een voornemen werkt beter als het... A. groot en vaag is · B. klein en concreet is · C. geheim is", size=20, gap=8)
e.ex("A2", "Multiple choice", "C", "tree out on Epiphany, 6 Jan",
     "De kerstboom gaat de deur uit op... A. 4 januari · B. 8 januari · C. 6 januari", size=20, gap=8)
e.ex("A2", "Multiple choice", "B", "cycle with lights in January, or a fine",
     "In januari fiets je... A. zonder licht · B. met licht · C. alleen overdag", size=20, gap=8)
e.head("B　WOORDEN", 25)
e.bridge("Fill in with words from page 2.")
e.ex("A2", "Sentence completion", "wekker", "wekker = alarm clock",
     "Maandag gaat de ___ weer vroeg.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "voornemen", "voornemen = resolution",
     "Mijn ___ voor januari: elke dag tien minuten lopen.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "kerstvakantie", "kerstvakantie = Christmas break",
     "Tot en met 3 januari is de ___ van de scholen.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "sportschool", "sportschool = gym",
     "In januari is de ___ druk met nieuwe sporters.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "koelkast", "koelkast = fridge",
     "Hang je voornemen op de ___ in de keuken.", instr="Fill in", size=20, gap=8)
e.head("C　CIJFERS", 25)
e.bridge("Fill in with numbers from page 2.")
e.ex("A2", "Sentence completion", "19", "break starts 19 December",
     "De kerstvakantie begint op ___ december.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "4", "school starts 4 Jan",
     "De school begint weer op ___ januari.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "tien", "walk ten minutes a day",
     "Ik loop elke dag ___ minuten.", instr="Fill in", size=20, gap=8)
e.ex("A2", "Sentence completion", "6", "Epiphany on 6 Jan",
     "Driekoningen is op ___ januari.", instr="Fill in", size=20, gap=8)
e.head("D　WOORDEN", 25)
e.match_set("A2", "Vocabulary matching",
            ["de wekker", "het voornemen", "de kerstvakantie", "de sportschool"],
            ["een plan dat je maakt voor jezelf",
             "waar je sport om fit te worden",
             "hij maakt je vroeg wakker op maandag",
             "vrij van school, van 19 december tot 3 januari"],
            ["c", "a", "d", "b"],
            ["wekker = alarm clock, c", "voornemen = resolution, a", "kerstvakantie = Christmas break, d", "sportschool = gym, b"],
            instr="Match the words")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-leven.svg")
print("P2 saved, exercises so far:", len(REG))
