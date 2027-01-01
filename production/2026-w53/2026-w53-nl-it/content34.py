# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTUUR (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTUUR　Cultura", "De Lucerna", "NIVEAU A2 → B1　Cabaret op oudejaarsavond en het laatste uur van de Top 2000　Cabaret di San Silvestro e finale della classifica")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("Twee cabaretiers, één oudejaarsavond", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2 → B1")
f.para("Nederland heeft een bijzondere traditie op oudejaarsavond: de oudejaarsconference. Eén cabaretier staat alleen op het podium en vertelt grappen over het hele jaar. De grappen gaan over de politiek, het nieuws en het dagelijks leven. De volgende dag praat iedereen over de beste zinnen.")
f.para("Dit jaar zijn er twee conferences op dezelfde avond, donderdag 31 december. Op NPO 1 doet Claudia de Breij de officiële oudejaarsconference; het is haar vierde keer. Op SBS6 is Guido Weijers terug, voor de twaalfde keer en na vier jaar pauze. Zijn voorstelling wordt op maandag 28 en dinsdag 29 december opgenomen in het Oude Luxor in Rotterdam.")
f.para("Kiezen is lastig: de ene show op de publieke omroep, de andere op de commerciële zender. Veel gezinnen kijken eerst naar de ene en daarna — of de volgende dag — naar de andere. De exacte begintijden: Guido Weijers begint om 20.30 uur op SBS6 en Claudia de Breij om 22.00 uur op NPO 1.")
f.para("En de muziek? De Top 2000 van NPO Radio 2 loopt sinds vrijdag 25 december om middernacht. Op oudejaarsavond komt het einde: van 23:00 tot 00:00 uur hoor je het laatste uur, van nummer 9 naar nummer 1. Nummer 1 is opnieuw «Bohemian Rhapsody» van Queen — voor de 23e keer in 28 edities. Het is het laatste liedje vóór middernacht.")
f.para("Eén uur eerder, tussen 22:00 en 23:00 uur, hoor je nummer 10: «Jolene» van Dolly Parton, de grote stijger van dit jaar, van plek 98 naar plek 10. Wie het hele laatste uur wil horen, zet om 23:00 uur de radio aan — en om middernacht begint het nieuwe jaar.")
f.para("Ook het goede doel hoort bij deze week. Het Glazen Huis van Serious Request sloot op donderdag 24 december om 20:00 uur in Arnhem; het geld gaat naar de Nederlandse Brandwonden Stichting. De eindstand: 18.647.121 euro — een recordbedrag, voor een vernieuwd kinderbrandwondencentrum in Beverwijk.")
f.para("Welke liedjes hoor je in dat laatste uur? Van nummer 9 naar nummer 1: «Wish You Were Here», «Stairway to Heaven», «Roller Coaster», «Avond», «Black», «Fix You», «Hotel California», «Piano Man» en als laatste «Bohemian Rhapsody». Bijna elk jaar dezelfde negen — dat is juist de traditie.")
f.head("WAAROM EEN CONFERENCE?", 25)
f.para("Waarom kijkt Nederland naar één persoon met grappen over het jaar? Omdat het jaar dan echt klaar is: je lacht om alles wat er gebeurde, en daarna begint het nieuwe jaar. Cabaret is in Nederland meer dan grappen — het is ook commentaar op de samenleving.")
f.head("HET LAATSTE UUR", 25)
f.para("Het laatste uur van de Top 2000 is voor veel mensen het echte aftellen: negen liedjes, elk jaar bijna dezelfde, en om middernacht stilte — dit jaar zonder eigen vuurwerk, maar met sterretjes.")
f.para("Leer de woorden: de conference, het podium, het laatste uur, de eindstand. Dan begrijp je oudejaarsavond op tv.")
f.head("KIJKEN EN LUISTEREN", 25)
f.para("Twee dingen donderdagavond: kies een conference op tv — en zet om 23:00 uur de radio aan voor het laatste uur van de Top 2000.")
f.gloss("oudejaarsconference cabaret di San Silvestro · cabaretier cabarettista · podium palco · eindstand totale finale · laatste uur ultima ora.")
f.end_report()

# col 3: image + facts box (sequential, measured)
ix = COLX[3]
image(p, "cabaret.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Cabaret in Nederland heeft een lange traditie (archiefbeeld). Op oudejaarsavond kijkt het hele land naar één cabaretier.",
              "Foto: Hugo van Gelderen / Anefo, Nationaal Archief — CC0")
