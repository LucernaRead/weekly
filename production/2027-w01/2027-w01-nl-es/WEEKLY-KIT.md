# WEEKLY-KIT — 2027-w01-nl-es, De Lucerna VOL.11 (4–10 January 2027)

Target nl, explanation layer Spanish (native). Fan-out of core-nl FINAL
(independent proofread round 3, zero findings). Core layer byte-untouched;
only the Chinese explanation layer was translated to Spanish.
Builder self-check only — NOT FINAL, independent proofread required.
Not published: no insert/commit/push, index.json untouched.

## Core four SHA (re-hashed before work, match dispatch + core KIT)
text 6de5e3af08aeb7beab07b16c9bf789f1cb7360fce7db798bd8f640a2ee41b7ee 49,933 B;
print e8b8ee0de039988e39613ccb98b268821f889a58992d92a2bca2bf7362b63330 2,244,470 B;
web 8b6ba4d9bd59eb16d6093d78cb7a412943de4c57e6d22a1224957a3c26196ba2 793,460 B;
ABSTRACT 02099bd886e042ae006bb3917b329e48789bd0dbeb57a64b28228bc4aef8da1c 532 B.
Trend pool: hidden_files/w01/trend-nl.md (core research, sources in core KIT).

## Method
Core copied to edition dir; map.json (258 entries, [old,new,count] literal
replaces) + apply_map.py two-phase count-asserted in scratch-fanout-nl-es,
built on the nl-de map skeleton with Spanish replacements. Layout fixes:
P4 gloss shortened (FLOW OVERFLOW), boxtitle titles Recuerda / Palabra
semanal. svglib _D5_READER cjk->latin (Spanish Latin runs in Newsreader).
P8 translation items 137–140 re-aimed nl<->es (keydiff 137/138 in p8
compare, informational). Dates verified date -d Europe/Amsterdam:
4 Mon, 6 Wed, 8 Fri, 9 Sat, 10 Sun.

## Build / reproduce
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-nl-es
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
# render under tools/render.lock.d (atomic mkdir + owner.txt, avail 1160MB
# at claim after queue wait; own lock released after)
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
- p8 compare CLEAN 150/150, missing=[] extra=0, keydiff=[137,138] (es keys).
- occlusion_audit selftest OK, 0 flags. boxtitle 25 titles/218 lines,
  0 DEFECT 0 OBSERVE. spill_sweep 26 boxes, 0 SPILL (60 OBSERVE).
- pdftotext print = web byte-identical, 51,118 B each; pdfinfo 8 pages
  both, 1462.5x2025 pt. pdffonts web: Newsreader R/B/I, UnifrakturMaguntia,
  Noto Sans/Serif CJK SC subsets (ideographic-space/TO-FILL bracket runs,
  core parity), all embedded + ToUnicode.
- P8 answers min font 13.5 SVG units (10.12 pt), last answer baseline
  y=2535.6 (footer line 2596).
- 8 cards viewed clean; P6 chart Spanish caption sits below the chart box
  exactly as core (core parity, occlusion 0).

## TO-FILL (9 in print, carried unchanged, never pre-filled)
T1 x3 (P1 brief + headline, P6), T3/T4/T6/T7/T8 (P4), T5 (P5).
List/due dates as core KIT. T2 filled in core (Serious Request amount).

## Four SHA (this edition)
text 848c71380ac590b09875f3c9391df7a1053b88ba0e12fd015e0b4819db0919d6 49,952 B;
print dbeb9ac2348e688397f423887fa49b894781b889ede15de849a27cb87092dae2 852,296 B;
web d087bc7000334a251d28d5d4f8725ac3d944279e4533252ed334984b8db97eee 456,935 B;
ABSTRACT 524c5fb11d5e2b119dae0c3959ada26053116cef0723124158b68bdffe551c57 623 B
(Spanish single line, no ASCII double quotes).

## Notes for coordinator
Edition dir still holds copied core artifacts (2027-w01-nl-nl.text.md,
FIX-LOG.md, proofread-round2/3-independent.md, registry.tsv) — brief
forbids deletions, left for coordinator/publisher to clean.
WEEKLY-KIT/proofread-round1 here supersede the core copies.
