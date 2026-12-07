# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P8 · TOETS EN ANTWOORDEN =================
CURPAGE[0] = 8
p = BSPage4()
p.band("TOETS EN ANTWOORDEN　TEST E RISPOSTE", "De Lucerna", "Pagina 8　De grote toets van de week + alle antwoorden")

f = Flow(p, [(COLX[i], CW) for i in range(4)], 180, 1252, tag="P8-ex")
f.head("A　VUL DE KRONIEK IN", 21, OLIVE, 5)
f.ex("B1", "Testo a buchi", "B", "La top 10 si annuncia il 7 dicembre",
     "De top 10 hoor je op maandag ___ december. (A. 5 · B. 7)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "B", "Il voto finisce alle 16:00",
     "Stemmen kan tot ___ uur. (A. 12:00 · B. 16:00)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "A", "Gouda bij Kaarslicht è l'11 dicembre",
     "Gouda bij Kaarslicht is op vrijdag ___ december. (A. 11 · B. 13)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "A", "L'albero viene dalla Norvegia",
     "De boom in Gouda komt uit ___. (A. Noorwegen · B. Zweden)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "B", "Il PSV guida l'Eredivisie con 32 punti",
     "PSV staat bovenaan met ___ punten. (A. 30 · B. 32)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "B", "La Eerste Kamer vota il 15 dicembre",
     "De Eerste Kamer stemt op dinsdag ___ december. (A. 8 · B. 15)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "B", "Il premio 3voor12 è andato a Elmer",
     "De 3voor12 Award ging naar ___. (A. De Staat · B. Elmer)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "B", "L'episodio 7 di Robinson è il 13 dicembre",
     "Expeditie Robinson, aflevering 7, is op zondag ___ december. (A. 6 · B. 13)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Scelta unica", "B", "La barca di Sinterklaas parte da Muiden verso le 17:45",
     "De boot met Sinterklaas vertrekt uit Muiden om... A. 17:15 uur · B. 17:45 uur · C. 18:30 uur", size=13.8, gap=0)
f.ex("A2", "Scelta unica", "C", "L'addio a Coevorden è verso le 18:30",
     "In Coevorden is het uitzwaaimoment om... A. 17:15 uur · B. 17:45 uur · C. 18:30 uur", size=13.8, gap=0)
f.ex("A2", "Scelta unica", "A", "Il mercato di dicembre di Dordrecht è dal 10 al 13 dicembre",
     "De Decembermarkt in Dordrecht is van... A. 10 tot 13 december · B. 11 tot 13 december · C. 17 tot 20 december", size=13.8, gap=0)
f.ex("B1", "Scelta unica", "B", "Babydoll è la numero 1 della Top 40",
     "Babydoll staat in de Top 40 op... A. nummer 21 · B. nummer 1 · C. nummer 26", size=13.8, gap=0)
f.ex("B1", "Scelta unica", "B", "Il derby olandese è finito 1–1",
     "Feyenoord – Ajax eindigde in... A. 0–1 · B. 1–1 · C. 5–1", size=13.8, gap=0)
f.ex("A2", "Scelta unica", "A", "La top 10 si annuncia il 7 dicembre",
     "De top 10 van de Top 2000 hoor je op... A. maandag 7 december · B. zaterdag 12 december · C. maandag 14 december", size=13.8, gap=0)
f.ex("B2", "Scelta unica", "B", "La Eerste Kamer può solo approvare o respingere, non modificare",
     "De Eerste Kamer kan een wetsvoorstel... A. wijzigen · B. alleen aannemen of verwerpen · C. negeren", size=13.8, gap=0)
