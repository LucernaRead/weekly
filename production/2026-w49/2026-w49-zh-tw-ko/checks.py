# -*- coding: utf-8 -*-
# W49 zh-tw core self-checks: phrases 2x, simplified-only scan, chart geometry.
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
quotes = ["《善男信女》奪得最佳劇情片", "阿信第一次開個人演唱會",
          "冬天真的來了", "德國聖誕市集連續第七年在台舉辦",
          "《善男信女》現正熱映中", "臺灣閱讀節邁入第15年",
          "12月5日，台港同夜開唱", "先選一件，其他的留到下次"]
ok = True
for q in quotes:
    n = alltext.count(q)
    print("PHRASE", n, q)
    ok = ok and n == 2
# simplified-only scan
simp_only = set("邮说国龙马发观欢对让认识语学读书报纸电话车门问间见风云气头")
cjk = set(ch for ch in alltext if "\u4e00" <= ch <= "\u9fff")
print("SIMP_ONLY_HITS", sorted(simp_only & cjk))
ok = ok and not (simp_only & cjk)
# P4 timeline dots: X0=188, X1=1371.5, DAY=(X1-X0)/4, days 2/4/5/6
svg4 = open(f"{SVGDIR}/p4-sport.svg", encoding="utf-8").read()
cxs4 = [round(float(m), 2) for m in re.findall(r'<circle cx="([\d.]+)" cy="[\d.]+" r="9"', svg4)]
day4 = (1371.5 - 188) / 4.0
exp4 = [round(188 + i * day4, 2) for i in (0, 2, 3, 4)]
print("CHART p4 dots", cxs4, "expect", exp4)
ok = ok and cxs4 == exp4
# P6 timeline dots: X0=188, X1=1371.5, DAY=(X1-X0)/6, days 12/2,12/3,12/4,12/5,12/6 (idx 2..6)
svg6 = open(f"{SVGDIR}/p6-deep.svg", encoding="utf-8").read()
cxs6 = [round(float(m), 2) for m in re.findall(r'<circle cx="([\d.]+)" cy="[\d.]+" r="9"', svg6)]
day6 = (1371.5 - 188) / 6.0
exp6 = [round(188 + i * day6, 2) for i in (2, 3, 4, 5, 6)]
print("CHART p6 dots", cxs6, "expect", exp6)
ok = ok and cxs6 == exp6
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
