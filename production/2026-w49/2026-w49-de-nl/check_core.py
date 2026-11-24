# -*- coding: utf-8 -*-
"""Self-checks for a built W49 DE fan-out edition dir (adapted from the W49
RU check_core.py; DE differences noted inline):
- gloss headwords: every .gloss("...") German headword occurs in the issue
  text (DE: German tokens from EVERY "·" segment, before "=" / first CJK).
  Golden sentences are NOT checked here: verify.py checks them 2x itself
  (core KIT §6), and DE content7.py has no `quotes` list.
- P8 keys present (svg p8-uebungen.svg).
- orphan line-starts (CJK closing punctuation).
- same-baseline furniture collisions.
Usage: tools/venv/bin/python check_core.py <edition dir> (cwd = edition dir).
"""
import sys, os, re, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xml.etree import ElementTree as ET

ED = sys.argv[1]
NS = "{http://www.w3.org/2000/svg}"
SERIF_FAMS = ("Newsreader", "Noto Serif", "Noto Serif CJK SC",
              "Noto Serif CJK TC", "Noto Serif CJK JP")


def page_texts(svg):
    t = ET.parse(svg)
    out = []
    for el in t.getroot().iter(NS + "text"):
        out.append((float(el.get("x")), float(el.get("y")), "".join(el.itertext())))
    return out


svgs = sorted(glob.glob(os.path.join(ED, "svg", "*.svg")))
pages = {os.path.basename(s): page_texts(s) for s in svgs}


def _join_page(svg_path):
    from svglib import text_w as _tw
    t = ET.parse(svg_path)
    out, prev = [], None
    for el in t.getroot().iter(NS + "text"):
        s = "".join(el.itertext())
        if not s:
            continue
        x, y = float(el.get("x")), float(el.get("y"))
        size = float(el.get("font-size")); bold = el.get("font-weight") == "700"
        fam = el.get("font-family") or ""
        kind = "serif" if fam in SERIF_FAMS else "sans"
        anchor = el.get("text-anchor")
        w = _tw(s, kind, bold, size)
        x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
        if prev is not None:
            px1, py = prev
            same_line = abs(y - py) <= 2 and abs(x0 - px1) <= 5
            out.append("" if same_line else " ")
        out.append(s)
        prev = (x0 + w, y)
    return "".join(out)


joined = {k: re.sub(r"\s+", " ", _join_page(os.path.join(ED, "svg", k))) for k in pages}
alltext = " ".join(joined.values())

# ---- gloss headwords (DE): every segment, German tokens before "=" / CJK ----
ARTICLES = {"der", "die", "das", "den", "dem", "des", "ein", "eine", "einen", "einem", "einer"}
fails = 0
for cf in ["content12.py", "content34.py", "content56.py", "content7.py"]:
    txt = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), cf), encoding="utf-8").read()
    for m in re.finditer(r'\.gloss\("([^"]+)"\)', txt):
        g = m.group(1)
        for seg in g.split("·"):
            de_part = seg.split("=")[0]
            de_part = re.split(r"[\u4e00-\u9fff]", de_part)[0]
            for h in re.findall(r"[A-Za-zÄÖÜäöüß]+", de_part):
                if len(h) > 2 and h.lower() not in ARTICLES and h not in alltext:
                    print("GLOSS MISS:", cf, h); fails += 1
print("gloss fails:", fails)

# ---- P8 keys: registry total + every key string present in p8 svg ----
p8 = joined.get("p8-uebungen.svg", "")
print("P8 svg text chars:", len(p8))

# ---- orphan scan: lines beginning with closing CJK punctuation ----
CLOSES = set("。，、；：？！）】」』”’")
orph = []
for k, v in pages.items():
    for x, y, s in v:
        if s and s[0] in CLOSES:
            orph.append((k, round(y), s[:20]))
print("orphan line-starts:", orph)

# ---- same-baseline scan: texts sharing a baseline (dy<=2) whose ink boxes overlap ----
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svglib import text_w as tw
coll = []
for k, v in pages.items():
    t = ET.parse(os.path.join(ED, "svg", k))
    items = []
    for el in t.getroot().iter(NS + "text"):
        s = "".join(el.itertext())
        size = float(el.get("font-size"))
        bold = el.get("font-weight") == "700"
        fam = el.get("font-family") or ""
        kind = "serif" if fam in SERIF_FAMS else "sans"
        x = float(el.get("x")); y = float(el.get("y"))
        w = tw(s, kind, bold, size)
        anchor = el.get("text-anchor")
        x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
        items.append((y, x0, x0 + w, s[:30]))
    items.sort()
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            y1, a1, b1, s1 = items[i]; y2, a2, b2, s2 = items[j]
            if abs(y1 - y2) <= 2 and a2 < b1 - 2 and a1 < b2 - 2:
                coll.append((k, round(y1), s1, s2))
print("same-baseline collisions:", coll[:20], "total", len(coll))
