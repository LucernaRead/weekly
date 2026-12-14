# -*- coding: utf-8 -*-
# W52 fr-de self-checks: 8 golden sentences verbatim (core counts),
# badge/footer pairing, TO-FILL markers = 10, no week codes in SVG text,
# page lines on 8 pages.
import re, glob, sys, os
SVGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")

def texts(f):
    t = open(f, encoding="utf-8").read()
    return re.findall(r"<text[^>]*>(.*?)</text>", t, re.S)

alltext = ""
for f in sorted(glob.glob(SVGDIR + "/*.svg")):
    alltext += "".join(texts(f))
ok = True
quotes = [
    "Cette année, Noël tombe un vendredi.",
    "Les Français prévoient sept cadeaux en moyenne, contre neuf l'an dernier.",
    "Lundi 21 décembre, le solstice d'hiver commence à 21 h 50.",
    "À Strasbourg, le marché de Noël ferme le jeudi 24 décembre à 18 heures.",
    "Shana Mendes, Miss Nord-Pas-de-Calais, a été élue Miss France 2027.",
    "Dimanche 27 décembre, sept matches de rugby se jouent le même jour.",
    "Il est prévu que les soldes commenceront le mercredi 6 janvier.",
    "Si les cadeaux étaient moins nombreux, ils pourraient coûter plus cher chacun.",
]
expected = [4, 2, 2, 3, 3, 3, 4, 4]
flat = re.sub(r"\s+", "", alltext)
for q, exp in zip(quotes, expected):
    n = flat.count(re.sub(r"\s+", "", q))
    print("PHRASE", n, "expect", exp, q[:60])
    ok = ok and n == exp
badge = "FRANZÖSISCHER TEXT　DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER"
print("BADGE", alltext.count(badge))
ok = ok and alltext.count(badge) >= 1
footer = "FRANZÖSISCHE WOCHENZEITUNG VOL.9"
print("FOOTER", alltext.count(footer))
ok = ok and alltext.count(footer) == 8
print("TO-FILL", alltext.count("TO-FILL"))
ok = ok and alltext.count("TO-FILL") == 10
for bad in ["2026-w52", "W52", "cover", "TODO"]:
    n = alltext.count(bad)
    print("FORBIDDEN", bad, n)
    ok = ok and n == 0
for n in range(1, 9):
    c = alltext.count("Seite %d von 8" % n)
    print("PAGELINE", n, c)
    ok = ok and c == 1
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
