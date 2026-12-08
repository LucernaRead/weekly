# -*- coding: utf-8 -*-
# W51 zh-cn-fr self-checks: phrases 2x, traditional-only scan, P6 bar geometry.
import re, glob, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SVGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")

def texts(f):
    t = open(f, encoding="utf-8").read()
    return re.findall(r"<text[^>]*>(.*?)</text>", t, re.S)

alltext = ""
for f in sorted(glob.glob(SVGDIR + "/*.svg")):
    alltext += "".join(texts(f))
# phrases: 8 quotes verbatim, exactly 2x each (article + P7)
quotes = ["预售破亿", "去之前，先看公告", "三餐四季", "先看出发，再看过弯",
          "先考这一轮", "曲线第一次拐了头", "词元登顶", "先看数字，再看说法"]
ok = True
for q in quotes:
    n = alltext.count(q)
    print("PHRASE", n, q)
    ok = ok and n == 2
# traditional-only scan (target is Simplified; no traditional-only char may appear)
trad_only = set("郵說國龍馬發觀歡對讓認識語學讀書報紙電話車門問間見風雲氣頭麼還週會來過這這個們為")
cjk = set(ch for ch in alltext if "\u4e00" <= ch <= "\u9fff")
print("TRAD_ONLY_HITS", sorted(trad_only & cjk))
ok = ok and not (trad_only & cjk)
# P6 chart bars: BARX0=268, SCALE=1.85, values 474/438/388/343/347
svg6 = open(f"{SVGDIR}/p6-shendu.svg", encoding="utf-8").read()
widths = [round(float(m), 2) for m in re.findall(r'<rect x="268(?:\.0)?" y="[\d.]+" width="([\d.]+)" height="28"', svg6)]
exp = [round(v * 1.85, 2) for v in (474, 438, 388, 343, 347)]
print("CHART p6 bars", widths, "expect", exp)
ok = ok and widths == exp
# P6 bar labels present
for lab in ("474万", "438万", "388万", "343万", "347万"):
    print("LABEL", lab, alltext.count(lab))
    ok = ok and alltext.count(lab) >= 1
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
