# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P1 · PRIMA PAGINA (A2) =================
CURPAGE[0] = 1
p = BSPage4()
p.text(MX, 92, "VOL. 11　ONZIÈME ÉDITION", 17, "sans", True, OLIVE, spacing=1.7)
p.text(975, 92, "OGNI SETTIMANA IN ITALIANO　CHAQUE SEMAINE EN ITALIEN", 17, "sans", False, GREY, anchor="middle", spacing=1.7)
p.text(RIGHT, 92, "SEMAINE DU 4 AU 10 JANVIER 2027", 17, "sans", False, GREY, anchor="end", spacing=1.7)
p.text(975, 262, "La Lucerna", 196, family="UnifrakturMaguntia", anchor="middle")
p.text(975, 330, "HEBDOMADAIRE ITALIEN　VOL.11　EPIFANIA　SALDI　SERIE A", 36, "serif", True, OLIVE, anchor="middle", spacing=8.5)
p.text(975, 372, "LE JOURNAL HEBDOMADAIRE POUR APPRENDRE — LA VRAIE ITALIE, EN ITALIEN, DEPUIS L'ITALIE", 16, "sans", False, GREY, anchor="middle")
p.hline(MX, RIGHT, 420, OLIVE, 2)
moth(p, 975, 420)
p.rect(MX, 470, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 30, 524, "MERCOLEDÌ 6 GENNAIO: L'EPIFANIA E LA BEFANA!", 46, "sans", True, ONCLOTH)
p.text(MX + 30, 568, "Calze con i dolci, cortei in costume e l'ultima festa di Natale.", 25, "serif", False, "#cac8ba")
p.text(RIGHT - 30, 524, "La calza", 27, "sans", True, GOOSE, anchor="end")
p.text(RIGHT - 30, 568, "Lotteria Italia in serata su Rai 1", 18, "sans", False, GOOSE, anchor="end")

hy = 590
p.text(MX, hy + 26, "LA NOTIZIA　LA NOUVELLE", 22, "sans", True, OLIVE)
hy = p.para(MX, hy + 92, "La Befana chiude le feste: calze, saldi e Lotteria", 44, "serif", True, INK, 1388, 1.2)
p.text(MX, hy + 28, "De la rédaction de La Lucerna　Niveau : A2", 20, "sans", False, GREY)
hy += 48
f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], hy, 1828, tag="P1-headline")
f.para("Mercoledì 6 gennaio è l'Epifania, la festa della Befana. Nella notte tra il 5 e il 6 gennaio la Befana lascia dolci nelle calze dei bambini buoni e carbone di zucchero a chi ha fatto i capricci.")
f.para("La festa più grande è a Urbania, nelle Marche: la Festa Nazionale della Befana arriva alla trentesima edizione, il 5 e 6 gennaio. Martedì alle 10 il sindaco consegna alla Befana la chiave della città; poi la vecchina sulla scopa scende dalla Torre Campanaria e lancia dolci alla gente.")
f.para("A Milano, mercoledì mattina, il Corteo dei Re Magi parte dal Duomo alle 11 e arriva a Sant'Eustorgio verso le 12.45. A Venezia le Befane remano sul Canal Grande, e a Roma il mercatino di piazza Navona chiude il 6 gennaio.")
f.para("E poi? Giovedì 7 gennaio si torna a scuola e la settimana normale ricomincia. L'Epifania tutte le feste porta via: è il proverbio, ed è vero!")
f.bridge("Note — la calza : la grande chaussette de friandises de la Befana. I capricci : quand les enfants disent « non ! » à tout.")
f.head("CHI VINCE LA LOTTERIA?", 25)
f.para("Mercoledì 6 gennaio, dopo le 21, su Rai 1 si estraggono i biglietti vincenti della Lotteria Italia: il primo premio è di 5 milioni di euro. I biglietti vincenti sono TO-FILL: li sapremo solo mercoledì sera, durante «Affari Tuoi».", 23.5)
f.para("Il biglietto costa 5 euro, fino alle 20.30 del 6 gennaio. A pagina 2 i saldi; a pagina 4 il calcio.", 23.5)
f.box("LA SETTIMANA IN CIFRE", [
    ("5 — gennaio, martedì: cominciano i saldi in quasi tutta Italia", "serif", False, INK, 20.5, 1.35),
    ("6 — gennaio, mercoledì: Epifania, festa nazionale", "serif", False, INK, 20.5, 1.35),
    ("5 milioni — il primo premio della Lotteria Italia", "serif", False, INK, 20.5, 1.35),
    ("7 — gennaio, giovedì: si torna a scuola (in Sicilia l'8)", "serif", False, INK, 20.5, 1.35),
], tsize=17.5)
f.para("La Befana è una festa per i bambini, ma anche per i grandi: una calza, un dolce e l'ultimo giorno di festa prima del rientro. Buona Epifania da La Lucerna!", 23.5)
f.head("ADESSO TU　À TOI", 25)
f.ex("A2", "Complète la phrase", "6", "L'Épiphanie est le 6 janvier",
     "L'Epifania è mercoledì ___ gennaio.", size=20, gap=7)
