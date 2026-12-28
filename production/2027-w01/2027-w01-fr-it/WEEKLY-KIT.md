# WEEKLY-KIT — 2027-w01 fr-it (VOL.11)

## Spec
- Target fr, explanation layer Italian (native-written). Issue week
  2027-01-04 to 2027-01-10, VOL.11. 8 pages, A2–B2, 150 exercises.
- Registry: TOTAL 150; by level A2 50 / B1 76 / B2 24; by page
  10/15/18/18/17/18/12/42.
- Fan-out of core-fr (FINAL independent proofread round 3, zero findings).
  Core layer byte-identical: content12/34/56/7/8.py, bslib4.py, run.py,
  dump_reg.py unchanged from core; only expl.py (Italian), svglib.py
  (_D5_READER "cjk" -> "latin"), render.py (print PDF name) differ.
- Furniture: footer TESTI IN FRANCESE / SPIEGAZIONI IN ITALIANO, gloss
  prefix Nota, page line Pagina {n} di 8 (W53 fr-it precedent).

## Contents
As core-fr KIT (P1 rentrée/soldes, P2 vie, P3 galette/cinéma/livres,
P4 Coupe de France/rugby, P5 jeux/mercato, P6 budget/calendrier,
P7 langue, P8 exercices + réponses), explanation layer in Italian:
glosses, vocabulary boxes, exercise instructions, answer notes, band
subtitles, footer/page line. French section titles kept bilingual
(e.g. EXERCICES / ESERCIZI); articles, stems, keys, captions unchanged.

## Trend & fact sources
- Trend file: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/trend-fr.md
  (core builder, checked 2026-12-28); full source list in core-fr KIT.
- Weekdays re-verified TZ='Europe/Paris' date -d: 2027-01-01 Friday,
  01-04 Monday, 01-06 Wednesday, 01-10 Sunday, 02-09 Tuesday,
  04-11 and 04-25 Sundays.

## Image licences
As core-fr KIT: galeries.jpg Joe deSousa CC0; serre-chevalier.jpg
FredrikLähnn public domain; galette.jpg Syced CC0; concarneau.jpg
Paul Géniaux public domain; lucerna-moth.svg house asset. Captions and
credits unchanged from core.

## TO-FILL (9 literal markers, as core)
- P2 bilan Dry January [TO-FILL 2027-02-01].
- P3 entrées premier week-end films du 6 janvier [TO-FILL 2027-01-11].
- P4 place Coupe Clermont/Red Star [TO-FILL 2027-01-08]; résultats
  week-end Coupe/Champions Cup [TO-FILL 2027-01-10]; résultats Ligue 1
  15e j. + Top 14 14e j. [TO-FILL 2027-01-03] (repeated P8 cloze).
- P5 place Coupe Clermont/Red Star [TO-FILL 2027-01-08].
- P6 décision/promulgation budget [TO-FILL 2027-01-21] x2.
- Count: 9 in text.md, 9 in print PDF text, 9 in web PDF text.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-fr-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
# text export: SVG text nodes in document order -> 2027-w01-fr-it.text.md
# render under render.lock.d + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 La-Lucerna-VOL11-fr-it.pdf <scratch>/print-q80.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 90 <scratch>/web-raw.pdf La-Lucerna-VOL11-fr-it.web.pdf
```
- Scratch (map.json 298 entries / 319 replacements, apply_map.py
  two-phase count check, gate logs, render logs):
  /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-fr-it/
- Render lock claimed/released by this builder (owner
  w01-fr-it-69591, available 922 MB at claim); earlier attempts timed
  out behind a stale fr-de lock (owner pid dead, cleared by another
  agent after the 30-minute stale rule) and queued holders.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
  TOO WIDE; re-run reproduced all 8 SVGs byte-identical.
- freeze.py baseline (core): 8/8 SVGs byte-identical, core unchanged.
- freeze.py diff core->edition: added CJK 17, all U+3000 fullwidth
  separators (bilingual furniture), no added CJK ideographs; added
  Latin strings 509 (Italian explanation layer, expected).
- p8.py compare: core 121 noted, edition 121 noted, status CLEAN,
  missing=[] extra=0 uncertain=[], keydiff=[150] (writing note, Italian).
- occlusion_audit.py: selftest OK; svg 0 flags.
- boxtitle_check.py: 38 titles, 293 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep.py: 33 boxes, 113 candidates, 0 SPILL, 113 OBSERVE.
- pdftotext print vs web byte-identical, 49,268 bytes each, sha256
  a230b51bc3f680f7... (full text hash in scratch print-final.txt).
- JPEG passthrough: print q80 (4 images, render mean diff max
  0.000281), web q90 (4 images, diff max 0.000374; q80 measured
  0.000652 > 0.0005 gate, same adjudication as core-fr). Print PDF
  642,128 B (<1 MB), web 365,022 B. Both 8 pages, 1462.5x2025 pt.
- P8 answers: min font 11.25 pt; last content baseline y=1896.77 pt
  (page 1462.5x2025 pt), footer baseline 1968 pt.
- pdffonts: Newsreader, UnifrakturMaguntia, DejaVu Sans, Noto Sans/Serif
  CJK SC embedded subsets (CJK faces carry fullwidth separators only).

## Proofread record
- proofread-round1.md — builder self-check only, not FINAL. Full visible
  text read page by page (text.md + 8 cards), Italian explanation layer
  checked item by item, all 150 keys re-derived, zero findings.
  Awaiting independent proofread.

## Files & SHA256
- 2027-w01-fr-it.text.md — 48,688 B — 96ac9be715298f20bd60f3ccd5b4c764d8bdef90065166f82edc715e710dacf0
- La-Lucerna-VOL11-fr-it.pdf — 642,128 B — 636ac9a8ca0fb841d3bd701152e8907e963ce00dfbd43fb63e0669daaa03afb9
- La-Lucerna-VOL11-fr-it.web.pdf — 365,022 B — 92cabb089a2146819231ad7f72391a59dbc29b7625fd10daf439e8071577d45c
- ABSTRACT.txt — 417 B — 2f7859ff9f587ffd79aa467760bb50c6d9d16451014e6a52b533a660a2f1d7db

## Core reference (verified, untouched)
- 2027-w01-fr-fr.text.md — 48,680 B — 6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11
- La-Lucerna-VOL11.pdf — 642,056 B — 5bec136b64c9dce1351b05314d74de9782f3bed73c7cfd5dbaf8f24f7d011097
- La-Lucerna-VOL11.web.pdf — 364,929 B — d7a7541ae9730b755bdd2e22803f231223a51cf5687484eb5f5191f50dfba78a
- ABSTRACT.txt — 435 B — ac3da384158ef8a936cb29698e84cb953857d8813ef9e8a7d31a1131c8327f79

## Coordinator adjudication
- Web PDF JPEG quality 90 instead of brief's 80: q80 render diff
  0.000652 exceeded the ≤0.0005 gate, q90 diff 0.000374, text layer
  byte-identical either way (same as core-fr).
- p8.py noted set 121/150 by PRINT_NOTES design (core-adjudicated);
  edition set equals core set exactly.
- No insert, no commit, no push, index.json untouched.
