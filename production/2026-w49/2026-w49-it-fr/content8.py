# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · VALUTAZIONE E RISPOSTE =================
CURPAGE[0] = 8
p = BSPage4()
p.band("VALUTAZIONE E RISPOSTE　EXERCICES ET RÉPONSES", "La Lucerna", "Page 8　La grande prova della settimana + tutte le risposte")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1332, tag="P8-ex")
f.head("A　COMPLETA LA CRONACA", 22, OLIVE, 5)
f.ex("B1", "Texte à trous", "A", "Le tirage a lieu dimanche 6 décembre",
     "Il sorteggio è domenica ___ dicembre. (A. 6 · B. 5)", size=15.5, gap=1)
f.ex("B1", "Texte à trous", "B", "L'Italie est tête de série",
     "L'Italia è ___ di serie. (A. seconda · B. testa)", size=15.5, gap=1)
f.ex("B1", "Texte à trous", "A", "La Lazio a 32 points après 12 journées",
     "La Lazio ha ___ punti dopo 12 giornate. (A. 32 · B. 30)", size=15.5, gap=1)
f.ex("B1", "Texte à trous", "A", "Atalanta–Inter 4–4",
     "Atalanta–Inter finisce ___. (A. 4–4 · B. 1–5)", size=15.5, gap=1)
f.ex("B1", "Texte à trous", "A", "Le marché du Duomo ouvre le 1er décembre",
     "Il mercatino del Duomo apre il ___ dicembre. (A. 1º · B. 8)", size=15.5, gap=1)
f.ex("B1", "Texte à trous", "B", "La finale de Sanremo Giovani est le 11 décembre",
     "La finale di Sanremo Giovani è l'___ dicembre. (A. 6 · B. 11)", size=15.5, gap=1)
f.ex("B1", "Texte à trous", "A", "Environ 6 600 amendements",
     "Gli emendamenti alla manovra sono circa ___. (A. 6.600 · B. 660)", size=15.5, gap=1)
f.ex("B1", "Texte à trous", "B", "L'Immaculée, c'est le 8 décembre",
     "L'Immacolata è l'___ dicembre. (A. 7 · B. 8)", size=15.5, gap=1)
f.head("B　DOMANDE GENERALI", 22, OLIVE, 5)
f.ex("A2", "Choix multiple", "B", "Le tirage a lieu à Belfast",
     "Il sorteggio di Euro 2028 è... A. a Roma · B. a Belfast · C. a Milano", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "A", "Les qualifications commencent en mars 2027",
     "Le qualificazioni a Euro 2028 cominciano... A. a marzo 2027 · B. a dicembre 2026 · C. a giugno 2028", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "A", "BookCity en est à sa 15e édition",
     "BookCity è alla sua... A. 15ª edizione · B. 44ª edizione · C. 12ª edizione", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "B", "Le marché de Bolzano compte 112 chalets en bois",
     "Il mercatino di Bolzano ha... A. 97 casette · B. 112 casette · C. 443 casette", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "A", "La loi doit être adoptée avant le 29 décembre",
     "La manovra deve essere approvata entro... A. il 29 dicembre · B. il 17 novembre · C. il 23 novembre", size=15.5, gap=1)
f.ex("B2", "Choix multiple", "B", "Une proposition du gouvernement n'est pas encore une loi",
     "«Il governo propone»... A. è già legge · B. non è ancora legge · C. è un errore", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "B", "Le vainqueur est choisi par la commission musicale",
     "Il vincitore di Sanremo Giovani è scelto... A. dal televoto · B. dalla commissione musicale · C. dal pubblico", size=15.5, gap=1)
f.ex("B1", "Choix multiple", "B", "Sant'Ambrogio n'est férié qu'à Milan",
     "Sant'Ambrogio è festa... A. in tutta Italia · B. solo a Milano · C. solo a Roma", size=15.5, gap=1)
f.head("C　LEGGI E RISPONDI", 22, OLIVE, 5)
f.para("Luca vive a Milano: lunedì 7 dicembre non va a scuola, è Sant'Ambrogio, e va a Oh Bej! Oh Bej! con suo padre. Anna vive a Roma: martedì 8 dicembre, festa dell'Immacolata, va al mercatino di piazza Navona con sua madre. Domenica 6 dicembre, alle 18, Luca e Anna guardano il sorteggio in televisione: l'Italia scopre il girone di Euro 2028. E Luca accende la seconda candela dell'Avvento.", 16.5, lh=1.3, split=False)
f.ex("A2", "Choix multiple", "B", "Luca va à Oh Bej! Oh Bej!",
     "Chi va a Oh Bej! Oh Bej!? A. Anna · B. Luca · C. i due", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "A", "Anna va mardi au marché de la place Navona",
     "Anna, martedì 8 dicembre, va... A. al mercatino di piazza Navona · B. a scuola · C. a Bolzano", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "A", "Le tirage a lieu dimanche 6 décembre",
     "Il sorteggio è domenica... A. 6 dicembre · B. 7 dicembre · C. 8 dicembre", size=15.5, gap=1)
f.ex("A2", "Choix multiple", "A", "Le titre résume deux villes et un pont de fête",
     "Il titolo migliore è... A. «Due città, un ponte» · B. «La manovra» · C. «Il meteo»", size=15.5, gap=1)
f.head("D　COSTRUISCI LE FRASI", 22, OLIVE, 5)
f.ex("A2", "Forme des phrases", "Domenica è il 6 dicembre.", "Le mot de temps d'abord",
     "domenica / è / il 6 dicembre → ___", instr="Forme des phrases", size=15.5, gap=1)