f.ex("A2", "Complète la phrase", "calze", "La Befana laisse des friandises dans les chaussettes",
     "La Befana lascia i dolci nelle ___ dei bambini.", size=20, gap=7)
f.ex("A2", "Complète la phrase", "Urbania", "La Festa Nazionale della Befana est à Urbania",
     "La Festa Nazionale della Befana è a ___, nelle Marche.", size=20, gap=7)
f.ex("A2", "Complète la phrase", "5 milioni", "Le premier prix de la Lotteria est de 5 millions",
     "Il primo premio della Lotteria Italia è di ___ di euro.", size=20, gap=7)
f.ex("A2", "Complète la phrase", "5", "Les soldes commencent le 5 janvier",
     "I saldi invernali cominciano martedì ___ gennaio.", size=20, gap=7)
f.ex("B1", "Complète la phrase", "chiave", "Le maire remet la clé de la ville",
     "A Urbania il sindaco consegna alla Befana la ___ della città.", size=20, gap=7)
f.end_report()

gx, gw = COLX[3], CW
gy = 588
p.rect(gx, gy, gw, 700, fill=BOX)
p.text(gx + 22, gy + 40, "LA SETTIMANA", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 76, "GIORNO PER GIORNO", 27, "sans", True, OLIVE)
p.text(gx + 22, gy + 106, "Ce qui se passe, jour après jour", 19, "sans", False, GREY)
sett = [
    "LUN 4 — Ultimi giorni di festa: a Urbania si aspetta la Befana.",
    "MAR 5 — Saldi in quasi tutta Italia; Serie A: Milan–Fiorentina 20.45.",
    "MER 6 — Epifania: cortei, regata a Venezia, Lotteria Italia la sera.",
    "GIO 7 — Si torna a scuola; Serie A: Napoli–Cagliari 20.45.",
    "VEN 8 — In Sicilia primo giorno di scuola; prove di sci in Val di Fassa.",
    "SAB 9 — Sci: discesa femminile in Val di Fassa; Roma–Milan 18.00.",
    "DOM 10 — Sci: super-G in Val di Fassa; Inter–Juventus 20.45.",
]
byy = gy + 148
for t in sett:
    byy = p.para(gx + 22, byy + 12, t, 19, "serif", False, INK, gw - 44, 1.36) + 2
byy = p.para(gx + 22, byy + 12, "Les dates et les horaires peuvent changer.", 18.5, "sans", False, GREY, gw - 44, 1.36) + 4
print("P1 settimana ends", byy)

sy = 1312
p.rect(gx, sy, gw, 340, fill=BOX)
p.text(gx + 22, sy + 40, "IN QUESTO NUMERO", 24, "sans", True, OLIVE)
som = [
    ("Pag. 2", "Saldi e rientro a scuola", "A2"),
    ("Pag. 3", "Cinema della Befana", "A2→B1"),
    ("Pag. 4", "Sport: Serie A e sci", "B1"),
    ("Pag. 5", "Giovani: esami e Sanremo", "B1"),
    ("Pag. 6", "La manovra e i numeri", "B2"),
    ("Pag. 7", "Frasi della settimana", "A2→B2"),
    ("Pag. 8", "Esercizi e risposte", "tous"),
]
yy = sy + 84
for pg, t, lv in som:
    p.text(gx + 22, yy, pg, 21, "sans", True, OLIVE)
    p.text(gx + 104, yy, t, 20, "serif", False, INK)
    p.text(gx + gw - 22, yy, lv, 18, "sans", True, OLIVE, anchor="end")
    yy += 40

