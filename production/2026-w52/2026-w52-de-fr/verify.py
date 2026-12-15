# -*- coding: utf-8 -*-
"""Verification for W52 de-fr (German text, French explanations).
REG stats via a one-process runpy run (same as run.py); SVGs re-hashed to
prove determinism. No content-module imports outside the build dir
(tools/README lesson 11)."""
import os, re, sys, glob, hashlib
from datetime import date
BUILD = "/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-de-fr"
sys.path.insert(0, BUILD)
ED = BUILD
SVG = os.path.join(ED, "svg")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

before = {os.path.basename(p): sha(p) for p in glob.glob(os.path.join(SVG, "*.svg"))}

import runpy
os.chdir(BUILD)
for f in ["content12.py", "content34.py", "content56.py", "content7.py", "content8.py"]:
    runpy.run_path(f, run_name="__main__")
import bslib4
REG = bslib4.REG
from collections import Counter
bypage = Counter(e["page"] for e in REG)
bylevel = Counter(e["level"] for e in REG)
bytype = Counter(e["type"] for e in REG)
print("TOTAL:", len(REG))
print("by page:", dict(sorted(bypage.items())))
print("by level:", dict(sorted(bylevel.items())))
print("by type:", dict(sorted(bytype.items())))
nums = [e["n"] for e in REG]
print("numbering continuous 1..N:", nums == list(range(1, len(REG) + 1)))

after = {os.path.basename(p): sha(p) for p in glob.glob(os.path.join(SVG, "*.svg"))}
print("SVGs byte-identical after verify run:", before == after)

# SOP 1.1 style audit (coordinator 2026-11-10): paper/badges/palette + no old style
import svglib
style_ok = (
    svglib.PAPER == "#fbfaf6" and svglib.INK == "#302c28" and svglib.OLIVE == "#46581f"
    and svglib.CLOTH == "#37402f" and svglib.GOOSE == "#f6e08e" and svglib.ONCLOTH == "#f4efe1"
    and svglib.BOX == "#f0eee5" and svglib.LINE == "#d8d2c4" and svglib.GREY == "#6f675d"
    and bslib4.LV_COLOR == {"A2": "#5c6e30", "B1": "#46581f", "B2": "#37402f"}
    and bslib4.MX == 88 and bslib4.CONTENT_BOTTOM == 2560)
src_all = ""
for _f in ["bslib4.py", "svglib.py", "content12.py", "content34.py", "content56.py", "content7.py", "content8.py"]:
    src_all += open(os.path.join(BUILD, _f), encoding="utf-8").read()
old_style = [h for h in ["#f7f1e2", "#c9a227", "#d4af37", "#8b6914"] if h in src_all.lower()]
print("SOP 1.1 style audit (paper/badges/palette/margins):", style_ok,
      "| old-style hexes found:", old_style)

def texts_of(path):
    raw = open(path, encoding="utf-8").read()
    return re.findall(r"<text[^>]*>(.*?)</text>", raw)

all_texts = {}
for p in sorted(glob.glob(os.path.join(SVG, "*.svg"))):
    all_texts[os.path.basename(p)] = texts_of(p)
vol = sum(len(t) for ts in all_texts.values() for t in ts)
print("text volume (chars, no separators):", vol)

def norm(s):
    s = s.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    return re.sub(r"\s+", " ", s).strip()

joined = norm(" ".join(norm(t) for ts in all_texts.values() for t in ts))
phrases = [
    "Am Mittwoch, dem 23. Dezember, singt Deutschland im Stadion.",
    "Das Original kommt aus Berlin: Bei Union Berlin singen die Fans seit 2003.",
    "Heiligabend ist am Donnerstag, dem 24. Dezember — aber er ist kein Feiertag.",
    "Eine Tasse kostet 2026 im Durchschnitt etwa 4,60 Euro.",
    "Kein Fußball an Weihnachten: Die Bundesliga macht Winterpause.",
    "In den deutschen Top 100 sind schon 54 Weihnachtssongs.",
    "Familien müssen Restbeträge des Jahresbetrags von bis zu 3.539 Euro bis zum 31. Dezember abrufen, sonst verfallen sie.",
    "Die Antwort gibt nicht die Sprache, sondern das nächste Jahr.",
]
print("P7 verbatim check (expect >=2 each; phrase 1 also in MUSTER = 3):")
ok = True
for ph in phrases:
    c = joined.count(norm(ph))
    print(f"  {c}x :: {ph[:60]}")
    ok = ok and (c >= 2)
