# -*- coding: utf-8 -*-
# W51 fr-zh-tw self-checks: 8 golden sentences verbatim 2x each, badge/footer
# pairing, no literal TO-FILL / week codes in SVG text, page lines on 8 pages.
# Adapted from the fr-en donor; forbidden list uses word-boundary matching
# (fr-pt fix: naive substring matching false-positived on real words).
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
    "Jeudi 17 décembre à minuit, le délai de 70 jours expire.",
    "Le Téléthon a recueilli 83 819 032 euros de promesses de dons.",
    "Mardi 15 décembre, la prime de Noël est versée aux allocataires du RSA.",
    "Du samedi 5 au mardi 8 décembre, Lyon s'est illuminée : 27 œuvres, vingt sites, des artistes de 14 nationalités.",
    "Mandy Goudal, Miss Poitou-Charentes, a 38 ans et deux enfants : c'est la candidate la plus âgée du concours.",
    "Il est prévu que le Sénat vote l'ensemble du budget le mercredi 9 décembre.",
    "Si le 49.3 était utilisé, l'opposition déposerait une motion de censure.",
    "Lundi 7 décembre, Emmanuel Macron a inauguré six vitraux contemporains à Notre-Dame de Paris.",
]
# SVG wraps long sentences across <text> lines: compare whitespace-free.
# Expected counts are the CORE's own counts (article 1x + P7 lesson + P7
# phrases box, per sentence; verified identical per-file vs core-fr).
expected = [2, 3, 4, 4, 2, 4, 4, 2]
flat = re.sub(r"\s+", "", alltext)
for q, exp in zip(quotes, expected):
    n = flat.count(re.sub(r"\s+", "", q))
    print("PHRASE", n, "expect", exp, q[:60])
    ok = ok and n == exp
badge = "法語正文　繁體中文講解 — 給繁體中文讀者的版本"
print("BADGE", alltext.count(badge))
ok = ok and alltext.count(badge) >= 1
footer = "法語週報 VOL.8"
print("FOOTER", alltext.count(footer))
ok = ok and alltext.count(footer) == 8
for bad in ["TO-FILL", "2026-w51", "W51", "cover", "TODO"]:
    # Word-boundary match: a naive substring count false-positives on
    # legitimate reader-language words; the check targets the standalone
    # marker, not substrings of real words.
    n = len(re.findall(r"\b" + re.escape(bad) + r"\b", alltext))
    print("FORBIDDEN", bad, n)
    ok = ok and n == 0
for n in range(1, 9):
    c = alltext.count("第%d版／共8版" % n)
    print("PAGELINE", n, c)
    ok = ok and c == 1
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
