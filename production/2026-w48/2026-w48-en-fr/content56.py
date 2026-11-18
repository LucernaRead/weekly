# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P5 · YOUTH (B1) =================
CURPAGE[0] = 5
p = BSPage4()
p.band("YOUTH　Jeunesse", "The Lucerna", "LEVEL B1　Into the jungle　Dans la jungle")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P5-main")
f.title("Into the Jungle: Eleven Campmates, Three Weeks", 32)
f.byline("By The Lucerna newsroom　Reading level: B1")
f.para("On Monday, November 16, at 9 p.m., eleven famous faces walk into the Australian jungle. “I'm a Celebrity... Get Me Out of Here!” is back on ITV1 — and it will be on every night for about three weeks. Ant and Dec are back too, live from the camp near Murwillumbah in New South Wales.")
f.para("Who is in the camp? Wayne Rooney, the former England captain, leads the line-up. Joanna Page, who plays Stacey in “Gavin & Stacey”, is there. So is Ade Adepitan, the Paralympic medallist and television presenter — the first wheelchair user ever to take part in the show. ITV has changed the camp for him: the paths and the trials are built so a wheelchair can use them.")
f.para("The other eight are AJ Odudu, the Big Brother presenter; Ricky Wilson, the Kaiser Chiefs singer; Sharky, the YouTuber from the Beta Squad; Chloe Burrows, from Love Island; Claire Sweeney, the actress; Jack Skipper, the comedian; Leomie Anderson, the model; and Mariella Frostrup, the broadcaster. Eleven campmates — and more may arrive later. Late arrivals are a tradition on this show.")
f.para("What do they do in the jungle? They live together, cook together, and take Bushtucker Trials — the challenges that win food for the camp. Each star is a meal: win ten stars, and the camp eats ten meals. The public votes, and the last one standing is the King or Queen of the Jungle.")
f.para("In the jungle, a star is a meal. That is the sentence to remember — and the reason the trials matter. A star is not a prize for the wall. It is dinner.")
f.para("Why does Britain watch? Because the jungle is honest television: famous people, no make-up, no phones, and rice and beans for dinner. And because the launch is a national moment: the show usually starts on a Sunday, but this year it starts on a Monday — because England played Spain in the Nations League on Sunday, November 15.")
f.box("THE CAMP IN NUMBERS　Le camp", [
    ("11 — campmates on the first night. 3 — weeks in the jungle, about. 1 — first wheelchair user in the show's history.", "serif", False, INK, 21.5, 1.4),
], tsize=20.5)
f.para("If you want to practise jungle English, try this: watch one trial, and say what happened in three English sentences. “He ate the bug. He won five stars. The camp eats tonight.” Three sentences — and a whole evening of practice.", 23.5)
f.gloss("Explication | a campmate = campeur · a trial = épreuve · a star = étoile (= un repas) · the public = public")
f.head("A　COMPREHENSION", 25)
f.bridge("Lisez l'article de la page 5 et choisissez la bonne réponse.")
f.ex("B1", "Choix multiple", "B", "La jungle commence le 16 novembre à 21 h",
     "“I'm a Celebrity” starts on... A. Sun, Nov 15 · B. Mon, Nov 16, 9 p.m. · C. Fri, Nov 20", size=22)
f.ex("B1", "Choix multiple", "A", "Le premier participant en fauteuil roulant est Ade Adepitan",
     "The first wheelchair user in the show is... A. Ade Adepitan · B. Wayne Rooney · C. Ricky Wilson", size=22)
f.ex("B1", "Choix multiple", "C", "Le camp se trouve en Nouvelle-Galles du Sud",
     "The camp is near... A. Sydney · B. Perth · C. Murwillumbah, New South Wales", size=22)
f.ex("B1", "Choix multiple", "B", "Onze campeurs la première nuit",
     "How many campmates on the first night? A. 8 · B. 11 · C. 12", size=22)
f.ex("B1", "Choix multiple", "A", "Une étoile, c'est un repas",
     "A star in a trial means... A. one meal for the camp · B. one vote · C. one night", size=22)