print("verbatim OK:", ok)

for bad in ["Le Lucerna", "The Lucerna", "VOL.8", "VOL.7", "VOL.6",
            "Nikolaus", "TODO", "ERKLÄRUNGEN AUF DEUTSCH", "HINWEIS", "Antworten auf Seite 8", "Und Sie?", "译注", "德语周报", "第", "版练习", "范文"]:
    hits = [pg for pg, ts in all_texts.items() if any(bad in t for t in ts)]
    print(f"stale/forbidden {bad!r} on pages:", hits)

# No CJK characters anywhere in the SVGs (de-de edition: German only).
# Excluded: U+3000 (the SOP-mandated full-width separator) and the three
# characters inside the inlined brand moth (assets/lucerna-moth.svg).
import unicodedata
def _cjk_chars(ts):
    out = set()
    for t in ts:
        for ch in t:
            if ch in "　三色蛾":
                continue
            if (0x4E00 <= ord(ch) <= 0x9FFF or 0x3400 <= ord(ch) <= 0x4DBF
                    or 0x3040 <= ord(ch) <= 0x30FF or 0xAC00 <= ord(ch) <= 0xD7AF):
                out.add(ch)
    return out
cjk = {pg: sorted(_cjk_chars(ts)) for pg, ts in all_texts.items() if _cjk_chars(ts)}
print("pages with real CJK chars (expect {}):", cjk)

# headline length (SOP: LIMITS.headline other = 56, whitespace-stripped)
hl = "Deutschland singt im Stadion"
print("P1 headline stripped chars:", len(re.sub(r"\s", "", hl)), "(limit 56)")

# furniture: footer + page line on all 8 pages
foot = "Die Lucerna　HEBDO ALLEMAND VOL.9　TEXTES EN ALLEMAND　EXPLICATIONS EN FRANÇAIS"
for pg, ts in sorted(all_texts.items()):
    joined_pg = "".join(norm(t) for t in ts)
    print(pg, "footer:", re.sub(r"\s+", "", foot) in re.sub(r"\s+", "", joined_pg),
          "pageline:", [t for t in ts if re.match(r"Page \d sur 8", t)] or re.findall(r"Page \d sur 8", joined_pg))
raw1 = open(os.path.join(SVG, "p1-front.svg"), encoding="utf-8").read()
print("P1 masthead:", "Die Lucerna" in raw1,
      "subtitle slot:", "TEXTES EN ALLEMAND" in raw1 and "EXPLICATIONS EN FRANÇAIS" in raw1,
      "week header:", "WOCHE VOM 21. BIS 27. DEZEMBER 2026" in raw1)

# P1 top-band same-baseline intervals (sizes as rendered: 17pt all three)
from svglib import text_w
from bslib4 import MX, RIGHT
checks = [
    ("VOL. 9　NEUNTE AUSGABE", MX, "start", 17, "sans", True),
    ("WÖCHENTLICH AUF DEUTSCH　CHAQUE SEMAINE", 975, "middle", 17, "sans", False),
    ("WOCHE VOM 21. BIS 27. DEZEMBER 2026", RIGHT, "end", 17, "sans", False),
]
ivs = []
for s, x, a, size, kind, bold in checks:
    w = text_w(s, kind, bold, size)
    iv = (x - w / 2, x + w / 2) if a == "middle" else ((x - w, x) if a == "end" else (x, x + w))
    ivs.append((s[:20], iv))
    print(f"  topband {s[:30]:32s} {iv[0]:.0f}..{iv[1]:.0f}")
for i in range(len(ivs)):
    for j in range(i + 1, len(ivs)):
        assert ivs[i][1][1] <= ivs[j][1][0] or ivs[j][1][1] <= ivs[i][1][0], f"OVERLAP {ivs[i]} {ivs[j]}"
print("P1 top band: no same-baseline overlap")

# P1 edition subtitle width (27pt, spacing 5): must fit inside the page
sub = "HEBDO ALLEMAND　VOL.9　L'ALLEMAGNE CHANTE"
print("P1 edition line width:", text_w(sub, "serif", True, 27) + 5 * (len(sub) - 1),
      "page width:", 1950 - 2 * MX)

