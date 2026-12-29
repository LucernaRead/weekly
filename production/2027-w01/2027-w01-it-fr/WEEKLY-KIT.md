# WEEKLY-KIT — 2027-w01-it-fr (VOL.11)

## Spec
- Target it, explanation layer French (native-written, it core untouched).
- Issue week 2027-01-04 to 2027-01-10, VOL.11. 8 pages, A2–B2, 150 exercises.
- Registry: TOTAL 150; by level A2 46 / B1 71 / B2 33; by page 10/18/18/18/18/18/12/38; zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE / NOSPACE.
- Core: /home/hatch/workspace/weekly-git/production/2027-w01/core-it/ (FINAL, proofread-round3-independent zero findings, TO-FILL by design).
- Core SHA256: text 575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b (49,869 B); print c5901722efd92e69d566779d5cf0ceeb2af6675762c435895c5bea0bb3c1c6d9 (454,004 B); web ba5d545a18028941c9ac2281ab36ded46e343dfe1dd10cf80e669022e0ff47ab (351,490 B); ABSTRACT 9c540c9c53fd41f6c2a8d0e5f1e30d720ba9ff8e03da6766eb8538111d5571ce (331 B). All four re-hashed and matched 2026-12-28.

## Contents
- Core content identical to core-it (see core WEEKLY-KIT.md): P1 Epifania/Befana + Lotteria, P2 saldi/rientro, P3 cinema della Befana, P4 Serie A/sci, P5 esami/Sanremo, P6 manovra 2027 + IRPEF chart, P7 prezzi/futuro/condizionale + lettere + frasi, P8 valutazione + all answers. Only the explanation layer (glosses, word lists, exercise instructions, answer notes, captions, furniture, footer/page line) is French; Italian core text, stems and keys byte-unchanged.
- Translation via map.json + apply_map.py in scratch (270 entries, 517 replacements, literal, count-checked two-phase); length fixes: P4 gloss/caption, P3 gloss, four box titles kept Italian-only (IN QUESTO NUMERO, IL PROGRAMMA, I GIOVANI IN NUMERI, ERRORI TIPICI). Retained Italian by precedent: contents list, band subtitles' Italian half, article/exercise headings, week calendar and fact boxes, «E tu?» Italian question with French writing instruction.

## Trend & fact sources
- Trend file: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/trend-it.md; full sources in core-it WEEKLY-KIT.md §4 (Epifania/Urbania/Milano/Venezia/Roma, saldi dates+rules, Lotteria, rientro, Serie A 18ª/19ª, sci Val di Fassa/Adelboden, SuperLega, cinema 5–6 Jan, manovra MEF, Sanremo 2027, university exam sessions).
- Weekday/date pairs re-verified TZ='Europe/Rome' date -d: 2027-01-04 Monday, 01-06 Wednesday, 01-10 Sunday.

## Image licences
- Same 7 assets as core (duomo.jpg CC0 Rijksmuseum, negozio.jpg PD, befana.jpg CC0 Pinelli, sailer.jpg PD 1956, mina1960.jpg PD, manzoni.jpg PD Hayez, lettera.jpg PD Vermeer; lucerna-moth.svg house asset) — see assets/CREDITS.md and core KIT §6. French captions; photo credits kept.

## TO-FILL (8 literal markers, same places as core)
- P1 Lotteria Italia winning tickets; P3 cinema weekend box office; P4 Serie A results ×2 + sci results + programme-line results; P6 manovra Senate vote/Gazzetta Ufficiale (article + Note bridge). Count 8 in text.md. Due dates/sources in core KIT §7.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-it-fr
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py  # registry.json to scratch + 2027-w01-it-fr.text.md
# render under render.lock.d + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL11-it-fr-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 La-Lucerna-VOL11-it-fr.pdf <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 La-Lucerna-VOL11-it-fr-web.pdf <out>
```
- Scratch (map, logs, gate outputs): /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-it-fr/
- Render lock claimed 2026-12-28T16:40:45Z (1s tight poll try 328, available 2,298 MB), rendered + webpdf + flate q80, released 16:41:10Z. Earlier 20-min wait timed out under contention; no other lock touched.

## Measurements
- freeze.py baseline: 8/8 core SVGs byte-identical. freeze diff: added CJK 32, all U+3000 fullwidth separators in French furniture; added Latin strings 490 are the French explanation layer.
- p8.py compare: CLEAN, core 150 noted = edition 150 noted, missing=[] extra_count=0 uncertain=[] keydiff=[] (keys unchanged).
- occlusion_audit.py svg: 0 flags (selftest planted classes fired). boxtitle_check: 24 titles, 210 body lines, 0 DEFECT/OBSERVE. spill_sweep: 29 boxes, 91 candidates, 0 SPILL, 91 OBSERVE.
- pdftotext -layout print vs web byte-identical (114,020 B each); flate q80 text byte-identical to raw for both; render diff vs raw max mean 0.000032 (print) / 0.000226 (web), ≤0.0005. Both PDFs 8 pages, 1462.5×2025 pt; fonts embedded subsets (Newsreader, UnifrakturMaguntia; CJK fallback families from SVG stacks, no CJK glyphs printed).
- P8 answers measured on print PDF (PyMuPDF): min answer font 9.75 pt.
- All 8 cards viewed page by page: French layer throughout, no overflow/overlap/footer intrusion; TO-FILL markers visible in place.
- Builder self-proofread round 1 in proofread-round1.md (self-check only, NOT FINAL; fresh independent zero-finding round required before publication).

## Deliverable hashes (2026-12-28)
    1c0bd394226bc1297409444944544191faef051f1f701149a66ecb54543554b6  2027-w01-it-fr.text.md (51,423 bytes)
    aaa981f51318d19e7c847b13590c8015f76edba97305171f30a8903ad6cf6ceb  La-Lucerna-VOL11-it-fr.pdf (461,744 bytes)
    15ff1074ea3570e8407a67776291ff1dfad47e7fe7bcc00102e40605ff028413  La-Lucerna-VOL11-it-fr-web.pdf (359,241 bytes)
    4dc9595b8b896aa3de71b271e7b45c73108422362bf28221f98ae04fbba3757b  ABSTRACT.txt (415 bytes)

- No git/publish/insert actions taken; index.json untouched.
