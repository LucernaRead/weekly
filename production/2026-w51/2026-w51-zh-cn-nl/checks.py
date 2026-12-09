# -*- coding: utf-8 -*-
# W51 zh-cn-nl self-checks (SVG text): 8 golden quotes verbatim 2x each
# (bare Chinese phrase: article 1x + P7 1x), their Dutch translations 1x
# each in P7, badge/footer pairing, TO-FILL verbatim (6, as the core:
# 2 markers per fill item), no week codes / TODO, standalone "cover"
# 0x (the core note "Presales cover entry..." is English explanation
# and was translated to Dutch),
# old English explanation strings 0x, page lines on 8 pages.
# Adapted from 2026-w51-es-nl/checks.py. Chinese is CORE here, so there
# is no CJK=0 check; instead old-English-spot-checks are 0x.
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
    "预售破亿",
    "去之前，先看公告",
    "三餐四季",
    "先看出发，再看过弯",
    "先考这一轮",
    "曲线第一次拐了头",
    "词元登顶",
    "先看数字，再看说法",
]
flat = re.sub(r"\s+", "", alltext)
for q in quotes:
    n = flat.count(re.sub(r"\s+", "", q))
    print("QUOTE", n, "expect 2", q)
    ok = ok and n == 2
nl_quotes = [
    "De voorverkoop brak de 100 miljoen yuan.",
    "Kijk vóór je gaat naar de aankondiging.",
    "Drie maaltijden per dag, vier seizoenen per jaar.",
    "Let op de start, dan op de bochten.",
    "Eerst komt de schriftelijke ronde.",
    "De curve boog voor het eerst om.",
    "Token staat bovenaan.",
    "Kijk eerst naar de cijfers, dan naar de beweringen.",
]
for q in nl_quotes:
    n = flat.count(re.sub(r"\s+", "", q))
    print("NL-QUOTE", n, "expect 1", q[:50])
    ok = ok and n == 1
badge = "TEKST IN HET VEREENVOUDIGD CHINEES\u3000UITLEG IN HET NEDERLANDS"
print("BADGE", alltext.count(badge))
ok = ok and alltext.count(badge) >= 1
footer = "简体中文周报 VOL.8"
print("FOOTER", alltext.count(footer))
ok = ok and alltext.count(footer) == 8
print("TO-FILL", alltext.count("TO-FILL"), "expect 6 (core count, verbatim)")
ok = ok and alltext.count("TO-FILL") == 6
for bad in ["2026-w51", "W51", "TODO"]:
    n = alltext.count(bad)
    print("FORBIDDEN", bad, n)
    ok = ok and n == 0
n_cover = len(re.findall(r"\bcover\b", alltext, re.I))
print("COVER-WORD", n_cover, "expect 0 (core note 'Presales cover entry from Dec 24.' was translated to Dutch)")
ok = ok and n_cover == 0
for old in ["Presales broke ¥100 million.", "Before you go, check the notice.",
            "Three meals a day, four seasons a year.", "Watch the start, then the turns.",
            "The written round comes first.", "The curve turned for the first time.",
            "Token takes the top spot.", "Check the numbers first, then the claims.",
            "Star Awards results, to be filled before press time.",
            "PMGC/PGC champions, to be filled before press time.",
            "Post-exam reactions, to be filled before press time."]:
    n = alltext.count(old)
    print("OLD-EN", n, "expect 0", old[:50])
    ok = ok and n == 0
print("NOTITIES", alltext.count("Notities｜"), "expect >= 1")
ok = ok and alltext.count("Notities｜") >= 1
for n in range(1, 9):
    c = alltext.count("Pagina %d van 8" % n)
    print("PAGELINE", n, c)
    ok = ok and c == 1
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
