# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTUUR (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTUUR　Cultura", "De Lucerna", "NIVEAU A2 → B1　Cabaret op oudejaarsavond en het laatste uur van de Top 2000　Cabaret de passagem de ano e o fim da lista")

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
f.gloss("de oudejaarsconference cabaret de fim de ano · de cabaretier artista · het podium palco · de eindstand montante final · het laatste uur última hora.")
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
p.text(MX, ey + 28, "OEFENINGEN　Exercícios da página 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　Níveis misturados; procura pelo número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lê o artigo da página 3 e escolhe a resposta certa.")
e.ex("A2", "Escolha múltipla", "B", "Claudia de Breij na NPO 1",
     "De officiële oudejaarsconference op NPO 1 is van... A. Guido Weijers · B. Claudia de Breij · C. Dolly Parton", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "C", "Guido Weijers, 12.ª vez, na SBS6",
     "Guido Weijers doet de conference voor de... A. vierde keer · B. tiende keer · C. twaalfde keer", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "B", "Última hora: 23:00–00:00",
     "Het laatste uur van de Top 2000 is op 31 december van... A. 22:00 tot 23:00 uur · B. 23:00 tot 00:00 uur · C. 20:00 tot 21:00 uur", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "B", "Jolene n.º 10, na hora das 22:00",
     "«Jolene» staat op plek... A. 1 · B. 10 · C. 98", size=20, gap=8)
