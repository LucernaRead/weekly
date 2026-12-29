# WEEKLY-KIT — 2027-w01-fr-pt (VOL.11)

## Spec
- Target fr, explanation layer Portuguese (European, native-written, fr core untouched).
- Issue week 2027-01-04 to 2027-01-10, VOL.11. 8 pages, A2–B2, 150 exercises.
- Registry: TOTAL 150; by level A2 50 / B1 76 / B2 24; by page 10/15/18/18/17/18/12/42; zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- Core: /home/hatch/workspace/weekly-git/production/2027-w01/core-fr/, FINAL (round 3).
- Core SHA256: text 6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 (48 680 B); print 5bec136b64c9dce1351b05314d74de9782f3bed73c7cfd5dbaf8f24f7d011097 (642 056 B); web d7a7541ae9730b755bdd2e22803f231223a51cf5687484eb5f5191f50dfba78a (364 929 B); ABSTRACT ac3da384158ef8a936cb29698e84cb953857d8813ef9e8a7d31a1131c8327f79 (435 B). All four re-hashed and matched 2026-12-28.

## Contents
- Core content identical to core-fr (see core WEEKLY-KIT.md): P1 rentrée/soldes/galette, P2 vie, P3 culture, P4 sport, P5 jeunesse, P6 politique & chiffres, P7 langue, P8 exercices + réponses. Only the explanation layer (glosses, word lists, exercise instructions, answer notes, furniture, footer/page line, badge) is Portuguese; French core text, stems and keys byte-unchanged except translated answer notes (p8 keydiff ex. 150 writing note only).
- Translation via map.json + apply_map.py in scratch (291 entries, 312 occurrences, literal replacements, count-checked two-phase); expl.py is the translated source; svglib.py reader flag latin; render.py output name only. Head titles shortened to Portuguese/bilingual short forms after HEAD TOO WIDE (9) and boxtitle DEFECT (4) in first builds; rebuilt clean.

## Trend & fact sources
- Trend file: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/trend-fr.md; full sources in core-fr WEEKLY-KIT.md (rentrée 4 janv., soldes 6 janv.–9 févr., galette, cinéma/livres 6–7 janv., Coupe de France/Champions Cup 8–10 janv., jeux, budget/Conseil constitutionnel, présidentielle 11/25 avr. 2027).
- Weekday/date pairs re-verified TZ='Europe/Paris' date -d: 2027-01-04 Monday, 01-06 Wednesday, 01-10 Sunday, 02-09 Tuesday, 04-11 and 04-25 Sundays.

## Image licences
- Same 4 assets as core (galeries.jpg CC0 Joe deSousa; serre-chevalier.jpg PD FredrikLähnn; galette.jpg CC0 Syced; concarneau.jpg PD Paul Géniaux; lucerna-moth.svg house asset) — see core KIT.

## TO-FILL (9 literal markers, same as core, by design)
- P2 Dry January bilan [TO-FILL 2027-02-01]; P3 film opening weekend [TO-FILL 2027-01-11]; P4 Clermont/Red Star place [TO-FILL 2027-01-08], Coupe/Champions Cup results [TO-FILL 2027-01-10], Ligue 1/Top 14 results [TO-FILL 2027-01-03]; P5 Clermont/Red Star place [TO-FILL 2027-01-08]; P6 budget decision [TO-FILL 2027-01-21] ×2 (article + calendar, calendar line in Portuguese); P8 cloze weekend results [TO-FILL 2027-01-03]. Count 9 in text.md and 9 in print PDF text.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-fr-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
# text export: SVG text nodes in document order -> 2027-w01-fr-pt.text.md
# render under render.lock.d + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL11-fr-pt.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 La-Lucerna-VOL11-fr-pt.pdf <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 90 La-Lucerna-VOL11-fr-pt.web.pdf <out>   # q80 web diff 0.000652 > gate; q90 diff 0.000374 (same adjudication as core)
```
- Scratch (map, logs, gate outputs): /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-fr-pt/
- Render lock claimed after queue (562 tries, 1 s poll), available 1 209 MB, own lock released.

## Measurements
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged. freeze diff: added CJK 18, all U+3000 fullwidth separators in Portuguese furniture; added Latin strings are the Portuguese explanation layer.
- p8.py compare: CLEAN, core 121 noted = edition 121 noted, missing=[] extra=0 uncertain=[], keydiff=[150] (translated writing note). 121/150 is the PRINT_NOTES design (core KIT adjudication, non-defect).
- occlusion_audit.py: selftest OK, svg 0 flags, NEW vs core 0. boxtitle_check.py: 37 titles, 289 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep.py: 33 boxes, 110 candidates, 0 SPILL, 110 OBSERVE.
- pdftotext print vs web byte-identical, 49 438 bytes, sha256 e3367c3027ad08423a59eea3bafb6afcd43a12e05083d3f00e6b7728cf76ea1b (also identical to uncompressed).
- flate_to_jpeg: print q80 646 721 B (render mean diff max 0.000281), web q90 369 618 B (diff max 0.000374; q80 measured 0.000652), 4 images swapped each, text layer byte-identical.
- P8 answers min font 11.25 pt; last content baseline y=1913.46 pt, footer baseline 1968 pt (page 1462.5×2025 pt, 8 pages). pdffonts: Newsreader, UnifrakturMaguntia, DejaVu Sans, Noto Sans/Serif CJK SC subsets (fullwidth separators), all embedded.
- 8 cards viewed page by page: no overflow, overlap, footer intrusion; Portuguese explanation layer throughout, French core intact.

## Proofread record
- proofread-round1.md — builder self-check only, NOT FINAL. Ready for independent proofread.

## Files & SHA256
- 2027-w01-fr-pt.text.md — 48 872 B — ef43ffd94d872d51499838903db34c29c8a266352a54eaa754b1f558f238bf86
- La-Lucerna-VOL11-fr-pt.pdf — 646 721 B — 5a51692abaf2cb738f2f55533b3a1f4e987e6a2f84abdb5dfe9dbb9c0588cb02
- La-Lucerna-VOL11-fr-pt.web.pdf — 369 618 B — a344898ff6e8d3387556355d18b77f2dedbd8f98351b2947eef3b77407bb0e44
- ABSTRACT.txt — 512 B — f790c499082ebedc73340f117125ad84fa5d3298224d5f9fc51ffc4c80776c17 (Portuguese, single line, no ASCII double quote)

## Coordinator adjudication
- p8 noted set 121/150 by PRINT_NOTES design, same as core; sets equal (non-defect per dispatch).
- Web PDF JPEG quality 90 instead of 80: q80 render diff 0.000652 exceeded the ≤0.0005 gate, q90 diff 0.000374, text layer byte-identical either way (same as core adjudication).
- Retained style items: "MICRO-DRILLS" head kept as in core/fr-de; French section heads kept with short Portuguese pairing (e.g. LE DÉBAT / O DEBATE); matching-exercise option definitions remain French core text, as in core/fr-de.
