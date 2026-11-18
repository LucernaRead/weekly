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
f.ex("B1", "Cloze", "B", "Real Madrid–PSV martedì a Madrid",
     "Real Madrid – PSV is op dinsdag in ___. (A. Amsterdam · B. Madrid)", size=13.8, gap=0)
f.ex("B1", "Cloze", "A", "Feyenoord e Ajax hanno entrambi 25 punti",
     "Feyenoord en Ajax hebben allebei ___ punten. (A. 25 · B. 26)", size=13.8, gap=0)
f.ex("B1", "Cloze", "A", "Il PSV è in testa all'Eredivisie con 26 punti",
     "PSV staat bovenaan met ___ punten. (A. 26 · B. 25)", size=13.8, gap=0)
f.ex("B1", "Cloze", "B", "Pakjesavond è in dicembre",
     "Pakjesavond is op ___ december. (A. november · B. december)", size=13.8, gap=0)
f.ex("B1", "Cloze", "B", "Il notiziario di Sinterklaas alle 18:00",
     "Het Sinterklaasjournaal is elke dag om ___ uur. (A. 12:00 · B. 18:00)", size=13.8, gap=0)
f.ex("B1", "Cloze", "B", "Robinson va in onda su RTL 4",
     "Expeditie Robinson is te zien op ___. (A. NPO 3 · B. RTL 4)", size=13.8, gap=0)
f.ex("B1", "Cloze", "B", "Un regalo travestito contiene una poesia",
     "Bij een surprise hoort een ___. (A. liedje · B. gedicht)", size=13.8, gap=0)
f.ex("B1", "Cloze", "B", "Il derby olandese = Feyenoord–Ajax",
     "«De klassieker» betekent ___. (A. de laatste plaats · B. de wedstrijd Feyenoord – Ajax)", size=13.8, gap=0)
f.head("B　ALGEMENE VRAGEN", 21, OLIVE, 5)
f.ex("A2", "Scelta multipla", "A", "Il notiziario di Sinterklaas va in onda ogni giorno alle 18:00",
     "Het Sinterklaasjournaal is elke dag om... A. 18:00 uur · B. 12:00 uur · C. 20:00 uur", size=13.8, gap=0)
f.ex("A2", "Scelta multipla", "B", "Grave si trova sul fiume Mosa",
     "Grave ligt aan... A. de Amstel · B. de Maas · C. de Rijn", size=13.8, gap=0)
f.ex("A2", "Scelta multipla", "B", "L'arrivo ad Amsterdam è l'88ª edizione",
     "De intocht in Amsterdam was de... A. 26e editie · B. 88e editie · C. 30e editie", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "Het diner è stato pubblicato nel 2009",
     "Het diner van Herman Koch is uit... A. 2009 · B. 2026 · C. 2017", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "C", "Il Feyenoord ospita il Porto in casa martedì",
     "Feyenoord speelt dinsdag thuis tegen... A. Ajax · B. Excelsior · C. FC Porto", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "Il PSV è in testa all'Eredivisie con 26 punti",
     "PSV staat bovenaan in de Eredivisie met ___ punten. A. 25 · B. 26 · C. 8", size=13.8, gap=0)
f.ex("B2", "Scelta multipla", "B", "Una tradizione vive quando la gente continua a festeggiarla",
     "Een traditie leeft als... A. ze oud is · B. mensen haar blijven vieren · C. ze op televisie is", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "A", "La 14ª giornata comincia venerdì 27 novembre",
     "Speelronde 14 begint op... A. vrijdag 27 november · B. zaterdag 28 november · C. maandag 23 november", size=13.8, gap=0)
f.head("C　LEES EN ANTWOORD", 21, OLIVE, 5)
f.para("Daan woont in Rotterdam. Op dinsdag 24 november kijkt hij om 21:00 uur naar Feyenoord – FC Porto. Elke dag kijkt hij om 18:00 uur naar het Sinterklaasjournaal. Vrijdag 27 november koopt hij een cadeau op Black Friday. Zondag zet hij zijn schoen met een wortel en een verlanglijstje. Op zondagavond kijkt hij ook naar Expeditie Robinson.", 15, lh=1.3, split=False)
f.ex("A2", "Scelta multipla", "B", "Daan abita a Rotterdam",
     "Waar woont Daan? A. in Grave · B. in Rotterdam · C. in Amsterdam", size=13.8, gap=0)
f.ex("A2", "Scelta multipla", "B", "Martedì guarda Feyenoord–Porto",
     "Wat doet Daan op dinsdag 24 november? A. Hij kijkt naar Robinson · B. Hij kijkt naar Feyenoord – FC Porto · C. Hij leest Het diner", size=13.8, gap=0)
f.ex("A2", "Scelta multipla", "B", "Mette una carota e una lista dei desideri nella scarpa",
     "Wat zit er in de schoen van Daan? A. een boek · B. een wortel en een verlanglijstje · C. een lampion", size=13.8, gap=0)
f.ex("B1", "Scelta multipla", "B", "Guarda il notiziario di Sinterklaas ogni giorno alle 18:00",
     "Wanneer kijkt Daan naar het Sinterklaasjournaal? A. om 12:00 uur · B. om 18:00 uur · C. om 20:00 uur", size=13.8, gap=0)
