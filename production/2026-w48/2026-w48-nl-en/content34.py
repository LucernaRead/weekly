# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTUUR (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTUUR　CULTURE", "De Lucerna", "NIVEAU A2 → B1　Een week na de intocht　One week after the arrival")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("Een week na de intocht: de schoen en het boek", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2 → B1")
f.para("Een week geleden kwam Sinterklaas aan in Nederland: zaterdag 14 november in Grave, een vestingstad aan de Maas in Noord-Brabant, en zondag 15 november in Amsterdam — de 88e editie. Burgemeester Marieke Moorman ontving hem in Grave; in Amsterdam kreeg hij de sleutel van de stad.")
f.para("Nu is het de tijd van de schoen: elke avond een wortel voor het paard Ozosnel en een verlanglijstje in de schoen. Het Sinterklaasjournaal is er elke dag om 18:00 uur op NPO Zapp, met presentatrice Merel Westrik.")
f.para("November is ook de maand van Heel Nederland Leest: heel Nederland leest dit jaar Het diner van Herman Koch, uit 2009. Het boek is gratis af te halen in de bibliotheek, ook als je geen lid bent. Er is ook een grootletterboek, een Makkelijk Lezen-editie, een e-book en een luisterboek.")
f.para("En zondag 29 november is het de eerste zondag van de advent: vier zondagen tot Kerstmis, op vrijdag 25 december. In de bibliotheek zijn er leeskringen — ook voor mensen die Nederlands leren.")
f.head("LEZEN EN KIJKEN", 25)
f.para("Twee dingen in november: 's avonds om 18:00 uur het Sinterklaasjournaal kijken, en overdag een boek lezen. Neem Het diner mee naar huis en praat erover met vrienden: samen lezen is leuker dan alleen lezen.")
f.para("En wie zijn schoen zet, kan er een verlanglijstje in doen — of een tekening. Sinterklaas leest alles.")
f.gloss("de vestingstad fortified town · ontvangen to receive, to welcome · de sleutel key · de editie edition · de advent Advent.")
f.end_report()

# col 3: image + facts box (sequential, measured)
ix = COLX[3]
image(p, "gracht.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Een boot in een Amsterdamse gracht. In Amsterdam begon de intocht bij De Omval en reed Sinterklaas te paard naar het Leidseplein.",
              "Foto: W. Punt / Anefo, Nationaal Archief — CC0")