# P5 chart: olive bars = Bitcoin price x 12 (58.9/40.8/48.5 -> 706.8/489.6/582)
# P6 chart: olive bars = Entlastungsbetrag x 2.2 (131/393 -> 288.2/864.6)
from bslib4 import OLIVE
raw5 = open(os.path.join(SVG, "p5-jugend.svg"), encoding="utf-8").read()
rects5 = [r for r in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"[^>]*fill="' + re.escape(OLIVE) + r'"', raw5) if float(r[2]) > 100]
print("P5 olive bars (chart widths >100, expect 438/405.6/356.4):", [r[2] for r in rects5])
raw6 = open(os.path.join(SVG, "p6-vertiefung.svg"), encoding="utf-8").read()
rects = [r for r in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"[^>]*fill="' + re.escape(OLIVE) + r'"', raw6) if float(r[2]) > 100]
print("P6 olive bars (chart widths >100, expect 556/584):", [r[2] for r in rects])

# MUSTER word count (whitespace split, as in W45)
raw8 = open(os.path.join(SVG, "p8-uebungen.svg"), encoding="utf-8").read()
text8 = "".join(re.findall(r"<text[^>]*>([^<]*)</text>", raw8))
m = re.search(r"MUSTER\s*Texte modèle \((\d+) mots\)", text8)
print("MUSTER label:", m.group(0) if m else "MISSING")
model = ("Am Montag, dem 21. Dezember, ist die längste Nacht des Jahres. Am Mittwoch, dem 23. Dezember, singt Deutschland im Stadion. In Düsseldorf werden mehr als 40.000 Menschen erwartet. Am Donnerstag, dem 24. Dezember, ist Heiligabend. Die Geschäfte schließen um 14 Uhr. Am Freitag und am Samstag sind Feiertage. Wir trinken Glühwein und schauen Aschenbrödel im Fernsehen. Am Sonntag, dem 27. Dezember, beginnt die Vierschanzentournee in Oberstdorf. Die Frauen springen erstmals an allen vier Orten mit. Ich wünsche allen ein frohes Fest und ein gutes neues Jahr mit viel Musik. Und am 29. Dezember kommen die Sternsinger nach Münster in Westfalen.")
print("MUSTER words (whitespace split):", len(model.split()))
print("MUSTER strict words (standalone dash excluded):",
      len([w for w in model.split() if w != "—"]))

# min font size per page in PDF points (SVG units x 0.75: page 1462.5pt / 1950 units)
for p in sorted(glob.glob(os.path.join(SVG, "*.svg"))):
    raw = open(p, encoding="utf-8").read()
    sizes = [float(x) for x in re.findall(r'font-size="([0-9.]+)"', raw)]
    print(os.path.basename(p), "min SVG font:", min(sizes), "-> PDF pt:", min(sizes) * 0.75)
print("P8 answers floor check (>= 9.75pt):",
      min(float(x) for x in re.findall(r'font-size="([0-9.]+)"', raw8)) * 0.75 >= 9.75)

# chart + date arithmetic spot checks
print("chart: 2 x 25 =", 2 * 25, "| 2 x 33 =", 2 * 33, "| 2 x 17 =", 2 * 17, "| 2 x 22 =", 2 * 22)
print("chart: 393 - 131 =", 393 - 131, "| 131 x 3 =", 131 * 3)
print("chart: 58.9 -> 40.8 =", round((40.8 - 58.9) / 58.9 * 100, 1), "%")
print("13 Dec + 7 days =", date(2026, 12, 13).toordinal() + 7 == date(2026, 12, 20).toordinal())
print("20 Dec + 1 day =", date(2026, 12, 20).toordinal() + 1 == date(2026, 12, 21).toordinal())
print("8 Dec + 7 days =", date(2026, 12, 8).toordinal() + 7 == date(2026, 12, 15).toordinal())
print("11 Dec + 7 days =", date(2026, 12, 11).toordinal() + 7 == date(2026, 12, 18).toordinal())
print("2 Dec + 5 days =", date(2026, 12, 2).toordinal() + 5 == date(2026, 12, 7).toordinal())

# registry freeze vs core (page/level/key/note identical 150/150)
import json
_core_reg = json.load(open("/home/hatch/workspace/weekly-git/production/2026-w52/core-de/reg.json", encoding="utf-8"))
_mism = [(a["n"], a, b) for a, b in zip(_core_reg, REG)
         if (a["page"], a["level"], a["key"], a["note"]) != (b["page"], b["level"], b["key"], b["note"])]
print("registry freeze vs core (page/level/key/note):", len(REG) - len(_mism), "/", len(_core_reg), "mismatches:", _mism[:5])
assert not _mism and len(REG) == len(_core_reg) == 150
