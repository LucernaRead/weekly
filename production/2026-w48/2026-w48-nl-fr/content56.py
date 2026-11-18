# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · JONGEREN (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("JONGEREN　JEUNESSE", "De Lucerna", "NIVEAU B1　Robinson, de surprise en het gedicht　Robinson, le cadeau déguisé et le petit poème")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P5-main")
f.title("Robinson op zondag — en de surprises", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B1")
f.para("Elke zondag om 20:00 uur is Expeditie Robinson te zien op RTL 4. Negentien bekende Nederlanders en Vlamingen leven 34 dagen op een onbewoond eiland in Maleisië. Nicolette Kluijver en Edson da Graça presenteren het programma, Camille Vanuxem is de verslaggever.")
f.para("De kandidaten slapen buiten en moeten alles zelf doen: vuur maken, eten zoeken, proeven winnen. Wie een proef verliest, kan naar huis worden gestemd. Wie het langst blijft, wint de expeditie. Het seizoen begon op zondag 1 november — en elke week wordt het spel harder. Zondag 29 november is er een nieuwe aflevering.")
f.para("Zondagavond is ook de avond van de surprises: over zes dagen is het pakjesavond, op zaterdag 5 december. Jongeren maken een surprise voor een vriend of vriendin: een cadeau in een gekke verpakking, met een gedicht erbij. Een surprise maken is ook Nederlands oefenen: schrijf het gedicht in het Nederlands.")
f.para("Een gedicht hoeft niet lang te zijn: vier regels zijn genoeg. Vertel in het gedicht wie het cadeau krijgt, waarom juist die persoon, en wat erin zit — maar verklap de surprise niet te snel. Sinterklaas leest Nederlands, zeggen kinderen — en de redactie ook.")
f.head("JONGEREN EN DE SURPRISE", 25)
f.para("Een surprise is niet alleen voor kleine kinderen. Jongeren maken surprises met een wortel voor het paard, een tekening — of een gedicht van vier regels. Klein of groot, een gedicht op papier is het begin van pakjesavond.")
f.box("ZO KIJK JE ROBINSON", [
    ("1. Kijk zondag om 20:00 uur op RTL 4 (regarder sur RTL 4, dimanche à 20 h 00)", "serif", False, INK, 21, 1.36),
    ("2. Let op de proeven: daar worden de punten verdeeld (regarde les épreuves : c'est là que se gagnent les points)", "serif", False, INK, 21, 1.36),
    ("3. Raad met vrienden wie het langst blijft (devine avec tes amis qui restera le plus longtemps)", "serif", False, INK, 21, 1.36),
    ("4. Schrijf daarna een gedicht voor je surprise (écris ensuite un poème pour ton cadeau déguisé)", "serif", False, INK, 21, 1.36),
])
f.gloss("de surprise cadeau déguisé · de aflevering (un) épisode · het gedicht poème · de verslaggever reporter · de proef épreuve, défi.")  # order: de aflevering moved 2nd — at iw 386.5 the text-order list wraps with '）集。' alone on line 4 (orphan sweep class b); this order wraps 4 clean lines ending '项目、考验。' with （一）集 whole. All senses kept.
f.end_report()

# col 3: facts + en jij + photo (sequential, measured)
ix = COLX[3]
facts = ["Expeditie Robinson: 19 kandidaten; elke zondag 20:00 uur, RTL 4.",
         "34 dagen op een onbewoond eiland in Maleisië; presentatie: Nicolette Kluijver en Edson da Graça.",
         "Pakjesavond is op zaterdag 5 december — nog 6 dagen vanaf zondag 29 november."]
sy3 = 200
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 64
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "JONGEREN IN CIJFERS", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "En jij? Kijk jij zondag naar Expeditie Robinson, of maak je liever een surprise met een gedicht? Schrijf twee zinnen in het Nederlands en stuur ze naar de redactie."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("Le dimanche, tu regardes Expeditie Robinson, ou tu préfères préparer un cadeau déguisé avec un petit poème ? Écris deux phrases en néerlandais et envoie-les.", "sans", False, 20, CW - 44)) * 29 + 20
p.rect(ix, ey3, CW, eh, fill="#f0eee5")
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "EN JIJ?　ET TOI ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(ix + 22, yy3 + 20, "Le dimanche, tu regardes Expeditie Robinson, ou tu préfères préparer un cadeau déguisé avec un petit poème ? Écris deux phrases en néerlandais et envoie-les.", 20, "sans", False, GREY, CW - 44, 1.42)
print("P5 col3 boxes end", ey3 + eh)
iy5 = ey3 + eh + 26
image(p, "strand.jpg", ix, iy5, CW, 250)
cy5 = caption(p, ix, iy5 + 250, CW, "Een tropische baai met palmen — net als het eiland in Maleisië waar Expeditie Robinson wordt opgenomen.",
              "Foto: Elise Iovenko / Unsplash — CC0")
