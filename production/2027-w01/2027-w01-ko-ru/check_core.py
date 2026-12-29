# -*- coding: utf-8 -*-
"""W01 ko-ru self-checks: gloss occurrence, P7 phrases verbatim, orphan scan
(10-45 window, >=3-syllable tail, parenthesised fragments, line-start orphan
punctuation), date arithmetic. Reads SVGs + build sources only; never writes
into edition dirs."""
import os, re, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xml.etree import ElementTree as ET

GOAL = os.path.expanduser("~/workspace/goals/lucernaread-social-media-operations")
ED = "/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ko-ru"
BUILD = os.path.dirname(os.path.abspath(__file__))

def page_texts(svg):
    root = ET.parse(svg).getroot()
    ns = "{http://www.w3.org/2000/svg}"
    out = []
    for t in root.iter(ns + "text"):
        s = "".join(t.itertext())
        out.append((float(t.get("x")), float(t.get("y")), s))
    return out

# ---- 1. gloss occurrence: every glossed Korean headword must occur in
# prose on the same page (gloss lines themselves excluded) ----
# Gloss headwords are extracted from gloss() calls in sources by hand list:
# (page, headword forms as they appear in prose)
GLOSS = {
 1: ["얼음낚시", "개막", "소한", "시상식"],
 2: ["소한", "절기", "태양", "위치", "빛축제", "마지막", "이어지", "설날", "연휴", "기차표", "예매", "전망", "평년", "장갑", "챙기", "두껍", "늦어지", "정하", "확인하"],
 3: ["시상식", "무대", "진행", "출연", "투표", "기리", "현장", "순서", "부문", "문화", "이어지", "추위", "약속", "실제", "안내", "고르", "수상", "결과"],
 4: ["실내", "경기", "만나", "공식", "배구", "대진", "최종", "썰매", "헬멧", "실력", "안전", "출구", "위험하"],
 5: ["발표", "가전", "소개하", "생중계", "주제", "로봇", "예고", "다시보기", "전시", "참가", "화제", "현장", "계획", "고비", "기록", "매일", "투표", "마감"],
 6: ["연납", "공제", "연세액", "기한", "연말정산", "기부", "환급", "급여", "대상", "예매", "예상", "사실", "상품권", "입장", "실제"],
 7: ["요일", "날짜", "잊", "기간", "횟수", "얼"],
}
print("== gloss occurrence ==")
fails = 0
for pg, words in GLOSS.items():
    fn = sorted(glob.glob(os.path.join(ED, "svg", "*.svg")))[pg - 1]
    texts = [s for _, _, s in page_texts(fn)]
    joined = "\n".join(texts)
    for w in words:
        # count occurrences outside gloss lines (lines starting with Пояснение — )
        prose = "\n".join(s for s in texts if not s.startswith("Пояснение —"))
        if w not in prose:
            print(f"  P{pg} MISS: {w}")
            fails += 1
print("  gloss fails:", fails)

# ---- 2. P7 phrases verbatim (whitespace-insensitive) against tagged pages ----
print("== P7 phrases ==")
phrases = [
 ("11월 7일은 입동이에요", 0),  # placeholder replaced below
]
# real phrases extracted from content7.py quotes list
import ast
src7 = open(os.path.join(BUILD, "content7.py"), encoding="utf-8").read()
m = re.search(r"quotes = \[(.*?)\n\]", src7, re.S)
pairs = re.findall(r'\("「(.*?)」", "(.*?)", "(.*?)"\)', m.group(1))
ok = True
for q, cn, pg in pairs:
    pnum = int(pg[0])
    fn = sorted(glob.glob(os.path.join(ED, "svg", "*.svg")))[pnum - 1]
    page = "".join(s for _, _, s in page_texts(fn))
    norm = lambda s: re.sub(r"\s+", "", s)
    if norm(q) not in norm(page):
        print(f"  NOT VERBATIM on p{pnum}: {q}")
        ok = False
    else:
        print(f"  ok p{pnum}: {q}")
print("  phrases all verbatim:", ok)

# ---- 3. orphan scan: 10-45 window ----
print("== orphan scan (window 10-45, >=3-syllable tail) ==")
from svglib import wrap, text_w
# Reconstruct wrapped lines per text element is not possible from SVG alone
# (SVG holds already-wrapped lines). Scan rendered lines: group by (page, x, size)
# using y-gaps: consecutive text elements with same x and y-step 10..45 that
# form a paragraph are approximated by same-x runs. Report: final line of a
# run that is a parenthesised fragment or a short tail, and runs starting
# with orphan punctuation.
ORPHAN_START = set(")]}〉》.,!?%:;」』】")
hangul = lambda ch: 0xAC00 <= ord(ch) <= 0xD7A3
def syllables(s):
    return sum(1 for ch in s if hangul(ch))
issues = []
for pi, fn in enumerate(sorted(glob.glob(os.path.join(ED, "svg", "*.svg"))), 1):
    texts = page_texts(fn)
    texts.sort(key=lambda t: (t[1], t[0]))
    # group into runs by x (rounded) and y-step
    runs = []
    for x, y, s in texts:
        if runs and abs(x - runs[-1][-1][0]) < 3 and 10 <= y - runs[-1][-1][1] <= 45 and len(runs[-1]) < 30:
            runs[-1].append((x, y, s))
        else:
            runs.append([(x, y, s)])
    for run in runs:
        if len(run) < 2:
            continue
        last = run[-1][2].strip()
        # parenthesised fragment: last line ends with ) or is "(...)" alone
        tail = last
        if tail.endswith(")") or tail.endswith("」") or tail.startswith("("):
            # count syllables after last space in the fragment's final segment
            seg = tail.split()[-1] if tail.split() else tail
            if syllables(seg) >= 3 or tail in ("(6면)",):
                issues.append((pi, "PAREN-FRAG", run[-1][1], last))
        # line-start orphan punctuation (excluding opening quotes handled by wrap)
        first = run[1][2].strip() if len(run) > 1 else ""
        if first and first[0] in ORPHAN_START:
            issues.append((pi, "START-PUNCT", run[1][1], first))
        # >=3-syllable tail: last line short relative to previous, tail segment
        # after last space in last line has >=3 syllables AND last line is
        # much shorter than the line above (single-word/short tail)
        prev = run[-2][2].strip()
        if len(last) <= 6 and syllables(last) >= 3 and len(prev) >= 14:
            # only flag if last line looks like a stranded verb ending / fragment
            if last.endswith(("요.", "요", "예요.", "예요", "어요.", "어요")) or ")" in last:
                issues.append((pi, "SHORT-TAIL", run[-1][1], last))
for it in issues:
    print(" ", it)
print("  orphan issues:", len(issues))

# ---- 4. date arithmetic ----
print("== dates ==")
from datetime import date
for d in [date(2027,1,3), date(2027,1,4), date(2027,1,5), date(2027,1,6), date(2027,1,7), date(2027,1,8), date(2027,1,9), date(2027,1,10), date(2027,1,15), date(2027,1,16), date(2027,1,20), date(2027,1,24), date(2027,1,31), date(2027,2,1), date(2027,2,5), date(2027,2,7), date(2027,2,9)]:
    print(f"  {d} {d.strftime('%A')}")
