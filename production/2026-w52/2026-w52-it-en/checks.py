# -*- coding: utf-8 -*-
# W52 it-en self-checks: 8 golden sentences (P7 FRASI quotes) verbatim with
# measured counts, footer pairing, TO-FILL == 11 (core has 11 boxed markers),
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
# built SVGs (each 1x in the P7 box; «la finale secca» also on P1 word box
# and P8 match lefts; «Panettone o pandoro?» also on P2).
quotes = [
    "«La Supercoppa torna a casa»",
    "«la finale secca»",
    "«Panettone o pandoro?»",
    "«il giorno più corto dell'anno»",
    "«i Campioni di Sanremo 2027 sono 25»",
    "«prima e imbattuta»",
    "«il pallone è quello della pallavolo»",
    "«approvato dal governo non vuol dire già legge»",
]
expected = [1, 3, 2, 1, 1, 1, 1, 1]
flat = re.sub(r"\s+", "", alltext)
for q, exp in zip(quotes, expected):
    n = flat.count(re.sub(r"\s+", "", q))
    print("PHRASE", n, "expect", exp, q[:60])
    ok = ok and n == exp
footer = "La Lucerna　ITALIAN WEEKLY　VOL.9　TEXT IN ITALIAN　EXPLANATIONS IN ENGLISH"
print("FOOTER", alltext.count(footer))
ok = ok and alltext.count(footer) == 8
n_tofill = alltext.count("TO-FILL")
print("TO-FILL", n_tofill)
ok = ok and n_tofill == 11
for bad in ["2026-w52", "W52", "TODO"]:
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
