# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JONGEREN (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JONGEREN　Junge Leute", "De Lucerna", "NIVEAU B1　Wie is de Mol? en een droge januari　Wer ist der Maulwurf?")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Zaterdag gaat het raden door", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Zaterdag 9 januari om 20:30 uur is op NPO 1 de tweede aflevering van het 27e seizoen van «Wie is de Mol?». Vorige week zaterdag, 2 januari, begon het seizoen. Tien kandidaten reizen samen en doen opdrachten voor geld. Maar één van hen is de Mol: die persoon saboteert de opdrachten in het geheim. Rik van de Westelaken is de presentator.")
f.para("Dit seizoen speelt in Engeland: van Londen via Brighton en de zuidkust naar Cornwall. De Mol heeft de codenaam «0027» — een knipoog naar James Bond, want het is seizoen 27. De tien kandidaten zijn Alkan Çöklü, Eva Laurenssen, Frank van Leeuwen, Isabelle Kafando, Jade Olieberg, Kim Kötter, Margôt Ros, René van Meurs, Stefan de Vries en Tom van 't Einde.")
f.para("Wie viel er in de eerste aflevering af? 【TO-FILL T5 — afvaller eerste aflevering Wie is de Mol?, 2 januari, NPO 1】 Na elke aflevering is er «MolTalk», dit jaar met nieuwe presentatoren: Geraldine Kemper en Quinty Misiedjan. Daar schuift de afvaller aan en praten fans over hints: kleine aanwijzingen in beeld of geluid.")
f.para("En dan de goede voornemens. In januari is het Dry January: een maand geen alcohol. In Nederland heet de actie IkPas — «ik pas» betekent: ik sla over, ik doe niet mee met drinken. Studenten kunnen in heel Nederland meedoen, met een gratis app. Voor veel jongeren is het een test: lukt het een maand zonder bier op feestjes?")
f.para("Voornemens zijn makkelijk te maken en moeilijk vol te houden. Maak je voornemen klein en concreet. Niet «ik ga gezonder leven», maar «ik drink in januari geen alcohol» of «ik loop elke dag tien minuten». Klein beginnen werkt beter dan groot beloven.")
f.para("Zo ziet de jongerenweek eruit: maandag weer naar school of college, zaterdagavond raden wie de Mol is, en de hele maand januari proberen om een voornemen vol te houden. Op sociale media gaat het raden de hele week door: wie verdacht jij na aflevering 1?")
f.para("Tip: schrijf na elke aflevering je verdenking op, met één reden. Aan het einde van het seizoen zie je of je goed zat — of dat de Mol je de hele tijd voor de gek hield.")
f.para("Tien mensen, één Mol. Wie een opdracht saboteert, valt op; wie te goed speelt, valt ook op. Daarom is raden zo moeilijk — en zo leuk om naar te kijken met vrienden, elk met een eigen verdenking.")
f.para("Ook studenten beginnen weer: colleges, tentamens en deadlines. Januari is voor veel studenten een maand van studeren én een voornemen volhouden. Een maand zonder alcohol helpt dan ook bij het leren — zeggen de studenten zelf.")
f.head("JONGEREN EN JANUARI", 25)
f.para("Kiezen is lastig: zaterdagavond «Wie is de Mol?», zondag schaatsen en Feyenoord–PSV — en maandag weer vroeg op. Vraag het je vrienden: wie is volgens hen de Mol?")
f.box("ZO DOE JE MEE", [
    ("1. Kijk zaterdag 20:30 uur naar Wie is de Mol? (Samstagabend ansehen)", "serif", False, INK, 21, 1.36),
    ("2. Schrijf je verdenking op: wie is de Mol? (Verdacht notieren)", "serif", False, INK, 21, 1.36),
    ("3. Kies één klein voornemen voor januari (kleiner Vorsatz)", "serif", False, INK, 21, 1.36),
    ("4. Houd het vol tot 31 januari (bis 31. Jan. durchhalten)", "serif", False, INK, 21, 1.36),
])
f.gloss("de Mol Maulwurf (Saboteur der Show) · saboteren sabotieren · de hint Hinweis · de verdenking Verdacht · volhouden durchhalten.")
f.end_report()

