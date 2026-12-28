# WEEKLY-KIT — 2027-w01-nl-de, De Lucerna VOL.11 (4–10 January 2027)

Target nl, explanation layer German (native). Fan-out of core-nl FINAL
(independent proofread round 3, zero findings). Core layer byte-untouched;
only the Chinese explanation layer was translated to German.
Builder self-check only — NOT FINAL, independent proofread required.
Not published: no insert/commit/push, index.json untouched.

## Core four SHA (re-hashed before work, match dispatch + core KIT)
text 6de5e3af08aeb7beab07b16c9bf789f1cb7360fce7db798bd8f640a2ee41b7ee 49,933 B;
print e8b8ee0de039988e39613ccb98b268821f889a58992d92a2bca2bf7362b63330 2,244,470 B;
web 8b6ba4d9bd59eb16d6093d78cb7a412943de4c57e6d22a1224957a3c26196ba2 793,460 B;
ABSTRACT 02099bd886e042ae006bb3917b329e48789bd0dbeb57a64b28228bc4aef8da1c 532 B.

## Method
Core copied to edition dir; map.json (265 entries incl. layout fixes,
[old,new,count] literal replaces) + apply_map.py two-phase count-asserted
in scratch-fanout-nl-de. svglib _D5_READER cjk->latin (German Latin runs
in Newsreader). P8 translation items 137–140 re-aimed nl<->de (keydiff
137/138 in p8 compare, informational). Dates verified date -d
Europe/Amsterdam: 4 Mon, 6 Wed, 8 Fri, 9 Sat, 10 Sun.

## Build / reproduce
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-nl-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
# render under tools/render.lock.d (atomic mkdir + owner.txt, avail>=500MB
# at claim: 1049MB and 1227MB; own lock released after)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 De-Lucerna-VOL11.pdf <scratch>/print-q80.pdf  # then replace
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf De-Lucerna-VOL11-web.pdf
# text.md: scratch export_text.py (SVG visible text, source order, core method)

## Measurements / gates (2026-12-28)
- run.py TOTAL 150 (A2 46/B1 72/B2 32; pages 10/18/18/18/18/18/12/38),
  zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE. Model 81 words.
- freeze baseline core 8/8 SVG byte-identical, core integrity OK;
  freeze diff added CJK 0 (remaining CJK = TO-FILL brackets, core parity).
- p8 compare CLEAN 150/150, missing=[] extra=0, keydiff=[137,138] (de keys).
- occlusion_audit selftest OK, 0 flags. boxtitle 25 titles/225 lines,
  0 DEFECT 0 OBSERVE. spill_sweep 26 boxes, 0 SPILL (64 OBSERVE).
- pdftotext print = web byte-identical, 51,140 B each; pdfinfo 8 pages
  both, 1462.5x2025 pt. pdffonts web: Newsreader R/B/I, UnifrakturMaguntia,
  Noto Sans/Serif CJK SC subsets (ideographic-space/TO-FILL bracket runs,
  core parity), all embedded + ToUnicode.
- P8 answers min font 13.5 SVG units (10.12 pt), last answer baseline
  y=2551.3 (footer line 2596).
- 8 cards viewed; P1 word gloss initially crossed the rule, shortened to
  one line, rebuilt + re-rendered + P1 re-viewed clean. P6 chart German
  caption sits below the chart box exactly as core (content y741 vs box
  719, photo at 745) — core parity, occlusion 0.

## TO-FILL (9 in print, carried unchanged, never pre-filled)
T1 x3 (P1 brief + headline, P6), T3/T4/T6/T7/T8 (P4), T5 (P5).
List/due dates as core KIT. T2 filled in core (Serious Request amount).

## Four SHA (this edition)
text 3bcb4be94eb98285d46c67e9156cde29bf3c6f1dbd0607b589e5848c0f75b206 49,955 B;
print eff8d3b12748bd5e87700667c055e5434318f1ea247ddfb47537660a1b7f33a6 848,782 B;
web e0fd97f74e585c4fec3bcc844ca8ccd0358df6c1606725bc0eacc565f3d97747 453,407 B;
ABSTRACT 3576df5d8ba3662daf287510216738e8af6bd0d3591fcee1e62c6b2f2b916fe0 568 B
(German single line, no ASCII double quotes).

## Notes for coordinator
Edition dir still holds copied core artifacts (2027-w01-nl-nl.text.md,
FIX-LOG.md, proofread-round2/3-independent.md) — brief forbids deletions,
left for coordinator/publisher to clean. WEEKLY-KIT/proofread-round1 here
supersede the core copies.
