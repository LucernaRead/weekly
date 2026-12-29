# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　ÉVALUATION ET RÉPONSES", "La Lucerna", "La grande épreuve de la semaine + toutes les réponses")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Choisis la réponse", "A", "L'Épiphanie est le mercredi 6 janvier",
     "L'Epifania è mercoledì ___ gennaio. (A. 6 · B. 5)", size=15.5, gap=1)
f.ex("B1", "Choisis la réponse", "A", "La Festa Nazionale della Befana est à Urbania",
     "La Festa Nazionale della Befana è a ___. (A. Urbania · B. Milano)", size=15.5, gap=1)
f.ex("B1", "Choisis la réponse", "A", "Le premier prix de la Lotteria est de 5 millions",
     "Il primo premio della Lotteria è di ___ milioni. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "Choisis la réponse", "A", "Les soldes commencent le 5 janvier",
     "I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Choisis la réponse", "A", "On rentre à l'école le jeudi 7 janvier",
     "Si torna a scuola giovedì ___ gennaio. (A. 7 · B. 6)", size=15.5, gap=1)
f.ex("B1", "Choisis la réponse", "B", "Les Campioni de Sanremo 2027 sont 25",
     "I Campioni di Sanremo 2027 sono ___. (A. 24 · B. 25)", size=15.5, gap=1)
f.ex("B1", "Choisis la réponse", "A", "Le billet de la Lotteria coûte 5 euros",
     "Un biglietto della Lotteria costa ___ euro. (A. 5 · B. 50)", size=15.5, gap=1)
f.ex("B1", "Choisis la réponse", "A", "« Cambiare l'acqua ai fiori » sort le 5 janvier",
     "«Cambiare l'acqua ai fiori» esce il ___ gennaio. (A. 5 · B. 13)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Choisis la réponse", "B", "L'Épiphanie est le mercredi 6 janvier",
     "L'Epifania è... A. martedì 5 gennaio · B. mercoledì 6 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("A2", "Choisis la réponse", "A", "Sanremo 2027 se tient du 16 au 20 février",
     "Sanremo 2027 si tiene... A. dal 16 al 20 febbraio · B. dal 6 al 10 gennaio · C. dal 24 al 28 novembre", size=15.5, gap=1)
f.ex("A2", "Choisis la réponse", "A", "Le prix précédent est le plus bas des 30 derniers jours",
     "Il prezzo «prima» ai saldi è... A. il più basso degli ultimi 30 giorni · B. il più alto · C. inventato", size=15.5, gap=1)
f.ex("B1", "Choisis la réponse", "B", "Juventus–Torino est le 6 janvier à 12.30",
     "Il derby Juventus–Torino è... A. il 5 gennaio · B. il 6 gennaio · C. il 10 gennaio", size=15.5, gap=1)
f.ex("B1", "Choisis la réponse", "B", "La descente en Val di Fassa est le samedi 9 janvier",
     "La discesa libera femminile in Val di Fassa è... A. domenica 10 gennaio · B. sabato 9 gennaio · C. giovedì 7 gennaio", size=15.5, gap=1)
f.ex("B2", "Choisis la réponse", "B", "« Il governo propone » n'est pas encore une loi",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Choisis la réponse", "B", "De Martino présente Sanremo pour la première fois",
     "Stefano De Martino conduce Sanremo... A. da dieci anni · B. per la prima volta · C. mai", size=15.5, gap=1)
