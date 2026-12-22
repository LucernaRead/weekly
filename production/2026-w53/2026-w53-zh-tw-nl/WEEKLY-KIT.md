# WEEKLY-KIT — W53 zh-tw-nl (VOL.10, 2026-12-28–2027-01-03)

## Spec

- Target: Traditional Chinese (`zh-tw`), reader language Dutch (`nl`).
  Fan-out of core-zh-tw (independent proofread round 4 FINAL); core
  layer frozen verbatim, explanation layer rewritten natively in
  Dutch. No Simplified↔Traditional conversion; zh-cn edition not
  consulted.
- Headline: 「一個午夜，兩座城市，三天連假」 (as core).
- Excerpt seed (zh-tw family, verbatim, exercises=150): 「12月31日星期四午夜，台北101放360秒煙火，香港維港放15分鐘。一個午夜，兩座城市用兩種煙火迎接2027年；倒數結束，台灣和香港一起放三天連假。」
- 8 pages: P1 front / P2 life / P3 culture / P4 sport / P5 youth /
  P6 deep read + chart / P7 language focus / P8 assessment + keys.
- 150 exercises, continuous 1–150, keys from registry. By page:
  10/18/18/18/18/18/12/38. By level: A2 44 / B1 74 / B2 32. By type:
  單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1. MCQ key
  balance A 27 / B 29 / C 23. P8 writing model 136 chars (120–180).
- Furniture verbatim from `tables.py furniture nl --target zh-tw`:
  badge `TEKSTEN IN HET CHINEES (TRADITIONEEL)　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS`,
  footer `Lucerna　CHINEES WEEKBLAD VOL.10　TEKSTEN IN HET CHINEES (TRADITIONEEL)　UITLEG IN HET NEDERLANDS`,
  page line `Pagina {n} van 8`, gloss prefix `Uitleg — `.
- CJK font layering: core layer Noto Serif/Sans CJK TC faces (TTC TC
  index 3), reader layer Latin (Newsreader); pdffonts verified
  (NotoSerifCJKtc / NotoSansCJKtc in print, LucernaNoto*TC subsets in
  web; no SC/JP face, no single-face Simplified default). Traditional
  glyphs spot-checked on all 8 cards （繁體/週/臺/躉船）.

## Contents

Identical to core-zh-tw (see its KIT for the full contents, trend and
fact sources, image licences and promise fulfilment). Explanation
layer (glosses, furniture, captions, answer notes, ABSTRACT) in
Dutch; Dutch conventions in SYNC-LOG.md.

## TO-FILL (literal `[TO-FILL YYYY-MM-DD]` markers; never invented)

24 markers in print, exactly as core, same pages and order:
P1×2, P2×2, P3×1 (`[TO-FILL 2027-01-01]`); P4×13
(`[TO-FILL 2027-01-03]` weekend scores, `[TO-FILL 2026-12-27]` W52
follow-ups); P5×6 (`[TO-FILL 2027-01-01]` awards winners,
`[TO-FILL 2027-01-03]` film figures). Items as core KIT list 1–6.
None pre-filled. (Marker date suffixes wrap across text nodes at
different points than core, so raw `TO-FILL <date>` grep counts
differ; per-page marker counts are identical: 2/2/1/13/6/0/0/0.)

## Key differences vs core

- p8.py compare: CLEAN 150/150, missing=[] extra_count=0
  keydiff=[] — every printed key identical to core.
- The only translated key is the open writing item 150 (no unique
  answer): core `(open task, model below)` → Dutch
  `(open opdracht, geen eenduidig antwoord; voorbeeld hieronder)`,
  note `Open opdracht (geen eenduidig antwoord); voorbeeld
  hierboven, 136 tekens`. p8.py does not count the ✓ writing key,
  hence keydiff=[].

## Exceptions

- freeze.py diff --strict-cjk: added CJK = 0 on every page (Dutch
  furniture replaces the core Chinese footer/subline, so no
  reader-language name in target script was added). Removed CJK is
  only that furniture （繁體中文週報/正文/英文講解， footer 第N版／共8版）.