f.head("D　MAAK DE ZINNEN", 21, OLIVE, 5)
f.ex("A2", "Forma la frase", "Het Sinterklaasjournaal begint om 18:00 uur.", "S + V + tempo",
     "het sinterklaasjournaal / begint / om 18:00 uur → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Forma la frase", "Wij zetten onze schoen bij de deur.", "S + V + O + luogo",
     "wij / zetten / onze schoen / bij de deur → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Forma la frase", "Feyenoord speelt zondag de Klassieker.", "S + V + tempo + O",
     "feyenoord / speelt / zondag / de klassieker → ___", instr="Forma la frase", size=13.8, gap=0)
f.ex("B1", "Forma la frase", "Ik zet mijn schoen met een wortel.", "S + V + O + modo",
     "ik / zet / mijn schoen / met een wortel → ___", instr="Forma la frase", size=13.8, gap=0)
f.head("E　VERTAAL", 21, OLIVE, 5)
f.ex("A2", "Traduzione", "Il notiziario di Sinterklaas va in onda ogni giorno alle 18:00.", "Confronta con l'articolo di pagina 3",
     "Het Sinterklaasjournaal is elke dag om 18:00 uur te zien. → ___", instr="Traduci in italiano", size=13.8, gap=0)
f.ex("B1", "Traduzione", "Il Feyenoord gioca tre partite in nove giorni a De Kuip.", "Frase originale da pagina 4 · De Kuip è lo stadio",
     "Feyenoord speelt drie keer in negen dagen in De Kuip. → ___", instr="Traduci in italiano", size=13.8, gap=0)
f.ex("B1", "Traduzione", "De intocht in Amsterdam was de 88e editie.", "Ordinale 88e",
     "L'arrivo ad Amsterdam è l'88ª edizione. → ___", instr="Traduci in olandese", size=13.8, gap=0)
f.ex("B2", "Traduzione", "Ik maak een surprise met een kort gedicht.", "espressione fissa",
     "Faccio una surprise con una breve poesia. → ___", instr="Traduci in olandese", size=13.8, gap=0)
f.head("F　WOORDEN VAN DE WEEK", 21, OLIVE, 5)
f.match_set("B2", "Abbinamento",
            ["de klassieker", "de groepsfase", "de schoen", "het gedicht"],
            ["een klein versje bij een cadeau",
             "de eerste ronde van de Champions League",
             "de wedstrijd Feyenoord – Ajax",
             "die staat 's avonds bij de deur"],
            ["c", "b", "d", "a"],
            ["klassieker = il derby olandese c", "groepsfase = fase a gironi b", "schoen = scarpa d", "gedicht=poesia a"],
            instr="Parola e significato")
f.head("G　DIALOOG BIJ DE SCHOEN", 21, OLIVE, 5)
f.ex("B1", "Cloze", "A", "schoen = scarpa",
     "— Mama, waar moet mijn ___? (A. schoen · B. boek)", size=13.8, gap=0)
f.ex("B1", "Cloze", "A", "wortel = carota (per il cavallo)",
     "— Bij de deur, met een ___ voor het paard. (A. wortel · B. lampion)", size=13.8, gap=0)
f.ex("B1", "Cloze", "A", "verlanglijstje = lista dei desideri",
     "— En mijn ___ erin? (A. verlanglijstje · B. journaal)", size=13.8, gap=0)
f.ex("B1", "Cloze", "B", "cadeautje = regalino",
     "— Ja. Sinterklaas brengt 's nachts een ___. (A. mantel · B. cadeautje)", size=13.8, gap=0)
f.ex("B1", "Cloze", "A", "18:00 = l'ora del notiziario di Sinterklaas",
     "— Eerst kijken we om ___ uur naar het Sinterklaasjournaal. (A. 18:00 · B. 20:45)", size=13.8, gap=0)
f.head("H　SCHRIJF ZELF", 21, OLIVE, 5)
MODELO = ("Dinsdag 24 november is het Europees voetbal: PSV speelt in Madrid tegen Real Madrid en Feyenoord speelt thuis tegen FC Porto. "
          "Ik kijk om 21:00 uur naar Feyenoord. "
          "Elke dag kijk ik om 18:00 uur naar het Sinterklaasjournaal. "
          "Op vrijdag koop ik een cadeau op Black Friday. "
          "Zaterdag kijk ik naar Excelsior – Telstar. "
          "Zondag is het Feyenoord – Ajax, de Klassieker, om 14:30 uur. "
          "Zondagavond kijk ik naar Expeditie Robinson. "
          "Ik zet mijn schoen met een wortel en een verlanglijstje. "
          "Zaterdag 5 december is het pakjesavond. "
          "Ik hoop op een boek. "
          "Wat een week vol voetbal en licht!")
NWORDS = len(MODELO.split())
f.bridge(f"Compito di scrittura (senza risposta unica); testo modello ({NWORDS} parole) sotto.")
f.ex("B1", "Scrittura", "(compito aperto, testo modello sotto)", f"Vedi il testo modello nella sezione H ({NWORDS} parole)",
     "«Mijn week met Europees voetbal en Sinterklaas» Schrijf 80–100 woorden: wat doe jij deze week, kijk jij naar de Klassieker, en zet jij je schoen?", instr="Scrivi", size=13.8, gap=0)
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
p.text(MX, 1302, "ANTWOORDEN　SOLUZIONI — ordinate per pagina: trova il tuo numero", 25, "sans", True, OLIVE)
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
        af.para(txt, 13.5, lh=1.16, gap=0.5, split=False)
af.end_report()
p.foot(8)
p.save(f"{OUT}/p8-toets.svg")
print("P8 saved, TOTAL exercises:", len(REG))
from collections import Counter
print("by level", dict(Counter(e["level"] for e in REG)))
print("by page", dict(sorted(Counter(e["page"] for e in REG).items())))
print("model words:", NWORDS)
