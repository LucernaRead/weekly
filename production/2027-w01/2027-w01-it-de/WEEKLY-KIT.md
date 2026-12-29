# WEEKLY-KIT — 2027-w01-it-de (VOL.11)

## Spec
- Target it, explanation layer German (native-written, it core untouched).
- Issue week 2027-01-04 to 2027-01-10, VOL.11. 8 pages, A2–B2, 150 exercises.
- Registry: TOTAL 150; by level A2 46 / B1 71 / B2 33; by page 10/18/18/18/18/18/12/38; zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE / NOSPACE.
- Core: /home/hatch/workspace/weekly-git/production/2027-w01/core-it/ (FINAL; fix round 2026-12-28, fresh independent zero-finding round still owed on core per its KIT).
- Core SHA256: text 575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b (49,869 B); print c5901722efd92e69d566779d5cf0ceeb2af6675762c435895c5bea0bb3c1c6d9 (454,004 B); web ba5d545a18028941c9ac2281ab36ded46e343dfe1dd10cf80e669022e0ff47ab (351,490 B); ABSTRACT 9c540c9c53fd41f6c2a8d0e5f1e30d720ba9ff8e03da6766eb8538111d5571ce (331 B). All four re-hashed and matched 2026-12-28.

## Contents
- Core content identical to core-it (see core WEEKLY-KIT.md): P1 Epifania/Befana + Lotteria, P2 saldi/rientro, P3 cinema della Befana, P4 Serie A/sci, P5 esami/Sanremo, P6 manovra 2027 + IRPEF chart, P7 prezzi/futuro/condizionale + lettere + frasi, P8 valutazione + all answers. Only the explanation layer (glosses, word lists, exercise instructions, answer notes, captions, furniture, footer/page line) is German; Italian core text, stems and keys byte-unchanged.
- Translation via map.json + apply_map.py in scratch (268 entries, 512 replacements, literal, count-checked two-phase); fix1 P8 answer-note shortening (flow overflow), fix2 P3 gloss-box column push + three box titles. Retained Italian by precedent: UNDICESIMA EDIZIONE top line, contents list, band subtitles' Italian half, article/exercise headings (bilingual where they fit; IL PROGRAMMA, LEGGERE I NUMERI, ERRORI TIPICI Italian alone), week calendar and fact boxes, «E tu?» Italian question with German writing instruction.

## Trend & fact sources
- Trend file: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/trend-it.md; full sources in core-it WEEKLY-KIT.md §4 (Epifania/Urbania/Milano/Venezia/Roma, saldi dates+rules, Lotteria, rientro, Serie A 18ª/19ª, sci Val di Fassa/Adelboden, SuperLega, cinema 5–6 Jan, manovra MEF, Sanremo 2027, university exam sessions).
- Weekday/date pairs re-verified TZ='Europe/Rome' date -d: 2027-01-04 Monday, 01-06 Wednesday, 01-10 Sunday (full week 4 Mon – 10 Sun per core KIT).

## Image licences
- Same 7 assets as core (duomo.jpg CC0 Rijksmuseum, negozio.jpg PD, befana.jpg CC0 Pinelli, sailer.jpg PD 1956, mina1960.jpg PD, manzoni.jpg PD Hayez, lettera.jpg PD Vermeer; lucerna-moth.svg house asset) — see assets/CREDITS.md and core KIT §6. German captions; photo credits kept.

## TO-FILL (8 literal markers, same places as core)
- P1 Lotteria Italia winning tickets; P3 cinema weekend box office; P4 Serie A results ×2 + sci results + programme-line results; P6 manovra Senate vote/Gazzetta Ufficiale (article + Hinweis bridge). Count 8 in text.md. Due dates/sources in core KIT §7.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-it-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py  # registry.json to scratch + 2027-w01-it-de.text.md
# render under render.lock.d + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL11-it-de-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 La-Lucerna-VOL11-it-de.pdf <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 La-Lucerna-VOL11-it-de-web.pdf <out>
```
- Scratch (map, logs, gate outputs): /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-it-de/
- Predecessor builder was killed by a restart drain while waiting for the render lock (translation, gates and self-proofread already done); continuation claimed the lock 2026-12-28T15:17:41Z (available 2,498 MB), rendered + webpdf + flate q80, released 15:18:18Z.

## Measurements
- freeze.py baseline: 8/8 core SVGs byte-identical. freeze diff: added CJK 49, all U+3000 fullwidth separators in German furniture; added Latin strings 482 are the German explanation layer.
- p8.py compare: CLEAN, core 150 noted = edition 150 noted, missing=[] extra=[] uncertain=[], keydiff=[] (keys unchanged).
- occlusion_audit.py svg: 0 flags (selftest planted classes fired). boxtitle_check: 28 titles, 207 body lines, 0 DEFECT/OBSERVE. spill_sweep: 29 boxes, 91 candidates, 0 SPILL, 91 OBSERVE.
- pdftotext -layout print vs web byte-identical (109,812 B each, after fix round); flate q80 text byte-identical to raw for both; render diff vs raw max mean 0.000033 (print) / 0.000231 (web), ≤0.0005. Both PDFs 8 pages, 1462.5×2025 pt; fonts embedded subsets (Newsreader, UnifrakturMaguntia; CJK fallback families from SVG stacks, no CJK glyphs printed).
- P8 answers measured on print PDF (PyMuPDF): min answer font 9.75 pt; last body baseline 1902.3 pt; footer baseline 1968.0 pt.
- All 8 cards viewed page by page: German layer throughout, no overflow/overlap/footer intrusion; TO-FILL markers visible in place.
- Builder self-proofread round 1 in proofread-round1.md (self-check only, NOT FINAL; fresh independent zero-finding round required before publication).

## Deliverable hashes (2026-12-28, after fix round: P3 «Immagine:»→«Bild:» per proofread-round2-independent; see FIX-LOG.md)
    a6c83ee1dfb8917de569334e7645ed088d0f534a7eed860112930fc23e5db238  2027-w01-it-de.text.md (50,471 bytes)
    59a01aa833035fb3396a39b8714ff361d3fee83346ad3916eacc4d9212a1e807  La-Lucerna-VOL11-it-de.pdf (463,323 bytes)
    5717ca764efca392a02405c8feb638ba87d930ae4f2f17fc2c72e01b72ad36a8  La-Lucerna-VOL11-it-de-web.pdf (360,821 bytes)
    8e26c79a5a192c80a0ccf557df061af20da83b13a7135283520b1443e48ef0af  ABSTRACT.txt (352 bytes)

- No git/publish/insert actions taken; index.json untouched.
