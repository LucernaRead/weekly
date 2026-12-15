# WEEKLY-KIT — 2026-w52-fr-ko

## §1 Identity
- Edition: `2026-w52-fr-ko` — French target, KOREAN readers. VOL.9,
  issue week 2026-12-21–2026-12-27 (Mon–Sun; weekdays verified with
  `TZ='Europe/Paris' date -d`: 21 Mon … 25 Fri Noël, 27 Sun rugby,
  2026-12-12 Sat Miss France, 2027-01-06 Wed soldes, 2027-04-18 Sun
  premier tour).
- Source: `production/2026-w52/core-fr/` (FINAL round 3). Core four SHA
  verified at start and end, unchanged: text `5a437053…8760` (48,082 B),
  print `c12a1c46…ad7` (830,538 B), web `d9731dd1…099` (393,579 B),
  ABSTRACT `f2734450…a3a` (338 B).
- French core frozen byte-for-byte: `content12/34/56/7/8.py`,
  `bslib4.py`, `run.py`, `dump_reg.py` byte-identical to core (cmp);
  only `expl.py` (309 keys, Korean native rewrite; `stem_e1`–`stem_e5`
  frozen French byte-identical), `svglib.py` (KR face + D2b/D2c/D2d),
  `render.py` (output name) differ. TO-FILL markers: 10, verbatim
  (text.md 10, SVG 10, pdftotext 10).
- Structure reference: W51 `2026-w51-fr-ko` (furniture/badge/해설 —),
  W52 `2026-w52-it-ko` (D2c/D2d junction guard, font_dedup).
- Built 2026-12-14 by the fr-ko fan-out builder. Not published
  (no insert/commit/push).

