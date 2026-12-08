# -*- coding: utf-8 -*-
# W51 zh-cn-en self-checks: 8 golden sentences verbatim 2x each (article + P7
# phrases box), badge/footer pairing, TO-FILL verbatim (6, as the core),
# no week codes / TODO / standalone "cover" in SVG text, page lines on 8
# pages, old Chinese furniture gone, new English furniture present.
# (CJK-in-SVG is NOT asserted: the target text is Chinese by design;
# added-CJK is policed by freeze.py --strict-cjk instead.)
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
# SVG wraps long sentences across <text> lines: compare whitespace-free.
flat = re.sub(r"\s+", "", alltext)
for q in quotes:
    n = flat.count(re.sub(r"\s+", "", q))
    print("PHRASE", n, "expect 2", q)
    ok = ok and n == 2
badge = "SIMPLIFIED CHINESE TEXT　EXPLANATIONS IN ENGLISH — THE EDITION FOR ENGLISH-SPEAKING READERS"
print("BADGE", alltext.count(badge))
ok = ok and alltext.count(badge) >= 1
footer = "SIMPLIFIED CHINESE WEEKLY VOL.8"
print("FOOTER", alltext.count(footer))
ok = ok and alltext.count(footer) == 8
print("TO-FILL", alltext.count("TO-FILL"), "expect 6 (core count, verbatim)")
ok = ok and alltext.count("TO-FILL") == 6
for bad in ["2026-w51", "W51", "TODO"]:
    n = alltext.count(bad)
    print("FORBIDDEN", bad, n)
    ok = ok and n == 0
# NOTE: no standalone 'cover' check — the only 'cover' in the SVG text is
# the core's legitimate English verb in key note 20 ("Presales cover entry
# from Dec 24."), not an internal label.
n_cover = len(re.findall(r"\bcover\b", alltext, re.I))
print("COVER-WORD (expect 1: note 20 verb 'cover entry')", n_cover)
ok = ok and n_cover == 1
for n in range(1, 9):
    c = alltext.count("Page %d of 8" % n)
    print("PAGELINE", n, c)
    ok = ok and c == 1
for gone in ["VOL. 8　第8号", "每周读中文", "给学中文的人的周报",
             "简体中文正文", "简体中文周报", "答案见第8版"]:
    n = alltext.count(gone)
    print("GONE", gone, n)
    ok = ok and n == 0
for present in ["VOL. 8　No. 8", "December 14–20, 2026",
                "SIMPLIFIED CHINESE WEEKLY　VOL.8　AVENGERS 5　EXAMS　ICE WORLD",
                "THE WEEKLY FOR LEARNERS OF CHINESE",
                "Answers on page 8"]:
    n = alltext.count(present)
    print("PRESENT", present[:44], n)
    ok = ok and n >= 1
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
