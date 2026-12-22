# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JONGEREN (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JONGEREN　Jeunes", "De Lucerna", "NIVEAU B1　Wie is de Mol? en een droge januari　Qui est la Taupe ? et un janvier sec")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Zaterdag begint het raden weer", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Zaterdag 2 januari om 20:30 uur begint op NPO 1 het 27e seizoen van «Wie is de Mol?». Tien kandidaten reizen samen en doen opdrachten voor geld. Maar één van hen is de Mol: die persoon saboteert de opdrachten in het geheim. De anderen moeten raden wie het is. Rik van de Westelaken is de presentator.")
f.para("Dit seizoen speelt in Engeland: in Londen, Brighton en Cornwall. De Mol heeft de codenaam «0027» — een knipoog naar James Bond, want het is seizoen 27. De tien kandidaten zijn onder anderen Alkan Çöklü, Eva Laurenssen, Frank van Leeuwen, Isabelle Kafando en René van Meurs. In november stemden kijkers op de website wie volgens hen de Mol is: René van Meurs en Stefan de Vries stonden toen allebei op 14 procent. Dat is een gok van kijkers, geen bewijs.")
f.para("Na de aflevering is er om 21:30 uur «MolTalk», met dit jaar nieuwe presentatoren: Geraldine Kemper en Quinty Misiedjan. Daar praten fans over hints: kleine aanwijzingen in beeld of geluid die naar de Mol wijzen. Op sociale media gaat het raden de hele week door.")
f.para("En dan de goede voornemens. Op 1 januari begint Dry January: een maand geen alcohol. In Nederland heet de actie IkPas — «ik pas» betekent: ik sla over, ik doe niet mee met drinken. Nieuw dit jaar: studenten kunnen in heel Nederland meedoen. In januari 2026 was het nog een proef in Nijmegen, Tilburg en Leiden; nu doen mbo, hbo en universiteiten in het hele land mee, met een gratis app.")
f.para("Waarom doen jongeren mee? De Gezondheidsraad zei in juni 2026 dat er voor alcohol geen veilige ondergrens is. Dat is een advies, geen verbod. Voor veel studenten is Dry January vooral een test: lukt het een maand zonder bier op feestjes?")
f.para("Voornemens zijn makkelijk te maken en moeilijk vol te houden. Gedragswetenschappers zeggen in december in alle kranten hetzelfde: maak je voornemen klein en concreet. Niet «ik ga gezonder leven», maar «ik drink in januari geen alcohol» of «ik loop elke dag tien minuten». Klein beginnen werkt beter dan groot beloven.")
f.para("Zo begint het jaar voor jongeren: zaterdag raden wie de Mol is, en de hele maand januari proberen om een voornemen vol te houden. En maandag 4 januari begint de school weer — ook dat is een voornemen: op tijd naar bed.")
f.para("De andere kandidaten zijn Jade Olieberg, Kim Kötter, Margôt Ros, Stefan de Vries en Tom van 't Einde. Tien mensen, één Mol. Wie een opdracht saboteert, valt op; wie te goed speelt, valt ook op. Daarom is raden zo moeilijk — en zo leuk om naar te kijken met vrienden, elk met een eigen verdenking.")
f.head("JONGEREN EN JANUARI", 25)
f.para("Kiezen is lastig: zaterdagavond «Wie is de Mol?», zondag de dartsfinale — en maandag weer naar school. Vraag het je vrienden: wie is volgens hen de Mol?")
f.box("ZO DOE JE MEE", [
    ("1. Kijk zaterdag 20:30 uur naar Wie is de Mol? (à regarder samedi)", "serif", False, INK, 21, 1.36),
    ("2. Schrijf je verdenking op: wie is de Mol? (note ton suspect)", "serif", False, INK, 21, 1.36),
    ("3. Kies één klein voornemen voor januari (choisis une petite résolution)", "serif", False, INK, 21, 1.36),
    ("4. Houd het vol tot 31 januari (tiens jusqu'au 31 janvier)", "serif", False, INK, 21, 1.36),
])
f.gloss("de Mol la Taupe (le saboteur de l'émission) · saboteren saboter · de hint l'indice · het voornemen la résolution · volhouden tenir bon.")
f.end_report()

