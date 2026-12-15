# -*- coding: utf-8 -*-
# W52 zh-tw core self-checks: quotes 2x, simplified-only scan, chart geometry.
import re, glob, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SVGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")
def texts(f):
    t = open(f, encoding="utf-8").read()
    return re.findall(r"<text[^>]*>(.*?)</text>", t, re.S)
def tc_texts(f):
    # zh-tw-ja: reader layer is Japanese (JP face); simplified-only scan
    # applies to core TC-face nodes only.
    t = open(f, encoding="utf-8").read()
    return [m.group(2) for m in re.finditer(
        r'<text[^>]*font-family="([^"]*)"[^>]*>(.*?)</text>', t, re.S)
        if "TC" in m.group(1)]
alltext = ""
for f in sorted(glob.glob(SVGDIR + "/*.svg")):
    alltext += "".join(texts(f))
quotes = ["湯圓還沒吃完，聖誕連假就來了", "請四天假，可以連放十天",
          "平安夜有八年來最大滿月", "冬至吃湯圓，香港做冬吃團年飯",
          "耶誕城最後一天是12月27日", "臺北馬拉松星期日早上六點半起跑",
          "期末考還沒考完，連假就來了", "先訂票，再排連假的行程"]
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
# P4 timeline dots Dec 20/24/27 on X0=188 X1=1371.5, 7 intervals
svg4 = open(f"{SVGDIR}/p4-sport.svg", encoding="utf-8").read()
cxs4 = [round(float(m), 2) for m in re.findall(r'<circle cx="([\d.]+)" cy="[\d.]+" r="9"', svg4)]
day4 = (1371.5 - 188) / 7.0
exp4 = [round(188 + i * day4, 2) for i in (0, 4, 7)]
print("CHART p4 dots", cxs4, "expect", exp4)
ok = ok and cxs4 == exp4
# P6 bars: widths proportional to 82/111/74/139, max 980
svg6 = open(f"{SVGDIR}/p6-deep.svg", encoding="utf-8").read()
widths = [round(float(m), 1) for m in re.findall(r'<rect x="278" y="[\d.]+" width="([\d.]+)" height="36"', svg6)]
exp6 = [round(980 * v / 139.0, 1) for v in (82, 111, 74, 139)]
print("CHART p6 bars", widths, "expect", exp6)
ok = ok and widths == exp6
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
