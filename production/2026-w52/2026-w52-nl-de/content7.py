# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bslib4 import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
os.makedirs(OUT, exist_ok=True)

# ================= P7 · TAAL (A2/B1/B2) =================
CURPAGE[0] = 7
p = BSPage4()
p.band("TAAL　Sprache", "De Lucerna", "Sprache im Fokus　Drie niveaus, drie gereedschappen　Drei Stufen, drei Werkzeuge")

# ---- A2 column ----
a = Flow(p, [(COLX[0], CW)], 200, 1560, tag="P7-a2")
a.head("A2　KERSTWOORDEN", 24)
a.para("Drie woorden van deze week. Gourmetten: aan tafel je eigen pannetje bakken. «Met Kerstmis gaan we gourmetten.» De kerststol: brood met vruchten en amandelspijs. «Er ligt een kerststol op tafel.» En sterretjes: klein F1-vuurwerk dat vonken geeft. «Sterretjes mogen nog wel.»", 21.5)
a.bridge("gourmetten am Tisch im Pfännchen braten; de kerststol Weihnachtsbrot mit Früchten; sterretjes Wunderkerzen.")
a.ex("A2", "Satz vervollständigen", "gourmetten", "gourmetten = am Tisch im Pfännchen braten",
     "Met Kerstmis gaan we ___ aan tafel.", instr="Lücke ausfüllen", size=20.5, gap=6)
a.ex("A2", "Satz vervollständigen", "kerststol", "kerststol = Weihnachtsbrot mit Früchten",
     "Er ligt een ___ op tafel, met amandelspijs.", instr="Lücke ausfüllen", size=20.5, gap=6)
a.ex("A2", "Mehrfachauswahl", "B", "sterretjes sind kleines F1-Feuerwerk",
     "Sterretjes zijn... A. verboden vuurwerk · B. F1-vuurwerk dat nog mag · C. een soort koekje", size=20.5, gap=6)
a.head("HET WOORD VAN HET JAAR", 24)
a.para("Elk jaar kiest Van Dale een Woord van het Jaar. Dit jaar kiest de redactie zelf — er is geen stemming door het publiek. Het woord wordt bekend op dinsdag 15 december. 【TO-FILL T3 — Van Dale Woord van het Jaar 2026, 15 december】", 21.5)
a.ex("A2", "Mehrfachauswahl", "C", "Van Dale: Wort des Jahres am 15. Dez.",
     "Het Woord van het Jaar wordt bekend op... A. 7 december · B. 14 december · C. 15 december", size=20.5, gap=6)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　RANGTELWOORDEN", 24)
b.para("Een rangtelwoord zegt op welke plek iets staat: eerste, tweede, derde. «Bohemian Rhapsody» staat op de eerste plek, «Piano Man» op de tweede en «Jolene» op de tiende. En nummer 2000? Dat is de tweeduizendste plek — de laatste van de lijst.", 21.5)
b.para("Let op de vorm: 1 tot 19 krijgen -de (vierde, vijfde, tiende), behalve eerste, derde en achtste. Vanaf 20 krijg je -ste: twintigste, honderdste, tweeduizendste. Ook dagen: Eerste Kerstdag en Tweede Kerstdag.", 21.5)
b.bridge("rangtelwoord die Ordnungszahl: eerste erste, tweede zweite, tiende zehnte, tweeduizendste zweitausendste.")
b.ex("B1", "Satz vervollständigen", "eerste", "Ordnungszahl zu 1: eerste",
     "«Bohemian Rhapsody» staat op de ___ plek. (1)", instr="Lücke ausfüllen", size=20.5, gap=10)
b.ex("B1", "Satz vervollständigen", "tiende", "Ordnungszahl zu 10: tiende",
     "«Jolene» staat op de ___ plek. (10)", instr="Lücke ausfüllen", size=20.5, gap=10)
b.ex("B1", "Satz vervollständigen", "tweede", "Ordnungszahl zu 2: tweede",
     "Zaterdag 26 december is ___ Kerstdag. (2)", instr="Lücke ausfüllen", size=20.5, gap=10)