f.ex("B1", "Choix multiple", "C", "Un jour plus tard à cause du match de l'Angleterre",
     "The show starts a day late because... A. of the rain · B. of the film · C. England played Spain on Sunday", size=22)
f.head("B　SENTENCES", 25)
f.bridge("Complétez la phrase avec le mot donné.")
f.ex("B1", "Compléter", "jungle", "jungle = la jungle",
     "Eleven famous faces walk into the ___.", instr="Complétez")
f.ex("B1", "Compléter", "stars", "star = étoile",
     "Win ten ___, and the camp eats ten meals.", instr="Complétez")
f.ex("A2", "Compléter", "vote", "vote = voter",
     "The public ___ for the King or Queen of the Jungle.", instr="Complétez")
f.ex("A2", "Compléter", "arrive", "arrive = arriver",
     "More campmates may ___ later.", instr="Complétez")
f.head("C　THE WORDS", 25)
f.match_set("B1", "Appariement",
            ["a campmate", "a trial", "a star", "the public"],
            ["the people who watch and vote",
             "a person who lives with you in the jungle camp",
             "a challenge that wins food",
             "one meal, won in a trial"],
            ["b", "c", "d", "a"],
            ["campmate = campeur b", "trial = épreuve c", "star = étoile d", "public = public a"],
            instr="Associez")
f.head("D　PRESENT CONTINUOUS", 25)
f.bridge("Réécrivez au présent continu (une action en cours).")
f.ex("B1", "Transformation", "The campmates are living in the jungle.", "live → are living",
     "The campmates (live) in the jungle. → ___", instr="Réécrivez")
f.ex("B1", "Transformation", "Ant and Dec are presenting the show.", "present → are presenting",
     "Ant and Dec (present) the show. → ___", instr="Réécrivez")
f.ex("B1", "Transformation", "The public is voting every night.", "vote → is voting",
     "The public (vote) every night. → ___", instr="Réécrivez")
f.ex("B1", "Transformation", "They are cooking rice for the camp.", "cook → are cooking",
     "They (cook) rice for the camp. → ___", instr="Réécrivez")
f.end_report()

# col 3: image + side flow
ix = COLX[3]
image(p, "tiger.jpg", ix, 200, CW, 470)
cy5 = caption(p, ix, 670, CW, "A tiger in a painted jungle: Henri Rousseau's “Surprised!” (1891). The real jungle is on television every night — and the campmates are in it.",
              "Henri Rousseau — public domain, via Wikimedia Commons")
v5 = Flow(p, [(ix, CW)], int(cy5) + 18, 2560, tag="P5-col3")
v5.box("SPEAK UP IN THE JUNGLE　La jungle", [
    ("“I'm a Celebrity — get me out of here!” “Ten stars!” “The camp eats tonight!” — three sentences for three weeks. Learn them, and Monday night in English is yours.", "serif", False, INK, 21.5, 1.42),
], tsize=19)
v5.head("THE TRIALS", 25)
v5.para("A trial is a test: eat it, hold it, find it. The stars are counted in public, and the camp watches every one. The worst trial is the one with no stars at all.", 22)
v5.bridge("Les épreuves | Manger, tenir, trouver — les étoiles sont comptées devant tout le monde, le camp regarde.")
v5.head("AFTER THE JUNGLE", 25)
v5.para("After three weeks, one campmate is crowned King or Queen of the Jungle. The others go home — to showers, to phones, and to real food. The jungle stays in Australia. The stories come home with them.", 22)
v5.end_report()
p.foot(5)
p.save(f"{OUT}/p5-youth.svg")
print("P5 saved, exercises so far:", len(REG))

