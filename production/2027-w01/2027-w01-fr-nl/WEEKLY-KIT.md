# WEEKLY-KIT — 2027-w01-fr-nl (VOL.11)

## Spec
- Target fr, explanation layer Dutch (native-written, fr core untouched).
- Issue week 2027-01-04 to 2027-01-10, VOL.11. 8 pages, A2–B2, 150 exercises.
- Registry: TOTAL 150; by level A2 50 / B1 76 / B2 24; by page 10/15/18/18/17/18/12/42; zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- Core: /home/hatch/workspace/weekly-git/production/2027-w01/core-fr/, independent proofread round 3 FINAL zero findings.
- Core SHA256: text 6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 (48 680 B); print 5bec136b64c9dce1351b05314d74de9782f3bed73c7cfd5dbaf8f24f7d011097 (642 056 B); web d7a7541ae9730b755bdd2e22803f231223a51cf5687484eb5f5191f50dfba78a (364 929 B); ABSTRACT ac3da384158ef8a936cb29698e84cb953857d8813ef9e8a7d31a1131c8327f79 (435 B). All four re-hashed and matched 2026-12-28.

## Contents
- Core content identical to core-fr (see core WEEKLY-KIT.md): P1 rentrée/soldes/galette, P2 vie, P3 culture, P4 sport, P5 jeunesse, P6 politique & chiffres, P7 langue, P8 exercices + réponses. Only the explanation layer (glosses, word lists, exercise instructions, answer notes, furniture, footer/page line, badge) is Dutch; French core text, stems and keys byte-unchanged except translated answer notes (p8 keydiff ex. 150 writing note only).
- Badge on masthead: TEKSTEN IN HET FRANS　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS (tables.json nl×fr pattern).
- Translation via map.json + apply_map.py in scratch (286 entries, 307 occurrences, literal replacements, count-checked two-phase); expl.py is the translated source; svglib.py reader flag latin; render.py output name only. content*.py, bslib4.py, assets unchanged from core.

## Trend & fact sources
- Trend file: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/trend-fr.md; full sources in core-fr WEEKLY-KIT.md (rentrée 4 janv., soldes 6 janv.–9 févr., galette, cinéma/livres 6–7 janv., Coupe de France/Champions Cup 8–10 janv., jeux, budget/Conseil constitutionnel, présidentielle 11/25 avr. 2027).
- Weekday/date pairs re-verified TZ='Europe/Paris' date -d: 2027-01-04 Monday, 01-06 Wednesday, 01-10 Sunday, 02-09 Tuesday, 04-11 and 04-25 Sundays.

## Image licences
- Same 4 assets as core (galeries.jpg CC0 Joe deSousa; serre-chevalier.jpg PD FredrikLähnn; galette.jpg CC0 Syced; concarneau.jpg PD Paul Géniaux; lucerna-moth.svg house asset) — see core KIT.

## TO-FILL (9 literal markers, same as core, by design)
- P2 Dry January bilan [TO-FILL 2027-02-01]; P3 film opening weekend [TO-FILL 2027-01-11]; P4 Clermont/Red Star place [TO-FILL 2027-01-08], Coupe/Champions Cup results [TO-FILL 2027-01-10], Ligue 1/Top 14 results [TO-FILL 2027-01-03]; P5 Clermont/Red Star place [TO-FILL 2027-01-08]; P6 budget decision [TO-FILL 2027-01-21] ×2 (article + calendar, calendar line in Dutch); P8 cloze weekend results [TO-FILL 2027-01-03]. Count 9 in text.md and 9 in print PDF text. No answer depends on them.

## Build reproduction
```
# build in scratch copy (OUT repointed there), outputs copied to edition dir:
cd /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-fr-nl/build
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
# text export: SVG text nodes in document order -> 2027-w01-fr-nl.text.md
# render under render.lock.d + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL11-fr-nl.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 La-Lucerna-VOL11-fr-nl.pdf <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 90 La-Lucerna-VOL11-fr-nl.web.pdf <out>
```
- Scratch (map, logs, gate outputs): /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-fr-nl/
- Render lock claimed after foreground polling (try 17, available 2 497 MB), own lock released; render rc=0.

## Measurements
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hashed unchanged. freeze diff: added CJK only U+3000 fullwidth separators (p1 +1, p3 +2, p4 +1, p5 +1; p2/p6/p7/p8 net fewer); zero CJK ideographs in edition text.md; added Latin strings are the Dutch explanation layer.
- p8.py compare: CLEAN, core 121 noted = edition 121 noted, missing=[] extra_count=0 uncertain=[], keydiff=[150] (translated writing note). 121/150 is the PRINT_NOTES design (core KIT adjudication).
- occlusion_audit.py: selftest OK, svg 0 flags, NEW vs core 0. boxtitle_check.py: 30 titles, 291 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep.py: 33 boxes, 110 candidates, 0 SPILL, 110 OBSERVE.
- pdftotext print vs web byte-identical, 48 976 bytes each.
- flate_to_jpeg: print q80 645 522 B, web q90 368 410 B, 4 images swapped each, text layer byte-identical (web q90 per core adjudication, not a defect).
- P8 answers min font 11.25 pt; last content bbox bottom y=1971.38 pt (page 1462.5×2025 pt); 8 pages. pdffonts: Newsreader, UnifrakturMaguntia, Noto Sans/Serif CJK SC subsets (fullwidth separators), DejaVu Sans, all embedded.
- 8 cards viewed page by page: no overflow, overlap, footer intrusion; Dutch explanation layer throughout, French core intact, images + credits present P1–P4.

## Proofread record
- proofread-round1.md — builder self-check only, NOT FINAL. Ready for independent proofread.

## Files & SHA256
- 2027-w01-fr-nl.text.md — 48 402 B — 5a29263357cd0921773a55cda8d5b5955ea13205b16d14c3fb7587924aa04c1c
- La-Lucerna-VOL11-fr-nl.pdf — 645 522 B — 2b5f516addc2bf5bbe79f0add8d78426814674dffa9b5d0c0ad4fb3dd9be14d1
- La-Lucerna-VOL11-fr-nl.web.pdf — 368 410 B — 26fcf7e216b9dbb9ae6129a9d9c39f3345915ad2a0d2cc7a6a2939679780ce09
- ABSTRACT.txt — 491 B — 362e6c58a062b7e04e299225e2d2c5d12679632dd5e704b5a111e73579861a27 (Dutch, single line, no ASCII double quote)

## Coordinator adjudication
- p8 noted set 121/150 by PRINT_NOTES design, same as core; sets equal.
- Web PDF JPEG quality 90 per core adjudication (q80 render diff exceeded gate in core); text layer byte-identical.
- Retained style items: answer notes keep French time format "om 21 h" (Dutch preposition + French time, unambiguous); matching-option definitions stay French (core exercise layer, as in fr-de).
