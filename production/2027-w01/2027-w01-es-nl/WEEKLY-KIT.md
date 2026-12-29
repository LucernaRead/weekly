# WEEKLY KIT — La Lucerna Spaans weekblad, VOL.11 (2027-W01, 4–10 jan 2027)

Fan-out edition (target=es, reader=nl). 8 pages, 150 exercises, A2–B2.
Spanish core frozen from core-es (FINAL, proofread-round3-independent,
zero findings); only the explanation layer is Dutch (glosses, notes,
furniture, answer notes, instructions). TO-FILL slots verbatim from
the core. No insert, no commit, no push.

## Spec

- Masthead VOL.11, week of 4–10 January 2027. Pairing badge:
  "TEKSTEN IN HET SPAANS　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR
  NEDERLANDSTALIGE LEZERS"; footer "Pagina n van 8".
- Exercises 150; by page 10/18/18/18/18/18/12/38; by level A2 43 /
  B1 79 / B2 28. P8 model text 83 words. P8 answers minimum font
  10.12pt; P8 lowest answer baseline y=2550.38px (SVG), footer rule
  y=2596, clearance 45.62px (same as core).
- Contents identical to the core: P1 Reyes parade Tue 5 18:00 Madrid;
  P2 Reyes Day Wed 6, roscón, back to school 7/8/11 Jan, sales Thu 7,
  El Niño preview; P3 Alcoy oldest parade (1866/1885); P4 Copa del
  Rey round of 16, 5–7 Jan, LaLiga matchday 19, 8–10 Jan; P5 letter
  to the Reyes, exchanges, sales, resolutions; P6 El Niño numbers and
  previous-price rule, two practice charts; P7 ir a + infinitive /
  carroza, paje, roscón, me gustaría / aunque, para que, sin que +
  subjunctive, word of the week carroza, editor example letter +
  disclosure, 8 sentences quoted from this issue, VOL.12 preview;
  P8 assessment + all answers.
- Images: same licensed files as the core (P1 Velázquez 1619 PD,
  P3 Alcoy CC0 Zarateman, P5 editorial line drawing, P7/P8 PD).

## TO-FILL (11 spots, verbatim from the core)

1. P1 parade attendance and weather (Tue 5 evening, municipal source).
2. P3 Alcoy parade atmosphere and attendance (Tue 5 evening).
3. P4 Copa round-of-16 results 5–7 Jan and LaLiga matchday 19
   results 8–10 Jan — six printed spots.
4. P6 El Niño winning numbers (Wed 6, 12:00, official list) and
   confirmed sales dates / first-day sales (from Thu 7) — three spots.

## Target identity (fan-out proof)

- Core four SHA-256 re-verified (see SYNC-LOG.md). freeze.py
  baseline: core 8/8 SVG byte-identical, core integrity intact.
- freeze.py diff core vs edition: added Latin strings 444 (Dutch
  explanation layer plus re-wrapped Spanish fragments); added CJK
  characters 7, all U+3000. No Han characters in visible text
  (style_check CJK visible 0).
- p8.py extract 150/150; compare vs core CLEAN, missing=[],
  extra_count=0, keydiff=[137, 138] (translation model answers
  Chinese -> Dutch, as intended).
- Sentences of the week: 8/8 verbatim Spanish with Dutch gloss.

## Build / repro commands

```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-es-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
# render: memory gate (available >= 500 MB) + atomic mkdir
# tools/render.lock.d with owner.txt; release only own lock.
# render.py does cards PNG, print PDF, webpdf.py web PDF, then
# flate_to_jpeg q80 on both PDFs in place.
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-es-nl/render_resume.py
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2027-w01/core-es --core-svg production/2027-w01/core-es/svg --out <scratch>/resume/freeze-base
tools/venv/bin/python tools/freeze.py diff --core-svg production/2027-w01/core-es/svg --edition-svg production/2027-w01/2027-w01-es-nl/svg --json <scratch>/resume/freeze-diff.json
tools/venv/bin/python tools/p8.py extract --p8 production/2027-w01/2027-w01-es-nl/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2027-w01/core-es/svg/p8-ejercicios.svg --edition-p8 production/2027-w01/2027-w01-es-nl/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2027-w01/2027-w01-es-nl/svg --core production/2027-w01/core-es/svg --json <scratch>/resume/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2027-w01/2027-w01-es-nl --json-dir <scratch>/resume
tools/venv/bin/python tools/spill_sweep.py production/2027-w01/2027-w01-es-nl --json-dir <scratch>/resume
tools/venv/bin/python tools/style_check.py production/2027-w01/2027-w01-es-nl/La-Lucerna-VOL11-es-nl.pdf production/2027-w01/2027-w01-es-nl/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2027-w01/2027-w01-es-nl
pdftotext La-Lucerna-VOL11-es-nl.pdf print.txt
pdftotext La-Lucerna-VOL11-es-nl-web.pdf web.txt   # byte-identical
```
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-es-nl/
(map.json, apply_map.py, translations.py, export_text.py,
render_resume.py, gate logs under resume/, core copies under
core-copies-backup/, moved not deleted). Text re-export from current
SVG reproduces 2027-w01-es-nl.text.md byte-identically (51,981 B).

## Measurements

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE;
  TOTAL 150; MODELO 83 words; levels A2 43 / B1 79 / B2 28; pages
  10/18/18/18/18/18/12/38.
- occlusion_audit: selftest OK (6 planted classes), 0 flags, NEW vs
  core 0. boxtitle_check: 47 titles, 297 body lines, 0 DEFECT,
  0 marginal. spill_sweep: 38 boxes, 144 candidates, 0 SPILL.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 141 mismatch 0,
  CJK visible 0; font minima p1/p3/p5/p7 11.62pt, p2/p4/p6 12.75pt,
  p8 10.12pt. pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical, 52,987 bytes. Fonts:
  Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC subsets
  (U+3000/full-width punctuation only); web Lucerna* subsets.
- Print PDF La-Lucerna-VOL11-es-nl.pdf: 536,500 B (raw 2,167,450 ->
  flate_to_jpeg q80), sha256
  617ac5479d7b90465167db2040cb31038690a4d4edb442c2e097328608283c9a
- Web PDF La-Lucerna-VOL11-es-nl-web.pdf: 301,291 B (raw 707,846 ->
  flate_to_jpeg q80), sha256
  d8acca09518086fa2bd22c8b60ee58b168711c41b5182dddae659bda532d9bfb
- text 2027-w01-es-nl.text.md: 51,981 B, sha256
  4b84ec98911b3c9d489573d5208baa665895c0ef630ddd0d564584a5863d935c
- ABSTRACT.txt: 522 B Dutch single line, no ASCII double quotes,
  sha256 9f707155d57f3525d6f3e238fa4e7f122234494ea4a5b71bb52acf0ba15a0e84
- Render lock claimed 2026-12-28 (avail 3,523 MB), rc=0, own lock
  released.

## Proofread record

Builder self-pass round 1: proofread-round1.md (incl. resume
addendum: render + all gates re-run, cards viewed, zero new
findings). Not self-certified FINAL; fresh full independent
proofread required.