f.ex("B1", "Scelta unica", "C", "La finale di Robinson è il 28 febbraio 2027",
     "De finale van Expeditie Robinson is op... A. 13 december · B. 25 december · C. 28 februari 2027", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Sanne woont in Utrecht. Op maandag 7 december luistert zij om 17:00 uur naar de top 10 van de Top 2000: haar nummer één is Bohemian Rhapsody. Vrijdag 11 december gaat zij naar Gouda bij Kaarslicht: om 19:50 uur gaan de lichtjes in de boom aan. Zaterdag 12 december gaat zij naar de kerstmarkt in Haarlem. Zondag 13 december is de derde zondag van de advent. Op zondagavond kijkt zij ook naar Expeditie Robinson.", 15, lh=1.3, split=False)
f.ex("A2", "Scelta unica", "B", "Sanne abita a Utrecht",
     "Waar woont Sanne? A. in Gouda · B. in Utrecht · C. in Haarlem", size=13.8, gap=0)
f.ex("A2", "Scelta unica", "B", "Lei ascolta la top 10 il 7 dicembre",
     "Wat doet Sanne op maandag 7 december? A. Zij kijkt naar Robinson · B. Zij luistert naar de top 10 · C. Zij leest een boek", size=13.8, gap=0)
f.ex("A2", "Scelta unica", "B", "Le luci dell'albero si accendono alle 19:50",
     "Wanneer gaan de lichtjes in de boom aan? A. om 17:00 uur · B. om 19:50 uur · C. om 22:00 uur", size=13.8, gap=0)
f.ex("B1", "Scelta unica", "B", "Lei guarda Robinson la domenica sera",
     "Wanneer kijkt Sanne naar Expeditie Robinson? A. op zaterdagavond · B. op zondagavond · C. op maandagavond", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Formare frasi", "De top 10 is op 7 december.", "Soggetto + verbo + tempo",
     "de top 10 / is / op 7 december → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Formare frasi", "Wij gaan zaterdag naar de kerstmarkt.", "Soggetto + verbo + tempo + luogo",
     "wij / gaan / zaterdag / naar de kerstmarkt → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Formare frasi", "Ik kijk vrijdag naar Gouda bij Kaarslicht.", "Soggetto + verbo + tempo + oggetto",
     "ik / kijk / vrijdag / naar gouda bij kaarslicht → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Formare frasi", "Sanne luistert maandag naar de top 10.", "Soggetto + verbo + tempo + oggetto",
     "sanne / luistert / maandag / naar de top 10 → ___", instr="Forma la frase", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "Traduzione", "La top 10 va in onda lunedì 7 dicembre alle 17:00.", "Confronta con l'articolo della pagina 1",
     "De top 10 hoor je op maandag 7 december om 17:00 uur. → ___", instr="Traduci in italiano", size=13.8, gap=0)
f.ex("B1", "Traduzione", "Il PSV vince 4–0 in casa contro il Go Ahead Eagles e guida con 32 punti.", "Frase originale della pagina 4",
     "PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten. → ___", instr="Traduci in italiano", size=13.8, gap=0)
f.ex("B1", "Traduzione", "De ceremonie van Gouda bij Kaarslicht is voor de Waag.", "Fai attenzione alla posizione di ceremonie",
     "La cerimonia di Gouda bij Kaarslicht è davanti alla Waag. → ___", instr="Traduci in olandese", size=13.8, gap=0)
f.ex("B2", "Traduzione", "De Eerste Kamer kan het Belastingplan alleen aannemen of verwerpen, niet wijzigen.", "I tre verbi aannemen/verwerpen/wijzigen",
     "La Eerste Kamer può solo approvare o respingere il Belastingplan, non modificarlo. → ___", instr="Traduci in olandese", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "Abbinare le parole",
            ["de top 10", "het kaarslicht", "de stembus", "de stemming"],
            ["het licht van kaarsen in het donker",
             "de bus die stemmen ophaalt in het land",
             "de tien beste liedjes aller tijden",
             "het moment waarop de Kamer ja of nee zegt"],
            ["c", "a", "b", "d"],
            ["top 10=la top 10 c", "kaarslicht=la luce delle candele a", "stembus=autobus del voto b", "stemming=il voto d"],
            instr="Abbina le coppie")
f.head("G　DIALOOG OP DE KERSTMARKT", 21, OLIVE, 5)
f.ex("B1", "Testo a buchi", "A", "kraam = bancarella",
     "— Mama, wat is dat? (A. een kraam · B. een boek)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "A", "lichtjes = lucine",
     "— Een kraam met ___ en cadeaus. (A. lichtjes · B. boeken)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "A", "kaars = candela",
     "— Mag ik een ___ kopen? (A. kaars · B. schoen)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "A", "Gouda bij Kaarslicht è a Gouda",
     "— Ja. En daarna gaan we naar Gouda bij ___. (A. Kaarslicht · B. Robinson)", size=13.8, gap=0)
f.ex("B1", "Testo a buchi", "A", "17:00 = l'ora di trasmissione della top 10",
     "— Maandag luisteren we om ___ uur naar de top 10. (A. 17:00 · B. 20:45)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Maandag 7 december luister ik om 17:00 uur naar de top 10 van de Top 2000: mijn nummer één is Bohemian Rhapsody. "
          "Op woensdag kijk ik naar PSV – Atlético Madrid. "
          "Op vrijdag ga ik naar Gouda bij Kaarslicht: rond 19:50 uur gaan de lichtjes in de boom aan. "
          "Zaterdag ga ik naar de kerstmarkt in Haarlem. "
          "Zondag is de derde zondag van de advent. "
          "'s Avonds kijk ik naar Expeditie Robinson, aflevering 7. "
          "Ik heb gestemd op de Top 2000 — en ik heb een kaartje voor het Top 2000 Café gekocht. "
          "Wat een week vol muziek en licht!")
NWORDS = len(MODELO.split())
f.bridge("Esercizio di scrittura (senza un'unica risposta corretta); vedi il testo modello qui sotto.")
f.ex("B1", "Scrittura", "(esercizio aperto, testo modello qui sotto)", f"Vedi il testo modello nella sezione H ({NWORDS} parole)",
     "«Mijn week met de Top 2000 en Gouda bij Kaarslicht» Schrijf 80–100 woorden: wat doe jij deze week, stem jij op de Top 2000, en ga jij naar een kerstmarkt?", instr="Scrivi", size=13.8, gap=0)
f.para("Tekstmodel: " + MODELO, 14.5, lh=1.3, split=False)
f.end_report()
print("P8-ex flow ended col", f.ci, "y", round(f.y, 1), "(bottom 1252)")

# ---- P8 photo (W47: every page carries a public-domain image) ----
# Placed in the final exercise column, below the flow, only if it fits
# above the answers rule at y=1264 (image + caption must end by 1252).
if f.ci == 3 and f.y + 16 + 200 + 78 <= 1252:
    _px = COLX[f.ci]
    _py = f.y + 16
    image(p, "pen.jpg", _px, _py, CW, 200)
    _cy = caption(p, _px, _py + 200, CW, "Een vulpen op een schrift. Schrijf je opstel eerst met de hand — dan in het net.",
                  "Foto: Aaron Burden / Unsplash — CC0")
    print("P8 photo placed at", _px, _py, "ends", _cy)
else:
    print("!! P8 photo NOT placed: flow ended col", f.ci, "y", round(f.y, 1))

# ================= ANTWOORDEN =================
p.hline(MX, RIGHT, 1264, OLIVE, 2)
p.text(MX, 1302, "ANTWOORDEN　RISPOSTE — ordinate per pagina: trova il tuo numero", 25, "sans", True, OLIVE)
p.text(RIGHT, 1302, "Ogni risposta ha una breve nota in italiano　✓ indica l'esercizio di scrittura", 19.5, "sans", False, GREY, anchor="end")
by_page = {}
for e_ in REG:
    by_page.setdefault(e_["page"], []).append(e_)
af = Flow(p, [(COLX[i], CW) for i in range(4)], 1328, 2560, tag="P8-keys")
for pg in sorted(by_page):
    af.para(f"— PAGINA {pg} —", 14, "sans", True, OLIVE, lh=1.16, gap=2, split=False)
    for e_ in by_page[pg]:
        txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
        if e_["type"] == "Scrittura":
            txt = f"{e_['n']}. ✓ {e_['note']}"
        af.para(txt, 13.5, lh=1.08, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-toets.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