ix = COLX[3]
facts = ["Wie is de Mol?, seizoen 27: aflevering 2 op zaterdag 9 januari, 20:30 uur, NPO 1.",
         "Tien kandidaten, één Mol met codenaam «0027», in Engeland.",
         "MolTalk na de aflevering, met Geraldine Kemper en Quinty Misiedjan.",
         "Dry January / IkPas: een maand geen alcohol, ook voor studenten."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 64
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "JONGEREN IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Wat is jouw voornemen voor januari — en wie is volgens jou de Mol? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Dein Vorsatz für den Januar — und wer ist der Maulwurf? Schreib zwei Sätze auf Niederländisch.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　Und du?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Dein Vorsatz für den Januar — und wer ist der Maulwurf? Schreib zwei Sätze auf Niederländisch.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 boxes end", ey3 + eh)
iy5 = ey3 + eh + 26
image(p, "londen-sneeuw.jpg", ix, iy5, CW, 250)
cy5 = caption(p, ix, iy5 + 250, CW, "Sneeuw in Londen (archiefbeeld). Het seizoen van «Wie is de Mol?» speelt in Engeland: Londen, Brighton en Cornwall.",
              "Foto: Nationaal Archief — CC0")
print("P5 col3 ends", cy5)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Übungen Seite 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten: Seite 8　Stufen gemischt, nach Nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lies den Text auf Seite 5 und wähle die richtige Antwort.")
e.ex("B1", "Auswahl", "B", "Folge 2: Sa., 9. Jan., 20:30",
     "Aflevering 2 van «Wie is de Mol?» is op... A. vrijdag 8 januari · B. zaterdag 9 januari om 20:30 uur · C. maandag 4 januari", size=20, gap=8)
e.ex("B1", "Auswahl", "C", "Diese Staffel: England",
     "Dit seizoen speelt in... A. Nederland · B. België · C. Engeland", size=20, gap=8)
e.ex("B1", "Auswahl", "A", "Zehn Kandidaten, ein Maulwurf",
     "Er zijn... A. tien kandidaten en één Mol · B. tien Mollen · C. 27 kandidaten", size=20, gap=8)
e.ex("B1", "Auswahl", "B", "IkPas: ich passe (kein Alkohol)",
     "«Ik pas» betekent hier... A. ik loop snel · B. ik sla over, ik drink niet mee · C. ik betaal", size=20, gap=8)
