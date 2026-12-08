# -*- coding: utf-8 -*-
# W51 it-en self-checks: 8 golden sentences (P7 FRASI quotes) verbatim with
# measured counts, footer pairing, TO-FILL == 8 (core has 8 boxed markers),
# no week codes / standalone "cover" / TODO in SVG text, page lines on 8 pages.
import re, glob, sys, os
SVGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")

def texts(f):
    t = open(f, encoding="utf-8").read()
    return re.findall(r"<text[^>]*>(.*?)</text>", t, re.S)

alltext = ""
for f in sorted(glob.glob(SVGDIR + "/*.svg")):
    alltext += "".join(texts(f))
ok = True
# P7 FRASI DELLA SETTIMANA quotes, verbatim; counts measured from the
# built SVGs (each 1x in the P7 box; "Caro Natale!" also 1x in the P2 text).
quotes = [
    "Mercoledì 16 dicembre: due film, un solo giorno!",
    "«Caro Natale!»",
    "«la tregua di Natale»",
    "«sono indiscrezioni, non l'elenco ufficiale»",
    "«la Lazio resta l'unica squadra imbattuta»",
    "«dieci anni di prove, poi il palco»",
    "«il calendario è stretto»",
    "«approvato dal governo non vuol dire già legge»",
]
expected = [1, 2, 1, 1, 1, 1, 1, 1]
flat = re.sub(r"\s+", "", alltext)
for q, exp in zip(quotes, expected):
    n = flat.count(re.sub(r"\s+", "", q))
    print("PHRASE", n, "expect", exp, q[:60])
    ok = ok and n == exp
footer = "La Lucerna　ITALIAN WEEKLY　VOL.8　TEXT IN ITALIAN　EXPLANATIONS IN ENGLISH"
print("FOOTER", alltext.count(footer))
ok = ok and alltext.count(footer) == 8
n_tofill = alltext.count("TO-FILL")
print("TO-FILL", n_tofill)
ok = ok and n_tofill == 8
for bad in ["2026-w51", "W51", "TODO"]:
    n = alltext.count(bad)
    print("FORBIDDEN", bad, n)
    ok = ok and n == 0
n_cover = len(re.findall(r"\bcover\b", alltext, flags=re.I))
print("FORBIDDEN cover(word)", n_cover)
ok = ok and n_cover == 0
for n in range(1, 9):
    c = alltext.count("Page %d of 8" % n)
    print("PAGELINE", n, c)
    ok = ok and c == 1
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
