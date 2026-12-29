# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P3 · CULTUUR (A2→B1) =================
CURPAGE[0] = 3
p = BSPage4()
p.band("CULTUUR　Cultura", "De Lucerna", "NIVEAU A2 → B1　Driekoningen en licht op de grachten　Reis e luz nos canais")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P3-feature")
f.title("Woensdag zingen de koningen", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: A2 → B1")
f.para("Woensdag 6 januari is het Driekoningen. Het feest sluit de kersttijd af. Het verhaal: drie wijzen uit het oosten volgen een ster naar Bethlehem en geven drie geschenken — goud, wierook en mirre. Daarom heet het feest Driekoningen: drie koningen, drie geschenken.")
f.para("In Nederland is Driekoningen geen vrije dag: scholen en winkels zijn gewoon open. Maar in Noord-Brabant en Limburg leeft een oude traditie: het driekoningenzingen. Kinderen verkleden zich als koningen, met een papieren kroon en een mantel, en lopen met een ster op een stok langs de deuren. Zij zingen een lied en krijgen snoep, fruit of een muntje.")
f.para("Aan tafel hoort er een koningentaart bij: bladerdeeg met amandelvulling. In de taart zit één boon verstopt. Wie de boon vindt, is voor één dag koning of koningin en draagt de papieren kroon. Pas op: de boon is hard — je eet hem niet op!")
f.para("Voor de meeste Nederlanders is 6 januari vooral de dag waarop de kerstboom de deur uit gaat. De ballen en lichtjes gaan in dozen, tot volgende december. Zo eindigt de kersttijd echt — midden in de eerste schoolweek van het jaar.")
f.para("Wie nog licht wil zien, gaat naar Amsterdam. Het Amsterdam Light Festival loopt tot en met zondag 17 januari: lichtkunst op en langs de grachten, elke avond van 16:30 tot 23:00 uur. Het is de vijftiende editie. Je kunt langs de grachten lopen of met een boot meevaren.")
f.para("En wie een sprookje wil: de Winter Efteling in Kaatsheuvel is open tot en met zondag 31 januari, met duizenden lichtjes, vuurkorven en een ijsbaan. In januari is het park rustiger dan in de kerstvakantie.")
f.para("Ook het goede doel van december krijgt nog een slot: de eindstand van Serious Request, het Glazen Huis dat op donderdag 24 december om 20:00 uur sloot: 18.647.121 euro voor de Nederlandse Brandwonden Stichting (NPO 3FM).")
f.para("In Tilburg is er elk jaar een wedstrijd driekoningenzingen, en in Midden-Brabant staat het gebruik sinds 2012 op de nationale inventaris van immaterieel erfgoed. Zo blijft een oud feest levend — niet als vrije dag, maar als lied aan de deur.")
f.para("Wie de koningentaart zelf wil bakken: bladerdeeg, amandelvulling, één boon en een papieren kroon ernaast. Snijd de taart in stukken, maar kijk goed waar de boon zit — de koning van de dag wil je niet missen.")
f.head("WAAROM EEN STER?", 25)
f.para("Waarom dragen de kinderen een ster? In het verhaal volgen de wijzen een ster naar het kind in Bethlehem. De ster op een stok wijst de weg — van deur naar deur, door de donkere januaristraten.")
f.head("LICHT IN JANUARI", 25)
f.para("Januari is donker, maar Nederland zet het licht aan: lichtkunst op de grachten van Amsterdam tot 17 januari, en duizenden lichtjes in de Winter Efteling tot 31 januari.")
f.para("Leer de woorden: de ster, de kroon, de boon en de gracht. Dan begrijp je Driekoningen en het lichtfestival.")
f.head("KIJKEN EN LUISTEREN", 25)
f.para("Twee dingen deze week: woensdag luisteren naar de koningen aan de deur — en in het weekend wandelen langs de verlichte grachten.")
f.gloss("Driekoningen Dia de Reis · de ster estrela · de kroon coroa · de boon fava · de gracht canal.")
f.end_report()

ix = COLX[3]
image(p, "gracht-januari.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Een bevroren gracht in Amsterdam, de Kloveniersburgwal (archiefbeeld). Tot 17 januari brandt er lichtkunst op de grachten.",
              "Foto: Hans Peters / Anefo, Nationaal Archief — CC0")
facts = ["Driekoningen: woensdag 6 januari, geen vrije dag.",
         "Driekoningenzingen: vooral in Brabant en Limburg.",
         "Koningentaart: wie de boon vindt, is koning voor een dag.",
         "Amsterdam Light Festival: tot en met 17 januari, 16:30–23:00 uur.",
         "Winter Efteling: open tot en met 31 januari."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 76
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "CULTUUR DEZE WEEK", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P3 col3 ends", sy3 + sh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Exercícios página 3", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas: página 8　níveis misturados, por número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P3-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lê o texto da página 3 e escolhe a resposta correta.")
e.ex("A2", "Opção", "B", "Dia de Reis: qua. 6 jan.",
     "Driekoningen is op... A. maandag 4 januari · B. woensdag 6 januari · C. zondag 10 januari", size=20, gap=8)
e.ex("A2", "Opção", "C", "Canto dos Reis: Brabante e Limburgo",
     "Kinderen zingen als koningen vooral in... A. Amsterdam · B. Friesland · C. Brabant en Limburg", size=20, gap=8)
e.ex("A2", "Opção", "B", "Fava encontrada: rei por um dia",
     "Wie de boon in de taart vindt... A. wint geld · B. is koning voor een dag · C. moet zingen", size=20, gap=8)
e.ex("A2", "Opção", "A", "Festival da Luz até 17 jan.",
     "Het Amsterdam Light Festival loopt tot en met... A. 17 januari · B. 6 januari · C. 31 januari", size=20, gap=8)
e.ex("A2", "Opção", "B", "Winter Efteling até 31 jan.",
     "De Winter Efteling is open tot en met... A. 17 januari · B. 31 januari · C. 10 januari", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Completa com as palavras do quadro.")
e.para("ster · kroon · boon · gracht · koningen", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("A2", "Completa a frase", "ster", "ster = estrela",
     "De wijzen volgen een ___ naar Bethlehem.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "kroon", "kroon = coroa",
     "De kinderen dragen een papieren ___ op hun hoofd.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "boon", "boon = fava",
     "In de koningentaart zit één ___ verstopt.", instr="Completa", size=20, gap=8)
e.ex("A2", "Completa a frase", "gracht", "gracht = canal",
     "De lichtkunst staat op en langs de ___ in Amsterdam.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "koningen", "koningen = reis (plural)",
     "Drie ___ geven drie geschenken.", instr="Completa", size=20, gap=8)
e.head("C　HET PERFECTUM", 25)
e.bridge("Completa no perfeito (hebben/zijn).")
e.ex("B1", "Completa a frase", "hebben gezongen", "Perfeito de zingen: hebben gezongen",
     "De kinderen ___ aan de deur ___ (zingen).", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "is gegaan", "Perfeito de gaan: is gegaan",
     "De kerstboom ___ de deur uit ___ (gaan).", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "heb gevonden", "Perfeito de vinden: heb gevonden",
     "Ik ___ de boon in de taart ___ (vinden).", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "is begonnen", "Perfeito de beginnen: is begonnen",
     "Het lichtfestival ___ in november ___ (beginnen).", instr="Completa", size=20, gap=8)
e.head("D　REKENEN", 25)
e.bridge("Calcula com os números da página 3.")
e.ex("B1", "Completa a frase", "15", "15.ª edição do Festival da Luz",
     "Het lichtfestival is de ___e editie.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "3", "Três reis, três presentes",
     "Er zijn ___ koningen met drie geschenken.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "11", "17 menos 6 são 11",
     "Van 6 tot 17 januari zijn het 17 − 6 = ___ dagen.", instr="Completa", size=20, gap=8)
e.ex("B2", "Completa a frase", "6,5", "16:30–23:00 = 6,5 horas",
     "Het licht brandt van 16:30 tot 23:00 uur: dat is ___ uur.", instr="Completa", size=20, gap=8)
e.end_report()
p.foot(3)
p.save(f"{OUT}/p3-cultuur.svg")
print("P3 saved, exercises so far:", len(REG))

# ================= P4 · SPORT (B1) =================
CURPAGE[0] = 4
p = BSPage4()
p.band("SPORT　Desporto", "De Lucerna", "NIVEAU B1　EK schaatsen, Eredivisie en veldrijden　Patinagem, futebol, ciclocrosse")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P4-feature")
f.title("Vrijdag begint het sportweekend", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Vrijdag 8 januari begint in Thialf in Heerenveen het EK Allround & Sprint schaatsen. Het toernooi duurt tot en met zondag 10 januari. Vrijdagavond rijden de sprinters hun eerste 500 en 1.000 meter. Zaterdag rijden de allrounders hun eerste afstanden en de sprinters hun tweede 500 en 1.000 meter. Zondag is de finaledag van de allround: 1.500 meter voor iedereen, 5.000 meter voor de vrouwen en 10.000 meter voor de mannen.")
f.para("Nederland heeft twaalf startbewijzen: drie per categorie — sprint vrouwen, sprint mannen, allround vrouwen en allround mannen. De rijders verdienden hun plaats op het NK van 27 en 28 december in dezelfde hal. De kampioenen van dat NK: 【TO-FILL T3 — kampioenen NK Allround & Sprint, 28 december, schaatsen.nl】 De definitieve EK-selectie maakt de KNSB uiterlijk maandag 4 januari bekend. 【TO-FILL T6 — EK-selectie KNSB, uiterlijk 4 januari】")
f.para("Ook het voetbal begint weer. De Eredivisie had winterstop en start vrijdag 8 januari om 20:00 uur met FC Twente tegen Fortuna Sittard. Zaterdag spelen onder meer Willem II tegen Ajax (20:00 uur) en AZ tegen sc Heerenveen (21:00 uur). Zondag om 14:30 uur is de topper: Feyenoord tegen PSV in Rotterdam. De uitslagen: 【TO-FILL T7 — uitslagen Eredivisie speelronde 18, 8–10 januari】")
f.para("Zondag 10 januari is er ook veldrijden in Nederland: het NK veldrijden in Gemert. Fietsen door de modder, soms met de fiets op de schouder rennen — dat zie je op de foto hiernaast. Na de kerstperiode in België is dit het Nederlandse kampioenschap.")
f.para("En nog één finale van vorige week: zondag 3 januari om 21:00 uur was de finale van het WK darts in Alexandra Palace in Londen. De wereldkampioen: 【TO-FILL T4 — wereldkampioen WK darts, finale 3 januari 21:00 uur】")
f.para("Zo ziet het weekend eruit: vrijdagavond sprinten op ijs en voetbal in Enschede, zaterdag schaatsen en vier wedstrijden, zondag de allroundfinales, Feyenoord–PSV en het NK veldrijden. Januari is koud, maar de sport is warm.")
f.para("Allround of sprint: wat is het verschil? Een allrounder rijdt vier afstanden. Vrouwen rijden 500, 3.000, 1.500 en 5.000 meter; mannen 500, 5.000, 1.500 en 10.000 meter. De punten van alle afstanden tellen samen. Een sprinter rijdt alleen de korte afstanden: twee keer 500 en twee keer 1.000 meter.")
f.para("Waarom is schaatsen zo groot in Nederland? Het land heeft veel water: kanalen en meren. Thialf is de bekendste baan: wereldbeker, NK en EK op dezelfde baan, met oranje publiek op de tribune.")
f.para("De Europese kampioenen van dit weekend: 【TO-FILL T8 — Europese kampioenen allround en sprint, 9–10 januari, Thialf】")
f.para("Op zaterdag spelen ook Sparta tegen Excelsior (16:30 uur) en PEC Zwolle tegen FC Utrecht (18:45 uur). Zondag om 12:15 uur begint NEC tegen SC Cambuur, om 14:30 uur ADO Den Haag tegen Telstar en om 16:45 uur speelt FC Groningen tegen Go Ahead Eagles. Negen wedstrijden in drie dagen: speelronde 18 van de Eredivisie.")
f.para("Kaarten voor Thialf zijn gewild: het EK in eigen land, met oranje publiek. Wie geen kaart heeft, kijkt thuis — met erwtensoep, zoals het hoort bij schaatsen.")
f.gloss("het EK Europeu · de sprint sprint · de winterstop pausa · het veldrijden ciclocrosse · de topper grande jogo.")
f.end_report()

ix = COLX[3]
image(p, "veldrijden.jpg", ix, 200, CW, 250)
cy3 = caption(p, ix, 450, CW, "Veldrijden in de modder (archiefbeeld, 1987). Zondag is het NK veldrijden in Gemert.",
              "Foto: Rob Bogaerts / Anefo, Nationaal Archief — CC0")
facts = ["Vrijdag 8 januari: EK schaatsen begint, Thialf; FC Twente–Fortuna Sittard, 20:00 uur.",
         "Zaterdag 9 januari: allround dag 1 en sprintfinale; Willem II–Ajax, 20:00 uur.",
         "Zondag 10 januari: allroundfinales; Feyenoord–PSV, 14:30 uur.",
         "Zondag 10 januari: NK veldrijden in Gemert.",
         "Desporto da semana: Europeu de patinagem, Eredivisie, nacional de ciclocrosse."]
sy3 = cy3 + 24
sh = 89 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32 + 74
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "SPORTAGENDA", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
print("P4 col3 ends", sy3 + sh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Exercícios página 4", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Respostas: página 8　níveis misturados, por número", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P4-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lê o texto da página 4 e escolhe a resposta correta.")
e.ex("B1", "Opção", "A", "Europeu 8–10 jan. em Thialf",
     "Het EK schaatsen is van... A. 8 tot 10 januari in Thialf · B. 4 tot 6 januari · C. 27 tot 28 december", size=20, gap=8)
e.ex("B1", "Opção", "B", "Twente–Fortuna sex. 20:00",
     "De Eredivisie start weer met... A. Feyenoord–PSV · B. FC Twente–Fortuna Sittard · C. Willem II–Ajax", size=20, gap=8)
e.ex("B1", "Opção", "C", "Feyenoord–PSV dom. 14:30",
     "Feyenoord–PSV is op... A. vrijdag 20:00 uur · B. zaterdag 21:00 uur · C. zondag 14:30 uur", size=20, gap=8)
e.ex("B1", "Opção", "A", "Nacional de ciclocrosse dom. em Gemert",
     "Het NK veldrijden is in... A. Gemert · B. Heerenveen · C. Londen", size=20, gap=8)
e.ex("B1", "Opção", "B", "12 vagas europeias, 3 por classe",
     "Nederland heeft op het EK... A. drie startbewijzen · B. twaalf startbewijzen · C. geen startbewijzen", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Completa com as palavras do quadro.")
e.para("sprint · winterstop · veldrijden · topper · finale", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Completa a frase", "sprint", "sprint = sprint (distância curta)",
     "Vrijdagavond rijden de sprinters de eerste 500 meter van de ___.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "winterstop", "winterstop = pausa de inverno",
     "Het voetbal had ___ en begint vrijdag weer.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "veldrijden", "veldrijden = ciclocrosse",
     "In de modder fietsen heet ___.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "topper", "topper = grande jogo",
     "Feyenoord–PSV is de ___ van zondag.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "finale", "finale = final",
     "Zondag is de ___ van de allround in Thialf.", instr="Completa", size=20, gap=8)
e.head("C　VERLEDEN TIJD", 25)
e.bridge("Completa no passado.")
e.ex("B1", "Completa a frase", "begon", "Passado de beginnen: begon",
     "Het NK ___ (beginnen) op zondag 27 december.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "verdienden", "verdienden no plural",
     "De rijders ___ (verdienen) hun plaats op het NK.", instr="Completa", size=20, gap=8)
e.ex("B1", "Completa a frase", "had", "Passado de hebben: had",
     "De Eredivisie ___ (hebben) winterstop.", instr="Completa", size=20, gap=8)
e.ex("B2", "Completa a frase", "reed", "rijden: reed (masculino 10.000 m)",
     "De mannelijke allrounder ___ (rijden) de 10.000 meter in Thialf.", instr="Completa", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "Verdadeiro ou falso", "Waar", "Correto: Europeu e nacional em Thialf",
     "Het EK en het NK schaatsen zijn in dezelfde hal, Thialf. Waar of niet waar?", instr="V ou F", size=20, gap=8)
e.ex("B1", "Verdadeiro ou falso", "Niet waar", "Falso: nacional em Gemert, não Bélgica",
     "Het NK veldrijden van zondag is in België. Waar of niet waar?", instr="V ou F", size=20, gap=8)
e.ex("B1", "Verdadeiro ou falso", "Waar", "Correto: feminino 500/3.000/1.500/5.000 m",
     "Vrouwelijke allrounders rijden 500, 3.000, 1.500 en 5.000 meter. Waar of niet waar?", instr="V ou F", size=20, gap=8)
e.ex("B1", "Verdadeiro ou falso", "Waar", "Correto: final de dardos dom. 3 jan., 21:00",
     "De finale van het WK darts was op zondag 3 januari om 21:00 uur. Waar of niet waar?", instr="V ou F", size=20, gap=8)
e.end_report()
p.foot(4)
p.save(f"{OUT}/p4-sport.svg")
print("P4 saved, exercises so far:", len(REG))
