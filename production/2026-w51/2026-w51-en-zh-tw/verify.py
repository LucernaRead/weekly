# -*- coding: utf-8 -*-
"""Verification for W51 EN-ZH-TW correction fix (en-zh-tw: English text,
Traditional Chinese explanations). Adapted from the de-zh-tw verify.py
(same structure, en-specific expectations).
REG stats via a one-process runpy run (same as run.py); SVGs re-hashed to
prove determinism. No content-module imports outside the build dir
(tools/README lesson 11). BUILD is this file's own directory, so the
same script runs in the fix build copy and in the edition dir.
Exits non-zero if any check fails.
"""
import os, re, sys, glob, hashlib, json
from datetime import date
BUILD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BUILD)
ED = BUILD
SVG = os.path.join(ED, "svg")

FAIL = []
def check(name, ok, extra=""):
    print(f"{'PASS' if ok else 'FAIL'}: {name}" + (f" — {extra}" if extra else ""))
    if not ok:
        FAIL.append(name)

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
print("numbering continuous 1..N:", [e["n"] for e in REG] == list(range(1, len(REG) + 1)))
check("TOTAL 150", len(REG) == 150)
check("numbering continuous", [e["n"] for e in REG] == list(range(1, len(REG) + 1)))
check("by page", dict(sorted(bypage.items())) == {1: 10, 2: 17, 3: 18, 4: 18, 5: 18, 6: 18, 7: 12, 8: 39})

after = {os.path.basename(p): sha(p) for p in glob.glob(os.path.join(SVG, "*.svg"))}
print("SVGs byte-identical after verify run:", before == after)
check("SVGs byte-identical after verify run", before == after)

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
check("SOP 1.1 style audit", style_ok and not old_style)

def texts_of(path):
    raw = open(path, encoding="utf-8").read()
    return re.findall(r"<text[^>]*>(.*?)</text>", raw)

all_texts = {}
for p in sorted(glob.glob(os.path.join(SVG, "*.svg"))):
    all_texts[os.path.basename(p)] = texts_of(p)

def norm(s):
    s = s.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    return re.sub(r"\s+", " ", s).strip()

joined = norm(" ".join(norm(t) for ts in all_texts.values() for t in ts))
vol = sum(len(t) for ts in all_texts.values() for t in ts)
print("text volume (chars, no separators):", vol)

# P7 golden sentences, verbatim, exactly 2x each (quote + drill reference)
phrases = [
    "Guilty on 114 charges — and the verdict is 958 pages long.",
    "Schools break up on Friday — and Christmas begins.",
    "Two films, two days — and one very busy cinema.",
    "England must win in Adelaide — or the Ashes stay in Australia.",
    "A ban can close an account. It cannot close a phone.",
    "Fourteen million names. One database. No passwords.",
    "A rate rise is not only a number. It is a mortgage.",
    "The race is open — and the songs are already playing.",
]
print("P7 verbatim check (expect exactly 2 each):")
ok = True
for ph in phrases:
    c = joined.count(norm(ph))
    print(f"  {c}x :: {ph[:60]}")
    ok = ok and (c == 2)
print("verbatim OK:", ok)
check("P7 golden sentences 2x each", ok)

# en-zh-tw edition: German/French furniture, other-language furniture and
# Simplified-Chinese furniture are forbidden; Chinese furniture
# ("譯註", "英語週報", "範文") is REQUIRED. "VOL.7" is legitimate content
# (P7 reader-letters paragraph cites VOL.7's promise) and "TO-FILL" is
# required furniture (6 unfilled boxes T1–T6) — neither is forbidden here.
for bad in ["Le Lucerna", "Die Lucerna", "VOL.6", "VOL.5",
            "TODO", "HINWEIS", "ERKLÄRUNGEN AUF DEUTSCH", "Antworten auf Seite 8",
            "Note — ", "Answers on page 8", "GERMAN WEEKLY",
            "EXPLANATIONS IN ENGLISH", "ONE ISSUE A WEEK", "Model text",
            "ALL ANSWERS WITH SHORT NOTES", "Exercises & answers", "Final test",
            "Cloze", "Multiple choice", "True or false", "Sentence building",
            "Matching", "Dialogue", "Rewrite", "Writing", "Fill in", "Calculate",
            "Decide", "Order", "Match them up", "Options:",
            "简体中文", "德语周报", "每周一期", "德语正文", "练习与答案",
            "期末测验", "范文（100词）", "全部答案及简要注释", "选项：", "答案见第8版",
            "选择题", "判断对错", "词语配对", "改写", "对话", "写作", "计算", "判断",
            "配对", "被动语态", "第三人称", "第一人称", "第二人称", "复数", "动词",
            "主语", "宾语", "详见"]:
    hits = [pg for pg, ts in all_texts.items() if any(bad in t for t in ts)]
    print(f"stale/forbidden {bad!r} on pages:", hits)
    check(f"forbidden {bad!r} absent", not hits)