# col 3: facts + en jij + photo (sequential, measured)
ix = COLX[3]
facts = ["Wie is de Mol?, seizoen 27: zaterdag 2 januari, 20:30 uur, NPO 1.",
         "Tien kandidaten, één Mol met codenaam «0027», in Engeland.",
         "MolTalk: 21:30 uur, met Geraldine Kemper en Quinty Misiedjan.",
         "Dry January / IkPas: vanaf 1 januari, nu ook voor studenten in heel Nederland."]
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
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Quelle est ta résolution de janvier — et qui est la Taupe, selon toi ? Écris deux phrases en néerlandais et envoie-les.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　À toi de parler", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Quelle est ta résolution de janvier — et qui est la Taupe, selon toi ? Écris deux phrases en néerlandais et envoie-les.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 boxes end", ey3 + eh)
iy5 = ey3 + eh + 26
image(p, "londen-sneeuw.jpg", ix, iy5, CW, 250)
cy5 = caption(p, ix, iy5 + 250, CW, "Sneeuw in Londen (archiefbeeld). Het nieuwe seizoen van «Wie is de Mol?» speelt in Engeland: Londen, Brighton en Cornwall.",
              "Foto: Nationaal Archief — CC0")
print("P5 col3 ends", cy5)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Exercices page 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Niveaux mélangés ; cherche par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lis l'article page 5 et choisis la bonne réponse.")
e.ex("B1", "Choix unique", "B", "Saison 27 dès samedi 2 janv., 20 h 30",
     "Seizoen 27 van «Wie is de Mol?» begint op... A. vrijdag 1 januari · B. zaterdag 2 januari om 20:30 uur · C. maandag 4 januari", size=20, gap=8)
e.ex("B1", "Choix unique", "C", "Cette saison a été tournée en Angleterre",
     "Dit seizoen speelt in... A. Nederland · B. België · C. Engeland", size=20, gap=8)
e.ex("B1", "Choix unique", "A", "Dix candidats, une Taupe",
     "Er zijn... A. tien kandidaten en één Mol · B. tien Mollen · C. 27 kandidaten", size=20, gap=8)
e.ex("B1", "Choix unique", "B", "IkPas veut dire je passe (je ne bois pas)",
     "«Ik pas» betekent hier... A. ik loop snel · B. ik sla over, ik drink niet mee · C. ik betaal", size=20, gap=8)
