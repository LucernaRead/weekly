# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　EXERCICES ET RÉPONSES", "La Lucerna", "Page 8　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Choix multiple", "A", "Le Nouvel An sur la place est le jeudi 31 décembre",
     "Il Capodanno in piazza è giovedì ___ dicembre. (A. 31 · B. 30)", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "La Rai retransmet depuis Palerme",
     "La Rai trasmette da ___. (A. Palermo · B. Alghero)", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "À Milan, il y a 20 000 places",
     "A Milano i posti in piazza sono ___. (A. 20.000 · B. 2.000)", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "La descente de Bormio est le 28 décembre",
     "La discesa libera di Bormio è il ___ dicembre. (A. 28 · B. 29)", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "Le Nouvel An est le vendredi 1er janvier",
     "Capodanno è venerdì ___ gennaio. (A. 1 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "B", "Les Campioni de Sanremo 2027 sont 25",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "Le cenone classique coûte 57,78 euros",
     "Il cenone classico costa ___ euro. (A. 57,78 · B. 33,27)", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "Trois films nouveaux sortent le 1er janvier",
     "Tre film nuovi escono il ___ gennaio. (A. 1 · B. 31)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Choix multiple", "B", "L'Épiphanie est le mercredi 6 janvier",
     "L'Epifania è... A. venerdì 1 gennaio · B. mercoledì 6 gennaio · C. sabato 2 gennaio", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "A", "Sanremo 2027 a lieu du 16 au 20 février",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 dicembre · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "A", "91 % des partants des fêtes restent en Italie",
     "Di chi parte per tutte le feste, resta in Italia... A. il 91% · B. il 33,5% · C. il 27,3%", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "B", "Les quarts de la Coppa Italia sont les 29 et 30 décembre",
     "I quarti di Coppa Italia di pallavolo sono... A. il 2 e 3 gennaio · B. il 29 e 30 dicembre · C. il 6 e 7 febbraio", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "B", "La manovra doit être approuvée d'ici le 31 décembre",
     "La manovra deve essere approvata entro... A. il 28 dicembre · B. il 31 dicembre · C. il 6 gennaio", size=15.5, gap=1)
f.ex("B2", "Choix multiple", "B", "«Il governo propone» n'est pas encore une loi",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "B", "Le concert de la Fenice du 1er janvier est à 11 h 15",
     "Il concerto della Fenice del 1 gennaio è... A. alle 16 · B. alle 11.15 · C. alle 20", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "La Serie A reprend le samedi 2 janvier",
     "La Serie A riprende... A. sabato 2 gennaio · B. giovedì 31 dicembre · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Palermo: giovedì 31 dicembre va in piazza Ruggero Settimo per lo spettacolo Rai con sua sorella. Marco vive a Milano: giovedì sera resta a casa per il cenone con i genitori, lenticchie e cotechino. Venerdì 1 gennaio Giulia guarda il concerto della Fenice in televisione, Marco va al cinema a vedere «Angry Birds 3». Sabato 2 gennaio Giulia guarda Cagliari–Genoa, Marco prepara la calza per la Befana.", 16.5, lh=1.3, split=False)
f.ex("A2", "Choix multiple", "B", "Giulia va sur la place à Palerme",
     "Chi va in piazza la notte di Capodanno? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "A", "Marco, jeudi soir, reste à la maison pour le cenone",
     "Marco, giovedì sera, resta... A. a casa per il cenone · B. in piazza a Palermo · C. al cinema", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "A", "La Befana est le 6 janvier",
     "La Befana è mercoledì... A. 6 gennaio · B. 1 gennaio · C. 2 gennaio", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "A", "Le meilleur titre est «Una settimana di Capodanno»",
     "Il titolo migliore è... A. «Una settimana di Capodanno» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Forme des phrases", "Giovedì è il 31 dicembre.", "Le jour de la semaine vient en premier",
     "giovedì / è / il 31 dicembre → ___", instr="Forme des phrases", size=15.5, gap=1)