e.ex("A2", "Escolha múltipla", "A", "Weijers gravado no Oude Luxor",
     "De voorstelling van Guido Weijers wordt opgenomen in... A. Rotterdam · B. Amsterdam · C. Arnhem", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Preenche com as palavras da caixa.")
e.para("conference · podium · eindstand · laatste · cabaretier", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Completar a frase", "conference", "conference = espetáculo de cabaret",
     "Op oudejaarsavond kijken we naar de oudejaars___.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "podium", "podium = palco",
     "Eén cabaretier staat alleen op het ___.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "cabaretier", "cabaretier = artista de cabaret",
     "Claudia de Breij is een bekende ___.", instr="Preencher", size=20, gap=8)
e.ex("A2", "Completar a frase", "laatste", "laatste = última",
     "Van 23:00 tot 00:00 uur hoor je het ___ uur van de lijst.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "eindstand", "eindstand = montante final angariado",
     "De ___ van Serious Request hoor je op 24 december.", instr="Preencher", size=20, gap=8)
e.head("C　HET PERFECTUM", 25)
e.bridge("Completa com o perfeito (hebben/zijn).")
e.ex("B1", "Completar a frase", "heeft gedaan", "Perfeito de doen: heeft gedaan",
     "Claudia de Breij ___ de conference al drie keer ___ (doen).", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "is gestegen", "Perfeito de stijgen: is gestegen",
     "«Jolene» ___ van plek 98 naar plek 10 ___ (stijgen).", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "hebben gekeken", "Perfeito de kijken: hebben gekeken",
     "Veel gezinnen ___ naar de conference ___ (kijken).", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "is begonnen", "Perfeito de beginnen: is begonnen",
     "De Top 2000 ___ op 25 december om middernacht ___ (beginnen).", instr="Preencher", size=20, gap=8)
e.head("D　REKENEN", 25)
e.bridge("Faz as contas: usa os números da página 3.")
e.ex("B1", "Completar a frase", "28", "É a 28.ª Top 2000",
     "De Top 2000 is de ___e editie.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "23", "Bohemian Rhapsody: n.º 1 pela 23.ª vez",
     "«Bohemian Rhapsody» staat voor de ___e keer op nummer 1.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "88", "98 menos 10 são 88",
     "«Jolene» stijgt 98 − 10 = ___ plekken.", instr="Preencher", size=20, gap=8)
e.ex("B2", "Completar a frase", "9", "Última hora: do n.º 9 ao n.º 1, nove canções",
     "In het laatste uur hoor je de nummers 9 tot en met 1: dat zijn ___ liedjes.", instr="Preencher", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultuur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　Desporto", "De Lucerna", "NIVEAU B1　Finales op ijs, bord en fiets　Finais no gelo, nos dardos e na bicicleta")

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
f.gloss("de finale final · de titelverdediger campeão em título · het veldrijden ciclocrosse · de kwartfinale quartos de final · uitverkocht esgotado.")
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
         "Desporto esta semana: finais de patinagem, decisões nos dardos, fim do ciclocrosse."]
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
p.text(MX, ey + 28, "OEFENINGEN　Exercícios da página 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas na página 8　Níveis misturados; procura pelo número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lê o artigo da página 4 e escolhe a resposta certa.")
e.ex("B1", "Escolha múltipla", "A", "Finais NK de patinagem: segunda, 28 de dez., Thialf",
     "De finales van het NK schaatsen zijn op... A. maandag 28 december · B. vrijdag 1 januari · C. zondag 3 januari", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "B", "Final de dardos: 3 de jan., 21:00",
     "De finale van het WK darts is op... A. 30 december · B. 3 januari om 21:00 uur · C. 8 januari", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "C", "Fim do ciclocrosse em Zonhoven (Bélgica)",
     "De laatste veldrit van de kerstperiode is in... A. Diegem · B. Baal · C. Zonhoven", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "A", "NK de pista curta em Leeuwarden",
     "Het NK shorttrack is in... A. Leeuwarden · B. Heerenveen · C. Londen", size=20, gap=8)
e.ex("B1", "Escolha múltipla", "B", "Europeu de patinagem 8–10 de jan., também no Thialf",
     "Het EK schaatsen is van... A. 28 tot 30 december · B. 8 tot 10 januari · C. 2 tot 3 januari", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Preenche com as palavras da caixa.")
e.para("finale · veldrijden · kwartfinale · uitverkocht · winterstop", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Completar a frase", "finale", "finale = final",
     "Zondag om 21:00 uur is de ___ van het WK darts.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "veldrijden", "veldrijden = ciclocrosse",
     "In de modder fietsen heet ___.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "kwartfinale", "kwartfinale = quartos de final",
     "Op 1 januari spelen de darters de ___.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "uitverkocht", "uitverkocht = esgotado",
     "Het NK shorttrack is helemaal ___.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "winterstop", "winterstop = pausa de inverno",
     "Het voetbal heeft ___ tot 8 januari.", instr="Preencher", size=20, gap=8)
e.head("C　VERLEDEN TIJD", 25)
e.bridge("Completa com o passado.")
e.ex("B1", "Completar a frase", "begon", "Passado de beginnen: begon",
     "Het NK ___ (beginnen) op zondag 27 december.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "brak", "Passado de breken: brak",
     "Jenning de Boo ___ (breken) eerder een sleutelbeen.", instr="Preencher", size=20, gap=8)
e.ex("B1", "Completar a frase", "werden", "Passado plural de worden: werden",
     "Velzeboer en Van 't Wout ___ (worden) sportvrouw en sportman van het jaar.", instr="Preencher", size=20, gap=8)
e.ex("B2", "Completar a frase", "reed", "Passado de rijden: reed",
     "De allrounder ___ (rijden) de 10.000 meter in Thialf.", instr="Preencher", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "Verdadeiro ou falso", "Waar", "Verdadeiro: quatro campeões nacionais nesse dia",
     "Op maandag 28 december zijn er vier Nederlandse kampioenen in Thialf. Waar of niet waar?", instr="Verdadeiro ou falso", size=20, gap=8)
e.ex("B1", "Verdadeiro ou falso", "Niet waar", "Falso: as corridas são na Bélgica",
     "De veldritten in Diegem, Baal en Zonhoven zijn in Nederland. Waar of niet waar?", instr="Verdadeiro ou falso", size=20, gap=8)
e.ex("B1", "Verdadeiro ou falso", "Waar", "Verdadeiro: 128 jogadores, 18 neerlandeses",
     "Er begonnen 128 spelers aan het WK darts, onder wie 18 Nederlanders. Waar of niet waar?", instr="Verdadeiro ou falso", size=20, gap=8)
e.ex("B1", "Verdadeiro ou falso", "Waar", "Verdadeiro: NK de pista curta esgotado",
     "Het NK shorttrack in Leeuwarden is uitverkocht. Waar of niet waar?", instr="Verdadeiro ou falso", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
