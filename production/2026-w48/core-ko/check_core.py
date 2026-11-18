# -*- coding: utf-8 -*-
"""W48 KO core self-checks: gloss occurrence, P7 phrases verbatim, orphan scan
(10-45 window, >=3-syllable tail, parenthesised fragments, line-start orphan
punctuation), date arithmetic. Reads SVGs + build sources only; never writes
into edition dirs."""
import os, re, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xml.etree import ElementTree as ET

GOAL = os.path.expanduser("~/workspace/goals/lucernaread-social-media-operations")
ED = os.path.expanduser("~/workspace/weekly-git/production/2026-w48/core-ko")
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
 1: ["푹", "적기", "끝물", "할인"],
 2: ["적기", "평균", "머무르", "투입하", "문항", "만점", "급수", "정기", "본격", "계절", "뜻", "아삭해", "약하", "김"],
 3: ["긴장", "풀", "추첨", "끝자락", "관측", "마무리", "끝물", "들여다보", "섞여", "겹쳐 입", "미끄러지", "돌"],
 4: ["진출권", "잔류", "일제히", "확정돼", "통산", "다시 보", "흔들", "하나가 돼"],
 5: ["가벼워", "푹", "기출문제", "배분", "기다려", "손길", "나르", "버무리", "피곤해", "졸려", "평소"],
 6: ["공정성", "간주해", "박탈돼", "총동원", "흔들려", "영향", "예정", "확정", "믿"],
 7: ["적기", "발효", "익", "아삭하", "줄임말", "심화", "예정", "채우"],
}
print("== gloss occurrence ==")
fails = 0
for pg, words in GLOSS.items():
    fn = sorted(glob.glob(os.path.join(ED, "svg", "*.svg")))[pg - 1]
    texts = [s for _, _, s in page_texts(fn)]
    joined = "\n".join(texts)
    for w in words:
        # count occurrences outside gloss lines (lines starting with 译注｜)
        prose = "\n".join(s for s in texts if not s.startswith("译注"))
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
han = date(2026, 11, 28)
for d, label in [(date(2026,11,23),"D-5"),(date(2026,11,28),"D-day"),(date(2026,11,29),"어텀페스타 마지막 날"),(date(2026,11,30),"서울 김장 적기")]:
    print(f"  {d} {d.strftime('%a')} -> {(han-d).days} days = {label}")
print("  Nov 23 weekday:", date(2026,11,23).strftime("%A"), "| Nov 26:", date(2026,11,26).strftime("%A"), "| Nov 27:", date(2026,11,27).strftime("%A"), "| Nov 28:", date(2026,11,28).strftime("%A"), "| Nov 29:", date(2026,11,29).strftime("%A"), "| Nov 30:", date(2026,11,30).strftime("%A"))
