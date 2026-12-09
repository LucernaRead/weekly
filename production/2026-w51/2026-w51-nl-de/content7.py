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
a.head("A2　DECEMBERWOORDEN", 24)
a.para("Drie woorden van deze week. De fatbike: een dikke, zware elektrische fiets. «Mijn buurman rijdt op een fatbike.» Het lijnnummer: het nummer van de treinlijn. «Kijk naar het lijnnummer, niet alleen naar de bestemming.» En het pepernoten-pensioen: een grapje van Merel Westrik over het afscheid van Jeroen Kramer na 21 jaar Sinterklaasjournaal.", 21.5)
a.bridge("de fatbike Fatbike; het lijnnummer Liniennummer; het pepernoten-pensioen Pepernoten-Rente (Scherz).")
a.ex("A2", "Satz vervollständigen", "fatbike", "fatbike = Fatbike",
     "Mijn buurman rijdt op een ___.", instr="Lücke ausfüllen", size=20.5, gap=6)
a.ex("A2", "Satz vervollständigen", "lijnnummer", "lijnnummer = Liniennummer",
     "Kijk naar het ___ van de trein, niet alleen naar de bestemming.", instr="Lücke ausfüllen", size=20.5, gap=6)
a.ex("A2", "Mehrfachauswahl", "B", "pepernoten-pensioen: Scherz über Kramers Abschied",
     "«Het pepernoten-pensioen» is... A. een pensioen van pepernoten · B. een grapje van Merel Westrik · C. een liedje", size=20.5, gap=6)
a.head("WOORDEN VAN HET JAAR", 24)
a.para("Elk jaar kiezen woordenboeken een woord van het jaar. Cambridge koos human (menselijk), Collins koos mogging. Oxford maakte de winnaar bekend op dinsdag 1 december: slopaganda — propagandatekst van slechte kwaliteit, gemaakt met generatieve AI en verspreid op internet.", 21.5)
a.ex("A2", "Mehrfachauswahl", "C", "Das Oxford-Wort des Jahres ist slopaganda",
     "Het woord van het jaar van Oxford is... A. human · B. mogging · C. slopaganda", size=20.5, gap=6)
a.end_report()

# ---- B1 column ----
b = Flow(p, [(COLX[1], CW)], 200, 1560, tag="P7-b1")
b.head("B1　ZULLEN + INFINITIEF", 24)
b.para("Nederlands vertelt over de toekomst met zullen + infinitief. De infinitief staat aan het einde: «Maandag zullen we de hele Top 2000-lijst horen.» «Dinsdag zal de Eerste Kamer stemmen over het Belastingplan.» «Zaterdag zal de kerstvakantie beginnen.»", 21.5)
b.para("Let op: zullen verandert met het onderwerp. Ik zal, jij zult, hij/zij zal, wij zullen, jullie zullen, zij zullen. En in spreektaal zeg je vaak gaan + infinitief: «Morgen ga ik naar de kerstmarkt.»", 21.5)
b.bridge("zullen = werden; zullen + Infinitiv drückt Zukunft aus, der Infinitiv steht am Satzende. Auch gaan + Infinitiv drückt Zukunft aus.")
b.ex("B1", "Satz vervollständigen", "zullen", "wij + zullen: zullen horen",
     "Maandag ___ (zullen) we de hele Top 2000-lijst horen.", instr="Lücke ausfüllen", size=20.5, gap=10)
b.ex("B1", "Satz vervollständigen", "zal", "de Eerste Kamer, Singular: zal stemmen",
     "Dinsdag ___ (zullen) de Eerste Kamer stemmen over het Belastingplan.", instr="Lücke ausfüllen", size=20.5, gap=10)
b.ex("B1", "Satz vervollständigen", "zal", "de kerstvakantie, Singular: zal beginnen",
     "Zaterdag ___ (zullen) de kerstvakantie beginnen.", instr="Lücke ausfüllen", size=20.5, gap=10)
b.ex("B1", "Mehrfachauswahl", "C", "zullen + Infinitiv ist Futur",
     "«Wij zullen stemmen» is... A. de verleden tijd · B. het perfectum · C. de toekomst", size=20.5, gap=10)