print("P5 col3 ends", cy5)

# ---- P5 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　EXERCICES PAGE 5", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux sont mélangés ; trouve ton numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P5-ex")
e.head("A　BEGRIJPEN", 25)
e.bridge("Lis l'article page 5 et choisis la bonne réponse.")
e.ex("B1", "Choix unique", "B", "Robinson passe chaque dimanche à 20 h 00 sur RTL 4",
     "Expeditie Robinson is elke zondag om... A. 18:00 uur · B. 20:00 uur · C. 12:00 uur", size=20, gap=8)
e.ex("B1", "Choix unique", "A", "19 candidats",
     "Expeditie Robinson heeft ___ kandidaten. A. 19 · B. 34 · C. 88", size=20, gap=8)
e.ex("B1", "Choix unique", "C", "L'émission est tournée sur une île déserte en Malaisie",
     "De kandidaten leven op een eiland in... A. Spanje · B. Grave · C. Maleisië", size=20, gap=8)
e.ex("B1", "Choix unique", "B", "Les candidats passent 34 jours sur l'île",
     "De kandidaten blijven ___ dagen op het eiland. A. 19 · B. 34 · C. 88", size=20, gap=8)
e.ex("B1", "Choix unique", "A", "Un cadeau déguisé contient un poème",
     "Bij een surprise hoort... A. een gedicht · B. een boek · C. een lampion", size=20, gap=8)
e.head("B　WOORDEN UIT DE TEKST", 25)
e.bridge("Complète avec les mots de l'encadré.")
e.para("surprise · gedicht · verslaggever · proef · aflevering · kandidaat", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B1", "Compléter les phrases", "surprise", "surprise = cadeau déguisé (de)",
     "Ik maak een ___ voor mijn vriendin.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter les phrases", "verslaggever", "verslaggever = reporter, mot en de",
     "Camille Vanuxem is de ___ van het programma.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter les phrases", "proef", "proef = épreuve, mot en de",
     "Wie een ___ verliest, kan naar huis gaan.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter les phrases", "gedicht", "gedicht = poème (het)",
     "In vier regels schrijf ik een ___.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter les phrases", "aflevering", "aflevering = épisode",
     "Zondag is er een nieuwe ___ van Robinson.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter les phrases", "kandidaten", "kandidaat, pluriel : kandidaten",
     "Er zijn 19 ___ op het eiland.", instr="Compléter", size=20, gap=8)
e.head("C　DE TOEKOMST MET GAAN", 25)
e.bridge("Parle du futur avec gaan + infinitif.")
e.ex("B1", "Compléter les phrases", "gaat winnen", "gaat winnen = va gagner, simple supposition",
     "Wie ___ (winnen) Expeditie Robinson, denk je?", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter les phrases", "gaan kijken", "wij → gaan + infinitif kijken",
     "Wij ___ (kijken) zondag naar de nieuwe aflevering.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter les phrases", "gaat maken", "zij → gaat maken",
     "Zij ___ (maken) zondag een surprise voor pakjesavond.", instr="Compléter", size=20, gap=8)
