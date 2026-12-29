# WEEKLY-KIT — Die Lucerna · German Weekly VOL.11 · Spanish (es) explanations

- Target de, reader native es, slug de-es, week 2027-01-04–2027-01-10, VOL.11, 8 pages, A2–B2.
- Fan-out of core-de (FINAL, proofread-round3-independent.md, whole round zero issues).
  Core four SHA recomputed, all match KIT/dispatch: text
  1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90 (44,951 B); print
  f4eb55d859211334d94acd662ed7ba4c1d2ea422296da7b0930b61beb44e42a8 (638,947 B); web
  6a8c17f5b3b367e3b67c6457ef79594c3e0e71b2e02cce97a5ae8c1ca7458ad9 (352,228 B); ABSTRACT
  71c1aab40b8de41a877f3b1d557e3ca8460a0dad325c37d6757380332c9306e4 (374 B).
- Only the explanation layer/furniture was translated, native Spanish (glosses, vocab
  boxes, ¿Y usted? boxes, captions, type/instruction labels, answer notes, bylines,
  headers/footers, edition line). Core layer frozen: articles, stems, options, match
  rights, heads, chart/calendar rows, MUSTER, reader letter, teaser byte-identical.
  Translation via scratch-fanout-de-es/map_entries.py (111 literal entries, 313
  replacements) + apply_map.py two-phase count-verified, plus 121 answer-note
  replacements in note position only. See SYNC-LOG.md.
- Exercises 150 (10/18/18/18/18/18/12/38; A2 69 B1 68 B2 13). Registry vs core: keys
  identical 149/150, #150 label translated (offene Aufgabe → tarea abierta); notes
  changed 118/150.
- Images as core, licences as core KIT §4 / assets/CREDITS.md (Sternsinger KF public
  domain; Berlin fireworks Leonhard Lenz CC0; Trondheim 1907 Anders Beer Wilse public
  domain; Library of Congress Carol M. Highsmith public domain; darts Nick2024a CC0).
  Captions in Spanish.
- TO-FILL: 12 items / 18 literal markers preserved verbatim (core KIT §5), none
  filled, none invented: 1 Berlin Yeah 27 attendance (31 Dec), 2 Dinner for One
  ratings (31 Dec), 3 Sternsinger Münster participation (29 Dec), 4 NEINhorn opening
  audience (3 Jan), 5 Vierschanze finals (5–6 Jan), 6 Tour de Ski (5–10 Jan),
  7 Biathlon Ruhpolding (6–10 Jan), 8 Bundesliga MD15 (8–10 Jan), 9 darts final
  (3 Jan), 10 Silvesterlauf (31 Dec), 11 fireworks sales/PM (1 Jan), 12 real reader
  letters (before VOL.12). Grep: text.md 18, pdftotext print 18.

## Build / repro commands
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-de-es
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2027-w01-de-es.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python verify.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg/
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/boxtitle_check.py .
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/spill_sweep.py .
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 ../core-de/svg/p8-uebungen.svg --edition-p8 svg/p8-uebungen.svg --total 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/freeze.py diff --core-svg ../core-de/svg --edition-svg svg
# render under tools/render.lock.d (atomic mkdir + owner.txt) + memory gate available >= 500 MB:
sh /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-de-es/render_chain.sh
#   = render.py (cards + raw print PDF) -> webpdf.py svg raw-web.pdf
#     -> flate_to_jpeg.py --quality 80 print-raw -> Die-Lucerna-VOL11-de-es.pdf
#     -> flate_to_jpeg.py --quality 80 raw-web   -> Die-Lucerna-VOL11-de-es.web.pdf
```
ABSTRACT.txt single line Spanish, no ASCII double quotes. Dates/weekdays verified
`TZ='Europe/Berlin' date -d`: 2026-12-27 Sun, 12-29 Tue, 12-31 Thu; 2027-01-01 Fri,
01-03 Sun, 01-04 Mon … 01-10 Sun, 01-11 Mon, 01-13 Wed — all as printed.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / warnings; rebuilt SVG/text
  deterministic (text.md 45,134 B unchanged on re-run). verify.py rc=0: numbering
  continuous, verbatim 8/8 at 2×, no real CJK, headline 36/56, MUSTER 100 words,
  TO-FILL 18, text volume 42,001 chars.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
  freeze.py diff core→edition: added CJK = 4 chars, all U+3000 furniture separators,
  no CJK glyphs; added Latin strings 371 (Spanish explanation layer).
- p8.py compare: CLEAN, noted 150/150 both, missing=[] extra=0, keydiff=[150].
  P8 answer min font 9.75 pt; P8 last answer baseline y=2553.86 SVG px (footer 2624).
- occlusion_audit rc=0: selftest OK (6 classes fired), svg/: 0 flags.
  boxtitle_check rc=0: 28 titles, 225 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
  spill_sweep rc=0: 32 boxes, 81 candidates, 0 SPILL / 81 OBSERVE.
- pdftotext print vs web byte-identical (46,203 B); flate_to_jpeg q80 step
  text-identical on both (raw vs final cmp clean). Render mean-abs-diff (72 dpi grey)
  worst page: print 7.44e-05, web 2.45e-04, both ≤0.0005. Print PDF 644,290 B
  (<1 MB), web PDF 357,535 B. Both 8 pages, 1462.5×2025 pt.
- pdffonts both PDFs: all embedded/subset/unicode (Newsreader + UnifrakturMaguntia +
  Noto Sans/Serif CJK SC for U+3000 separators); reader layer Latin, no tofu.
- 8 cards viewed (final render): no overflow/overlap/footer intrusion; P3/P4 Spanish
  bylines one line; badge pairing visible P1, footer pairing every page.
- Render lock claimed/released by this builder for the final render (atomic mkdir,
  owner.txt read back, own lock released; avail 2,127,884 kB at claim, ≥500 MB gate).
  An earlier render was superseded by the P3/P4 byline shortening; final cards/PDFs
  are from the locked re-render of the current SVG.

## Files & SHA256
- 2027-w01-de-es.text.md — 45,134 B — a4e26471076e0ed1d3632adb733464439b629f55d85362df49f5da34935788ff
- Die-Lucerna-VOL11-de-es.pdf — 644,290 B — 6a9a3970b9e1ba93abeb36061800431a016d18b95fc502ddb5edaf64d2a66a9c
- Die-Lucerna-VOL11-de-es.web.pdf — 357,535 B — 1e5cddc956b1e1194ad0be071843f3352c99eea05a0b692855d698b21893e07f
- ABSTRACT.txt — 493 B — c72c7d38d1ae662d4a909c6e4c9d5e826aec413ef1945795f2a877d2f28c084a

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
Not published: no insert/commit/push, index.json untouched.