# ================= P6 · DEEP READ (B2) =================
CURPAGE[0] = 6
p = BSPage4()
p.band("DEEP READ　En profondeur", "The Lucerna", "LEVEL B2　The Budget　Le budget")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 2560, tag="P6-main")
f.title("The Budget and Your Winter Bills", 32)
f.byline("By The Lucerna newsroom　Reading level: B2")
f.para("On Wednesday, October 28, the Chancellor of the Exchequer, John Healey, stood up in the House of Commons and read the Budget. It was his first Budget — and the first Budget of the new Prime Minister, Andy Burnham. The slogan was “Breathing Space now, Hope for the Future”. In plain English: help now, hope later.")
f.para("What is a budget? It is the government's plan for the year: how much money it will take in tax, and how much it will spend. A budget is a plan, not a present. The money has to come from somewhere — and this Budget says it will not come from higher taxes on working people. That promise was in the government's 2024 manifesto, and the Chancellor says he will keep it.")
f.para("So what changes for you? Three things this winter. First, £100 for energy: households in Council Tax bands A to D in England get a £100 Household Energy Payment this winter. Second, the 5p cut in fuel duty — the tax on petrol and diesel — runs until July 2027. Third, the VAT cut on electricity at home runs until July 2027 too. A hundred pounds does not buy a winter — but it buys a warmer one.")
f.para("What else? The Budget also raises money in other places: a temporary 3% rise in the tax on the profits of banks and building societies, for fifteen months from January 2027. And the Finance Bill — the law that turns the Budget into rules — was introduced in Parliament on November 3.")
f.para("What happens next? The Budget is not one day. The Welsh Government publishes its draft budget on November 17. The Scottish Parliament sets its tax rates on December 3. Parliament debates the Finance Bill, line by line. And the help arrives in the winter — when the bills arrive too.")
f.para("A note on numbers in this issue: this paper prints the Budget of October 28, and says so. The numbers are the ones the Chancellor read to the House of Commons. When the Finance Bill becomes law, VOL.6 will report what changed.")
f.box("A PRACTICE BILL　Une facture", [
    ("Your winter bill: electricity £120 a month · gas £90 a month. The £100 payment covers most of one month of electricity. The numbers are practice numbers — they teach how to read a bill, not what you will pay.", "serif", False, INK, 21.5, 1.4),
], tsize=20.5)
f.para("This issue went to press on Monday, November 16, 2026. The Welsh draft budget comes out on Tuesday, November 17 — one day after press time. VOL.6 will carry the Welsh numbers.", 23.5)
f.gloss("Explication | a budget = budget · a manifesto = programme électoral · fuel duty = taxe sur le carburant · a bill = facture ; projet de loi.")
# practice chart
f.head("READ THE CHART　Graphique", 25)
f.para("How big was the help? The chart is the Budget of October 28 — not a prediction.", 22)
for lab in ["Budget day: Wednesday, October 28, 2026",
            "Energy payment: £100, Council Tax bands A–D, England",
            "Fuel duty cut: 5p a litre, until July 2027",
            "VAT cut on home electricity: until July 2027",
            "Bank tax rise: 3%, fifteen months from January 2027",
            "Next dates: Wales November 17 · Scotland December 3"]:
    f.para(lab, 22, "serif", True, OLIVE, 1.3, 2)
f.head("A　CHART READING", 25)
f.bridge("Lis le tableau du budget ci-dessus et choisis la bonne réponse.")
f.ex("B2", "Lecture du graphique", "B", "Le budget a été présenté le 28 octobre",
     "The Budget was read on... A. Nov 16 · B. Wed, Oct 28 · C. Dec 3", size=22)
f.ex("B2", "Lecture du graphique", "A", "Aide énergie : 100 livres",
     "The energy payment is... A. £100 · B. £5 · C. £1,000", size=22)
f.ex("B2", "Lecture du graphique", "C", "La baisse de la taxe sur le carburant court jusqu'en juillet 2027",
     "The fuel duty cut runs until... A. Nov 2026 · B. Jan 2027 · C. July 2027", size=22)
f.ex("B2", "Lecture du graphique", "B", "La taxe bancaire dure 15 mois",
     "The bank tax rise lasts... A. 3 months · B. 15 months · C. 3 years", size=22)