e.ex("B1", "Compléter les phrases", "gaan schrijven", "zij (pluriel) → gaan schrijven",
     "De kinderen ___ (schrijven) een gedicht van vier regels.", instr="Compléter", size=20, gap=8)
e.head("D　WAAR OF NIET WAAR?", 25)
e.ex("B1", "Vrai ou faux", "Waar", "Vrai : l'émission a commencé le 1er novembre",
     "Expeditie Robinson begon op 1 november. Waar of niet waar?", instr="Vrai ou faux", size=20, gap=8)
e.ex("B1", "Vrai ou faux", "Niet waar", "Faux : l'émission est tournée en Malaisie",
     "Expeditie Robinson speelt in Spanje. Waar of niet waar?", instr="Vrai ou faux", size=20, gap=8)
e.ex("B2", "Vrai ou faux", "Niet waar", "Faux : quatre vers suffisent pour un poème",
     "Een gedicht voor een surprise moet minstens twintig regels hebben. Waar of niet waar?", instr="Vrai ou faux", size=20, gap=8)
e.end_report()
p.foot(5)
p.save(f"{OUT}/p5-jongeren.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · VERDIEPING (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("VERDIEPING　EN PROFONDEUR", "De Lucerna", "NIVEAU B2　Kopen of zelf maken?　Acheter ou le faire soi-même ?")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1560, tag="P6-main")
f.title("Kopen of zelf maken? Black Friday en pakjesavond", 32)
f.byline("Van de redactie van De Lucerna　Leesniveau: B2")
f.para("Vrijdag 27 november is het Black Friday: winkels geven korting op speelgoed, boeken en elektronica. De acties beginnen vaak al op maandag 23 november — de hele week is het Black Week. Veel mensen kopen dan alvast een cadeau voor pakjesavond, op zaterdag 5 december.")
f.para("Maar is kopen de enige manier? Vroeger kreeg je een cadeau in een doos; nu maken veel families een surprise: het cadeau zit verstopt in iets geks, met een gedicht erbij. Het gedicht is vaak het leukste van de avond — grappig, lief of een beetje plagend.")
f.para("Een surprise maken kost tijd, maar geen geld voor een duur cadeau. Wie koopt, betaalt voor het cadeau — en soms voor de haast. Wie maakt, betaalt met tijd en aandacht. Een cadeau met een gedicht blijft vaak langer hangen dan een cadeau uit de winkel.")
f.para("Let op bij Black Friday: vergelijk de prijs met vorige week. Een korting is pas echt als de oude prijs ook echt was. En denk aan de levertijd: wie online bestelt voor pakjesavond, moet op tijd bestellen.")
f.para("Een traditie leeft als mensen haar blijven vieren. Op straat, in de huiskamer of allebei: de schoen staat klaar als het donker wordt, en het gedicht klinkt op pakjesavond bij elk cadeau.")
f.head("VOOR OF TEGEN KOPEN?", 25)
f.para("Voorstanders van kopen zeggen: zo krijgt iedereen precies wat hij wil, en snel. Tegenstanders zeggen: een surprise met een gedicht is persoonlijker dan een doos uit de winkel. De krant kiest niet: koop of maak — maar schrijf het gedicht in het Nederlands.")
f.gloss("de korting réduction · de surprise cadeau déguisé · het gedicht poème · de levertijd délai de livraison · de traditie tradition.")
f.end_report()

# col 3: OEFENDATA chart + pro/contra box (sequential, measured)
ix = COLX[3]
rows = [
    ("Ik maak zelf een surprise", "42", 168),
    ("Ik koop een cadeau op Black Friday", "31", 124),
    ("Ik koop een cadeaubon", "15", 60),
    ("Nog niets", "12", 48),
]
cap = "OEFENDATA — verzonnen cijfers om mee te oefenen, geen echte enquête. Vraag: wat doe jij voor pakjesavond? (100 jongeren)"
capcn = "Données d'exercice : chiffres inventés, pour s'entraîner seulement, pas une vraie enquête. Question : que feras-tu pour Pakjesavond ? (100 jeunes)"
# W48 fan-out: capcn_w = CW-44 (width scan).
capcn_w = CW - 44
ch = 62 + len(rows) * 58 + 14 + len(wrap(cap, "serif", False, 19, CW - 44)) * 27 + 6 + len(wrap(capcn, "sans", False, 18.5, capcn_w)) * 26 + 18
p.rect(ix, 200, CW, ch, fill=BOX)
yy3 = 216
p.text(ix + 22, yy3 + 26, "DE GRAFIEK　DONNÉES FICTIVES", 21, "sans", True, OLIVE)
yy3 += 58
for lab, val, bw in rows:
    p.text(ix + 22, yy3 + 20, lab, 19.5, "serif", True, INK)
    p.text(ix + CW - 22, yy3 + 20, val, 19.5, "sans", True, OLIVE, anchor="end")
    p.rect(ix + 22, yy3 + 30, bw, 18, fill=OLIVE)
    yy3 += 58
yy3 += 14
yy3 = p.para(ix + 22, yy3 + 19, cap, 19, "serif", False, GREY, CW - 44, 1.36)
yy3 = p.para(ix + 22, yy3 + 18.5, capcn, 18.5, "sans", False, GREY, capcn_w, 1.32) + 6  # W47 fix4 D8: capcn_w, see above
print("P6 chart ends", 200 + ch, "content to", yy3)
by6 = 200 + ch + 26
bt = [
    ("Voor kopen: zo krijgt iedereen precies wat hij wil, en snel.", "serif", False, INK, 21, 1.4),
    ("Tegen kopen: een surprise met een gedicht is persoonlijker.", "serif", False, INK, 21, 1.4),
    ("De krant kiest niet: koop of maak — en schrijf in het Nederlands.", "serif", False, INK, 21, 1.4),
]
bh = 62 + sum(len(wrap(t, "serif", False, 21, CW - 44)) * 29.5 + 8 for t, *_ in bt) + 16 + 30
p.rect(ix, by6, CW, bh, fill="#f0eee5")
yy3 = by6 + 16
p.text(ix + 22, yy3 + 26, "VOOR OF TEGEN?　POUR OU CONTRE", 19, "sans", True, OLIVE)
yy3 += 52
for t, k, b, fl, s, lh in bt:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21, "serif", False, INK, CW - 44, 1.4) + 8
print("P6 col3 ends", by6 + bh)

