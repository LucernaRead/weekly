# WEEKLY-KIT — 2027-w01-it-nl (VOL.11)

## Spec
- Target it, explanation layer Dutch (native-written, it core untouched).
- Issue week 2027-01-04 to 2027-01-10, VOL.11. 8 pages, A2–B2, 150 exercises.
- Registry: TOTAL 150; by level A2 46 / B1 71 / B2 33; by page 10/18/18/18/18/18/12/38; zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE / NOSPACE.
- Core: /home/hatch/workspace/weekly-git/production/2027-w01/core-it/ (FINAL, independent round 3 zero-finding).
- Core SHA256: text 575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b (49,869 B); print c5901722efd92e69d566779d5cf0ceeb2af6675762c435895c5bea0bb3c1c6d9 (454,004 B); web ba5d545a18028941c9ac2281ab36ded46e343dfe1dd10cf80e669022e0ff47ab (351,490 B); ABSTRACT 9c540c9c53fd41f6c2a8d0e5f1e30d720ba9ff8e03da6766eb8538111d5571ce (331 B). All four re-hashed and matched 2026-12-28.

## Contents
- Core content identical to core-it (see core WEEKLY-KIT.md): P1 Epifania/Befana + Lotteria, P2 saldi/rientro, P3 cinema della Befana, P4 Serie A/sci, P5 esami/Sanremo, P6 manovra 2027 + IRPEF chart, P7 prezzi/futuro/condizionale + lettere + frasi, P8 valutazione + all answers. Only the explanation layer (glosses, word lists, exercise instructions, answer notes, captions, furniture, footer/page line) is Dutch; Italian core text, stems and keys byte-unchanged.
- Translation via map.json in scratch (269 entries, 513 replacements, literal, count-checked two-phase; entry list follows the it-de sibling map, Dutch written against the Italian originals; it-de fix1 note shortenings and fix2 box-title reverts/gloss shortening applied from the start, plus «Afbeelding:» credit). Retained Italian by precedent: UNDICESIMA EDIZIONE top line, contents list, band subtitles' Italian half, article/exercise headings (bilingual where they fit; IL PROGRAMMA, LEGGERE I NUMERI, ERRORI TIPICI Italian alone), week calendar and fact boxes, «E tu?» Italian question with Dutch writing instruction.
- Self-fix after card view: P4 matching option a shortened («de atletes leren de piste kennen») — first render line crossed into the D column; rebuilt and re-rendered, all gates re-run.

## Trend & fact sources
- Trend file: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/trend-it.md; full sources in core-it WEEKLY-KIT.md §4 (Epifania/Urbania/Milano/Venezia/Roma, saldi dates+rules, Lotteria, rientro, Serie A 18ª/19ª, sci Val di Fassa/Adelboden, SuperLega, cinema 5–6 Jan, manovra MEF, Sanremo 2027, university exam sessions).
- Weekday/date pairs re-verified TZ='Europe/Rome' date -d: 2027-01-04 Monday, 01-06 Wednesday, 01-10 Sunday.

## Image licences
- Same 7 assets as core (duomo.jpg CC0 Rijksmuseum, negozio.jpg PD, befana.jpg CC0 Pinelli, sailer.jpg PD 1956, mina1960.jpg PD, manzoni.jpg PD Hayez, lettera.jpg PD Vermeer; lucerna-moth.svg house asset) — see assets/CREDITS.md and core KIT §6. Dutch captions; photo credits kept.

## TO-FILL (8 literal markers, same places as core)
- P1 Lotteria Italia winning tickets; P3 cinema weekend box office; P4 Serie A results ×2 + sci results + programme-line results; P6 manovra Senate vote/Gazzetta Ufficiale (article + Uitleg bridge). Count 8 in text.md. Due dates/sources in core KIT §7.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-it-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py  # registry.json to scratch + 2027-w01-it-nl.text.md
# render under render.lock.d + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL11-it-nl-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 La-Lucerna-VOL11-it-nl.pdf <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 La-Lucerna-VOL11-it-nl-web.pdf <out>
```
- Scratch (map, logs, gate outputs): /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-it-nl/
- Render lock claimed 2026-12-28T17:56:07Z (try 964, available 2,536 MB), released 17:56:43Z; fix re-render claimed 17:59:42Z (available 1,868 MB), released 18:00:11Z.

## Measurements
- freeze.py baseline: 8/8 core SVGs byte-identical. freeze diff: added CJK 44, all U+3000 fullwidth separators in Dutch furniture; added Latin strings 466 are the Dutch explanation layer.
- p8.py compare: CLEAN, core 150 noted = edition 150 noted, missing=[] extra=0 uncertain=[], keydiff=[] (keys unchanged).
- occlusion_audit.py svg: 0 flags (selftest planted classes fired). boxtitle_check: 28 titles, 203 body lines, 0 DEFECT/OBSERVE. spill_sweep: 29 boxes, 93 candidates, 0 SPILL, 93 OBSERVE.
- pdftotext -layout print vs web byte-identical (109,824 B each, after fix); flate q80 text byte-identical to raw for both; render diff vs raw max mean 0.000033 (print) / 0.000231 (web), ≤0.0005. Both PDFs 8 pages, 1462.5×2025 pt; fonts embedded subsets (Newsreader, UnifrakturMaguntia; CJK fallback families from SVG stacks, no CJK glyphs printed).
- P8 answers measured on print PDF (PyMuPDF): min answer font 9.75 pt; last body baseline 1902.3 pt; footer baseline 1968.0 pt.
- All 8 cards viewed page by page (P4 re-viewed after fix): Dutch layer throughout, no overflow/overlap/footer intrusion; TO-FILL markers visible in place.
- Builder self-proofread round 1 in proofread-round1.md (self-check only, NOT FINAL; fresh independent zero-finding round required before publication). proofread-round2/3 files in this dir are the copied core records, not this edition's.

## Deliverable hashes (2026-12-28, after round2 fix: P5 band «Januari-examens en Sanremo»)
    7a0dd1e1e36d589cb5e9e29b2cbd0e5ed85fee743140ea3569175ee90a456cee  2027-w01-it-nl.text.md (50,276 bytes)
    1d1c211ca6d48f8a0b4c65f4ee8e06fb7a871ab6040dfa3aacb7c2bf22ce74d1  La-Lucerna-VOL11-it-nl.pdf (459,240 bytes)
    dbe602d378c884bfe9fc3414929f8c1f0703f1656df831a5312e485e812c55fe  La-Lucerna-VOL11-it-nl-web.pdf (356,714 bytes)
    3b77c4f0ed03ff646b3e9a6f75ec533b41f5d74e3599278eaddfecf1afa02b46  ABSTRACT.txt (592 bytes)

- No git/publish/insert actions taken; index.json untouched. Copied core-named PDFs/text.md removed from edition dir (byte-identical duplicates of core).
