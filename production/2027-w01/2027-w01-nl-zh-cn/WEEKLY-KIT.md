# WEEKLY-KIT — 2027-w01 nl-zh-cn, De Lucerna VOL.11 (4–10 January 2027)

Fan-out edition (target nl × reader zh-cn). 8 pages, 150 exercises, A2–B2.
Built 2026-12-28. Dutch core layer frozen verbatim; core explanation layer
is already Simplified Chinese (Dutch core convention), so only furniture
pairing changed, as W53 nl-zh-cn: P1 subtitle 荷兰语正文　简体中文讲解 —
为中文读者编写的版本 and footer 正文荷兰语　讲解简体中文 on all 8 pages.
Simplified native-written, zh-tw not consulted, never converted.
Source diff vs core: only content12.py (badge line) + bslib4.py (footer);
content34/56/7/8.py, svglib.py (SC faces, D2 trailing-space fix present),
run.py, render.py, dump_reg.py byte-identical to core. Map: scratch
map.json 2 rules, apply_map.py two-phase count-verified.
No core residue files in edition dir (core PDFs/text/ABSTRACT/proofreads
not copied); publish set excludes cards/ svg/ print PDF as usual.
TO-FILL 9 printed verbatim (T1×3, T3–T8×1; core KIT list), no answer
depends on them: grep text.md 9, pdftotext print 9, web 9. None filled.
Excerpt for insert (core P1 verbatim): "Maandag 4 januari begint de school
weer. Ook het werk begint weer, na twee weken kerstvakantie en
feestdagen. En in het weekend wacht sport: schaatsen en voetbal."
exercises=150.

## Core verification
Core-nl FINAL text SHA recomputed at start and end, matches dispatch/KIT;
core unmodified: text
6de5e3af08aeb7beab07b16c9bf789f1cb7360fce7db798bd8f640a2ee41b7ee
(49,933 B); print
e8b8ee0de039988e39613ccb98b268821f889a58992d92a2bca2bf7362b63330
(2,244,470 B); web
8b6ba4d9bd59eb16d6093d78cb7a412943de4c57e6d22a1224957a3c26196ba2
(793,460 B); ABSTRACT
02099bd886e042ae006bb3917b329e48789bd0dbeb57a64b28228bc4aef8da1c (532 B).
Contents, TO-FILL, W53 promises, sources, image licences as core KIT.

## Registry
TOTAL 150. Levels A2 46, B1 72, B2 32. Pages 10/18/18/18/18/18/12/38.
Answers registry-generated; p8 compare keydiff=[] vs core.

## Build / repro commands
Scratch: hidden_files/w01/scratch-fanout-nl-zh-cn/ (map.json, apply_map.py,
export_text.py, render_locked.sh, gate logs). Build in scratch copy:
```
tools/venv/bin/python run.py            # TOTAL 150, zero warnings
tools/venv/bin/python dump_reg.py <scratch>/registry-edition.tsv
tools/venv/bin/python <scratch>/export_text.py  # core byte-exact, then edition
sh <scratch>/render_locked.sh           # render.lock.d atomic mkdir+owner,
                                        # avail>=500MB gate; render.py + webpdf.py
tools/venv/bin/python tools/flate_to_jpeg.py --quality 80 <print-raw> <print-q80>
tools/venv/bin/python tools/font_dedup.py <print-q80> De-Lucerna-VOL11.pdf
tools/venv/bin/python tools/flate_to_jpeg.py --quality 80 <web-raw> De-Lucerna-VOL11-web.pdf
tools/venv/bin/python tools/freeze.py baseline --build ../production/2027-w01/core-nl --core-svg ../production/2027-w01/core-nl/svg --out <scratch>/freeze-base
tools/venv/bin/python tools/freeze.py diff --core-svg ../production/2027-w01/core-nl/svg --edition-svg svg --json <scratch>/freeze-diff.json
tools/venv/bin/python tools/p8.py compare --core-p8 ../production/2027-w01/core-nl/svg/p8-toets.svg --edition-p8 svg/p8-toets.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py svg --core ../production/2027-w01/core-nl/svg
tools/venv/bin/python tools/boxtitle_check.py . --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py . --json-dir <scratch>
```
ABSTRACT.txt single line Simplified Chinese, no ASCII double quotes.

## Measurements (this edition, measured)
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
  freeze diff: added CJK 118 (all furniture pairing), added Latin 0.
- p8 compare CLEAN: core 150 noted, edition 150 noted, missing=[],
  extra=0, keydiff=[]. P8 answers min font-size 13.5 SVG units; last
  answer baseline y=2535.6 (footer rule 2596), same as core.
- occlusion_audit: selftest OK (6 classes fired), 0 flags, NEW vs core 0.
  boxtitle: 25 titles, 322 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
  spill: 26 boxes, 0 SPILL, 70 OBSERVE.
- Render under render.lock.d (owner nl-zh-cn-w01, claimed avail 742MB
  >=500, own lock released). Print raw 3,924,286 B -> flate q80
  2,252,899 B -> font_dedup 1,050,899 B. Web raw 1,353,083 B -> q80
  787,634 B. Render diff raw vs final (72dpi grey mean-abs): print worst
  0.000184 / mean 0.000094, web worst 0.000303 / mean 0.000141 (<=0.0005).
- pdftotext print == web == both raws byte-identical, 51,039 B each, >0.
  Both PDFs 8 pages, 1462.5x2025 pt. pdffonts print/web: Newsreader,
  UnifrakturMaguntia, Noto Sans/Serif CJK SC subsets only (no TC/JP/KR),
  all embedded with ToUnicode.
- Explanation layer all Simplified Chinese, every vocab entry glossed;
  Traditional-only probe: only 黑 (identical in Simplified). Dates/
  weekdays verified TZ=Europe/Amsterdam date -d (4 Mon, 6 Wed, 8 Fri,
  9 Sat, 10 Sun).
- 8 cards viewed in full, clean; P1 badge + footer pairing visible,
  SC glyph forms correct, no overflow/overlap/footer intrusion/tofu.
- Self-proofread: proofread-round1.md (not FINAL).

## Edition four SHA
- text 2027-w01-nl-zh-cn.text.md 50,047 B
  22b9857f8442cd8792593c1857afb7fdd1b8033561fd377910aaaee82e311898
- print De-Lucerna-VOL11.pdf 1,050,899 B
  34eee395fa0c4fdceba2a3234712d48f039c6ea1d00cfb416d1bc7130f640a71
- web De-Lucerna-VOL11-web.pdf 787,634 B
  a46aeec815b277fd7075f95db0a40544bd0cfdbb2b18a0304720c93ca4b8a977
- ABSTRACT.txt 548 B (Simplified Chinese, single line, no ASCII quotes)
  93d4dc9e1b786924b60a0b4cf787c8bbc4c2bf7f25ff7c40a71cbb550b9b1f5c

## Files
content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, assets/ (8 photos + moth, as core), svg/ (8), cards/ (8),
De-Lucerna-VOL11.pdf, De-Lucerna-VOL11-web.pdf, 2027-w01-nl-zh-cn.text.md,
ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md, proofread-round1.md.
Not published, no git operations, index.json untouched.