b.end_report()

# ---- B2 column ----
c = Flow(p, [(COLX[2], CW)], 200, 1560, tag="P7-b2")
c.head("B2　ALS-ZINNEN", 24)
c.para("Een als-zin is een voorwaarde: «Als de Eerste Kamer het plan aanneemt, geldt het vanaf 1 januari 2027.» «Als Buma zijn advies geeft, weet het kabinet meer.» «Als je stemt, kies je mee.»", 21.5)
c.para("Let op de woordvolgorde: na de als-zin staat het werkwoord vooraan in de hoofdzin. Niet: «Als de Eerste Kamer nee zegt, het plan wordt verworpen.» Maar: «Als de Eerste Kamer nee zegt, wordt het plan verworpen.»", 21.5)
c.bridge("als = wenn; nach einem als-Satz steht das Verb des Hauptsatzes an erster Stelle.", w=370)
c.ex("B2", "Satz vervollständigen", "geldt", "gelden im Präsens: geldt",
     "Als de Eerste Kamer het plan aanneemt, ___ (gelden) het vanaf 1 januari.", instr="Lücke ausfüllen", size=20.5, gap=10)
c.ex("B2", "Satz vervollständigen", "weet", "weten im Präsens: weet",
     "Als Buma zijn advies geeft, ___ (weten) het kabinet meer.", instr="Lücke ausfüllen", size=20.5, gap=10)
c.ex("B2", "Satz vervollständigen", "kies je", "kiezen im Präsens + Inversion: kies je",
     "Als je stemt, ___ (kiezen) je mee.", instr="Lücke ausfüllen", size=20.5, gap=10)
c.ex("B2", "Mehrfachauswahl", "B", "Nach als-Satz: Verb des Hauptsatzes zuerst",
     "In «Als het regent, blijf ik thuis» staat het werkwoord in de hoofdzin... A. aan het einde · B. vooraan (na de als-zin) · C. in het midden", size=20.5, gap=10)
c.end_report()

