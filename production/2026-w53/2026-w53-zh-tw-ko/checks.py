# -*- coding: utf-8 -*-
# W53 zh-tw core self-checks: quotes 2x, simplified-only scan, chart geometry.
import re, glob, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SVGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
def texts(f):
    t = open(f, encoding="utf-8").read()
    return re.findall(r"<text[^>]*>(.*?)</text>", t, re.S)
def tc_texts(f):
    # zh-tw-ko: reader layer is Korean (KR face); simplified-only scan
    # applies to core TC-face nodes only.
    t = open(f, encoding="utf-8").read()
    return [m.group(2) for m in re.finditer(
        r'<text[^>]*font-family="([^"]*)"[^>]*>(.*?)</text>', t, re.S)
        if "TC" in m.group(1)]
alltext = ""
for f in sorted(glob.glob(SVGDIR + "/*.svg")):
    alltext += "".join(texts(f))
quotes = ["一個午夜，兩座城市，三天連假", "請四天假，可以連放十天",
          "北捷四十二小時不收班，散場這樣走", "最長的煙火不在台北",
          "連假球場不休息，職籃週末開打", "五月天進戲院跨年",
          "別人放連假，高三在倒數", "新年第一天，薪水單先變了"]
ok = True
for q in quotes:
    n = alltext.count(q)
    print("PHRASE", n, q)
    ok = ok and n == 2
simp_only = set("邮说国龙马发观欢对让认识语学读书报纸电话车门问间见风云气头")
tctext = ""
for f in sorted(glob.glob(SVGDIR + "/*.svg")):
    tctext += "".join(tc_texts(f))
cjk = set(ch for ch in tctext if "\u4e00" <= ch <= "\u9fff")
print("SIMP_ONLY_HITS", sorted(simp_only & cjk))
ok = ok and not (simp_only & cjk)
# P4 timeline dots Dec30/Jan1/Jan3 on X0=188 X1=1371.5, 6 intervals
svg4 = open(f"{SVGDIR}/p4-sport.svg", encoding="utf-8").read()
cxs4 = [round(float(m), 2) for m in re.findall(r'<circle cx="([\d.]+)" cy="[\d.]+" r="9"', svg4)]
day4 = (1371.5 - 188) / 6.0
exp4 = [round(188 + i * day4, 2) for i in (2, 4, 6)]
print("CHART p4 dots", cxs4, "expect", exp4)
ok = ok and cxs4 == exp4
# P6 bars: widths proportional to 17280/20008/29500/30900, max 980
svg6 = open(f"{SVGDIR}/p6-deep.svg", encoding="utf-8").read()
widths = [round(float(m), 1) for m in re.findall(r'<rect x="278" y="[\d.]+" width="([\d.]+)" height="36"', svg6)]
exp6 = [round(980 * v / 30900.0, 1) for v in (17280, 20008, 29500, 30900)]
print("CHART p6 bars", widths, "expect", exp6)
ok = ok and widths == exp6
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