e.ex("B1", "Auswahl", "A", "MolTalk: Geraldine und Quinty neu",
     "MolTalk heeft dit jaar... A. nieuwe presentatoren · B. geen presentatoren · C. dezelfde presentatoren", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Fülle mit den Wörtern aus dem Kasten aus.")
e.para("Mol · saboteren · hint · verdenking · volhouden · raden", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Satz vervollständigen", "Mol", "Mol = Saboteur der Show",
     "Eén kandidaat is de ___ en saboteert in het geheim.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Satz vervollständigen", "hint", "hint = Hinweis",
     "In MolTalk praten fans over elke ___ in beeld.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Satz vervollständigen", "verdenking", "verdenking = Verdacht",
     "Schrijf na elke aflevering je ___ op.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Satz vervollständigen", "raden", "raden = raten",
     "De kandidaten moeten ___ wie de Mol is.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Satz vervollständigen", "volhouden", "volhouden = durchhalten",
     "Een voornemen maken is makkelijk; het ___ is moeilijk.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Satz vervollständigen", "saboteren", "saboteren = sabotieren",
     "De Mol probeert de opdrachten te ___.", instr="Ausfüllen", size=20, gap=8)
e.head("C　DE TOEKOMST MET GAAN", 25)
e.bridge("Zukunft mit gaan + Infinitiv; der Infinitiv steht am Satzende.")
e.ex("B1", "Satz vervollständigen", "kijken", "Infinitiv am Ende: ga … kijken",
     "Ik ga zaterdag naar «Wie is de Mol?» ___ (kijken).", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Satz vervollständigen", "raden", "Infinitiv am Ende: gaan … raden",
     "Wij gaan de hele week ___ (raden) wie de Mol is.", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Satz vervollständigen", "drinken", "Infinitiv am Ende: ga … drinken",
     "In januari ga ik geen alcohol ___ (drinken).", instr="Ausfüllen", size=20, gap=8)
e.ex("B1", "Satz vervollständigen", "beginnen", "Infinitiv am Ende: gaat … beginnen",
     "Maandag gaat de school weer ___ (beginnen).", instr="Ausfüllen", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "Richtig oder falsch", "Waar", "Richtig: Codename 0027, Staffel 27",
     "De codenaam van de Mol is «0027». Waar of niet waar?", instr="Richtig/falsch", size=20, gap=8)
e.ex("B1", "Richtig oder falsch", "Niet waar", "Falsch: Folge 1 am 2., Folge 2 am 9. Jan.",
     "Aflevering 2 is de eerste aflevering van het seizoen. Waar of niet waar?", instr="Richtig/falsch", size=20, gap=8)
e.ex("B2", "Richtig oder falsch", "Waar", "Richtig: London–Brighton–Cornwall",
     "De route loopt van Londen via Brighton naar Cornwall. Waar of niet waar?", instr="Richtig/falsch", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jongeren.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · VERDIEPING (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERDIEPING　Tiefenlektüre", "De Lucerna", "NIVEAU B2　Januari in cijfers: loon, zorg en zon　Januar in Zahlen")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P6-main")
f.title("Wat verandert er in je portemonnee?", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B2")
f.para("Op 1 januari veranderen in Nederland elk jaar bedragen en regels. Je ziet ze in januari terug op je loonstrook, je zorgpolis en je toeslagbericht. Dit jaar zijn er drie grote veranderingen: het minimumloon, de zorg en de zonnestroom.")
f.para("Het minimumuurloon voor volwassenen van 21 jaar en ouder is vanaf 1 januari 15,29 euro bruto per uur. In de tweede helft van 2026 was dat 14,99 euro. Jongeren gaan er extra op vooruit: hun loon is een percentage van het volwassen loon, en dat percentage stijgt voor 16- tot en met 20-jarigen. Een 19-jarige krijgt nu 75 procent: 11,47 euro per uur. De grafiek hiernaast toont de bedragen per leeftijd.")
f.para("In de zorg stijgt het verplichte eigen risico van 385 naar 400 euro per jaar. Het eigen risico is het bedrag dat je eerst zelf betaalt voordat de basisverzekering de kosten vergoedt. Voor de huisarts geldt het niet, en kinderen onder de 18 betalen het ook niet. De maximale zorgtoeslag voor een alleenstaande stijgt naar 140 euro per maand.")
f.para("Wie zonnepanelen heeft, merkt een derde verandering: salderen stopt op 1 januari 2027. Stroom die je teruglevert aan het net kun je niet meer wegstrepen tegen stroom die je gebruikt. Tot 2030 krijg je minstens 50 procent van het kale leveringstarief als vergoeding. Eigen stroom direct zelf gebruiken wordt dus belangrijker.")
f.para("En dan de terugblik van pagina 1: hoe was de eerste oudejaarsavond zonder eigen vuurwerk, met alleen sterretjes en professionele shows? 【TO-FILL T1 — verloop eerste oudejaarsavond zonder eigen vuurwerk, 1 januari, gemeenten/politie】")
f.para("Niet elk cijfer is zeker. De gemiddelde zorgpremie van ongeveer 169 euro per maand is een raming van het kabinet; je eigen polis kan afwijken. In deze krant staat daarom bij elk cijfer of het vastgesteld is of een raming — reken altijd na met je eigen papieren.")
f.para("Voor jongeren is het jeugdloon het belangrijkste nieuws: wie 19 jaar is en in een supermarkt of café werkt, verdient per uur meer dan vorig jaar.")
f.para("De reiskostenvergoeding blijft 0,25 euro per kilometer onbelast, met terugwerkende kracht vanaf 1 januari 2026 (Belastingplan 2027), ook in 2027; in 2025 was het 0,23 euro. Wie met de auto naar het werk rijdt, merkt dat op de loonstrook.")
f.para("En de zorgpolis kiezen kan nog: wie voor 31 december de oude polis opzegde, heeft tot 1 februari om een nieuwe te kiezen, die terugwerkt tot 1 januari. Vergelijk dus rustig, maar vergeet de datum niet.")
f.head("WAT GEBEURT ER NU?", 25)
f.para("Deze week: de eerste loonstrook met het nieuwe minimumloon, de eerste zorgpolis met 400 euro eigen risico — en de vraag hoe de vuurwerkvrije jaarwisseling voelde.")
f.head("VOOR WIE IS DIT BELANGRIJK?", 25)
f.para("Voor iedereen met een baan, een zorgverzekering of zonnepanelen — en vooral voor jongeren met een bijbaan, die er het meest op vooruitgaan.")
f.para("Rekenvoorbeeld: een 19-jarige die tien uur per week werkt, verdient nu 114,70 euro per week bruto. Vorig jaar was dat 89,90 euro. Dat verschil zie je meteen op je loonstrook.")
f.gloss("het minimumloon Mindestlohn · bruto brutto · het eigen risico Selbstbehalt · de zorgtoeslag Gesundheitszuschuss · salderen Nettoverrechnung.")
f.end_report()

ix = COLX[3]
rows = [
    ("21 jaar en ouder", "15,29", 352),
    ("20 jaar (87,5%)", "13,38", 308),
    ("19 jaar (75%)", "11,47", 264),
    ("18 jaar (62,5%)", "9,56", 220),
]
cap = "Echte cijfers: minimumuurloon vanaf 1 januari 2027, bruto per uur. Volwassenen 15,29 euro (was 14,99); jongeren krijgen een hoger percentage. (bron: Rijksoverheid)"
capcn = "Echte Zahlen: Mindestlohn ab Jan. 2027, 15,29 Euro brutto."
capcn_w = CW - 25
ch = 62 + len(rows) * 58 + 14 + len(wrap(cap, "serif", False, 19, CW - 44)) * 27 + 6 + len(wrap(capcn, "sans", False, 18.5, capcn_w)) * 26 + 18
p.rect(ix, 200, CW, ch, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DE GRAFIEK　Die Grafik", 24, "sans", True, OLIVE)
yy3 += 58
for lab, val, bw in rows:
    p.text(ix + 22, yy3 + 20, lab, 19.5, "serif", True, INK)
    p.text(ix + CW - 22, yy3 + 20, val, 19.5, "sans", True, OLIVE, anchor="end")
    p.rect(ix + 22, yy3 + 30, bw, 18, fill=OLIVE)
    yy3 += 58
yy3 += 14
yy3 = p.para(ix + 22, yy3 + 19, cap, 19, "serif", False, GREY, CW - 44, 1.36)
yy3 = p.para(ix + 22, yy3 + 18.5, capcn, 18.5, "sans", False, GREY, capcn_w, 1.32) + 6
print("P6 chart ends", 200 + ch, "content to", yy3)
iy6 = 200 + ch + 26
image(p, "binnenhof.jpg", ix, iy6, CW, 250)
cy6 = caption(p, ix, iy6 + 250, CW, "Het Binnenhof in Den Haag in 1934 (archiefbeeld). In Den Haag worden de bedragen voor loon, zorg en toeslagen vastgesteld.",
              "Foto: Berit Wallenberg, via Wikimedia Commons — publiek domein")
print("P6 photo ends", cy6)
by6 = cy6 + 26
bt = [
    "Minimumloon 21+: 15,29 euro bruto per uur (Mindestlohn Erwachsene).",
    "Eigen risico zorg: 400 euro per jaar (Selbstbehalt).",
    "Zorgtoeslag alleenstaande: maximaal 140 euro per maand.",
    "Salderen van zonnestroom stopt op 1 januari 2027.",
]
bh = 62 + sum(len(wrap(t, "serif", False, 21, CW - 44)) * 29.5 + 8 for t in bt) + 16 + 30
p.rect(ix, by6, CW, bh, fill="#f0eee5")
yy3 = by6 + 16
p.text(ix + 22, yy3 + 26, "JANUARI: WAT VERANDERT ER?", 21, "sans", True, OLIVE)
yy3 += 52
for t in bt:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21, "serif", False, INK, CW - 44, 1.4) + 8
print("P6 col3 ends", by6 + bh)

ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Übungen Seite 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Antworten: Seite 8　Stufen gemischt, nach Nummer", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEES DE GRAFIEK", 25)
e.bridge("Antworte mit der Grafik auf Seite 6.")
e.ex("B2", "Satz vervollständigen", "15,29", "Mindestlohn Erwachsene: 15,29 Euro",
     "Het minimumuurloon vanaf 21 jaar is ___ euro bruto.", instr="Ausfüllen", size=21.5, gap=9)
e.ex("B2", "Satz vervollständigen", "13,38", "Mit 20: 13,38 Euro pro Stunde",
     "Een 20-jarige krijgt ___ euro per uur.", instr="Ausfüllen", size=21.5, gap=9)
e.ex("B2", "Satz vervollständigen", "11,47", "Mit 19: 11,47 Euro pro Stunde",
     "Een 19-jarige krijgt ___ euro per uur.", instr="Ausfüllen", size=21.5, gap=9)
e.ex("B2", "Satz vervollständigen", "75", "Mit 19: 75 % des Erwachsenenlohns",
     "Een 19-jarige krijgt ___ procent van het volwassen loon.", instr="Ausfüllen", size=21.5, gap=9)
e.ex("B2", "Satz vervollständigen", "14,99", "2026 (2. Hälfte): 14,99 Euro",
     "Vorig jaar was het minimumuurloon ___ euro.", instr="Ausfüllen", size=21.5, gap=9)
e.head("B　BEGRIJPEN", 25)
e.bridge("Lies den Text auf Seite 6 und wähle die richtige Antwort.")
e.ex("B2", "Auswahl", "B", "Selbstbehalt steigt 385 → 400 Euro",
     "Het eigen risico stijgt naar... A. 385 euro · B. 400 euro · C. 140 euro", size=21.5, gap=9)
e.ex("B2", "Auswahl", "A", "Zuschuss allein: max. 140 Euro/Monat",
     "De maximale zorgtoeslag voor een alleenstaande is... A. 140 euro per maand · B. 400 euro · C. 15,29 euro", size=21.5, gap=9)
e.ex("B2", "Auswahl", "B", "Salderen endet 1. Jan. 2027",
     "Salderen van zonnestroom stopt op... A. 31 december 2026 · B. 1 januari 2027 · C. 1 juli 2027", size=21.5, gap=9)
e.ex("B2", "Auswahl", "C", "169 Euro Prämie: Schätzung, kein Festbetrag",
     "De gemiddelde premie van 169 euro is... A. voor iedereen gelijk · B. een boete · C. een raming van het kabinet", size=21.5, gap=9)
e.ex("B2", "Auswahl", "A", "Kein Selbstbehalt: Hausarzt, unter 18",
     "Het eigen risico geldt niet voor... A. de huisarts · B. het ziekenhuis · C. medicijnen", size=21.5, gap=9)
e.head("C　WOORDEN", 25)
e.bridge("Fülle mit den Wörtern aus dem Kasten aus.")
e.para("minimumloon · eigen risico · zorgtoeslag · raming", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B2", "Satz vervollständigen", "minimumloon", "minimumloon = Mindestlohn",
     "Het ___ voor volwassenen is 15,29 euro per uur.", instr="Ausfüllen", size=21.5, gap=9)
e.ex("B2", "Satz vervollständigen", "eigen risico", "eigen risico = Selbstbehalt",
     "Je betaalt eerst zelf: dat is het ___.", instr="Ausfüllen", size=21.5, gap=9)
e.ex("B2", "Satz vervollständigen", "zorgtoeslag", "zorgtoeslag = Gesundheitszuschuss",
     "Wie weinig verdient, krijgt ___ van de overheid.", instr="Ausfüllen", size=21.5, gap=9)
e.ex("B2", "Satz vervollständigen", "raming", "raming = Schätzung",
     "169 euro premie is een ___, geen vast bedrag.", instr="Ausfüllen", size=21.5, gap=9)
e.head("D　MAAK DE ZINNEN", 25)
e.bridge("Bilde aus den Wörtern richtige Sätze.")
e.ex("B2", "Satz bilden", "Het minimumloon stijgt in januari.", "Subjekt + Verb + Zeit",
     "het minimumloon / stijgt / in januari → ___", instr="Satz bilden", size=21.5, gap=9)
e.ex("B2", "Satz bilden", "Jongeren krijgen een hoger percentage.", "Subjekt + Verb + Objekt",
     "jongeren / krijgen / een hoger percentage → ___", instr="Satz bilden", size=21.5, gap=9)
e.ex("B2", "Satz bilden", "Salderen stopt op 1 januari.", "Subjekt + Verb + Zeit",
     "salderen / stopt / op 1 januari → ___", instr="Satz bilden", size=21.5, gap=9)
e.ex("B2", "Satz bilden", "Controleer je eerste loonstrook.", "Imperativ",
     "controleer / je eerste loonstrook → ___", instr="Satz bilden", size=21.5, gap=9)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-verdieping.svg")
print("P6 saved, exercises so far:", len(REG))
