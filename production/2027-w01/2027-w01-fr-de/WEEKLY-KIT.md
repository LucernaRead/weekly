# WEEKLY-KIT — 2027-w01-fr-de (VOL.11)

## Spec
- Target fr, explanation layer German (native-written, fr core untouched).
- Issue week 2027-01-04 to 2027-01-10, VOL.11. 8 pages, A2–B2, 150 exercises.
- Registry: TOTAL 150; by level A2 50 / B1 76 / B2 24; by page 10/15/18/18/17/18/12/42; zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- Core: /home/hatch/workspace/weekly-git/production/2027-w01/core-fr/, independent proofread round 3 FINAL zero findings.
- Core SHA256: text 6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 (48 680 B); print 5bec136b64c9dce1351b05314d74de9782f3bed73c7cfd5dbaf8f24f7d011097 (642 056 B); web d7a7541ae9730b755bdd2e22803f231223a51cf5687484eb5f5191f50dfba78a (364 929 B); ABSTRACT ac3da384158ef8a936cb29698e84cb953857d8813ef9e8a7d31a1131c8327f79 (435 B). All four re-hashed and matched 2026-12-28.

## Contents
- Core content identical to core-fr (see core WEEKLY-KIT.md): P1 rentrée/soldes/galette, P2 vie, P3 culture, P4 sport, P5 jeunesse, P6 politique & chiffres, P7 langue, P8 exercices + réponses. Only the explanation layer (glosses, word lists, exercise instructions, answer notes, furniture, footer/page line, badge) is German; French core text, stems and keys byte-unchanged except translated answer notes (p8 keydiff ex. 150 writing note only).
- Translation via map.json + apply_map.py in scratch (literal replacements, count-checked two-phase); expl.py is the translated source; svglib.py reader flag latin; render.py output name only.

## Trend & fact sources
- Trend file: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/trend-fr.md; full sources in core-fr WEEKLY-KIT.md (rentrée 4 janv., soldes 6 janv.–9 févr., galette, cinéma/livres 6–7 janv., Coupe de France/Champions Cup 8–10 janv., jeux, budget/Conseil constitutionnel, présidentielle 11/25 avr. 2027).
- Weekday/date pairs re-verified TZ='Europe/Paris' date -d: 2027-01-04 Monday, 01-06 Wednesday, 01-10 Sunday, 02-09 Tuesday, 04-11 and 04-25 Sundays.

## Image licences
- Same 4 assets as core (galeries.jpg CC0 Joe deSousa; serre-chevalier.jpg PD FredrikLähnn; galette.jpg CC0 Syced; concarneau.jpg PD Paul Géniaux; lucerna-moth.svg house asset) — see core KIT.

## TO-FILL (9 literal markers, same as core)
- P2 Dry January bilan [TO-FILL 2027-02-01]; P3 film opening weekend [TO-FILL 2027-01-11]; P4 Clermont/Red Star place [TO-FILL 2027-01-08], Coupe/Champions Cup results [TO-FILL 2027-01-10], Ligue 1/Top 14 results [TO-FILL 2027-01-03]; P5 Clermont/Red Star place [TO-FILL 2027-01-08]; P6 budget decision [TO-FILL 2027-01-21] ×2 (article + calendar, calendar line in German); P8 cloze weekend results [TO-FILL 2027-01-03]. Count 9 in text.md.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-fr-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
# text export: SVG text nodes in document order -> 2027-w01-fr-de.text.md
# render under render.lock.d + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL11-fr-de.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 La-Lucerna-VOL11-fr-de.pdf <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 La-Lucerna-VOL11-fr-de.web.pdf <out>
```
- Scratch (map, logs, gate outputs): /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-fr-de/
- Predecessor builder was killed by a restart during webpdf, leaving its render lock (fr-de-52466, pid dead); lock cleared after the 30-minute stale rule, then webpdf + flate finished under own lock (available 917 MB) and released.

## Measurements
- freeze.py baseline: 8/8 core SVGs byte-identical. freeze diff: added CJK 19 (after round-2 fix; was 20), all U+3000 fullwidth separators in German furniture; zero CJK ideographs in edition text.md; added Latin strings are the German explanation layer.
- p8.py compare: CLEAN, core 121 noted = edition 121 noted, missing=[] extra=0 uncertain=[], keydiff=[150] (translated writing note). 121/150 is the PRINT_NOTES design (core KIT adjudication).
- occlusion_audit.py: selftest OK, svg 0 flags, NEW vs core 0. boxtitle_check.py: 38 titles, 298 body lines (after fix; was 297), 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep.py: 33 boxes, 112 candidates, 0 SPILL, 112 OBSERVE (after fix).
- pdftotext print vs web byte-identical, 49 827 bytes after round-2 fix (was 49 805).
- flate_to_jpeg q80 both (round-2 fix rebuild): print 649 740 B, web 340 668 B, 4 images swapped each, text layer byte-identical. (Pre-fix: print 649 731 B / web 340 663 B.)
- P8 answers min font 11.25 pt; 8 pages, 1462.5×2025 pt. pdffonts: Newsreader, UnifrakturMaguntia, Noto Sans/Serif CJK SC subsets (fullwidth separators), all embedded.
- 8 cards viewed page by page: no overflow, overlap, footer intrusion; German explanation layer throughout, French core intact.

## Proofread record
- proofread-round1.md — builder self-check only, NOT FINAL.
- proofread-round2-independent.md — NOT FINAL, 3 German-layer defects + 1 ambiguity; all fixed 2026-12-28, see FIX-LOG.md. Ready for independent round 3.

## Files & SHA256
- 2027-w01-fr-de.text.md — 49 238 B — 05a1741328700ac6c2a016db1c0634e78bbe18a1c201b81132869e8876674fe1
- La-Lucerna-VOL11-fr-de.pdf — 649 740 B — 4142add4cb42f1a77f2df7a91c6269af1c9e8dfe7580432c95e9a1c84f44f136
- La-Lucerna-VOL11-fr-de.web.pdf — 340 668 B — 6a4aa86d91799825d555396a389786dce8623529cc7434c1315ea5a81c37f0d4
- ABSTRACT.txt — 517 B — 752648d2748cf8476f1adc1840f1f203d9a84dbc70471df079fc17404f3f0075 (German, single line, no ASCII double quote)

## Coordinator adjudication
- p8 noted set 121/150 by PRINT_NOTES design, same as core; sets equal.
- Retained style items: answer notes "um 21 h" (German preposition + French time format, unambiguous); "HINWEIS —" prefix on two boxes vs bare "HINWEIS" elsewhere (core Note —/Note pattern mirrored).