my = 1652
p.text(gx, my + 24, "LA PAROLA DELLA SETTIMANA", 22, "sans", True, OLIVE)
p.hline(gx, gx + gw, my + 38, OLIVE, 2)
y2 = p.para(gx, my + 76, "« la calza » : la grande chaussette de friandises que la Befana laisse aux enfants", 21.5, "serif", False, INK, gw, 1.4)
p.para(gx, y2 + 28, "Dans la nuit du 5 au 6 janvier : friandises ou charbon ?", 19, "sans", False, GREY, gw, 1.35)

p.hline(MX, RIGHT, 1864, LINE, 1.2)
iy = 1874
ix, iw = span_x(0, 2)
image(p, "duomo.jpg", ix, iy, iw, 320)
caption(p, ix, iy + 320, iw,
        "Piazza del Duomo à Milan sur une vieille photo : le mercredi 6 janvier, le Corteo dei Re Magi part d'ici.",
        "Photo : Rijksmuseum — Wikimedia Commons, CC0")
f2 = Flow(p, [(COLX[2], CW)], 1874, 2290, tag="P1-lotteria")
f2.head("LA LOTTERIA IN CIFRE", 25)
f2.para("Un biglietto costa 5 euro; il primo premio vale 5 milioni di euro. L'estrazione è mercoledì 6 gennaio dopo le 21, su Rai 1. A pagina 2 i saldi e le loro regole.", 22.5)
f2.para("Il consiglio: il biglietto è un gioco, non un piano per diventare ricchi!", 22.5)
f2.end_report()
bx = COLX[3]
p.rect(bx, 1874, CW, 430, fill=BOX)
p.text(bx + 22, 1914, "IN BREVE　EN BREF", 24, "sans", True, OLIVE)
brefs = [
    ("SALDI", "Dès le 5 janvier, soldes dans presque toute l'Italie ; en Vallée d'Aoste dès le 2. (Page 2)"),
    ("SERIE A", "Du 5 au 7 janvier, dix matchs, même le jour de la Befana. (Page 4)"),
    ("SANREMO", "Stefano De Martino et 25 Campioni : le Festival approche. (Page 5)"),
]
byy = 1944
for h, b in brefs:
    p.text(bx + 22, byy + 22, h, 20, "sans", True, OLIVE)
    byy = p.para(bx + 22, byy + 50, b, 20, "serif", False, INK, CW - 44, 1.30) + 8

qy = 2312
p.hline(MX, RIGHT, qy, OLIVE, 2)
p.text(MX, qy + 36, "QUIZ LAMPO　QUIZ ÉCLAIR", 26, "sans", True, OLIVE)
p.text(RIGHT, qy + 36, "Lis la première page et choisis la bonne réponse　Les réponses sont à la page 8", 20, "sans", False, GREY, anchor="end")
qf = Flow(p, [(COLX[i], CW) for i in range(4)], qy + 54, 2540, tag="P1-quiz")
qf.ex("A2", "Choisis la réponse", "B", "L'Épiphanie est le mercredi 6 janvier",
      "L'Epifania è... A. martedì 5 gennaio · B. mercoledì 6 gennaio · C. giovedì 7 gennaio", size=21)
qf.ex("A2", "Choisis la réponse", "A", "La fête de la Befana est à Urbania",
      "La Festa Nazionale della Befana è a... A. Urbania · B. Milano · C. Venezia", size=21)
qf.ex("A2", "Choisis la réponse", "C", "Le billet de la Lotteria coûte 5 euros",
      "Un biglietto della Lotteria Italia costa... A. 50 euro · B. 1 euro · C. 5 euro", size=21)