# ---- P6 exercises ----
ey = 1620
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "OEFENINGEN　EXERCICES PAGE 6", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Réponses page 8　Les niveaux sont mélangés ; trouve ton numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P6-ex")
e.head("A　LEES DE GRAFIEK", 25)
e.bridge("Réponds avec le graphique page 6 (données fictives).")
e.ex("B2", "Compléter les phrases", "42", "42 jeunes font eux-mêmes une surprise",
     "___ van de 100 jongeren maken zelf een surprise.", instr="Compléter", size=21.5, gap=9)
e.ex("B2", "Compléter les phrases", "31", "31 achètent un cadeau le Black Friday",
     "___ jongeren kopen een cadeau op Black Friday.", instr="Compléter", size=21.5, gap=9)
e.ex("B2", "Compléter les phrases", "73", "42 + 31 = 73",
     "Surprise en Black Friday samen: ___ jongeren.", instr="Compléter", size=21.5, gap=9)
e.ex("B2", "Compléter les phrases", "15", "15 achètent une carte cadeau",
     "___ jongeren kopen een cadeaubon.", instr="Compléter", size=21.5, gap=9)
e.ex("B2", "Compléter les phrases", "100", "Le graphique compte 100 personnes en tout : 42+31+15+12",
     "De grafiek telt in totaal ___ jongeren.", instr="Compléter", size=21.5, gap=9)