## §2 Build / reproduce
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-fr-ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
# render under tools/render.lock.d (atomic mkdir + owner.txt, 0.2s tight
# poll, memory gate available >= 500MB; claimed after contention,
# MemAvailable 1282MB at script start):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # cards/ + print PDF
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL9-fr-ko.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-pre> La-Lucerna-VOL9-fr-ko.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py La-Lucerna-VOL9-fr-ko.pdf <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 85 <web-pre> La-Lucerna-VOL9-fr-ko.web.pdf
```
- Translation via scratch `map-ko.json` + `apply_map.py` (key-set verify
  first, abort writing nothing on mismatch; 309 keys).
- Font layer: `svglib.py` CJK face SC → KR (`_kr_index`, families
  "Noto Serif/Sans CJK KR", `_D5_READER="cjk"`); D2 trailing-space fix
  already in core, plus D2b per-glyph rounding, D2c CJK-run rounding,
  D2d no-space Hangul junction guard (ported from it-ko).
- `.text.md` exported from SVG text elements in document order
  (exporter verified byte-exact against core `2026-w52-fr-fr.text.md`
  with core header); header Korean.
- `ABSTRACT.txt`: one line, Korean, practice framing, no ASCII double
  quotes.
- Scratch: `goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-fr-ko/`
  (map, apply/patch/export/junction scripts, run/render/gate logs).

## §3 Counts (registry, verified)
- TOTAL 150; by page 10/15/18/18/17/18/12/42; by level A2 51 / B1 76 /
  B2 23. `run.py` zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE.
  P1-headline ends y=1825/1812 (same as core, visually clear);
  P6-ex 2555/2560, P1-quiz 2557/2560 (core margins).
- Registry vs core: key/level/page/type identical 149/150; only #150
  key is the translated writing label. Notes translated 145/150
  (5 identical French/numeric forms).
- P8 printed notes 121/150, set equal to core.

## §4 Files — sizes and SHA-256
- Text `2026-w52-fr-ko.text.md`: 49,428 B
  `726b5f7a4643ed103ba8807bba1677673c3cc5ebaf46ff297dba5b50fab07659`
- Print PDF `La-Lucerna-VOL9-fr-ko.pdf`: 871,462 B
  `7228adb5d53f1fd4b9891255edf6314a1762401a641e5522814bcb97dc5e2580`
- Web PDF `La-Lucerna-VOL9-fr-ko.web.pdf`: 732,566 B
  `e7206379f58757466a529c8cdbbc4416ed81fb470c606d6bfbd307e39eb17dd9`
- `ABSTRACT.txt`: 376 B
  `4c0540ac9b1b0c7ba95bac71418312691d730f2d47a7a80b5609f74ddc8489be`
- 8 SVG in `svg/`, 8 cards (1950×2700 PNG) in `cards/`, assets = core
  public-domain/CC0 images only (Colmar PD, Strasbourg CC0, Serre
  Chevalier PD, Les Menuires PD; licences per core KIT).

## §5 Gates (measured)
- `tools/freeze.py baseline`: 8/8 SVGs byte-identical, core integrity
  re-hash unchanged.
- `tools/freeze.py diff` vs core: added CJK 2,942 chars — all Hangul
  syllables + U+3000 (26), 0 Hanja (SVG text, text.md, ABSTRACT,
  expl.py all scanned 0); added Latin strings 262 (French fragments
  inside Korean notes, same class as fr-ja/it-ko).
- `tools/p8.py compare`: CLEAN, core 121 noted = edition 121 noted,
  missing=[] extra_count=0, keydiff=[150] (translated writing label).
- `tools/occlusion_audit.py`: 0 flags (selftest planted classes fired).
  First run 6 flags (3 over-wide heads) — fixed in-map, re-audit 0.
- `tools/boxtitle_check.py`: 0 DEFECT (54 titles, 649 body lines).
  First run 5 DEFECT — heads shortened in-map, re-check 0.
- `tools/spill_sweep.py`: 0 SPILL / 142 OBSERVE (33 boxes).
- `checks.py`: PASS — 8 golden sentences verbatim with core-identical
  counts [4,2,2,3,3,3,4,4], badge ×1, footer pairing ×8, TO-FILL=10,
  no week codes/cover/TODO, page lines 제 n 면 / 총 8 면 ×8.
- Junction scan (scratch `junction_scan.py`, edition svglib bearings,
  unkerned drawn width): 542 Latin↔Hangul no-space junctions, min ink
  gap 1.106px = 0.829pt, 0 below 0.5pt, 0 negative.
- pdftotext print vs web byte-identical, 49,408 B each; TO-FILL ×10.
- Slimming: print flate q80 7,754,040 → 3,658,387, then font_dedup
  (Sans KR Bold 8→1, Sans KR Regular 8→1, Serif KR Bold 1→1, Serif KR
  Regular 7→1; pages remapped 8/8) → 871,462 B; text byte-identical
  before/after dedup. Render diff (PyMuPDF 100dpi, pre-jpeg vs final)
  print worst 0.000137 ≤ 0.0005.
- Web flate q80 worst render diff 0.000524 > 0.0005 (P1 image) →
  re-done at q85 (fr-family precedent): 1,768,162 → 732,566 B, worst
  0.000141 ≤ 0.0005.
- Fonts: print pdffonts 4 KR faces (`NotoSansCJKkr`/`NotoSerifCJKkr`
  Regular+Bold), 0 SC/TC/JP; web `LucernaNotoSansCJKKR`/
  `LucernaNotoSerifCJKKR` subsets only. Latin Newsreader.
- P8 min font 11.25pt print and web; P8 last content bbox bottom
  y=1971.7pt (page 2025pt), PyMuPDF.
- 8 cards viewed full-page: badge visible P1, footer pairing + page
  line every page, no overflow/overlap/orphan punctuation seen.

## §6 Fix record (builder, in-map only; core untouched)
- 6 HEAD TOO WIDE (French head + Korean gloss): heads made Korean-only
  (head_budget3/dieppe_ex/foot/opinion/comp6/clinic).
- Occlusion 6 flags: dates_box_title, head_sortir, head_3dates shortened.
- Boxtitle 5 DEFECT: head_mots_fetes/zoom/mots_tennis/cine/chiffres
  shortened.
- Wrap orphan: bridge_dates ")." alone on line 2 → reworded to one line
  (wrap-simulated with edition `wrap()`).
- Web q80 → q85 (above). Each fix rebuilt + re-gated.
- Round-2 independent proofread NOT FINAL (2 Korean-layer issues),
  fixed 2026-12-15 (takeover): P4 box_gagne 경기가 이겼다고 →
  팀이 이겼다고 말할 때; P8 note 92 n_micro6a 1 884명 → 1,884명
  (Korean thousands separator; frozen French 1 884 untouched).
  Same-class sweep: expl.py digit-space-digit 0, 경기/시합 subject
  errors 0, 연휴 0. Full rebuild: run.py TOTAL 150 zero warnings,
  8 SVG re-rendered (cards + print + web), print q80+dedup diff
  0.000137, web q80 0.000524 > 0.0005 → q85 0.000141 (recorded).
  Gates re-run: freeze diff added CJK 2,942, p8 CLEAN 121=121
  keydiff=[150], occlusion 0, boxtitle 0 DEFECT, spill 0/142,
  checks PASS, pdftotext print=web 49,408 B, TO-FILL 10 verbatim,
  KR fonts only, P8 min font 11.25pt, 8 cards viewed.

## §7 TO-FILL (10 markers, verbatim from core)
La Poste verification 2026-12-20 (P2); PSG Intercontinental
2026-12-16 (P4); budget decision 2026-12-17 (P6); handball final
2026-12-20 (P4); Coupe de France 2026-12-20 (P4); snow 2026-12-21
(P4); Top 14 results 2026-12-27 ×3 (P4, P6 chart note, P8 Q111);
cinema box office 2026-12-28 (P3). Fill round must not add lines to
P6-ex (5px margin) / P1-quiz (3px margin).

## §8 Proofread
`proofread-round1.md`: builder self-check. `proofread-round2.md`:
independent, NOT FINAL (2 issues, fixed above). Awaiting fresh
independent round 3.