f.ex("B2", "Lecture du graphique", "A", "Le projet de budget gallois, le 17 novembre",
     "Wales publishes its draft budget on... A. November 17 · B. November 3 · C. December 3", size=22)
f.ex("B2", "Lecture du graphique", "C", "L'Écosse fixe ses taux d'imposition le 3 décembre",
     "Scotland sets its tax rates on... A. Nov 17 · B. Oct 28 · C. Dec 3", size=22)
f.head("B　COMPREHENSION", 25)
f.bridge("Lisez l'article de la page 6 et choisissez la bonne réponse.")
f.ex("B2", "Choix multiple", "B", "Un budget est un plan pour l'année",
     "A budget is... A. a present · B. a plan for the year · C. a bank", size=22)
f.ex("B2", "Choix multiple", "A", "Pas de hausse d'impôts pour les travailleurs",
     "The Chancellor says taxes on working people will... A. not rise · B. rise a lot · C. fall to zero", size=22)
f.ex("B2", "Choix multiple", "C", "Aide réservée à l'Angleterre, tranches A–D",
     "The £100 payment is for... A. shops · B. every home in the UK · C. homes in bands A–D in England", size=22)
f.ex("B2", "Choix multiple", "B", "Le projet de loi de finances a été déposé le 3 novembre",
     "The Finance Bill was introduced on... A. Oct 28 · B. Nov 3 · C. Dec 3", size=22)
f.ex("B2", "Choix multiple", "A", "Devise : du répit maintenant, de l'espoir pour l'avenir",
     "The Budget's slogan is... A. “Breathing Space now, Hope for the Future” · B. “Black November” · C. “Don't give up on giving”", size=22)
f.ex("B2", "Choix multiple", "C", "VOL.6 racontera ce qui change quand le projet de loi deviendra loi",
     "What will VOL.6 report? A. the 2024 sales · B. the jungle final · C. what changed when the Bill becomes law", size=22)
f.head("C　SENTENCES", 25)
f.bridge("Complétez la phrase avec le mot donné.")
f.ex("B2", "Compléter", "budget", "budget = budget",
     "The ___ is the government's plan for the year.", instr="Complétez")
f.ex("B2", "Compléter", "keep", "keep = tenir",
     "The Chancellor says he will ___ his promise.", instr="Complétez")
f.ex("B2", "Compléter", "until", "until = jusqu'à",
     "The fuel duty cut runs ___ July 2027.", instr="Complétez")
f.ex("B1", "Compléter", "debates", "debate, 3e personne : debates",
     "Parliament ___ the Finance Bill, line by line.", instr="Complétez")
f.ex("B1", "Compléter", "arrives", "arrive, 3e personne : arrives",
     "The help ___ in the winter.", instr="Complétez")
f.ex("B1", "Compléter", "raises", "raise, 3e personne : raises",
     "The Budget ___ money from the banks.", instr="Complétez")
f.end_report()

# col 3: terms box (no photo on this page; the chart carries it)
ix = COLX[3]
v6 = Flow(p, [(ix, CW)], 200, 2560, tag="P6-col3")
v6.box("THREE WINTER HELPS　Trois aides", [
    ("£100 energy payment · 5p fuel duty cut · VAT cut on home electricity. All three run this winter.", "serif", False, INK, 21.5, 1.42),
], tsize=20.5)
v6.head("A PLAN, NOT A PRESENT", 25)
v6.para("A budget is a plan, not a present. Learn the plan, and the winter makes sense.", 22)
v6.bridge("Un plan, pas un cadeau | Un budget est un plan, pas un cadeau — comprends le plan, et l'hiver devient clair.")
v6.head("WHO PAYS?", 25)
v6.para("Every budget has two sides: who gets help, and who pays. This Budget helps homes with their bills — and asks the banks to pay a little more, for fifteen months.", 22)
v6.bridge("Qui est aidé, qui paie ? | Chaque budget a deux faces : qui reçoit de l'aide, et qui paie.")
v6.end_report()
p.foot(6)
p.save(f"{OUT}/p6-deep.svg")
print("P6 saved, exercises so far:", len(REG))
