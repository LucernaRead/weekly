# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · TAAL (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("TAAL　LA LINGUA", "De Lucerna", "Focus sulla lingua　Drie niveaus, drie gereedschappen　Tre livelli, tre strumenti")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　KERSTWOORDEN", 24)
a.para("De woorden van deze week horen bij afscheid en Kerstmis: uitzwaaien, de kaars, de kerstmarkt en het kaarslicht. Op 6 december zwaaien we Sinterklaas uit: tot volgend jaar! Op 11 december gaan de kaarsen aan in Gouda.", 21.5)
a.para("Een kaars geeft licht in het donker. Op de kerstmarkt koop je kaarsen, cadeaus en lekkers. En kaarslicht is het licht van de kaarsen — zacht, warm en gezellig. Onthoud ook: stemmen is kiezen — je stemt op de Top 2000.", 21.5)
a.bridge("uitzwaaien salutare; de kaars candela. de kerstmarkt mercatino di Natale; het kaarslicht la luce delle candele.")
a.ex("A2", "Completare le frasi", "uitzwaaien", "uitzwaaien = salutare",
     "Op 6 december gaan wij Sinterklaas ___.", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Completare le frasi", "kaars", "kaars = candela",
     "Een ___ geeft licht in het donker.", instr="Completa", size=20.5, gap=10)
a.ex("A2", "Scelta unica", "B", "kerstmarkt è un mercato con luci e regali",
     "«De kerstmarkt» is... A. een liedje · B. een markt met lichtjes en cadeaus · C. een boek", size=20.5, gap=10)
a.ex("A2", "Completare le frasi", "Kaarslicht", "kaarslicht = la luce delle candele",
     "Gouda bij ___ is een feest van licht.", instr="Completa", size=20.5, gap=10)
a.head("WOORDEN VAN HET JAAR", 24)
a.para("Elk jaar kiezen woordenboeken een woord van het jaar. Cambridge koos human, Collins koos mogging. Oxford maakte de winnaar bekend op 1 december. Wat is jouw Nederlandse woord van 2026?", 21.5)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　HET PERFECTUM", 24)
b.para("Nederlands vertelt over het verleden met het perfectum: hebben of zijn + voltooid deelwoord. Voorbeelden: «Ik heb gestemd op de Top 2000.» «Wij zijn naar Gouda geweest.» «Flower In A Hurricane is geklommen naar nummer 7.»", 21.5)
b.para("Let op: zijn gebruik je bij gaan, komen, klimmen en blijven — «Ik ben naar Groningen gegaan.» Het voltooid deelwoord eindigt vaak op -d of -t: gestemd, gemaakt, gekeken. Of het is onregelmatig: gezongen, gewonnen, geschreven.", 21.5)
b.bridge("gestemd ha votato; geweest è stato; gekeken ha guardato; gezongen ha cantato. Il passato prossimo parla di ciò che è già successo.")
b.ex("B1", "Completare le frasi", "heb gestemd", "Il passato prossimo di stemmen: heb gestemd",
     "Ik ___ (stemmen) op de Top 2000.", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Completare le frasi", "zijn geweest", "Il passato prossimo di gaan: zijn geweest",
     "Wij ___ (gaan) naar Gouda.", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Completare le frasi", "is geklommen", "klimmen prende zijn: is geklommen",
     "Flower In A Hurricane ___ (klimmen) naar nummer 7.", instr="Completa", size=20.5, gap=10)