e.ex("B1", "Choix unique", "A", "Édition étudiants dans tout le pays cette année",
     "Dry January voor studenten is dit jaar... A. in heel Nederland · B. alleen in Leiden · C. alleen in Amsterdam", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Complète avec les mots de l'encadré.")
e.para("Mol · saboteren · hint · voornemen · volhouden · raden", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Compléter les phrases", "Mol", "Mol = le saboteur de l'émission",
     "Eén kandidaat is de ___ en saboteert in het geheim.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter les phrases", "hint", "hint = indice",
     "In MolTalk praten fans over elke ___ in beeld.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter les phrases", "voornemen", "voornemen = résolution",
     "Mijn ___ voor januari: geen alcohol.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter les phrases", "raden", "raden = deviner",
     "De kandidaten moeten ___ wie de Mol is.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter les phrases", "volhouden", "volhouden = tenir bon",
     "Een voornemen maken is makkelijk; het ___ is moeilijk.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter les phrases", "saboteren", "saboteren = saboter",
     "De Mol probeert de opdrachten te ___.", instr="Compléter", size=20, gap=8)
e.head("C　DE TOEKOMST MET GAAN", 25)
e.bridge("Futur avec gaan + infinitif ; l'infinitif va en fin de phrase.")
e.ex("B1", "Compléter les phrases", "kijken", "Infinitif en fin : ga … kijken",
     "Ik ga zaterdag naar «Wie is de Mol?» ___ (kijken).", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter les phrases", "raden", "Infinitif en fin : gaan … raden",
     "Wij gaan de hele week ___ (raden) wie de Mol is.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter les phrases", "drinken", "Infinitif en fin : ga … drinken",
     "In januari ga ik geen alcohol ___ (drinken).", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter les phrases", "beginnen", "Infinitif en fin : gaat … beginnen",
     "Maandag gaat de school weer ___ (beginnen).", instr="Compléter", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "Vrai ou faux", "Waar", "Vrai : nom de code 0027, pour la saison 27",
     "De codenaam van de Mol is «0027». Waar of niet waar?", instr="Vrai/faux", size=20, gap=8)
e.ex("B1", "Vrai ou faux", "Niet waar", "Faux : 14 % est un pronostic, pas une preuve",
     "René van Meurs is zeker de Mol, want hij stond op 14 procent. Waar of niet waar?", instr="Vrai/faux", size=20, gap=8)
e.ex("B2", "Vrai ou faux", "Waar", "Vrai : le Conseil de la santé conseille, n'interdit pas",
     "«Geen veilige ondergrens» is een advies van de Gezondheidsraad, geen verbod. Waar of niet waar?", instr="Vrai/faux", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jongeren.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · VERDIEPING (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERDIEPING　En profondeur", "De Lucerna", "NIVEAU B2　De wet achter het verbod en de kans op het lot　La loi derrière l'interdiction, et les chances")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P6-main")
f.title("Wie mag wat, en wie beslist?", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B2")
f.para("Donderdag 31 december is de eerste jaarwisseling met de Wet veilige jaarwisseling. Sinds 1 augustus 2026 mag een particulier geen vuurwerk van de categorieën F2, F3 en F4 kopen, bezitten of afsteken. Alleen F1 mag nog: sterretjes, knalerwten, trektouwtjes en kleine fonteintjes, het hele jaar door en vanaf 12 jaar. Op de verpakking staat de categorie.")
f.para("Waarom deze wet? Elk jaar vielen er rond oud en nieuw gewonden en was er schade en overlast voor mensen en dieren. De Eerste Kamer nam de wet op 1 juli 2025 aan. Oud vuurwerk kon je in het najaar anoniem inleveren. Wie toch verboden vuurwerk afsteekt of bezit, riskeert een boete en mogelijk een aantekening op het strafblad; politie en boa's controleren rond de jaarwisseling.")
f.para("Helemaal zonder vuurwerk hoeft oudjaar niet te zijn. Professionele shows mogen doorgaan, zoals «Het Nationale Vuurwerk» bij de Erasmusbrug in Rotterdam. Die show kostte vorig jaar 816.194 euro; de gemeente wilde eerst een drone- en lasershow, maar koos in oktober toch weer voor vuurwerk, omdat de tijd en het budget voor iets nieuws te krap waren. Amsterdam koos wel voor licht: «Electric Fireworks» op het Museumplein. En de burgemeester kan een lokale vereniging een ontheffing geven voor aangewezen F2-vuurwerk op oudejaarsavond; sommige gemeenten geven juist geen ontheffingen.")
f.para("Er is ook een andere kant: voor veel mensen hoort vuurwerk bij oud en nieuw en zij vinden het verbod jammer. Anderen zijn blij, omdat hun hond elk jaar bang was. Carbid valt buiten de wet: carbidschieten is geen vuurwerk en blijft een zaak van de gemeente (pagina 2). Dit jaar zien we voor het eerst hoe oudjaar zonder consumentenvuurwerk voelt.")
f.para("Nog een traditie die dit jaar ontbreekt: het NOS Journaal Jaaroverzicht, het nieuwsjaaroverzicht op tv, gaat volgens mediaberichten niet door vanwege bezuinigingen bij de publieke omroep — voor het eerst sinds 1956. Het sportjaaroverzicht was er wel, op zondag 27 december. Zo blijft de vraag: wie geeft het jaar een einde? De cabaretiers en de Top 2000 doen het nog wel (pagina 3).")
f.para("En het lot van pagina 2? De hoofdprijs van de Oudejaarstrekking is 30 miljoen euro voor een heel lot en 15 miljoen voor een half lot; er zijn ook 200 elektrische MINI's te winnen. Dit jaar maakte de Staatsloterij al 25 spelers miljonair. Hoe groot is je kans? Dat hangt af van het aantal verkochte loten. De grafiek hiernaast toont daarom alleen de prijzen, geen kansen.")
f.para("De ontheffing heeft voorwaarden: alleen een lokale vereniging kan hem krijgen, alleen voor aangewezen F2-vuurwerk, tussen 18:00 en 02:00 uur. Veel gemeenten, zoals Diemen, geven juist geen ontheffingen.")
f.head("WAT GEBEURT ER NU?", 25)
f.para("Deze week: oliebollen, sterretjes, een show in de stad — en daarna de eerste ervaring met de nieuwe wet. Hoe de avond verliep, staat in de volgende editie. 【TO-FILL T1 — verloop oudejaarsavond, 1 januari】")
f.head("VOOR WIE IS DIT BELANGRIJK?", 25)
f.para("Voor iedereen die vroeger vuurwerk kocht — en voor honden, katten en hun baasjes. En voor wie een lot koopt: droom gerust, maar reken eerst.")
f.gloss("de ontheffing la dérogation · de boete l'amende · de bezuiniging les économies budgétaires · het jaaroverzicht la rétrospective de l'année · de kans la chance, la probabilité.")
f.end_report()

# col 3: OEFENDATA chart + photo + box (sequential, measured)
ix = COLX[3]
rows = [
    ("Heel lot: hoofdprijs", "30 mln", 352),
    ("Half lot: hoofdprijs", "15 mln", 176),
]
cap = "Echte cijfers van de Oudejaarstrekking: hoofdprijs 30 miljoen euro (heel lot) en 15 miljoen (half lot), 200 MINI's, en al 25 miljonairs dit jaar. (bron: Nederlandse Loterij)"
capcn = "Chiffres réels : gros lot 30 millions, demi-billet 15 millions, 200 MINI électriques, 25 nouveaux millionnaires cette année."
capcn_w = CW - 25
ch = 62 + len(rows) * 58 + 14 + len(wrap(cap, "serif", False, 19, CW - 44)) * 27 + 6 + len(wrap(capcn, "sans", False, 18.5, capcn_w)) * 26 + 18
p.rect(ix, 200, CW, ch, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DE GRAFIEK　Le graphique", 24, "sans", True, OLIVE)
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
cy6 = caption(p, ix, iy6 + 250, CW, "Het Binnenhof in Den Haag in 1934 (archiefbeeld), het oude huis van de Eerste Kamer. Sinds 2021 zit zij aan de Kazernestraat en het Lange Voorhout; daar nam zij op 1 juli 2025 de Wet veilige jaarwisseling aan.",
              "Foto: Berit Wallenberg, via Wikimedia Commons — publiek domein")
print("P6 photo ends", cy6)
by6 = cy6 + 26
bt = [
    "F1: sterretjes en knalerwten (cierges magiques, pois fulminants) — mag wel, vanaf 12 jaar.",
    "F2, F3, F4: pijlen en cakes (fusées, batteries de feux) — verboden voor consumenten.",
    "Professionele shows mogen doorgaan.",
    "Ontheffing via de burgemeester is soms mogelijk.",
]
bh = 62 + sum(len(wrap(t, "serif", False, 21, CW - 44)) * 29.5 + 8 for t in bt) + 16 + 30
p.rect(ix, by6, CW, bh, fill="#f0eee5")
yy3 = by6 + 16
p.text(ix + 22, yy3 + 26, "VUURWERK: WAT MAG NOG?", 21, "sans", True, OLIVE)
yy3 += 52
for t in bt:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21, "serif", False, INK, CW - 44, 1.4) + 8
print("P6 col3 ends", by6 + bh)

# ---- P6 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　Exercices page 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Niveaux mélangés ; cherche par numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEES DE GRAFIEK", 25)
e.bridge("Réponds d'après le graphique page 6.")
e.ex("B2", "Compléter les phrases", "30", "Billet entier : 30 millions d'euros",
     "De hoofdprijs voor een heel lot is ___ miljoen euro.", instr="Compléter", size=21.5, gap=9)
e.ex("B2", "Compléter les phrases", "15", "Demi-billet : 15 millions d'euros",
     "Een half lot wint ___ miljoen euro.", instr="Compléter", size=21.5, gap=9)
e.ex("B2", "Compléter les phrases", "200", "Plus 200 MINI électriques",
     "Er zijn ___ elektrische MINI's te winnen.", instr="Compléter", size=21.5, gap=9)
e.ex("B2", "Compléter les phrases", "25", "25 millionnaires créés cette année",
     "De Staatsloterij maakte dit jaar al ___ spelers miljonair.", instr="Compléter", size=21.5, gap=9)
e.ex("B2", "Compléter les phrases", "45", "30 + 15 = 45",
     "Heel lot plus half lot: 30 + 15 = ___ miljoen euro.", instr="Compléter", size=21.5, gap=9)
e.head("B　BEGRIJPEN", 25)
e.bridge("Lis l'article page 6 et choisis la bonne réponse.")
e.ex("B2", "Choix unique", "B", "Interdiction des feux depuis le 1er août 2026",
     "Het verbod geldt sinds... A. 1 juli 2025 · B. 1 augustus 2026 · C. 31 december 2026", size=21.5, gap=9)
e.ex("B2", "Choix unique", "A", "Le Sénat a adopté la loi le 1er juill. 2025",
     "De Eerste Kamer nam de wet aan op... A. 1 juli 2025 · B. 1 augustus 2026 · C. 31 december 2026", size=21.5, gap=9)
e.ex("B2", "Choix unique", "B", "Spectacle de Rotterdam : 816 194 euros",
     "De show in Rotterdam kostte vorig jaar... A. 200.000 euro · B. 816.194 euro · C. 30 miljoen euro", size=21.5, gap=9)
e.ex("B2", "Choix unique", "C", "Rétrospective NOS abandonnée sur fond d'économies (selon la presse)",
     "Het NOS Jaaroverzicht gaat niet door vanwege... A. het vuurwerkverbod · B. het weer · C. bezuinigingen", size=21.5, gap=9)
e.ex("B2", "Choix unique", "A", "Carbid : hors de la loi, affaire locale",
     "Carbidschieten... A. valt buiten de wet · B. is F2-vuurwerk · C. mag alleen in Rotterdam", size=21.5, gap=9)
e.head("C　WOORDEN", 25)
e.bridge("Complète avec les mots de l'encadré.")
e.para("ontheffing · boete · bezuinigingen · jaaroverzicht", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B2", "Compléter les phrases", "ontheffing", "ontheffing = dérogation",
     "De burgemeester kan een vereniging een ___ geven.", instr="Compléter", size=21.5, gap=9)
e.ex("B2", "Compléter les phrases", "boete", "boete = amende",
     "Wie verboden vuurwerk afsteekt, riskeert een ___.", instr="Compléter", size=21.5, gap=9)
e.ex("B2", "Compléter les phrases", "bezuinigingen", "bezuinigingen = économies budgétaires",
     "Het jaaroverzicht verdwijnt vanwege ___ bij de omroep.", instr="Compléter", size=21.5, gap=9)
e.ex("B2", "Compléter les phrases", "jaaroverzicht", "jaaroverzicht = rétrospective de l'année",
     "Het sport___ was op zondag 27 december op tv.", instr="Compléter", size=21.5, gap=9)
e.head("D　MAAK DE ZINNEN", 25)
e.bridge("Mets les mots dans le bon ordre.")
e.ex("B2", "Faire des phrases", "Het verbod geldt sinds 1 augustus.", "Sujet + verbe + temps",
     "het verbod / geldt / sinds 1 augustus → ___", instr="Faire des phrases", size=21.5, gap=9)
e.ex("B2", "Faire des phrases", "Sterretjes mogen nog wel.", "Sujet + verbe",
     "sterretjes / mogen / nog wel → ___", instr="Faire des phrases", size=21.5, gap=9)
e.ex("B2", "Faire des phrases", "De burgemeester kan een ontheffing geven.", "Verbe modal + infinitif en fin",
     "de burgemeester / kan / een ontheffing / geven → ___", instr="Faire des phrases", size=21.5, gap=9)
e.ex("B2", "Faire des phrases", "Oudjaar voelt dit jaar anders.", "Sujet + verbe + attribut",
     "oudjaar / voelt / dit jaar anders → ___", instr="Faire des phrases", size=21.5, gap=9)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-verdieping.svg")
print("P6 saved, exercises so far:", len(REG))