# ---- col 3: pas op + het woord + brieven ----
bx = COLX[3]
errs = [
    ("«Ik ga naar de fatbike.»", "→ Je rijdt op een fatbike: «Ik rijd op een fatbike.»", "Fatbike: op … rijden, nicht naar … gaan"),
    ("«Als de Eerste Kamer nee zegt, het plan wordt verworpen.»", "→ «... wordt het plan verworpen.» (werkwoord vooraan)", "Nach als: Verb zuerst: wordt het plan."),
    ("«Ik heb de Top 2000 gestemd.»", "→ Je stemt op iets: «Ik heb op de Top 2000 gestemd.»", "stemmen + op: stemmen op de Top 2000."),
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
wt = "«de fatbike» betekent: een dikke, zware elektrische fiets met dikke banden. Vanaf 14 jaar mag je erop rijden."
wh = 62 + len(wrap(wt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap("fatbike = Fatbike: E-Bike, breite Reifen, ab 14.", "sans", False, 20, CW - 44)) * 29 + 28
p.rect(bx, wy, CW, wh, fill="#f0eee5")
yy3 = wy + 16
p.text(bx + 22, yy3 + 26, "HET WOORD　Wort der Woche", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, wt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
p.para(bx + 22, yy3 + 20, "fatbike = Fatbike: E-Bike, breite Reifen, ab 14.", 20, "sans", False, GREY, CW - 44, 1.42)
ly = wy + wh + 18
lt = "«Hallo! Ik ben Joris en ik leer Nederlands. Maandag hoor ik de hele Top 2000-lijst: mijn nummer één is Bohemian Rhapsody. Zaterdag ga ik naar de kerstmarkt in Maastricht!» — Joris (voorbeeldbrief van de redactie)"
dt_nl = "Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.9."
dt_zh = "Bis Redaktionsschluss keine echten Briefe — Musterbrief, Versprechen für VOL.9."
dt_zh_w = CW - 32
lh = 62 + len(wrap(lt, "serif", False, 21.5, CW - 44)) * 30.5 + 12 + len(wrap(dt_nl, "serif", False, 21.5, CW - 44)) * 30.5 + 10 + len(wrap(dt_zh, "sans", False, 20, dt_zh_w)) * 29 + 10 + len(wrap("Musterbrief der Redaktion, kein echter Leserbrief. Schick uns deinen Brief und deinen Aufsatz — wir drucken sie in VOL.9!", "sans", False, 20, CW - 44)) * 29 + 34 + 50
p.rect(bx, ly, CW, lh, fill=BOX)
yy3 = ly + 16
p.text(bx + 22, yy3 + 26, "BRIEVEN VAN LEZERS", 23, "sans", True, OLIVE)
yy3 += 52
yy3 = p.para(bx + 22, yy3 + 21, lt, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 21, dt_nl, 21.5, "serif", False, INK, CW - 44, 1.42) + 10
yy3 = p.para(bx + 22, yy3 + 20, dt_zh, 20, "sans", False, GREY, dt_zh_w, 1.42) + 10
p.para(bx + 22, yy3 + 20, "Musterbrief, kein echter Leserbrief. Schick uns deinen Brief — wir drucken ihn in VOL.9!", 20, "sans", False, GREY, CW - 44, 1.42)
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
p.text(MX, fy + 24, "ZINNEN VAN DE WEEK　Die Sätze der Woche (wörtlich aus den Artikeln dieser Ausgabe)", 27, "sans", True, OLIVE)
quotes = [
    ("«Sybrand Buma haalt de deadline van donderdag 17 december niet.»", "Sybrand Buma schafft die Frist am Donnerstag, dem 17. Dezember, nicht.", "Pagina 1"),
    ("«Het kabinet van D66, VVD en CDA heeft geen meerderheid in de Tweede Kamer.»", "Das Kabinett aus D66, VVD und CDA hat keine Mehrheit im Unterhaus.", "Pagina 1"),
    ("«Zaterdag 19 december begint de kerstvakantie.»", "Am Samstag, dem 19. Dezember, beginnen die Weihnachtsferien.", "Pagina 2"),
    ("«Zondag 13 december gaat de nieuwe dienstregeling van NS in.»", "Am Sonntag, dem 13. Dezember, tritt der neue NS-Fahrplan in Kraft.", "Pagina 2"),
    ("«Maandag 14 december is het zover: dan hoor je de hele Top 2000-lijst — alle 2000 liedjes.»", "Montag, 14. Dezember: die vollständige Top-2000-Liste — alle 2000 Songs.", "Pagina 3"),
    ("«Speelronde 17 is volgend weekend, van vrijdag 18 tot zondag 20 december — de laatste volledige ronde vóór de winterstop.»", "Der 17. Spieltag ist am nächsten Wochenende, 18.–20. Dezember — die letzte volle Runde vor der Winterpause.", "Pagina 4"),
    ("«Vrijdag 18 december begint het: 3FM Serious Request.»", "Am Freitag, dem 18. Dezember, beginnt es: 3FM Serious Request.", "Pagina 5"),
    ("«De Eerste Kamer kan een wetsvoorstel alleen aannemen of verwerpen — niet wijzigen.»", "Der Senat kann ein Gesetz nur annehmen oder ablehnen — nicht ändern.", "Pagina 6"),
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
p.text(MX + 28, py + 44, "VOLGENDE WEEK　Vorschau auf die nächste Ausgabe (VOL.9)", 24, "sans", True, ONCLOTH)
p.para(MX + 28, py + 84, "Maandag 14 december hoor je de hele Top 2000-lijst en dinsdag 15 december stemt de Eerste Kamer over het Belastingplan — de uitslagen lees je in VOL.9. Verder: jullie brieven en de beste teksten van pagina 8, en de uitslagen van speelronde 16. Tot maandag!", 21, "serif", False, "#cac8ba", RIGHT - MX - 56, 1.36)
p.foot(7)
p.save(f"{OUT}/p7-taal.svg")
print("P7 saved, exercises so far:", len(REG))