b.ex("B1", "Scelta unica", "B", "heb gestemd è il passato prossimo",
     "«Heb gestemd» is... A. de verleden tijd · B. het perfectum · C. de toekomst", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　DE LIJDENDE VORM", 24)
c.para("De Eerste Kamer kan een wetsvoorstel alleen aannemen of verwerpen — niet wijzigen. In de lijdende vorm zeg je: «Het plan wordt aangenomen.» «Het plan wordt verworpen.» «De boom wordt ontstoken.»", 21.5)
c.para("De lijdende vorm is: worden + voltooid deelwoord. In het perfectum: «Het plan is aangenomen.» Wie doet het? Dat staat er niet bij — de nadruk ligt op het plan, niet op de Kamer.", 21.5)
c.bridge("aannemen approvare; verwerpen respingere; wijzigen modificare. Passivo: wordt aangenomen è approvato.", w=370)
c.ex("B2", "Completare le frasi", "aangenomen", "aangenomen è il participio passato passivo di aannemen",
     "Het plan wordt ___ door de Eerste Kamer.", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Scelta unica", "B", "wordt aangenomen è la voce passiva",
     "«Het plan wordt aangenomen» is... A. actief · B. passief (lijdende vorm) · C. een vraag", size=20.5, gap=10)
c.ex("B2", "Completare le frasi", "wordt", "worden, presente: wordt",
     "De boom ___ ontstoken rond 19:50 uur.", instr="Completa", size=20.5, gap=10)
c.ex("B2", "Completare le frasi", "verworpen", "verworpen è il participio passato passivo di verwerpen",
     "Als de Eerste Kamer nee zegt, wordt het plan ___.", instr="Completa", size=20.5, gap=10)
c.end_report()

# ---- col 3: pas op + het woord + brieven ----
bx = COLX[3]
errs = [
    ("«Ik stem voor de Top 2000.»", "→ Je stemt op een liedje of een lijst: «Ik stem op de Top 2000.» Vóór stem je bij een voorstel of een plan.", "op: canzone, classifica, partito; vóór: proposta, piano."),
    ("«Ik ga naar de markt in Haarlem.»", "→ In december bedoel je: «Ik ga naar de kerstmarkt in Haarlem.»", "A dicembre: kerstmarkt, non markt."),
    ("«De boom wordt ontsteken.»", "→ Het voltooid deelwoord is ontstoken: «De boom wordt ontstoken.»", "Participio passato di ontsteken: ontstoken."),
    ("«Als de Eerste Kamer nee zegt, het plan valt.»", "→ Na de als-zin staat het werkwoord vooraan: «... valt het plan.»", "Dopo als: il verbo prima, valt het plan."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 192
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "PAS OP!　ATTENZIONE!", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 18
wt = "«kaarslicht» betekent: het licht van kaarsen in het donker."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("kaarslicht = la luce delle candele.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "HET WOORD　PAROLA DELLA SETTIMANA", 17, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "kaarslicht = la luce delle candele.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 18
lt = "«Hallo! Ik ben Sanne en ik leer Nederlands. Maandag stem ik op de Top 2000: mijn nummer één is Bohemian Rhapsody. Vrijdag kijk ik naar Gouda bij Kaarslicht — de boom gaat rond 19:50 uur aan!» — Sanne (voorbeeldbrief van de redactie)"
dt_nl = "Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.8."
dt_zh = "Nessuna lettera vera né miglior testo — un esempio; nel VOL.8."
dt_zh_w = CW - 32
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(dt_nl, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(dt_zh, "sans", False, 20, dt_zh_w)) * 29 + 10 + len(wrap("Manda le tue — nel VOL.8!", "sans", False, 20, CW - 44)) * 29 + 34 + 50
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "BRIEVEN VAN LEZERS", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, dt_nl, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, dt_zh, 20, "sans", False, GREY, dt_zh_w, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Manda le tue — nel VOL.8!", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- P7 photo (W47: every page carries a public-domain image) ----
ix7, iw7 = span_x(0, 2)
image(p, "boeken.jpg", ix7, 1580, iw7, 240)
cy7 = caption(p, ix7, 1820, iw7, "Boeken in een boekwinkel. In december leest heel Nederland — en zingt mee met de Top 2000.",
              "Foto: Cristina Gottardi / Unsplash — CC0")
print("P7 photo ends", cy7)

# ---- zinnen van de week (verbatim from this issue) ----
fy = 1951
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ZINNEN VAN DE WEEK　Le frasi della settimana (prese parola per parola da questo numero)", 27, "sans", True, OLIVE)
quotes = [
    ("«Op maandag 7 december om 17:00 uur hoor je de top 10 van de Top 2000 op NPO Radio 2»", "Lunedì 7 dicembre alle 17:00 sentirai la top 10 del Top 2000.", "Pagina 1"),
    ("«Stemmen kan tot 16:00 uur — dan sluit de stemming»", "Il voto finisce alle 16:00.", "Pagina 1"),
    ("«Op 6 december zwaaien we Sinterklaas uit: tot volgend jaar!»", "Il 6 dicembre salutiamo Sinterklaas.", "Pagina 7"),
    ("«De boom is een geschenk van de Noorse zusterstad Kongsberg, 20 tot 30 meter hoog»", "Quest'albero è un regalo della città gemella norvegese di Kongsberg.", "Pagina 3"),
    ("«PSV won met 4–0 van Go Ahead Eagles en staat bovenaan met 32 punten»", "Il PSV vince 4–0 in casa contro il Go Ahead Eagles e guida con 32 punti.", "Pagina 4"),
    ("«De 3voor12 Award 2026, de juryprijs voor het beste Nederlandse album, ging naar Elmer — voor het album MAN, OH MAN!»", "Il premio 2026 è andato a Elmer.", "Pagina 5"),
    ("«De Eerste Kamer kan een wetsvoorstel alleen aannemen of verwerpen — niet wijzigen»", "La Eerste Kamer può solo approvare o respingere un disegno di legge.", "Pagina 6"),
    ("«Wie werkt, betaalt belasting over het loon»", "Chi lavora paga le tasse sul salario.", "Pagina 6"),
]
colw = (RIGHT - MX - GUT) // 2
col_y = [fy + 66, fy + 66]
for i, (q, cn, pg) in enumerate(quotes):
    col = i // 4
    cx = MX + col * (colw + GUT)
    yyq = p.para(cx, col_y[col] + 21, q, 21.5, "serif", False, INK, colw, 1.38)
    yyc = p.para(cx, yyq + 20, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
    col_y[col] = yyc

# ---- volgende week ----
py = 2439
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "VOLGENDE WEEK　La prossima settimana (VOL.8)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Maandag 14 december hoor je de hele Top 2000-lijst — en dinsdag 15 december stemt de Eerste Kamer over het Belastingplan. Verder: jullie brieven en de beste teksten van pagina 8. En de kerstvakantie begint op zaterdag 19 december. Tot maandag!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-taal.svg")
print("P7 saved, exercises so far:", len(REG))
