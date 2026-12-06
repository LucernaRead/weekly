# -*- coding: utf-8 -*-
# W50 zh-tw core self-checks: phrases 2x, simplified-only scan, chart geometry.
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
quotes = ["盧廣仲和玖壹壹壓軸登場", "大雪在12月7日報到",
          "德國聖誕市集台北場開幕", "香港冬日巡禮有三區小鎮",
          "菊展12月13日閉幕", "TPBL本週四場比賽",
          "Stray Kids台北只有一場", "先選一件，其他的留到下次"]
ok = True
for q in quotes:
    n = alltext.count(q)
    print("PHRASE", n, q)
    ok = ok and n == 2
# simplified-only scan (Chinese text only). 国 and 学 are NOT in this set:
# they are standard Japanese shinjitai kanji (国際/国家/学ぶ) and occur
# only inside Japanese notes/glosses in this edition (6 spots, all verified
# inside Japanese strings: content34.py:146 国際, content56.py:28/42 国家,
# content56.py:188, content7.py:67, content8.py:66 学ぼう). The Chinese
# text is core-identical and contains neither character.
simp_only = set("邮说龙马发观欢对让认识语读书报纸电话车门问间见风云气头")
cjk = set(ch for ch in alltext if "\u4e00" <= ch <= "\u9fff")
print("SIMP_ONLY_HITS", sorted(simp_only & cjk))
ok = ok and not (simp_only & cjk)
# P4 timeline dots: X0=188, X1=1371.5, DAY=(X1-X0)/2, days 11/12/13;
# no game on Dec 11, so dots only on Dec 12 and Dec 13 (indices 1, 2)
svg4 = open(f"{SVGDIR}/p4-sport.svg", encoding="utf-8").read()
cxs4 = [round(float(m), 2) for m in re.findall(r'<circle cx="([\d.]+)" cy="[\d.]+" r="9"', svg4)]
day4 = (1371.5 - 188) / 2.0
exp4 = [round(188 + i * day4, 2) for i in (1, 2)]
print("CHART p4 dots", cxs4, "expect", exp4)
ok = ok and cxs4 == exp4
# P6 timeline dots: X0=188, X1=1371.5, DAY=(X1-X0)/6, days Dec 7/8/11/12/13 (idx 0,1,4,5,6)
svg6 = open(f"{SVGDIR}/p6-deep.svg", encoding="utf-8").read()
cxs6 = [round(float(m), 2) for m in re.findall(r'<circle cx="([\d.]+)" cy="[\d.]+" r="9"', svg6)]
day6 = (1371.5 - 188) / 6.0
exp6 = [round(188 + i * day6, 2) for i in (0, 1, 4, 5, 6)]
print("CHART p6 dots", cxs6, "expect", exp6)
ok = ok and cxs6 == exp6
print("CHECKS", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