f.ex("B1", "Forme des phrases", "Il concerto è giovedì.", "Sujet + verbe + jour",
     "il concerto / è / giovedì → ___", instr="Forme des phrases", size=15.5, gap=1)
f.ex("B1", "Forme des phrases", "A che ora è il brindisi?", "La question commence par «a che ora»",
     "a che ora / è / il brindisi / ? → ___", instr="Forme des phrases", size=15.5, gap=1)
f.ex("B1", "Forme des phrases", "La Serie A riprende sabato.", "Sujet + verbe + jour",
     "la Serie A / riprende / sabato → ___", instr="Forme des phrases", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Trouve l'erreur", "Giovedì", "Le 31 décembre 2026 est un jeudi, pas un vendredi",
     "«Capodanno è venerdì 31 dicembre.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("A2", "Trouve l'erreur", "La manovra", "«manovra» est féminin : la manovra",
     "«Il manovra è legge.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("B1", "Trouve l'erreur", "2 gennaio", "La Serie A reprend le 2 janvier, pas le 31 décembre",
     "«La Serie A riprende il 31 dicembre.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("B2", "Trouve l'erreur", "25", "Les Campioni de Sanremo sont 25, pas 24",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Associe les mots",
            ["il brindisi", "il cenone", "il ponte", "l'esercizio provvisorio"],
            ["deux jours de congé, six jours à la maison",
             "à minuit, on lève son verre",
             "l'État dépense un douzième par mois",
             "le grand dîner du 31 décembre"],
            ["b", "d", "a", "c"],
            ["brindisi = un verre à minuit (b)", "cenone = dîner du 31 décembre (d)",
             "ponte = congé entre deux fêtes (a)", "esercizio provvisorio = un douzième (c)"],
            instr="Associe à la définition")
f.head("G　DIALOGO IN PIAZZA", 22, OLIVE, 5)
f.ex("B1", "Choix multiple", "A", "prenotazione = la place réservée",
     "— Per Milano serve la ___ gratuita. (A. prenotazione · B. lenticchia)", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "a mezzanotte = l'heure du brindisi",
     "— Il brindisi è ___. (A. a mezzanotte · B. a tre euro)", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "B", "quanto costa? = le prix",
     "— Quanto ___ il cenone classico? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "pagare con carta = payer par carte",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "La fête sur la place est le 31 décembre",
     "— La festa in piazza è il ___ dicembre. (A. 31 · B. 25)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Giovedì 31 dicembre festeggio il Capodanno in piazza con i miei amici. "
          "La sera comincia con il cenone a casa di mia sorella: lenticchie, cotechino e un dolce. "
          "Alle undici andiamo in piazza per il concerto: c'è tanta gente e la musica è bellissima. "
          "A mezzanotte facciamo il conto alla rovescia e brindiamo con lo spumante: «Buon anno!» "
          "Il mio proposito per il 2027 è semplice: leggere un libro in italiano ogni mese. "
          "Il primo gennaio dormo fino a tardi e guardo il concerto della Fenice in televisione.")
NWORDS = len(MODELO.split())
f.bridge(f"Rédaction (pas de réponse unique) ; le texte modèle ({NWORDS} mots) est ci-dessous.")
f.ex("B1", "Rédaction", "(sujet libre, texte modèle ci-dessous)", f"Texte modèle dans l'encadré H ({NWORDS} mots)",
     "«La mia notte di Capodanno» Scrivi 80–100 parole: la cena, la piazza, il tuo proposito.", instr="Écris", size=15.5, gap=1)
f.para("Texte modèle : " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Écrire et lire une lettre : la rédaction est le dernier exercice de la semaine.",
            "Photo : Johannes Vermeer — Wikimedia Commons, domaine public")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　RÉPONSES — page par page", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Chaque réponse avec une courte note · ✓ = rédaction", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGE {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Rédaction":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13, lh=1.14, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-valutazione.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