- style_check palette extras (#34483A, #4D72B4, #4F765D, #7898CD,
  #84A283, #D7B257, #EDD17F, #F1E8D4) are chart/moth colours,
  byte-identical set in core.
- Print PDF >1 MB on CJK font subsets, as core/W52.

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Render under render lock + memory gate (available ≥500 MB) only;
scratch = `hidden_files/w53/scratch-fanout-zh-tw-nl/` (map.json +
apply_map.py there: count-checked literal replacements, two-phase).

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-tw-nl
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
$PY run.py                 # content*.py -> svg/, TOTAL 150, zero warnings
$PY checks.py              # quotes 2x, simplified scan, chart geometry
$PY /home/hatch/workspace/weekly-git/tools/freeze.py baseline --build ../core-zh-tw --core-svg ../core-zh-tw/svg --out <scratch>/freeze-audit
$PY /home/hatch/workspace/weekly-git/tools/freeze.py diff --core-svg ../core-zh-tw/svg --edition-svg svg --strict-cjk
$PY /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 ../core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
$PY /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg
$PY /home/hatch/workspace/weekly-git/tools/boxtitle_check.py .
$PY /home/hatch/workspace/weekly-git/tools/spill_sweep.py .
$PY /home/hatch/workspace/weekly-git/tools/style_check.py Lucerna-VOL10-zh-tw-nl.pdf svg
$PY /home/hatch/workspace/weekly-git/tools/pdf_edge_scan.py . --json-dir <scratch>/qc
# claim render lock (atomic mkdir + owner.txt, memory gate), then:
$PY render.py              # cards/*.png + Lucerna-VOL10-zh-tw-nl.pdf (raw print)
cp Lucerna-VOL10-zh-tw-nl.pdf <scratch>/print-raw.pdf
$PY /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
# release own lock, then JPEG passthrough + font dedup (print AND web):
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL10-zh-tw-nl.pdf
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf <scratch>/web-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/web-jpeg.pdf Lucerna-VOL10-zh-tw-nl-web.pdf
$PY export_zhtw_textmd.py svg 2026-w53-zh-tw-nl.text.md "Lucerna — Chinees weekblad (traditioneel), VOL.10"
```

## Measurements

- Gates: run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE (3 P7 heads shortened after first run);
  checks.py PASS (8 quotes exactly 2x, SIMP_ONLY_HITS [], P4 dots
  [582.5, 977.0, 1371.5], P6 bars [548.0, 634.6, 935.6, 980.0]);
  freeze baseline 8/8 byte-identical, diff added CJK = 0;
  p8 compare CLEAN 150/150 keydiff=[]; occlusion 0 flags
  (positive control fired, EDGE class included); boxtitle 46
  titles, 0 DEFECT / 0 OBSERVE / 0 marginal; spill 0 SPILL
  (143 OBSERVE); style_check rc=0, P8 min 9.75 pt, badges 138 no
  mismatch; pdf_edge_scan 8 pages, 0 TOUCH, 0 NEAR.
- PDFs: 8 pages, 1462.5×2025 pts. pdftotext -layout print = web =
  raw stages byte-identical, 104,623 B each. Slimming: print raw
  7,013,630 B → JPEG q80 4,629,488 B → final below; web raw
  2,132,497 B → JPEG q80 1,609,083 B → final below. Sampled render
  diff vs raw ≤0.000145 print / ≤0.000106 web (gate ≤0.0005).
- P8 answer minimum 13.0 px = 9.75 pt; last answer baseline
  y=2542.16 (footer band 2580, margin 37.84 px, measured on SVG
  text nodes).
- Dates/weekdays verified with `date -d` Asia/Taipei (2026-12-31
  Thursday, 2027-01-01 Friday, 01-02 Saturday, 01-03 Sunday,
  01-05 Tuesday, 01-22 Friday, 01-24 Sunday).
- 8 cards viewed page by page; no overflow/overlap/footer
  intrusion; Traditional glyphs correct.
- SHA-256 / bytes:
  - `2026-w53-zh-tw-nl.text.md` e16369812c32c478f81a5ec80b28fadc838f06754496107275721c3a4b52e651, 49,956 B
  - `Lucerna-VOL10-zh-tw-nl.pdf` 0291403f3a6cd646fb81ea631395bbb345cde7170dc3c44a65481929b39b9d91, 1,189,615 B
  - `Lucerna-VOL10-zh-tw-nl-web.pdf` 9bd10cdc1d7caf68584169ebd2c3ad22fa37d8d608919f992c6735f52c3506ad, 953,830 B
  - `ABSTRACT.txt` 229e5ef1579a0ecce98d278e350a036e67c956dabab02c9f34436b562754cda1, 578 B

## Proofread record

Builder self-proofread round 1 complete, see `proofread-round1.md`
(1 finding fixed during build: 3 P7 heads too wide, shortened).
Not self-certified FINAL; independent proofread to be assigned by
coordinator.