facts = ["Landelijke intocht: zaterdag 14 november, Grave, Maaskade, vanaf 12:00 uur op tv.",
         "Amsterdam: zondag 15 november, boot 10:15 uur, stoet 13:00 uur, 88e editie.",
         "Sinterklaasjournaal: elke dag 18:00 uur, NPO Zapp, met Merel Westrik.",
         "Eerste zondag van de advent: zondag 29 november; Kerstmis is op vrijdag 25 december."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 64
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "SINTERKLAAS IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 ends", sy3 + sh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　EXERCISES ON PAGE 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed; find your number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Read the article on page 3 and choose the right answer.")
e.ex("A2", "choice", "B", "The national arrival is in Grave",
     "De landelijke intocht was in... A. Amsterdam · B. Grave · C. Utrecht", size=20, gap=8)
e.ex("A2", "choice", "B", "The Grave arrival is on TV from 12:00",
     "De intocht in Grave is op tv vanaf... A. 18:00 uur · B. 12:00 uur · C. 20:45 uur", size=20, gap=8)
e.ex("A2", "choice", "C", "The Amsterdam boat arrives at De Omval at 10:15",
     "De boot in Amsterdam kwam aan om... A. 12:00 uur · B. 13:00 uur · C. 10:15 uur", size=20, gap=8)
e.ex("A2", "choice", "A", "The Amsterdam arrival is the 88th edition",
     "De intocht in Amsterdam was de... A. 88e editie · B. 26e editie · C. 30e editie", size=20, gap=8)
e.ex("A2", "choice", "B", "Het diner is free to pick up at the library",
     "Het diner is gratis af te halen in... A. de boekwinkel · B. de bibliotheek · C. het museum", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Fill in with the words from the box.")
e.para("vestingstad · ontvangen · sleutel · editie · advent", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "complete", "vestingstad", "vestingstad = fortress town",
     "Grave is een oude ___ aan de Maas.", instr="Fill in", size=20, gap=8)
e.ex("B1", "complete", "ontving", "ontvangen past tense: ontving",
     "Burgemeester Moorman ___ Sinterklaas in Grave.", instr="Fill in", size=20, gap=8)
e.ex("B1", "complete", "sleutel", "sleutel = key",
     "Sinterklaas kreeg de ___ van de stad.", instr="Fill in", size=20, gap=8)
e.ex("B1", "complete", "editie", "editie = edition",
     "Het was de 88e ___ van de Amsterdamse intocht.", instr="Fill in", size=20, gap=8)
e.ex("A2", "complete", "advent", "advent = Advent",
     "Zondag 29 november is de eerste zondag van de ___.", instr="Fill in", size=20, gap=8)
e.head("C　HET PERFECTUM", 25)
e.bridge("Complete with the present perfect. Watch the auxiliaries hebben/zijn.")  # W47 fix3 D6: 窄 40px 使句末 。 回上一行（原断行 。 独占一行）
e.ex("B1", "complete", "is aangekomen", "aankomen takes zijn: is aangekomen",
     "Sinterklaas ___ (aankomen) in Grave.", instr="Fill in", size=20, gap=8)
e.ex("B1", "complete", "heeft ontvangen", "ontvangen perfectum: heeft ontvangen",
     "De burgemeester ___ (ontvangen) Sinterklaas.", instr="Fill in", size=20, gap=8)
e.ex("B1", "complete", "is gevaren", "varen takes zijn: is gevaren",
     "De boot ___ (varen) van De Omval naar het Scheepvaartmuseum.", instr="Fill in", size=20, gap=8)
e.ex("B1", "complete", "hebben gelezen", "lezen perfectum: hebben gelezen",
     "Veel mensen ___ (lezen) Het diner in november.", instr="Fill in", size=20, gap=8)
e.head("D　REKENEN", 25)
e.bridge("Work it out: answer with the numbers from page 3.")
e.ex("B1", "complete", "1", "From 14 to 15 November is 1 day",
     "Van zaterdag 14 tot zondag 15 november: ___ dag.", instr="Fill in", size=20, gap=8)
e.ex("B1", "complete", "5", "From the 13:00 parade to the 18:00 news is 5 hours",
     "Van 13:00 tot 18:00 uur: ___ uur.", instr="Fill in", size=20, gap=8)
e.ex("B1", "complete", "12", "23 November to 5 December is 12 days apart",
     "Van 23 november tot 5 december: ___ dagen.", instr="Fill in", size=20, gap=8)
e.ex("B2", "complete", "17", "Het diner is from 2009: 17 years ago in 2026",
     "Het diner is uit 2009; in 2026 is dat ___ jaar geleden.", instr="Fill in", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultuur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　SPORT", "De Lucerna", "NIVEAU B1　Europees voetbal en de Klassieker　European football and the Dutch derby")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P4-feature")
f.title("Europees voetbal en de Klassieker", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Op dinsdag 24 november is het Europees voetbal: PSV speelt in Madrid tegen Real Madrid en Feyenoord speelt thuis in De Kuip tegen FC Porto. Beide wedstrijden beginnen om 21:00 uur. Het is de vijfde wedstrijd in de groepsfase van de Champions League.")
f.para("Voor Feyenoord is het een drukke week in De Kuip: zaterdag 21 november thuis tegen Excelsior, dinsdag tegen FC Porto en zondag 29 november thuis tegen Ajax. Drie wedstrijden in negen dagen — allemaal in Rotterdam.")
f.para("Zondag 29 november om 14:30 uur is het Feyenoord – Ajax: de Klassieker, de grootste wedstrijd van Nederland. Na twaalf wedstrijden staat PSV bovenaan met 26 punten; Feyenoord en Ajax hebben allebei 25 punten. De winnaar van de Klassieker doet bovenaan mee.")
f.para("Speelronde 14 begint vrijdag 27 november: Groningen speelt om 20:00 uur thuis tegen Willem II. Zaterdag speelt PSV om 18:45 uur thuis tegen Go Ahead Eagles en speelt Excelsior om 16:30 uur thuis tegen Telstar. Zondag speelt ADO om 12:15 uur thuis tegen Utrecht. Maandagavond 16 november viel in Berlijn de beslissing in groep 2 van de Nations League: Oranje speelde tegen Duitsland.")
f.head("DE STAND IN DE EREDIVISIE", 25)
f.para("PSV 26 punten, Feyenoord 25, Ajax 25. Drie clubs, één punt verschil. Zondag in De Kuip is dus bijna een finale — de Klassieker beslist wie bovenaan blijft.")
f.gloss("de groepsfase group stage · de klassieker the Dutch derby · thuis at home · uit away · de stand the league table.")
f.end_report()

# col 3: image + programme box (sequential, measured)
ix = COLX[3]
image(p, "kinderdijk.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "De molens van Kinderdijk, in Zuid-Holland — dezelfde provincie als De Kuip in Rotterdam, waar zondag de Klassieker is.",
              "Foto: Nationaal Archief — CC0")
facts = ["Dinsdag 24 november, 21:00 uur: Real Madrid – PSV, Madrid; Feyenoord – FC Porto, Rotterdam.",
         "Feyenoord speelt drie keer in De Kuip: 21 november Excelsior, 24 november FC Porto, 29 november Ajax.",
         "Speelronde 12: Heerenveen – Feyenoord 5–3; Cambuur – PSV 2–5; Twente – Ajax 2–2.",
         "Stand Eredivisie na 12 ronden: PSV 26, Feyenoord 25, Ajax 25 punten.",
         "Speelronde 14: zaterdag Excelsior – Telstar 16:30 uur; zondag Feyenoord – Ajax 14:30 uur."]
sy3 = cy3 + 24
# W47 fix5 D11: top reserve was 62 but box-top -> first baseline is really
# 16 (pad) + 52 (title block) + 21 (para y-offset) = 89; the 27px shortfall
# put the last baseline 6.89px below the box bottom. With 89 the simulated
# last baseline sits 617.89 below the top and sh=638 leaves 20.11px below it.
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32 + 30
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "HET PROGRAMMA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy3 + sh)

# ---- P4 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　EXERCISES ON PAGE 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Answers on page 8　Levels are mixed; find your number", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Read the article on page 4 and choose the right answer.")
e.ex("B1", "choice", "B", "Real Madrid–PSV on Tuesday 24 November",
     "Real Madrid – PSV is op... A. maandag 23 november · B. dinsdag 24 november · C. zondag 29 november", size=20, gap=8)
e.ex("B1", "choice", "C", "Feyenoord host Porto at home on Tuesday",
     "Feyenoord speelt dinsdag thuis tegen... A. Ajax · B. Excelsior · C. FC Porto", size=20, gap=8)
e.ex("B1", "choice", "B", "Feyenoord–Ajax on Sunday 29 November",
     "Feyenoord – Ajax is op... A. zaterdag 28 november · B. zondag 29 november · C. dinsdag 24 november", size=20, gap=8)
e.ex("B1", "choice", "A", "Eredivisie matchday 14 starts Friday 27 November",
     "Speelronde 14 begint op... A. vrijdag 27 november · B. zaterdag 28 november · C. maandag 23 november", size=20, gap=8)
e.ex("B1", "choice", "B", "PSV beat Cambuur 2–5",
     "PSV won met 2–5 van... A. Feyenoord · B. Cambuur · C. Ajax", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Fill in with the words from the box. Watch the verb forms.")
e.para("groepsfase · klassieker · thuis · uit · stand", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "complete", "groepsfase", "groepsfase = group stage",
     "Dinsdag is de vijfde wedstrijd in de ___.", instr="Fill in", size=20, gap=8)
e.ex("B1", "complete", "klassieker", "klassieker = the Dutch derby",
     "Feyenoord – Ajax heet de ___.", instr="Fill in", size=20, gap=8)
e.ex("B1", "complete", "thuis", "thuis = at home",
     "Feyenoord speelt ___ in De Kuip.", instr="Fill in", size=20, gap=8)
e.ex("B1", "complete", "uit", "uit = away",
     "PSV speelt dinsdag ___ in Madrid.", instr="Fill in", size=20, gap=8)
e.ex("B1", "complete", "stand", "stand = the table",
     "Op de ___ staat PSV bovenaan met 26 punten.", instr="Fill in", size=20, gap=8)
e.head("C　VERLEDEN TIJD", 25)
e.bridge("Complete with the past tense or the perfect tense.")
e.ex("B1", "complete", "speelde", "spelen past tense: speelde",
     "Cambuur ___ (spelen) 2–5 tegen PSV.", instr="Fill in", size=20, gap=8)
e.ex("B1", "complete", "won", "winnen past tense: won",
     "PSV ___ (winnen) met 2–5 van Cambuur.", instr="Fill in", size=20, gap=8)
e.ex("B1", "complete", "verloor", "verliezen past tense: verloor",
     "Feyenoord ___ (verliezen) met 5–3 bij Heerenveen.", instr="Fill in", size=20, gap=8)
e.ex("B2", "complete", "speelden", "spelen past tense plural: speelden",
     "Twente en Ajax ___ (spelen) 2–2 gelijk.", instr="Fill in", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "true or false", "Waar", "True: Real Madrid–PSV on Tuesday at 21:00",
     "Real Madrid – PSV begint dinsdag om 21:00 uur. Waar of niet waar?", instr="True or false?", size=20, gap=8)
e.ex("B1", "true or false", "Niet waar", "False: Feyenoord play Ajax on Sunday",
     "Feyenoord speelt zondag tegen Real Madrid. Waar of niet waar?", instr="True or false?", size=20, gap=8)
e.ex("B1", "true or false", "Niet waar", "False: PSV top the Eredivisie with 26 points",
     "PSV staat onderaan in de Eredivisie. Waar of niet waar?", instr="True or false?", size=20, gap=8)
e.ex("B1", "true or false", "Waar", "True: Heerenveen beat Feyenoord 5–3",
     "Heerenveen won met 5–3 van Feyenoord. Waar of niet waar?", instr="True or false?", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
