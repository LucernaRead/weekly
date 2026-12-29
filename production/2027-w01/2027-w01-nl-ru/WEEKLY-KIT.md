# WEEKLY-KIT — 2027-w01-nl-ru, De Lucerna VOL.11 (4–10 January 2027)

Target nl, explanation layer Russian (native). Fan-out of core-nl FINAL.
Core layer byte-untouched except translation keys/stems 137–140 and
masthead pairing badge; only the Chinese explanation layer was
translated to Russian. Builder self-check only — NOT FINAL,
independent proofread required. Not published: no insert/commit/push,
index.json untouched.

## Core four SHA (re-hashed before work, match dispatch + core KIT)
text 6de5e3af08aeb7beab07b16c9bf789f1cb7360fce7db798bd8f640a2ee41b7ee 49,933 B;
print e8b8ee0de039988e39613ccb98b268821f889a58992d92a2bca2bf7362b63330 2,244,470 B;
web 8b6ba4d9bd59eb16d6093d78cb7a412943de4c57e6d22a1224957a3c26196ba2 793,460 B;
ABSTRACT 02099bd886e042ae006bb3917b329e48789bd0dbeb57a64b28228bc4aef8da1c 532 B.

## Method
Core copied to edition dir; map.json (259 entries + layout/seam fixes,
[old,new,count] literal replaces) + apply_map.py two-phase
count-asserted in scratch-fanout-nl-ru. svglib _D5_READER cjk->ru
(Russian explanation in Noto Sans); serif Cyrillic routed to Noto
Serif with seam reclass + junction pads + unkerned advance (en-ru
port; CJK SC face under-measured Cyrillic and ate inter-word spaces,
seen on P4/P8 cards, fixed and re-rendered). Masthead badge:
ТЕКСТ НА НИДЕРЛАНДСКОМ / ПОЯСНЕНИЯ НА РУССКОМ. P8 translation items
137–140 re-aimed nl<->ru (keydiff 137/138 in p8 compare). Dates
verified date -d Europe/Amsterdam: 4 Mon, 6 Wed, 8 Fri, 9 Sat, 10 Sun.
Build/render ran in scratch copy (OUT redirected), never in edition dir.

## Build / reproduce
scratch build copy of edition *.py+assets:
tools/venv/bin/python run.py
# render under tools/render.lock.d (atomic mkdir + owner.txt,
# avail>=500MB at claim: 3011/3126/4129/1790MB; own lock released)
tools/venv/bin/python render.py
tools/venv/bin/python tools/flate_to_jpeg.py --quality 80 print-raw.pdf De-Lucerna-VOL11.pdf
tools/venv/bin/python tools/webpdf.py svg web-raw.pdf
tools/venv/bin/python tools/flate_to_jpeg.py --quality 80 web-raw.pdf De-Lucerna-VOL11-web.pdf
# text.md: scratch export_text.py (SVG visible text, source order)

## Measurements / gates (2026-12-28)
- run.py TOTAL 150 (A2 46/B1 72/B2 32; pages 10/18/18/18/18/18/12/38),
  zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE. Model 81 words.
- freeze baseline core 8/8 SVG byte-identical, core integrity OK;
  freeze diff added CJK 15, all U+3000 separators, no ideographs.
- p8 compare CLEAN 150/150, missing=[] extra=0, keydiff=[137,138].
- occlusion_audit selftest OK, 0 flags. boxtitle 25 titles/239 lines,
  0 DEFECT 0 OBSERVE. spill_sweep 26 boxes, 0 SPILL (64 OBSERVE).
- pdftotext print = web byte-identical, 57,391 B each; q80 text
  byte-identical to raw both; render diff (36dpi) print max 0.000001,
  web max 0.000235 (both <=0.0005). pdfinfo 8 pages both, 1462.5x2025 pt.
  pdffonts web: Newsreader, Noto Sans, Noto Serif, Noto Sans/Serif CJK
  SC (U+3000/TO-FILL brackets), UnifrakturMaguntia; embedded+ToUnicode.
- P8 answers min font 13.5 SVG units (10.12 pt), last answer baseline
  y=2537.3 (footer line 2596).
- 8 cards viewed final version; P1 word gloss shortened to one line,
  P3/P4 gloss overflow and Cyrillic seam space collapse found, fixed,
  rebuilt + re-rendered + re-viewed clean.

## TO-FILL (9 in print, carried unchanged, never pre-filled)
T1 x3 (P1 brief + headline, P6), T3/T4/T6/T7/T8 (P4), T5 (P5).
List/due dates as core KIT. T2 filled in core (Serious Request amount).

## Four SHA (this edition)
text b7070a83838de1fbf0ea47d983ed9481339a5748671d676f9396e7f01bc1bf86 56,226 B;
print be4cf755178256bedab58b85892216af7497148e96094e6f9fa47fbee9201188 1,133,973 B;
web cff4cc090f24ce98e78aaeed0634df5ee5e9b328a8a57ffafe8bf9fa4ef45862 735,409 B;
ABSTRACT 1342ab1ae0c88fe65fd4b9ef1dee9ff7494a69066156b2cc1398baab447b3e34 1,112 B
(Russian single line, no ASCII double quotes).

## Fix round (proofread-round2, 2026-12-28)
P4 gloss winterstop пауза -> зимняя пауза; veldrijden кросс ->
велокросс in gloss, band subtitle, SPORTAGENDA, answer-50 note
(content34.py only; Dutch core text untouched, text.md diff exactly
the fix locations, only p4/p8 SVG changed). Same-class sweep: other
4 gloss boxes checked, no truncated glosses. Gloss box gained a
line: gap reclaim on 5 P4 col-2 paras (10->4) + gloss gap 12->6,
flow ended y=1547/1560, zero overflow warnings. Rebuilt in scratch
(render lock, avail 2606MB at claim, own lock released), all gates
re-run green (see Measurements). NOT FINAL: needs fresh independent
proofread round. Not published, no git.

## Notes for coordinator
Edition dir still holds copied core artifacts (2027-w01-nl-nl.text.md,
FIX-LOG.md, proofread-round2/3-independent.md) — brief forbids
deletions, left for coordinator/publisher to clean. WEEKLY-KIT/
proofread-round1 here supersede the core copies.
