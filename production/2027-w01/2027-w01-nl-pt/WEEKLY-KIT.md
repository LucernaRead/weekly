# WEEKLY-KIT — 2027-w01-nl-pt, De Lucerna VOL.11 (4–10 January 2027)

Target nl, explanation layer European Portuguese (native). Fan-out of
core-nl FINAL (independent proofread round 3, zero findings). Core layer
byte-untouched; only the Chinese explanation layer was translated to
Portuguese. Masthead pairing badge visible: SEMANÁRIO NEERLANDÊS VOL.11.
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
replaces) + apply_map.py two-phase count-asserted in scratch-fanout-nl-pt,
built on the nl-es map skeleton with Portuguese replacements. Layout fixes:
P4 gloss shortened (FLOW OVERFLOW), P1 boxtitle "Números" (boxtitle DEFECT
+19.2px). svglib _D5_READER cjk->latin (Portuguese Latin runs in
Newsreader). P8 translation items 137–140 re-aimed nl<->pt (keydiff
137/138 in p8 compare, informational). Dates verified date -d
Europe/Amsterdam: 4 Mon, 6 Wed, 8 Fri, 9 Sat, 10 Sun.
Build ran in scratch copy (build/, OUT repointed there), not in edition dir;
svg/cards/PDFs copied back.

## Build / reproduce
# in scratch-fanout-nl-pt/build (copy of edition sources + assets):
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
# render under tools/render.lock.d (atomic mkdir + owner.txt, avail 1452MB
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
- p8 compare CLEAN 150/150, missing=[] extra=0, keydiff=[137,138] (pt keys).
- occlusion_audit selftest OK, 0 flags. boxtitle 25 titles/218 lines,
  0 DEFECT 0 OBSERVE. spill_sweep 26 boxes, 0 SPILL (62 OBSERVE).
- pdftotext print = web byte-identical, 51,043 B each; pdfinfo 8 pages
  both, 1462.5x2025 pt. pdffonts web: Newsreader R/B/I, UnifrakturMaguntia,
  Noto Sans/Serif CJK SC subsets (ideographic-space/TO-FILL bracket runs,
  core parity), all embedded + ToUnicode.
- P8 answers min font 13.5 SVG units (10.12 pt), last answer baseline
  y=2551.3 (footer line 2596).
- 8 cards viewed clean.

## TO-FILL (9 in print, carried unchanged, never pre-filled)
T1 x3 (P1 brief + headline, P6), T3/T4/T6/T7/T8 (P4), T5 (P5).
List/due dates as core KIT. T2 filled in core (Serious Request amount).

## Four SHA (this edition)
text 620406af296453d14769be31d7f65d3d089c224a56d6e0659b60c2769730c07f 49,864 B;
print 5ac2eb17cc635d227df9853cc533d604e60f9d4d2b0088c8db6e11394b524318 854,191 B;
web 115384ea485f9e565e8203674e076dc0752029b0014e9e11efa09380371fadc6 458,808 B;
ABSTRACT 1d4698e24fd057780d3c248f62817b45c454b7b856b3c27cf061239a82114444 404 B
(Portuguese single line, no ASCII double quotes).

## Notes for coordinator
Edition dir still holds copied core artifacts (2027-w01-nl-nl.text.md,
FIX-LOG.md, proofread-round2/3-independent.md) — brief forbids deletions,
left for coordinator/publisher to clean.
WEEKLY-KIT/proofread-round1 here supersede the core copies.