f.ex("B1", "Forme des phrases", "Il sorteggio è a Belfast.", "Sujet + verbe + lieu",
     "il sorteggio / è / a Belfast → ___", instr="Forme des phrases", size=15.5, gap=1)
f.ex("B1", "Forme des phrases", "A che ora è il sorteggio?", "Le groupe interrogatif en tête",
     "a che ora / è / il sorteggio / ? → ___", instr="Forme des phrases", size=15.5, gap=1)
f.ex("B1", "Forme des phrases", "Il mercatino apre a Bolzano.", "Sujet + verbe + lieu",
     "il mercatino / apre / a Bolzano → ___", instr="Forme des phrases", size=15.5, gap=1)
f.head("E　TRADUCI", 22, OLIVE, 5)
f.ex("A2", "Traduire", "Dimanche, le tirage a lieu à Belfast.", "Compare avec l'original",
     "Domenica c'è il sorteggio a Belfast. → ___", instr="Traduire en français", size=15.5, gap=1)
f.ex("B1", "Traduire", "Lundi, c'est Sant'Ambrogio à Milan.", "Compare avec l'original",
     "Lunedì è Sant'Ambrogio a Milano. → ___", instr="Traduire en français", size=15.5, gap=1)
f.ex("B1", "Traduire", "Vendredi, la 14e journée commence.", "Compare avec l'original",
     "Venerdì comincia la 14ª giornata. → ___", instr="Traduire en français", size=15.5, gap=1)
f.ex("B2", "Traduire", "Le texte peut encore changer.", "Compare avec l'original",
     "Il testo può ancora cambiare. → ___", instr="Traduire en français", size=15.5, gap=1)
f.head("F　LE PAROLE DELLA SETTIMANA", 22, OLIVE, 5)
f.match_set("B2", "Associe les mots",
            ["il sorteggio", "la capolista", "il presepe", "l'Avvento"],
            ["il tempo delle quattro domeniche prima di Natale",
             "il momento in cui si decide chi gioca contro chi",
             "il simbolo di Natale, a Napoli un'arte",
             "la prima in classifica, la squadra in vetta"],
            ["b", "d", "c", "a"],
            ["sorteggio = tirage b", "capolista = leader d", "presepe = crèche de Noël c", "Avvento = Avent, a"],
            instr="Associe mots et définitions")
f.head("G　DIALOGO AL MERCATINO", 22, OLIVE, 5)
f.ex("B1", "Texte à trous", "A", "regalo = cadeau",
     "— Cerco un ___ di Natale. (A. regalo · B. biglietto)", size=15.5, gap=1)
f.ex("B1", "Texte à trous", "A", "arte = art",
     "— Il presepe è un'___. (A. arte · B. film)", size=15.5, gap=1)
f.ex("B1", "Texte à trous", "B", "quanto costa? = combien ça coûte ?",
     "— Quanto ___ questa candela? (A. dorme · B. costa)", size=15.5, gap=1)
f.ex("B1", "Texte à trous", "A", "pagare con carta = payer par carte",
     "— Pago con ___. (A. carta · B. cosplay)", size=15.5, gap=1)
f.ex("B1", "Texte à trous", "A", "Bolzano compte 112 chalets",
     "— A Bolzano le casette sono ___. (A. 112 · B. 443)", size=15.5, gap=1)
f.head("H　SCRIVI TU", 22, OLIVE, 5)
MODELO = ("Sabato 5 dicembre comincio il ponte dell'Immacolata: quattro giorni di vacanza, dal 5 all'8 dicembre. "
          "Vado al mercatino di Bolzano, in piazza Walther: 112 casette, luci e dolci. "
          "Domenica 6 dicembre guardo Lazio–Atalanta alle 15, poi il sorteggio di Euro 2028 alle 18: l'Italia scopre il girone. "
          "Lunedì 7 dicembre leggo un libro nuovo e preparo i regali. "
          "Martedì 8 dicembre, festa dell'Immacolata, torno a casa con un regalo: un libro per me e uno per mia sorella. "
          "Quattro giorni di Natale, calcio e libri.")
NWORDS = len(MODELO.split())
f.bridge(f"Tâche de rédaction (pas de réponse unique) ; texte modèle ({NWORDS} mots) ci-dessous.")
f.ex("B1", "Rédaction", "(Tâche ouverte — texte modèle ci-dessous)", f"Texte modèle ci-dessous ({NWORDS} mots)",
     "«Il tuo ponte dell'Immacolata» Scrivi 80–100 parole: un mercatino, una partita, il sorteggio.", instr="Écrire", size=15.5, gap=1)
f.para("Testo modello: " + MODELO, 16, lh=1.3, split=False)
f.end_report()
print("P8 exercises flow ends col", f.ci, "y=", f.y)
# ---- Vermeer image under the exercises flow (measured slot, col 3) ----
if f.y + 10 + 170 + 70 <= 1332:
    image(p, "lettera.jpg", COLX[3], f.y + 10, CW, 170)
    caption(p, COLX[3], f.y + 180, CW, "Una donna scrive una lettera: la scrittura è l'ultimo esercizio della settimana.",
            "Foto: Johannes Vermeer — Wikimedia Commons, dominio pubblico")
    print("P8 lettera image placed at y=", f.y + 10)
else:
    print("  !! P8 LETTERA NOSPACE: flow ends y=", f.y)

# ================= RISPOSTE =================
p.hline(MX, RIGHT, 1344, OLIVE, 2)
p.text(MX, 1382, "RISPOSTE　CORRIGÉ — PAR PAGE : CHERCHE TON NUMÉRO", 25, "sans", True, OLIVE)
p.text(RIGHT, 1382, "Chaque réponse a une note d'une ligne en français　✓ = tâche avec texte modèle", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1408, 2552, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.14, gap=2, split=False)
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