e.head("B　BEGRIJPEN", 25)
e.bridge("Lis l'article page 6 et choisis la bonne réponse.")
e.ex("B2", "Choix unique", "B", "Le Black Friday tombe vendredi 27 novembre",
     "Black Friday is op... A. maandag 23 november · B. vrijdag 27 november · C. zaterdag 5 december", size=21.5, gap=9)
e.ex("B2", "Choix unique", "B", "Une surprise est un cadeau caché dans un emballage bizarre",
     "Een surprise is een cadeau... A. in een doos van de winkel · B. verstopt in iets geks · C. zonder gedicht", size=21.5, gap=9)
e.ex("B2", "Choix unique", "C", "Le journal de Sinterklaas est tous les jours à 18 h 00",
     "Het Sinterklaasjournaal is elke dag om... A. 12:00 uur · B. 20:00 uur · C. 18:00 uur", size=21.5, gap=9)
e.ex("B2", "Choix unique", "B", "Une tradition vit quand les gens continuent de la fêter",
     "Een traditie leeft als... A. ze oud is · B. mensen haar blijven vieren · C. ze op televisie is", size=21.5, gap=9)
e.ex("B2", "Choix unique", "A", "Qui commande en ligne un cadeau pour Pakjesavond doit commander à temps",
     "Wie online bestelt voor pakjesavond, moet... A. op tijd bestellen · B. nooit bestellen · C. alleen op zondag bestellen", size=21.5, gap=9)
e.head("C　WOORDEN", 25)
e.bridge("Complète avec les mots de l'encadré.")
e.para("korting · surprise · gedicht · kopen", 20, "sans", True, OLIVE, 1.35, 6)
e.ex("B2", "Compléter les phrases", "korting", "korting = réduction",
     "Op Black Friday is er ___ in de winkels.", instr="Compléter", size=21.5, gap=9)
e.ex("B2", "Compléter les phrases", "surprise", "surprise = cadeau déguisé (de)",
     "Het cadeau zit verstopt in een ___.", instr="Compléter", size=21.5, gap=9)
e.ex("B2", "Compléter les phrases", "gedicht", "gedicht = poème (het)",
     "Bij het cadeau hoort een ___ van vier regels.", instr="Compléter", size=21.5, gap=9)
e.ex("B2", "Compléter les phrases", "kopen", "kopen = acheter",
     "Veel mensen ___ (kopen) hun cadeau op Black Friday.", instr="Compléter", size=21.5, gap=9)
e.head("D　MAAK DE ZINNEN", 25)
e.bridge("Mets les mots dans le bon ordre pour faire des phrases.")
e.ex("B2", "Faire des phrases", "Black Friday is op vrijdag 27 november.", "Sujet + verbe + temps",
     "black friday / is / op vrijdag 27 november → ___", instr="Former la phrase", size=21.5, gap=9)
e.ex("B2", "Faire des phrases", "Veel mensen kopen een cadeau voor pakjesavond.", "Sujet + verbe + objet + but",
     "veel mensen / kopen / een cadeau / voor pakjesavond → ___", instr="Former la phrase", size=21.5, gap=9)
e.ex("B2", "Faire des phrases", "Een traditie leeft als mensen haar blijven vieren.", "La proposition en als vient en dernier",
     "een traditie / leeft / als mensen haar blijven vieren → ___", instr="Former la phrase", size=21.5, gap=9)
e.ex("B2", "Faire des phrases", "De schoen staat klaar als het donker wordt.", "Sujet + verbe + proposition de temps",
     "de schoen / staat klaar / als het donker wordt → ___", instr="Former la phrase", size=21.5, gap=9)
e.end_report()
p.foot(6)
p.save(f"{OUT}/p6-verdieping.svg")
print("P6 saved, exercises so far:", len(REG))
