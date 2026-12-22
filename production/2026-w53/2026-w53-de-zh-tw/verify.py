# -*- coding: utf-8 -*-
"""Verification for W53 DE-ZH-TW edition (German text, Traditional Chinese explanations).
REG stats via a one-process runpy run (same as run.py); SVGs re-hashed to
prove determinism. No content-module imports outside the build dir
(tools/README lesson 11)."""
import os, re, sys, glob, hashlib
from datetime import date
BUILD = "/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-de-zh-tw"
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
    "Am Montag springen die Frauen in Oberstdorf.",
    "Die Party ist kostenlos, aber man braucht ein Ticket.",
    "Silvester, der 31. Dezember, ist kein Feiertag.",
    "Das Thema 2027 heißt: „Gutes Essen, starke Kinder“.",
    "Weiter geht es am Freitag, dem 8. Januar 2027, mit Dortmund gegen Mainz.",
    "Wichtig: Die Umfrage zeigt Wünsche, keine Garantie — aber ein Anfang ist sie allemal.",
    "Nicht alles, was angekündigt wird, gilt schon.",
    "Beschlossen oder geplant, erlaubt oder verboten: 2027 beginnt mit klaren Regeln — und einer offenen Debatte.",
]
print("P7 verbatim check (expect >=2 each; phrase 1 also in MUSTER = 3):")
ok = True
for ph in phrases:
    c = joined.count(norm(ph))
    print(f"  {c}x :: {ph[:60]}")
    ok = ok and (c >= 2)
print("verbatim OK:", ok)

for bad in ["Le Lucerna", "The Lucerna", "VOL.9", "VOL.8", "VOL.7",
            "Nikolaus", "TODO", "HINWEIS", "ERKLÄRUNGEN AUF DEUTSCH",
            "Antworten auf Seite 8", "Note — ", "Answers on page 8",
            "GERMAN WEEKLY", "EXPLANATIONS IN ENGLISH", "ONE ISSUE A WEEK",
            "Model text", "ALL ANSWERS WITH SHORT NOTES",
            "MUSTERTEXT"]:
    hits = [pg for pg, ts in all_texts.items() if any(bad in t for t in ts)]
    print(f"stale/forbidden {bad!r} on pages:", hits)

# Traditional Chinese MUST be present on every page; Simplified-only probe absent.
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
print("pages with CJK chars (expect all 8):", {pg: len(v) for pg, v in sorted(cjk.items())})
SIMP_PROBE = set("发学书会国们时说话电视脑现开关长门问题头点线让证据语讲页过还这几个么为吗个无与万乐东车马鸟鱼龙龟黄红绿蓝阳阴云风节两译读选词练题简复数称义历览馆图华庆欢积悬决错动给导经计划订俭许压装试验证认识论讨议设访课务员听产业务听")
trad = {pg: sorted(set("".join(ts)) & SIMP_PROBE) for pg, ts in all_texts.items()}
trad = {pg: v for pg, v in trad.items() if v}
print("Simplified-only probe chars (expect {}):", trad)

# headline length (SOP: LIMITS.headline other = 56, whitespace-stripped)
hl = "Frauen springen über vier Schanzen"
print("P1 headline stripped chars:", len(re.sub(r"\s", "", hl)), "(limit 56)")

# furniture: footer + page line on all 8 pages
foot = "Die Lucerna　德語週報 VOL.10　正文德語　講解繁體中文"
for pg, ts in sorted(all_texts.items()):
    joined_pg = "".join(norm(t) for t in ts)
    print(pg, "footer:", re.sub(r"\s+", "", foot) in re.sub(r"\s+", "", joined_pg),
          "pageline:", [t for t in ts if re.match(r"第\d版／共8版", t)] or re.findall(r"第\d版／共8版", joined_pg))
raw1 = open(os.path.join(SVG, "p1-front.svg"), encoding="utf-8").read()
print("P1 masthead:", "Die Lucerna" in raw1,
      "subtitle slot:", "繁體中文講解" in raw1,
      "week header:", "WOCHE VOM 28. DEZEMBER 2026 BIS 3. JANUAR 2027" in raw1)

# P1 top-band same-baseline intervals (sizes as rendered: 17pt all three)
from svglib import text_w
from bslib4 import MX, RIGHT
checks = [
    ("VOL. 10　ZEHNTE AUSGABE", MX, "start", 17, "sans", True),
    ("WÖCHENTLICH AUF DEUTSCH　每週一期", 975, "middle", 17, "sans", False),
    ("WOCHE VOM 28. DEZEMBER 2026 BIS 3. JANUAR 2027", RIGHT, "end", 17, "sans", False),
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
sub = "德語週報　VOL.10　女子跳四山"
print("P1 edition line width:", text_w(sub, "serif", True, 27) + 5 * (len(sub) - 1),
      "page width:", 1950 - 2 * MX)

# P5 chart: olive bars = Bitcoin price x 12 (58.9/40.8/48.5 -> 706.8/489.6/582)
# P6 chart: olive bars = Entlastungsbetrag x 2.2 (131/393 -> 288.2/864.6)
from bslib4 import OLIVE
raw5 = open(os.path.join(SVG, "p5-jugend.svg"), encoding="utf-8").read()
rects5 = [r for r in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"[^>]*fill="' + re.escape(OLIVE) + r'"', raw5) if float(r[2]) > 100]
print("P5 olive bars (chart widths >100, expect 385/308/287):", [r[2] for r in rects5])
raw6 = open(os.path.join(SVG, "p6-vertiefung.svg"), encoding="utf-8").read()
rects = [r for r in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"[^>]*fill="' + re.escape(OLIVE) + r'"', raw6) if float(r[2]) > 100]
print("P6 olive bars (chart widths >100, expect 556/584):", [r[2] for r in rects])

# MUSTER word count (whitespace split, as in W45)
raw8 = open(os.path.join(SVG, "p8-uebungen.svg"), encoding="utf-8").read()
text8 = "".join(re.findall(r"<text[^>]*>([^<]*)</text>", raw8))
m = re.search(r"MUSTER\s*範文（100詞）", text8)
print("MUSTER label:", m.group(0) if m else "MISSING")
model = ("Am Montag, dem 28. Dezember, springen die Frauen in Oberstdorf. Am Dienstag kommen die Sternsinger nach Münster. Am Donnerstag ist Silvester. In Berlin tanzen wir am Brandenburger Tor und schauen um Mitternacht das Feuerwerk. Am Freitag, dem 1. Januar, ist Neujahr. Wir schlafen lange und schauen das Neujahrsspringen im Fernsehen. Am Sonntag ist das Darts-Finale in London. Und am Samstag gehen wir spazieren und trinken heißen Tee. Mein Vorsatz für 2027 ist klein und klar: Ich lerne jeden Tag zehn Minuten Deutsch und laufe zweimal pro Woche. Ich wünsche allen ein frohes neues Jahr mit viel Musik und wenig Stress.")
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