facts = ["Claudia de Breij: vierde oudejaarsconference, op NPO 1.",
         "Guido Weijers: twaalfde keer, op SBS6, na vier jaar pauze.",
         "Opname Weijers: 28 en 29 december, Oude Luxor, Rotterdam.",
         "Top 2000, laatste uur: 31 december 23:00–00:00 uur.",
         "Nummer 1: «Bohemian Rhapsody» — voor de 23e keer."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 76
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "OUDEJAARSAVOND OP TV", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 ends", sy3 + sh)

# ---- P3 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Esercizi di pagina 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　Livelli misti: cerca il numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Leggi l’articolo di pagina 3 e scegli la risposta giusta.")
e.ex("A2", "Scelta multipla", "B", "Claudia de Breij su NPO 1",
     "De officiële oudejaarsconference op NPO 1 is van... A. Guido Weijers · B. Claudia de Breij · C. Dolly Parton", size=20, gap=8)
e.ex("A2", "Scelta multipla", "C", "Guido Weijers per la 12ª volta, su SBS6",
     "Guido Weijers doet de conference voor de... A. vierde keer · B. tiende keer · C. twaalfde keer", size=20, gap=8)
e.ex("A2", "Scelta multipla", "B", "Ultima ora: 23:00–00:00",
     "Het laatste uur van de Top 2000 is op 31 december van... A. 22:00 tot 23:00 uur · B. 23:00 tot 00:00 uur · C. 20:00 tot 21:00 uur", size=20, gap=8)
e.ex("A2", "Scelta multipla", "B", "Jolene al 10° posto, ora dalle 22:00",
     "«Jolene» staat op plek... A. 1 · B. 10 · C. 98", size=20, gap=8)
e.ex("A2", "Scelta multipla", "A", "Weijers registrato all’Oude Luxor",
     "De voorstelling van Guido Weijers wordt opgenomen in... A. Rotterdam · B. Amsterdam · C. Arnhem", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Completa con le parole nel riquadro.")
e.para("conference · podium · eindstand · laatste · cabaretier", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Completa la frase", "conference", "conference = cabaret di San Silvestro",
     "Op oudejaarsavond kijken we naar de oudejaars___.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "podium", "podium = palco",
     "Eén cabaretier staat alleen op het ___.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "cabaretier", "cabaretier = cabarettista",
     "Claudia de Breij is een bekende ___.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa la frase", "laatste", "laatste = ultima",
     "Van 23:00 tot 00:00 uur hoor je het ___ uur van de lijst.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "eindstand", "eindstand = totale finale delle donazioni",
     "De ___ van Serious Request hoor je op 24 december.", instr="Completa", size=20, gap=8)
e.head("C　HET PERFECTUM", 25)
e.bridge("Completa al passato prossimo (hebben/zijn).")
e.ex("B1", "Completa la frase", "heeft gedaan", "Passato prossimo di doen: heeft gedaan",
     "Claudia de Breij ___ de conference al drie keer ___ (doen).", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "is gestegen", "Passato prossimo di stijgen: is gestegen",
     "«Jolene» ___ van plek 98 naar plek 10 ___ (stijgen).", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "hebben gekeken", "Passato prossimo di kijken: hebben gekeken",
     "Veel gezinnen ___ naar de conference ___ (kijken).", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "is begonnen", "Passato prossimo di beginnen: is begonnen",
     "De Top 2000 ___ op 25 december om middernacht ___ (beginnen).", instr="Completa", size=20, gap=8)
e.head("D　REKENEN", 25)
e.bridge("Calcola: rispondi con i numeri di pagina 3.")
e.ex("B1", "Completa la frase", "28", "La Top 2000 è alla 28ª edizione",
     "De Top 2000 is de ___e editie.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "23", "Bohemian Rhapsody: 1° posto per la 23ª volta",
     "«Bohemian Rhapsody» staat voor de ___e keer op nummer 1.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "88", "98 meno 10 fa 88",
     "«Jolene» stijgt 98 − 10 = ___ plekken.", instr="Completa", size=20, gap=8)
e.ex("B2", "Completa la frase", "9", "Ultima ora: dal 9° al 1° posto, nove brani",
     "In het laatste uur hoor je de nummers 9 tot en met 1: dat zijn ___ liedjes.", instr="Completa", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultuur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　Sport", "De Lucerna", "NIVEAU B1　Finales op ijs, bord en fiets　Finali su ghiaccio, bersaglio e bici")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P4-feature")
f.title("Maandag finales in Thialf", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Maandag 28 december is de finaledag van het NK Allround & Sprint in Thialf in Heerenveen. Het toernooi begon op zondag 27 december. Op maandag rijden de vrouwen de 1.500 en de 5.000 meter en de mannen de 1.500 en de 10.000 meter; de sprinters rijden hun tweede 500 en 1.000 meter. Aan het einde van de dag zijn er vier Nederlandse kampioenen.")
f.para("De titelverdedigers: bij de sprint Suzanne Schulting en Janno Botman, bij de allround Gioya Lancee en Marcel Bosker. Sprinter Jenning de Boo brak eerder een sleutelbeen en richt zich op dit NK als rentree. Er staat meer op het spel dan de titels: in Thialf zijn ook startbewijzen te verdienen voor het EK Allround & Sprint, van vrijdag 8 tot zondag 10 januari op dezelfde baan. De kampioenen: allround Gioya Lancee (vrouwen) en Marcel Bosker (mannen); sprint Angel Daleman (vrouwen) en Jenning de Boo (mannen).")
f.para("En darts: het WK in Alexandra Palace in Londen gaat naar de beslissing. Vrijdag 1 januari zijn de kwartfinales, zaterdag 2 januari de halve finales en zondag 3 januari om 21:00 uur de finale. Er begonnen 128 spelers, onder wie 18 Nederlanders. Wie er in de kwartfinales staan: Soutar–Joyce, Anderson–Ross Smith, Humphries–Gilding en Littler–Cross. Geen Nederlander haalde de laatste acht; Jermaine Wattimena verloor met 1–4 van Humphries.")
f.para("Ook het veldrijden heeft zijn kerstperiode: dertien wedstrijden tussen 17 december en 3 januari. Woensdag 30 december is er een avondwedstrijd in Diegem, vrijdag 1 januari de GP Sven Nys in Baal en zondag 3 januari de wereldbeker in Zonhoven, de afsluiter. Die wedstrijden zijn in België, maar met Nederlandse renners en Nederlandse televisie. Mathieu van der Poel rijdt deze winter maar zeven veldritten en is er in Zonhoven weer bij, samen met Wout van Aert en Thibau Nys.")
f.para("In het weekend is er nog meer ijs. Zaterdag 2 januari is het NK marathonschaatsen in Thialf. En op zaterdag 2 en zondag 3 januari is het NK shorttrack in de Elfstedenhal in Leeuwarden, vanaf 12:00 uur. Daar rijden ook Xandra Velzeboer en Jens van 't Wout, die op 16 december sportvrouw en sportman van het jaar werden. Het toernooi is uitverkocht.")
f.para("Zo ziet de sportweek eruit: maandag schaatsen in Thialf, woensdagavond veldrijden in Diegem, vrijdag darts en veldrijden, en zondag de grote finale van het WK darts. Het voetbal heeft winterstop tot vrijdag 8 januari.")
f.para("Waarom is schaatsen zo groot in Nederland? Het land heeft veel water: kanalen en meren. Thialf is de bekendste baan: wereldbeker, NK en EK op dezelfde baan.")
f.para("Allround of sprint: wat is het verschil? Een allrounder rijdt alle afstanden, van 500 meter tot 10.000 meter, en de punten van alle afstanden tellen samen. Een sprinter rijdt alleen de korte afstanden: twee keer 500 en twee keer 1.000 meter.")
f.para("En darts? Bij het WK speel je in sets. De finale op zondag 3 januari gaat over maximaal dertien sets: wie het eerst zeven sets wint, is wereldkampioen. Veldrijden is fietsen door de modder: soms moet de renner van de fiets af en met de fiets op de schouder rennen — dat zie je op de foto hiernaast.")
f.gloss("de finale finale · de titelverdediger campione in carica · het veldrijden ciclocross · de kwartfinale quarto di finale · uitverkocht esaurito.")
f.end_report()

# col 3: image + agenda box (sequential, measured)
ix = COLX[3]
image(p, "veldrijden.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Veldrijden in de modder (archiefbeeld, 1987). Deze week eindigt de kerstperiode in Zonhoven.",
              "Foto: Rob Bogaerts / Anefo, Nationaal Archief — CC0")
facts = ["Maandag 28 december: finales NK Allround & Sprint, Thialf.",
         "Woensdag 30 december: veldrijden in Diegem, in de avond.",
         "Vrijdag 1 januari: kwartfinales WK darts; veldrijden in Baal.",
         "Zaterdag 2 januari: NK marathonschaatsen, Thialf; NK shorttrack, Leeuwarden.",
         "Zondag 3 januari: finale WK darts, 21:00 uur; veldrijden in Zonhoven.",
         "Sport della settimana: finali sul ghiaccio, freccette, ciclocross."]
sy3 = cy3 + 24
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32 + 74
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "SPORTAGENDA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy3 + sh)

# ---- P4 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Esercizi di pagina 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Risposte a pagina 8　Livelli misti: cerca il numero", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Leggi l’articolo di pagina 4 e scegli la risposta giusta.")
e.ex("B1", "Scelta multipla", "A", "Finali NK sul ghiaccio: lunedì 28 dicembre, Thialf",
     "De finales van het NK schaatsen zijn op... A. maandag 28 december · B. vrijdag 1 januari · C. zondag 3 januari", size=20, gap=8)
e.ex("B1", "Scelta multipla", "B", "Finale di freccette: 3 gennaio, 21:00",
     "De finale van het WK darts is op... A. 30 december · B. 3 januari om 21:00 uur · C. 8 januari", size=20, gap=8)
e.ex("B1", "Scelta multipla", "C", "Finale di ciclocross a Zonhoven (Belgio)",
     "De laatste veldrit van de kerstperiode is in... A. Diegem · B. Baal · C. Zonhoven", size=20, gap=8)
e.ex("B1", "Scelta multipla", "A", "NK di short track a Leeuwarden",
     "Het NK shorttrack is in... A. Leeuwarden · B. Heerenveen · C. Londen", size=20, gap=8)
e.ex("B1", "Scelta multipla", "B", "Europei di pattinaggio 8–10 gennaio, Thialf",
     "Het EK schaatsen is van... A. 28 tot 30 december · B. 8 tot 10 januari · C. 2 tot 3 januari", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Completa con le parole nel riquadro.")
e.para("finale · veldrijden · kwartfinale · uitverkocht · winterstop", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Completa la frase", "finale", "finale = finale",
     "Zondag om 21:00 uur is de ___ van het WK darts.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "veldrijden", "veldrijden = ciclocross",
     "In de modder fietsen heet ___.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "kwartfinale", "kwartfinale = quarto di finale",
     "Op 1 januari spelen de darters de ___.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "uitverkocht", "uitverkocht = esaurito",
     "Het NK shorttrack is helemaal ___.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "winterstop", "winterstop = pausa invernale",
     "Het voetbal heeft ___ tot 8 januari.", instr="Completa", size=20, gap=8)
e.head("C　VERLEDEN TIJD", 25)
e.bridge("Completa al passato semplice.")
e.ex("B1", "Completa la frase", "begon", "Passato semplice di beginnen: begon",
     "Het NK ___ (beginnen) op zondag 27 december.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "brak", "Passato semplice di breken: brak",
     "Jenning de Boo ___ (breken) eerder een sleutelbeen.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa la frase", "werden", "Passato semplice plurale di worden: werden",
     "Velzeboer en Van 't Wout ___ (worden) sportvrouw en sportman van het jaar.", instr="Completa", size=20, gap=8)
e.ex("B2", "Completa la frase", "reed", "Passato semplice di rijden: reed",
     "De allrounder ___ (rijden) de 10.000 meter in Thialf.", instr="Completa", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "Vero o falso", "Waar", "Vero: quattro campioni nazionali quel giorno",
     "Op maandag 28 december zijn er vier Nederlandse kampioenen in Thialf. Waar of niet waar?", instr="Vero o falso", size=20, gap=8)
e.ex("B1", "Vero o falso", "Niet waar", "Falso: le gare sono in Belgio",
     "De veldritten in Diegem, Baal en Zonhoven zijn in Nederland. Waar of niet waar?", instr="Vero o falso", size=20, gap=8)
e.ex("B1", "Vero o falso", "Waar", "Vero: 128 giocatori, 18 olandesi all’inizio",
     "Er begonnen 128 spelers aan het WK darts, onder wie 18 Nederlanders. Waar of niet waar?", instr="Vero o falso", size=20, gap=8)
e.ex("B1", "Vero o falso", "Waar", "Vero: NK di short track esaurito",
     "Het NK shorttrack in Leeuwarden is uitverkocht. Waar of niet waar?", instr="Vero o falso", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