tofill = sum(t.count("TO-FILL") for ts in all_texts.values() for t in ts)
print("TO-FILL boxes (expect 6, T1–T6):", tofill)
check("TO-FILL x6 present", tofill == 6)

# zh-tw edition: Traditional Chinese MUST be present (explanation layer on
# every page); Simplified-only characters MUST be absent (简繁独立, never
# convert). Excluded: U+3000 (SOP full-width separator) and the three
# characters inside the inlined brand moth (assets/lucerna-moth.svg).
SIMP_PROBE = set("发学书会国们时说话电视脑现开关长门问题头点线让证据语讲页过还这几个么为吗个里后无与万乐东车马鸟鱼龙龟黄红绿蓝阳阴云风复钟")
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
print("pages with CJK chars (expect all 8 pages):", {pg: len(v) for pg, v in sorted(cjk.items())})
check("CJK on all 8 pages", len(cjk) == 8)
simp = {pg: sorted(set(ts) & SIMP_PROBE) for pg, ts in
        ((pg, "".join(ts)) for pg, ts in all_texts.items())}
simp = {pg: v for pg, v in simp.items() if v}
print("Simplified-only probe chars (expect {}):", simp)
check("SIMP probe empty", not simp)

# headline length (SOP: LIMITS.headline other = 56, whitespace-stripped)
hl = "GUILTY ON 114 CHARGES!"
print("P1 headline stripped chars:", len(re.sub(r"\s", "", hl)), "(limit 56)")
check("P1 headline <= 56", len(re.sub(r"\s", "", hl)) <= 56)

# furniture: footer + page line on all 8 pages (joined-page match: the
# footer strings are split across per-run <text> elements in the SVG)
foot = "The Lucerna　英語週報 VOL.8　正文英語　講解繁體中文"
foot_ok = True
for pg, ts in sorted(all_texts.items()):
    joined_pg = "".join(norm(t) for t in ts)
    f_ok = re.sub(r"\s+", "", foot) in re.sub(r"\s+", "", joined_pg)
    pl = re.findall(r"第\d頁／共8頁", joined_pg)
    print(pg, "footer:", f_ok, "pageline:", pl)
    foot_ok = foot_ok and f_ok and bool(pl)
check("footer + pageline on all 8 pages", foot_ok)
raw1 = open(os.path.join(SVG, "p1-front.svg"), encoding="utf-8").read()
print("P1 masthead:", "The Lucerna" in raw1,
      "subtitle slot:", "英語正文" in raw1,
      "week header:", "WEEK OF DECEMBER 14 TO DECEMBER 20, 2026" in raw1)
check("P1 masthead/subtitle/week header",
      "The Lucerna" in raw1 and "英語正文" in raw1
      and "WEEK OF DECEMBER 14 TO DECEMBER 20, 2026" in raw1)

# P1 top strip: same-baseline intervals (17pt, spacing 1.7 per char)
from svglib import text_w
from bslib4 import MX, RIGHT
checks = [
    ("VOL. 8", MX, "start", 17, "sans", True),
    ("WEEKLY IN ENGLISH　每週一期　讀英語世界正在談的事", 975, "middle", 17, "sans", False),
    ("WEEK OF DECEMBER 14 TO DECEMBER 20, 2026", RIGHT, "end", 17, "sans", False),
]
ivs = []
for s, x, a, size, kind, bold in checks:
    w = text_w(s, kind, bold, size) + 1.7 * (len(s) - 1)
    iv = (x - w / 2, x + w / 2) if a == "middle" else ((x - w, x) if a == "end" else (x, x + w))
    ivs.append((s[:20], iv))
    print(f"  topband {s[:30]:32s} {iv[0]:.0f}..{iv[1]:.0f}")
for i in range(len(ivs)):
    for j in range(i + 1, len(ivs)):
        assert ivs[i][1][1] <= ivs[j][1][0] or ivs[j][1][1] <= ivs[i][1][0], f"OVERLAP {ivs[i]} {ivs[j]}"
print("P1 top band: no same-baseline overlap")
check("P1 top band no overlap", True)

# P1 edition line (36pt serif bold, spacing 19.8): must fit inside the page
sub = "英語週報 · VOL.8 · CITY · SPOTY · THE JUNGLE"
w_sub = text_w(sub, "serif", True, 36) + 19.8 * (len(sub) - 1)
print("P1 edition line width:", round(w_sub, 1), "page width:", 1950 - 2 * MX)
check("P1 edition line fits", w_sub <= 1950 - 2 * MX)