f.ex("B1", "Choisis la réponse", "A", "Inter–Juventus est le dimanche 10 janvier",
     "Inter–Juventus si gioca... A. domenica 10 gennaio · B. sabato 9 gennaio · C. mercoledì 6 gennaio", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Giulia vive a Urbania: martedì 5 gennaio va in piazza per la Festa della Befana e guarda la vecchina che scende dalla torre. Marco vive a Milano: mercoledì 6 gennaio guarda il Corteo dei Re Magi con i genitori. Giovedì 7 gennaio Giulia torna a scuola, Marco comincia a studiare per un esame all'università. Domenica 10 gennaio i due guardano Inter–Juventus in televisione.", 16.5, lh=1.3, split=False)
f.ex("A2", "Choisis la réponse", "B", "Giulia regarde la Befana qui descend de la tour",
     "Chi guarda la Befana che scende dalla torre? A. Marco · B. Giulia · C. i due", size=15.5, gap=1)
f.ex("A2", "Choisis la réponse", "A", "Marco regarde le Corteo dei Re Magi à Milan",
     "Marco, mercoledì 6 gennaio, guarda... A. il Corteo dei Re Magi · B. la regata a Venezia · C. un film", size=15.5, gap=1)
f.ex("A2", "Choisis la réponse", "A", "La Befana est le 6 janvier",
     "La Befana è mercoledì... A. 6 gennaio · B. 5 gennaio · C. 7 gennaio", size=15.5, gap=1)
f.ex("A2", "Choisis la réponse", "A", "Le meilleur titre est « Una settimana di Epifania »",
     "Il titolo migliore è... A. «Una settimana di Epifania» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Réordonne", "Mercoledì è il 6 gennaio.", "Le jour de la semaine vient en premier",
     "mercoledì / è / il 6 gennaio → ___", instr="Réordonne", size=15.5, gap=1)
f.ex("B1", "Réordonne", "Il corteo è mercoledì.", "Sujet + verbe + jour",
     "il corteo / è / mercoledì → ___", instr="Réordonne", size=15.5, gap=1)
f.ex("B1", "Réordonne", "A che ora è l'estrazione?", "La question commence par « a che ora »",
     "a che ora / è / l'estrazione / ? → ___", instr="Réordonne", size=15.5, gap=1)
f.ex("B1", "Réordonne", "I saldi cominciano martedì.", "Sujet + verbe + jour",
     "i saldi / cominciano / martedì → ___", instr="Réordonne", size=15.5, gap=1)
f.head("E　TROVA L'ERRORE", 22, OLIVE, 5)
f.ex("A2", "Trouve l'erreur", "Mercoledì", "Le 6 janvier 2027 est un mercredi, pas un jeudi",
     "«L'Epifania è giovedì 6 gennaio.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("A2", "Trouve l'erreur", "5 gennaio", "Les soldes commencent le 5 janvier, pas le 6",
     "«I saldi cominciano il 6 gennaio.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("B1", "Trouve l'erreur", "7 gennaio", "On rentre à l'école le 7 janvier, pas le 6",
     "«Si torna a scuola il 6 gennaio.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.ex("B2", "Trouve l'erreur", "25", "Les Campioni de Sanremo sont 25, pas 24",
     "«I Campioni di Sanremo sono 24.» L'errore è: ___", instr="Corrige", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Associe",
            ["la calza", "il cartellino", "il derby", "l'imponibile"],
            ["le match entre deux équipes de la même ville",
             "la chaussette de friandises de la Befana",
             "la base sur laquelle on calcule l'impôt",
             "la petite étiquette avec le prix"],
            ["b", "d", "a", "c"],
            ["calza = friandises de la Befana (b)", "cartellino = étiquette avec le prix (d)",
             "derby = même ville (a)", "imponibile = base de l'impôt (c)"],
            instr="Associe les mots")
f.head("G　DIALOGO AI SALDI", 22, OLIVE, 5)
f.ex("B1", "Choisis la réponse", "A", "taglia = la taille du vêtement",
     "— Scusi, avete la ___ M di questo cappotto? (A. taglia · B. calza)", size=15.5, gap=1)
f.ex("B1", "Choisis la réponse", "A", "sconto = la réduction du prix",
     "— Che ___ c'è su questo capo? (A. sconto · B. derby)", size=15.5, gap=1)
f.ex("B1", "Choisis la réponse", "B", "quanto costa? = combien ça coûte ?",
     "— Quanto ___ questo cappotto? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Choisis la réponse", "A", "pagare con carta = payer par carte",
     "— Pago con ___. (A. carta · B. carbone)", size=15.5, gap=1)
f.ex("B1", "Choisis la réponse", "A", "Les soldes commencent le 5 janvier",
     "— I saldi cominciano il ___ gennaio. (A. 5 · B. 6)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Mercoledì 6 gennaio è l'Epifania, la festa della Befana. "
          "La mattina trovo la calza con i dolci vicino alla finestra: cioccolato, caramelle e un pezzo di carbone di zucchero. "
          "Poi vado in centro con la mia famiglia per guardare il corteo dei Re Magi: ci sono costumi belli e tanta gente. "
          "Il pomeriggio andiamo al cinema a vedere un film nuovo. "
          "La sera guardiamo la Lotteria Italia in televisione, ma il nostro biglietto non vince. "
          "Giovedì si torna a scuola: le feste sono finite, ma gennaio è appena cominciato.")
NWORDS = len(MODELO.split())
f.bridge(f"Sujet d'écriture (sans une seule bonne réponse) ; le texte modèle ({NWORDS} mots) est ci-dessous.")
f.ex("B1", "Écriture", "(sujet ouvert, texte modèle ci-dessous)", f"Texte modèle dans l'encadré H ({NWORDS} mots)",
     "«La mia Epifania» Scrivi 80–100 parole: la calza, la piazza, la sera.", instr="Écris", size=15.5, gap=1)
f.para("Texte modèle : " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Écrire et lire une lettre : l'écriture est le dernier exercice de la semaine.",
            "Photo : Johannes Vermeer — Wikimedia Commons, domaine public")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　RÉPONSES — page par page, retrouve-les par leur numéro", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Chaque réponse avec une courte note · ✓ = sujet d'écriture", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGE {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Écriture":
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