b.ex("B1", "Mehrfachauswahl", "C", "Ordnungszahl zu 2000: tweeduizendste",
     "De 2000e plek is de... A. tweeduizendde · B. tweeduizende · C. tweeduizendste", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　ALS-ZINNEN", 24)
c.para("Een als-zin is een voorwaarde: «Als het vuurwerkverbod werkt, wordt oudjaar rustiger.» «Als je een plaat aanvraagt, doneer je ook.» «Als de Top 2000 begint, zing ik mee.»", 21.5)
c.para("Let op de woordvolgorde: na de als-zin staat het werkwoord vooraan in de hoofdzin. Niet: «Als het verbod werkt, oudjaar wordt rustiger.» Maar: «Als het verbod werkt, wordt oudjaar rustiger.»", 21.5)
c.bridge("als wenn; nach dem als-Satz steht das Verb im Hauptsatz vorn.", w=370)
c.ex("B2", "Satz vervollständigen", "wordt", "Präsens von worden: wordt",
     "Als het verbod werkt, ___ (worden) oudjaar rustiger.", instr="Lücke ausfüllen", size=20.5, gap=10)
c.ex("B2", "Satz vervollständigen", "doneer", "doneren + Inversion: doneer je",
     "Als je een plaat aanvraagt, ___ (doneren) je ook.", instr="Lücke ausfüllen", size=20.5, gap=10)
c.ex("B2", "Satz vervollständigen", "zing", "zingen + Inversion: zing ik",
     "Als de Top 2000 begint, ___ (zingen) ik mee.", instr="Lücke ausfüllen", size=20.5, gap=10)
c.ex("B2", "Mehrfachauswahl", "B", "Nach dem als-Satz steht das Verb vorn",
     "In «Als het regent, blijf ik thuis» staat het werkwoord in de hoofdzin... A. aan het einde · B. vooraan (na de als-zin) · C. in het midden", size=20.5, gap=10)
c.end_report()

# ---- col 3: pas op + het woord + brieven ----
bx = COLX[3]
errs = [
    ("«Ik luister de Top 2000.»", "→ Je luistert naar iets: «Ik luister naar de Top 2000.»", "luisteren + naar: luisteren naar de radio."),
    ("«Als het verbod werkt, oudjaar wordt rustiger.»", "→ «... wordt oudjaar rustiger.» (werkwoord vooraan)", "Nach als steht das Verb vorn: wordt oudjaar."),
    ("«Ik heb op «Jolene» gestemd.»", "→ Dat klopt! Stemmen doe je op een liedje.", "stemmen + op: stemmen op een liedje."),
]
eh = 62 + sum((len(wrap(r[0], "serif", True, 21.5, CW - 44)) + len(wrap(r[1], "serif", False, 20.5, CW - 44)) + len(wrap(r[2], "sans", False, 19.5, CW - 44))) * 29.5 + 10 for r in errs) + 16 + 192
p.rect(bx, 200, CW, eh, fill=BOX)
yy3 = 216
p.text(bx + 22, yy3 + 26, "PAS OP!　Fehlerklinik", 23, "sans", True, OLIVE)
yy3 += 54
for wrong, right, cn in errs:
    yy3 = p.para(bx + 22, yy3 + 21, wrong, 21.5, "serif", True, OLIVE, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 21, right, 20.5, "serif", False, INK, CW - 44, 1.36)
    yy3 = p.para(bx + 22, yy3 + 20, cn, 19.5, "sans", False, GREY, CW - 44, 1.36) + 10
wy = 200 + eh + 18
wt = "«het Glazen Huis» betekent: de glazen radiostudio van Serious Request, waar dj\u2019s een week radio maken voor een goed doel."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("het Glazen Huis = das Glashaus von Serious Request: eine Woche Radio für Spenden.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "HET WOORD　Wort der Woche", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "het Glazen Huis = das Glashaus von Serious Request: eine Woche Radio für Spenden.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 18
lt = "«Hallo! Ik ben Joris en ik leer Nederlands. Vrijdag om middernacht hoor ik het eerste liedje van de Top 2000. Mijn nummer één is Bohemian Rhapsody — en met Kerstmis gaan wij gourmetten!» — Joris (voorbeeldbrief van de redactie)"
dt_nl = "Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.10."
dt_zh = "Keine echten Briefe bei Redaktionsschluss – daher der Beispielbrief; Versprechen für VOL.10."
dt_zh_w = CW - 32
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(dt_nl, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(dt_zh, "sans", False, 20, dt_zh_w)) * 29 + 10 + len(wrap("Beispielbrief, kein echter Brief. Schick uns deinen – VOL.10!", "sans", False, 20, CW - 44)) * 29 + 34 + 50
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "BRIEVEN VAN LEZERS", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, dt_nl, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, dt_zh, 20, "sans", False, GREY, dt_zh_w, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Beispielbrief, kein echter Brief. Schick uns deinen – VOL.10!", 20, "sans", False, GREY, CW - 44, 1.42)
print("P7 col3 ends", ly + lh)

# ---- P7 photo ----
ix7, iw7 = span_x(0, 2)
image(p, "boeken.jpg", ix7, 1580, iw7, 240)
cy7 = caption(p, ix7, 1820, iw7, "Boeken in een boekwinkel. In december leest heel Nederland — en zingt mee met de Top 2000.",
              "Foto: Cristina Gottardi / Unsplash — CC0")
print("P7 photo ends", cy7)

# ---- zinnen van de week (verbatim from this issue) ----
fy = 1951
p.hline(MX, RIGHT, fy - 14, OLIVE, 2)
p.text(MX, fy + 24, "ZINNEN VAN DE WEEK　Die Sätze der Woche (wörtlich aus dieser Ausgabe)", 27, "sans", True, OLIVE)
quotes = [
    ("«Nederland luistert de kerst door.»", "Die Niederlande hören zu Weihnachten Radio.", "Pagina 1"),
    ("«Donderdag 24 december om 20:00 uur sluit het Glazen Huis in Arnhem.»", "Donnerstag, 24. Dez., 20:00 Uhr: Das Glashaus in Arnhem schließt.", "Pagina 1"),
    ("«Vrijdag 25 december is het Eerste Kerstdag en zaterdag 26 december Tweede Kerstdag.»", "Freitag, 25. Dez., ist der 1. Weihnachtstag, Samstag, 26. Dez., der 2.", "Pagina 2"),
    ("«Maandag 21 december is de kortste dag van het jaar.»", "Montag, 21. Dez., ist der kürzeste Tag des Jahres.", "Pagina 2"),
    ("«Bovenaan staat opnieuw «Bohemian Rhapsody» van Queen — voor de 23e keer.»", "Bohemian Rhapsody von Queen steht wieder oben – zum 23. Mal.", "Pagina 3"),
    ("«FC Groningen – Feyenoord werd 6–5.»", "FC Groningen gegen Feyenoord endete 6–5.", "Pagina 4"),
    ("«December is donker, maar er is genoeg te doen.»", "Der Dezember ist dunkel, aber es gibt genug zu tun.", "Pagina 5"),
    ("«Alleen F1-vuurwerk: het lichtste vuurwerk, zoals sterretjes, knalerwten, trektouwtjes en kleine fonteintjes.»", "Nur F1-Feuerwerk: das leichteste Feuerwerk wie Wunderkerzen und Knallerbsen.", "Pagina 6"),
]
colw = (RIGHT - MX - GUT) // 2
col_y = [fy + 66, fy + 66]
for i, (q, cn, pg) in enumerate(quotes):
    col = i // 4
    cx = MX + col * (colw + GUT)
    yyq = p.para(cx, col_y[col] + 14, q, 21.5, "serif", False, INK, colw, 1.38)
    yyc = p.para(cx, yyq + 13, cn + " (" + pg + ")", 19.5, "sans", False, GREY, colw, 1.35)
    col_y[col] = yyc

# ---- volgende week ----
py = 2439
p.rect(MX, py, RIGHT - MX, 118, fill=CLOTH)
p.text(MX + 28, py + 44, "VOLGENDE WEEK　Vorschau auf die nächste Ausgabe (VOL.10)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Volgende week: de finale van het NK schaatsen op maandag 28 december, de eindstand van Serious Request, het einde van de Top 2000 op oudejaarsavond en de eerste oudejaarsavond zonder consumentenvuurwerk. En jullie brieven en de beste teksten van pagina 8. Tot maandag!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-taal.svg")
print("P7 saved, exercises so far:", len(REG))