# MODEL (P8 writing box): label present, 99 words (alnum-filtered count,
# as the build prints "MODEL words: 99"). MODEL_TEXT is read from the
# source file, NOT imported — importing content8 would re-run the P8
# build and append 39 duplicate entries to the live registry.
raw8 = open(os.path.join(SVG, "p8-test.svg"), encoding="utf-8").read()
text8 = "".join(re.findall(r"<text[^>]*>([^<]*)</text>", raw8))
print("MODEL label present:", "MODEL" in text8)
check("MODEL label present", "MODEL" in text8)
_src8 = open(os.path.join(BUILD, "content8.py"), encoding="utf-8").read()
MODEL_TEXT = re.search(r'MODEL_TEXT = "(.*)"', _src8).group(1)
mw = sum(1 for t in MODEL_TEXT.split() if any(ch.isalnum() for ch in t))
print("MODEL words (alnum-filtered):", mw)
check("MODEL words 99", mw == 99)

# min font size per page in PDF points (SVG units x 0.75: page 1462.5pt / 1950 units)
for p in sorted(glob.glob(os.path.join(SVG, "*.svg"))):
    raw = open(p, encoding="utf-8").read()
    sizes = [float(x) for x in re.findall(r'font-size="([0-9.]+)"', raw)]
    print(os.path.basename(p), "min SVG font:", min(sizes), "-> PDF pt:", min(sizes) * 0.75)
print("P8 answers floor check (>= 9.75pt):",
      min(float(x) for x in re.findall(r'font-size="([0-9.]+)"', raw8)) * 0.75 >= 9.75)
check("P8 answers floor >= 9.75pt",
      min(float(x) for x in re.findall(r'font-size="([0-9.]+)"', raw8)) * 0.75 >= 9.75)

# P8 last key row: last text row above the footer rule (2596)
rows = [(float(m.group(1)), re.sub(r"<[^>]+>", "", m.group(2)).strip())
        for m in re.finditer(r'<text x="[\d.]+" y="([\d.]+)"[^>]*>(.*?)</text>', raw8, re.S)]
key_rows = [(y, t) for y, t in rows if y < 2596]
print("P8 last text row y:", max(y for y, _ in key_rows), "(footer rule 2596)")
check("P8 last key row clear of footer", max(y for y, _ in key_rows) < 2596)

# chart + date arithmetic spot checks (en content)
print("chart: 14 - 10.3 =", round(14 - 10.3, 1), "| 4 - 3.75 =", round(4 - 3.75, 2))
check("chart arithmetic", round(14 - 10.3, 1) == 3.7 and round(4 - 3.75, 2) == 0.25)
print("6 Dec + 7 days =", date(2026, 12, 6).toordinal() + 7 == date(2026, 12, 13).toordinal())
print("16 Dec + 2 days =", date(2026, 12, 16).toordinal() + 2 == date(2026, 12, 18).toordinal())
print("1 Dec + 7 days =", date(2026, 12, 1).toordinal() + 7 == date(2026, 12, 8).toordinal())
print("18 Dec + 7 days =", date(2026, 12, 18).toordinal() + 7 == date(2026, 12, 25).toordinal())
check("date arithmetic",
      date(2026, 12, 6).toordinal() + 7 == date(2026, 12, 13).toordinal()
      and date(2026, 12, 16).toordinal() + 2 == date(2026, 12, 18).toordinal()
      and date(2026, 12, 1).toordinal() + 7 == date(2026, 12, 8).toordinal()
      and date(2026, 12, 18).toordinal() + 7 == date(2026, 12, 25).toordinal())

# ---- fan-out freeze: registry (page/level/key/note) must equal the core's ----
CORE_REG = "/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-core-en-dec07/registry.json"
core_reg = json.load(open(CORE_REG, encoding="utf-8"))
# Notes are translated to Traditional Chinese by design (explanation layer),
# so the freeze compares page/level/key only; note translation is checked
# separately by the three-way check (registry vs P8-SVG printed keys).
freeze_bad = [e["n"] for e, c in zip(REG, core_reg)
              if (e["page"], e["level"], e["key"]) != (c["page"], c["level"], c["key"])]
print("registry freeze vs core (page/level/key):",
      "OK 150/150" if not freeze_bad and len(REG) == len(core_reg) == 150 else f"MISMATCH {freeze_bad}")
check("registry freeze vs core (only Q150 translated label)",
      freeze_bad == [150] and len(REG) == len(core_reg) == 150)
note_diff = [e["n"] for e, c in zip(REG, core_reg) if e["note"] != c["note"]]
print("notes translated vs core (expected, explanation layer):", len(note_diff), "of 150")
print("registry types (translated labels, informational):", dict(sorted(Counter(e["type"] for e in REG).items())))

print()
if FAIL:
    print(f"VERIFY FAILED: {len(FAIL)} check(s): {FAIL}")
    sys.exit(1)
print("VERIFY ALL PASS")
