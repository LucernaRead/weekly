# -*- coding: utf-8 -*-
# W51 zh-tw core self-checks: phrases 2x, simplified-only scan, chart geometry.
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
quotes = ["雙子座流星雨今晚到極大", "《沙丘》星期二先上，《復聯》星期三接著來",
          "臺北馬拉松星期日早上六點半起跑", "暖冬還沒走，首波冷氣團還沒來",
          "劉德華星期五在紅館開唱", "莫內《睡蓮》來台北了",
          "福袋一袋249元，頭獎是台積電股票", "先看時間軸，再排一週的行程"]
ok = True
for q in quotes:
    n = alltext.count(q)
    print("PHRASE", n, q)
    ok = ok and n == 2
# simplified-only scan
# simplified-only scan (Chinese text only). 国 and 学 are NOT in this set:
# they are standard Japanese shinjitai kanji (国際/国家/学ぶ) and occur
# only inside Japanese notes/glosses in this edition. The Chinese text is
# core-identical and contains neither character.
simp_only = set("邮说龙马发观欢对让认识语读书报纸电话车门问间见风云气头")
cjk = set(ch for ch in alltext if "\u4e00" <= ch <= "\u9fff")
print("SIMP_ONLY_HITS", sorted(simp_only & cjk))
ok = ok and not (simp_only & cjk)
# P4 timeline dots: X0=188, X1=1371.5, DAY=(X1-X0)/4, days 16/17/18/19/20;
# dots on Dec 16, 17, 19, 20 (indices 0, 1, 3, 4) — no dot on Dec 18.
svg4 = open(f"{SVGDIR}/p4-sport.svg", encoding="utf-8").read()
cxs4 = [round(float(m), 2) for m in re.findall(r'<circle cx="([\d.]+)" cy="[\d.]+" r="9"', svg4)]
day4 = (1371.5 - 188) / 4.0
exp4 = [round(188 + i * day4, 2) for i in (0, 1, 3, 4)]
print("CHART p4 dots", cxs4, "expect", exp4)
ok = ok and cxs4 == exp4
# P6 timeline dots: X0=188, X1=1371.5, DAY=(X1-X0)/6, days Dec 14/15/16/17/18/19/20
# (idx 0,1,2,3,4,5,6); dots on Dec 14/15/16/18/20 (idx 0,1,2,4,6) — no dot
# on Dec 17 or Dec 19.
svg6 = open(f"{SVGDIR}/p6-deep.svg", encoding="utf-8").read()
cxs6 = [round(float(m), 2) for m in re.findall(r'<circle cx="([\d.]+)" cy="[\d.]+" r="9"', svg6)]
day6 = (1371.5 - 188) / 6.0
exp6 = [round(188 + i * day6, 2) for i in (0, 1, 2, 4, 6)]
print("CHART p6 dots", cxs6, "expect", exp6)
ok = ok and cxs6 == exp6
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