qf.ex("A2", "Choisis la réponse", "A", "Les soldes commencent le 5 janvier",
      "I saldi cominciano... A. il 5 gennaio · B. il 6 gennaio · C. il 7 gennaio", size=21)
qf.end_report()
p.foot(1)
p.save(f"{OUT}/p1-prima.svg")
print("P1 saved, exercises so far:", len(REG))

# ================= P2 · VITA (A2) =================
CURPAGE[0] = 2
p = BSPage4()
p.band("VITA　VIE QUOTIDIENNE", "La Lucerna", "NIVEAU A2　Saldi e rientro a scuola　Soldes et rentrée des classes")

f = Flow(p, [(COLX[0], CW), (COLX[1], CW), (COLX[2], CW)], 200, 1540, tag="P2-feature")
f.title("Saldi dal 5 gennaio: sconti veri, regole chiare", 37)
f.byline("De la rédaction de La Lucerna　Niveau : A2")
f.para("Martedì 5 gennaio cominciano i saldi invernali in quasi tutta Italia: è il primo giorno feriale prima dell'Epifania, come dice la regola delle Regioni. Solo la Valle d'Aosta comincia prima, sabato 2 gennaio. I saldi durano settimane: nel Lazio fino al 1 marzo, in Lombardia fino al 5 marzo, in Veneto fino al 28 febbraio.")
f.para("Ma lo sconto è vero? La legge dice: sul cartellino deve esserci il prezzo precedente, cioè il prezzo più basso degli ultimi trenta giorni. Se un cappotto costava 120 euro a novembre e 90 euro a dicembre, il prezzo «prima» è 90 euro, non 120. Lo sconto si calcola da lì.")
f.para("E il cambio? Se la taglia è sbagliata ma il capo è perfetto, in negozio il cambio non è un diritto: decide il negozio. Chiedete prima di pagare! Se invece il capo è difettoso, la garanzia legale di due anni vale anche in saldo. Online, invece, avete 14 giorni per restituire la merce.")
f.para("E giovedì 7 gennaio si torna a scuola in quasi tutta Italia, dopo le vacanze di Natale. Solo in Sicilia si rientra venerdì 8 gennaio. Zaino pronto, calza della Befana quasi vuota: la settimana normale ricomincia.")
f.head("COME COMPRARE BENE", 25)
f.para("Tre consigli semplici: fate una lista prima di entrare in negozio; guardate il prezzo precedente, non solo la percentuale; provate il capo e chiedete le regole del cambio. Un cappotto al 50% è un affare solo se vi serve davvero.", 23.5)
f.para("Attenzione anche alle date: ogni regione decide il suo calendario dei saldi. A Trento, per esempio, ogni negozio sceglie il suo periodo, per sessanta giorni al massimo.", 23.5)
f.bridge("Note — il cartellino : la petite étiquette avec le prix. La taglia : la taille du vêtement, par exemple M ou L.")
f.box("LA FRASE PER RICORDARE", [
    ("«L'Epifania tutte le feste porta via»: dopo il 6 gennaio, le feste di Natale sono finite.", "serif", False, INK, 21.5, 1.4),
], tsize=21.5)
f.para("E la calza? Nella notte tra il 5 e il 6 gennaio i bambini appendono la calza vicino al camino o alla finestra. La mattina trovano dolci, cioccolato e, per scherzo, un pezzo di carbone di zucchero.", 23.5)
f.para("Il carbone vero, una volta, era per i bambini cattivi. Oggi è quasi sempre di zucchero nero: si mangia, ed è buono. La Befana moderna è severa solo per finta.", 23.5)
f.para("E gli adulti? Molti comprano la calza già pronta al supermercato, con dolci e cioccolatini. Altri la preparano a casa, con le loro mani: è più lenta, ma è più bella.", 23.5)
f.para("Intanto i negozi preparano le vetrine: «Saldi!», «-30%», «-50%». Le percentuali sono grandi, ma la domanda giusta è piccola: quanto costava prima, negli ultimi trenta giorni?", 23.5)
f.para("E i saldi online? La regola del prezzo precedente vale anche online, e avete sempre 14 giorni per restituire la merce, anche in saldo.", 23.5)
f.para("Un ultimo consiglio: conservate lo scontrino. Senza scontrino, anche la garanzia per un capo difettoso diventa difficile. Lo scontrino è piccolo, ma vale come un contratto.", 23.5)
f.gloss("i saldi (soldes) · il cartellino (étiquette de prix) · il prezzo precedente (prix précédent) · la taglia (taille) · il cambio (échange) · la garanzia (garantie).")
f.end_report()

