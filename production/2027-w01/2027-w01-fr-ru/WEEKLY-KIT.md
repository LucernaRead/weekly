# WEEKLY-KIT — Le Lucerna · French Weekly VOL.11 · Russian (ru) explanations

- Target fr, reader native ru, slug fr-ru, week 2027-01-04–2027-01-10, VOL.11, 8 pages, A2–B2.
  Weekdays verified with `TZ='Europe/Paris' date -d`: 4 Jan Mon, 6 Jan Wed, 10 Jan Sun,
  9 Feb Tue, 11 Apr and 25 Apr 2027 Sun.
- Fan-out of core-fr (FINAL). Core text SHA recomputed at start, matches dispatch:
  6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 (48,680 B); print
  5bec136b64c9dce1351b05314d74de9782f3bed73c7cfd5dbaf8f24f7d011097 (642,056 B); web
  d7a7541ae9730b755bdd2e22803f231223a51cf5687484eb5f5191f50dfba78a (364,929 B); ABSTRACT
  ac3da384158ef8a936cb29698e84cb953857d8813ef9e8a7d31a1131c8327f79 (435 B).
- Reference edition: 2026-w53-fr-ru (same pair) — furniture, badge
  `ТЕКСТЫ НА ФРАНЦУЗСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ`,
  footer, page line `Страница {n} из {total}`, gloss prefix `Пояснение — `,
  _D5_READER ru, PDF naming La-Lucerna-VOL11-fr-ru.pdf followed from it.
  `tools/tables.py` has no ru furniture column (known).
- Only expl.py differs in content from core (309 keys, Russian native-written;
  stem_e1–e5 frozen French reformulation stems byte-identical; chart_note keeps
  [TO-FILL 2027-01-21]), plus svglib.py _D5_READER cjk→ru and render.py print PDF
  name. 183 keys whose French source is byte-identical to the W53 core reuse the
  W53 fr-ru Russian value; 126 keys are new Russian translations. Translation map:
  scratch-fanout-fr-ru/map.json (293 literal entries, 315 occurrences, two-phase
  apply_map.py, count-verified on a copy before writing, round-trip parsed back to
  the exact target dict). content12/34/56/7.py, bslib4.py, run.py, dump_reg.py
  byte-identical to core (cmp). One layout-only deviation in content8.py:
  badge_opt option-line size 19.5→19 — under ru routing the French option lines
  set in Noto Sans wrap and push the P8 dialogue under the model box (occlusion
  COVER×2); text unchanged, battery flow ends y=1356/1485 after the change.
- Font routing: _D5_READER="ru" — sans Latin+Cyrillic in Noto Sans, French serif
  in Newsreader. pdffonts web: all embedded, subset, ToUnicode; no tofu on cards.
- Exercises 150 (10/15/18/18/17/18/12/42; A2 50 B1 76 B2 24). Registry vs core:
  only note fields (141) and #150 writing key differ; all answer keys/stems identical.
- Images as core, licences as core KIT: Galeries Lafayette ceiling CC0 (Joe deSousa),
  Serre Chevalier public domain, galette CC0 (Syced), Concarneau port public domain
  (Paul Géniaux). Captions remain French (core layer, SOP §6), as W53 fr-ru.
- TO-FILL: 9 literal markers preserved verbatim (core KIT list): P2 Dry January bilan
  2027-02-01; P3 cinema first-weekend entries 2027-01-11; P4 Coupe Clermont/Red Star
  place 2027-01-08, weekend results 2027-01-10, Ligue 1/Top 14 results 2027-01-03
  (P8 cloze repeats the 2027-01-03 marker); P5 Clermont/Red Star place 2027-01-08;
  P6 budget decision/promulgation 2027-01-21 ×2 (article + chart note). Grep: text.md 9,
  pdftotext print 9, web 9. None filled.

## Build reproduction
```
# built in scratch copy (not in edition dir), outputs copied to edition dir
cd /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-fr-ru/build
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL11-fr-ru.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 90 <web> <out>   # adjudicated: web JPEG q90 not a defect
```
text.md exported from SVG text runs in document order (exporter verified byte-exact
against core text.md); header Russian. ABSTRACT.txt single line, Russian, no ASCII
double quotes (766 B).

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  P8 battery ends y=1356/1485; P8 keys 2467/2560. Fixes during build (expl.py only
  except badge_opt above): g6 gloss shortened (P6-deep FLOW OVERFLOW → 0),
  dates3_note shortened (spill SPILL×1 → 0), mots_tennis/mots_photo lines shortened
  (boxtitle DEFECT×2 → 0), bridge_dialogue5 shortened.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 22 chars, all U+3000 fullwidth furniture
  separators, no Han/Kana/Hangul; removed strings are the French explanation layer
  and P8 answer-note fragments only; added Latin strings are French terms inside
  Russian glosses/notes (adjudicated). No article text removed.
- p8.py compare: CLEAN, noted 121/150 both (PRINT_NOTES design, adjudicated),
  missing=[] extra=0, keydiff=[150] (translated writing label). P8 answer min font
  11.25 pt; last content bbox bottom 1889.4 pt / 2025 pt (PyMuPDF, footer excluded).
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 38 titles,
  394 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep: 33 boxes, 0 SPILL /
  118 OBSERVE.
- pdftotext print vs web byte-identical (56,708 B), unchanged by JPEG passthrough
  (print q80, web q90; 4 images swapped in each PDF). Render mean-abs-diff (72 dpi
  grey) worst page: print 0.000164, web 0.000303, both ≤0.0005. Print PDF 931,271 B
  (<1 MB), web 629,016 B.
- 8 cards viewed: no overflow/overlap/footer intrusion/tofu; badge pairing visible
  P1, footer pairing every page; images credited as core.
- Render lock claimed twice by this builder only (atomic mkdir, owner.txt read back,
  own lock released; avail 5,172 MB and 3,930 MB at claim). Second render because a
  bridge_micro4 token fix landed between print and web renders of the first.

## Files & SHA256
- 2027-w01-fr-ru.text.md — 56,238 B — 204d8c3b815da44895f37f3051543937e97d82f0d3a52d92c336ab339f9d449b
- La-Lucerna-VOL11-fr-ru.pdf — 931,271 B — 48030af71fd2fc0939290b7e68fdf10f5052c9b04e861c726356386d15118e89
- La-Lucerna-VOL11-fr-ru.web.pdf — 629,016 B — 627c1aae45280170f68a07d4fbd1528797ca537691690101f50abc4bde48b766
- ABSTRACT.txt — 766 B — f0d1adb3d945f65c7b544fa12fc9526246e7d59b1c5a621914de00aa5e35a1c0

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
Not published: no insert/commit/push, index.json untouched.
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-fr-ru/