ix = COLX[3]
image(p, "negozio.jpg", ix, 200, CW, 270)
cy3 = caption(p, ix, 470, CW, "Un magasin de vêtements à Trieste sur une vieille photo : dès le 5 janvier, les soldes sont dans presque toute l'Italie.",
              "Photo : Cooperative Operaie di Trieste — Wikimedia Commons, domaine public")
facts = ["5 gennaio: i saldi in quasi tutta Italia (Valle d'Aosta dal 2).",
         "Prezzo precedente: il più basso degli ultimi 30 giorni.",
         "7 gennaio: si torna a scuola; in Sicilia l'8 gennaio."]
sy3 = cy3 + 24
sh = 62 + sum(len(wrap(t, "serif", False, 21.5, CW - 44)) * 30.5 + 12 for t in facts) + 32
p.rect(ix, sy3, CW, sh, fill=BOX)
yy3 = sy3 + 16
p.text(ix + 22, yy3 + 26, "LO SAPEVI?　LE SAVAIS-TU ?", 24, "sans", True, OLIVE)
yy3 += 52
for t in facts:
    yy3 = p.para(ix + 22, yy3 + 21, t, 21.5, "serif", False, INK, CW - 44, 1.42) + 12
ey3 = sy3 + sh + 26
etvous = "E tu? Che cosa cerchi ai saldi? Écris deux phrases en italien et envoie-les à la rédaction : les meilleures paraissent dans le VOL.12 (page 7, « Lettere dei lettori »)."
eh = 62 + len(wrap(etvous, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + 20
p.rect(ix, ey3, CW, eh, fill=BOX)
yy3 = ey3 + 16
p.text(ix + 22, yy3 + 26, "E TU?　ET TOI ?", 24, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(ix + 22, yy3 + 21, etvous, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
print("P2 col3 ends", ey3 + eh)

dy = 1566
p.hline(MX, RIGHT, dy - 12, OLIVE, 2)
p.text(MX, dy + 28, "IL RIENTRO: SCUOLA, LAVORO E BUONI PROPOSITI", 28, "sans", True, OLIVE)
p.text(RIGHT, dy + 28, "Dès le 7 janvier", 20, "sans", False, GREY, anchor="end")
p.para(MX, dy + 72, "Giovedì 7 gennaio le scuole riaprono in quasi tutta Italia; in Sicilia venerdì 8. Per molti adulti è anche il primo giorno di lavoro dopo le feste: il calendario normale ricomincia, con la sveglia presto e il traffico del mattino.", 22.5, "serif", False, INK, RIGHT - MX, 1.45)
p.para(MX, dy + 196, "I buoni propositi di Capodanno sono ancora giovani: più sport, meno telefono, un libro in italiano al mese. A pagina 5 leggiamo gli studenti e gli esami di gennaio.", 21, "serif", False, INK, RIGHT - MX, 1.45)

ey = dy + 282
p.hline(MX, RIGHT, ey - 12, OLIVE, 2)
p.text(MX, ey + 28, "ESERCIZI　EXERCICES", 28, "sans", True, OLIVE)
p.text(RIGHT, ey + 28, "Les réponses sont à la page 8 · Retrouve l'exercice par son numéro", 20, "sans", False, GREY, anchor="end")
e = Flow(p, [(COLX[i], CW) for i in range(4)], ey + 56, 2580, tag="P2-ex")
e.head("A　I NUMERI DEI SALDI", 25)
e.bridge("Complète les phrases avec les chiffres du texte.")
e.ex("A2", "Complète la phrase", "5", "Les soldes commencent le 5 janvier",
     "I saldi cominciano martedì ___ gennaio.", instr="Complète", size=20, gap=8)
e.ex("A2", "Complète la phrase", "2", "En Vallée d'Aoste, les soldes commencent le 2 janvier",
     "In Valle d'Aosta i saldi cominciano il ___ gennaio.", instr="Complète", size=20, gap=8)
e.ex("A2", "Complète la phrase", "trenta", "Le prix précédent est le plus bas des trente derniers jours",
     "Il prezzo precedente è il più basso degli ultimi ___ giorni.", instr="Complète", size=20, gap=8)
e.ex("A2", "Complète la phrase", "14", "En ligne, vous avez 14 jours pour renvoyer la marchandise",
     "Online avete ___ giorni per restituire la merce.", instr="Complète", size=20, gap=8)
e.ex("A2", "Complète la phrase", "8", "En Sicile, on rentre à l'école le 8 janvier",
     "In Sicilia si torna a scuola venerdì ___ gennaio.", instr="Complète", size=20, gap=8)
e.keep_next(200)
e.head("B　IL PRESENTE", 25)
e.bridge("Complète avec le verbe au présent.")
e.ex("A2", "Complète la phrase", "cominciano", "cominciare: i saldi cominciano il 5 gennaio",
     "I saldi ___ (cominciare) il 5 gennaio.", instr="Complète", size=20, gap=8)
e.ex("A2", "Complète la phrase", "costa", "costare: il biglietto costa 5 euro",
     "Un biglietto della Lotteria ___ (costare) 5 euro.", instr="Complète", size=20, gap=8)
e.ex("A2", "Complète la phrase", "torniamo", "tornare: giovedì torniamo a scuola",
     "Giovedì 7 gennaio noi ___ (tornare) a scuola.", instr="Complète", size=20, gap=8)
e.ex("A2", "Complète la phrase", "appendono", "appendere: i bambini appendono la calza",
     "I bambini ___ (appendere) la calza vicino al camino.", instr="Complète", size=20, gap=8)
e.ex("A2", "Complète la phrase", "decide", "decidere: ogni regione decide il calendario",
     "Ogni regione ___ (decidere) il suo calendario dei saldi.", instr="Complète", size=20, gap=8)
e.keep_next(200)
e.head("C　COMPRENSIONE", 25)
e.bridge("Lis la page 2 et choisis la bonne réponse.")
e.ex("A2", "Choisis la réponse", "B", "Le prix précédent est le plus bas des 30 derniers jours",
     "Il prezzo «prima» sul cartellino è... A. il più alto · B. il più basso degli ultimi 30 giorni · C. un prezzo inventato", size=20, gap=8)
e.ex("A2", "Choisis la réponse", "A", "En magasin, l'échange de taille n'est pas un droit",
     "In negozio, il cambio di taglia... A. non è un diritto · B. è sempre obbligatorio · C. è vietato", size=20, gap=8)
e.ex("A2", "Choisis la réponse", "B", "La garantie légale dure deux ans, même en soldes",
     "La garanzia per un capo difettoso dura... A. 14 giorni · B. due anni · C. trenta giorni", size=20, gap=8)
e.ex("B1", "Choisis la réponse", "A", "Les soldes commencent le premier jour ouvrable avant l'Épiphanie",
     "I saldi cominciano... A. il primo giorno feriale prima dell'Epifania · B. il giorno di Natale · C. il 1 febbraio", size=20, gap=8)
e.keep_next(520)
e.head("D　LE PAROLE DEI SALDI", 22)
e.match_set("A2", "Associe",
            ["i saldi", "il cartellino", "la taglia", "la calza"],
            ["la taille du vêtement : S, M, L",
             "la chaussette de friandises de la Befana",
             "les remises de fin de saison",
             "la petite étiquette avec le prix"],
            ["c", "d", "a", "b"],
            ["saldi = remises de fin de saison (c)", "cartellino = étiquette avec le prix (d)",
             "taglia = taille du vêtement (a)", "calza = friandises de la Befana (b)"],
            instr="Associe les mots")
e.end_report()
p.foot(2)
p.save(f"{OUT}/p2-vita.svg")
print("P2 saved, exercises so far:", len(REG))
