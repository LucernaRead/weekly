# WEEKLY-KIT — W53 zh-tw-de (VOL.10, 2026-12-28–2027-01-03)

## Spec

- Target: Traditional Chinese (`zh-tw`), reader language German (`de`).
  Fan-out of core-zh-tw (independent proofread round 4 FINAL); core
  layer frozen verbatim, explanation layer in German. No
  Simplified↔Traditional conversion.
- Headline: 「一個午夜，兩座城市，三天連假」 (as core).
- 8 pages: P1 front / P2 life / P3 culture / P4 sport / P5 youth /
  P6 deep read + chart / P7 language focus / P8 assessment + keys.
- 150 exercises, continuous 1–150, keys from registry. By page:
  10/18/18/18/18/18/12/38. By level: A2 44 / B1 74 / B2 32. By type:
  單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1. MCQ key
  balance A 27 / B 29 / C 23. P8 writing model 136 chars (120–180).
- CJK font layering: Noto Serif/Sans CJK TC faces, Latin in
  Newsreader; pdffonts verified (NotoSerifCJKtc / NotoSansCJKtc in
  print, LucernaNoto*TC subsets in web; no SC/JP face).

## Contents

Identical to core-zh-tw (see its KIT for the full contents, trend and
fact sources, image licences and promise fulfilment). Explanation
layer (glosses, furniture, captions, answer notes, ABSTRACT) in
German; German conventions in SYNC-LOG.md.

## TO-FILL (literal `[TO-FILL YYYY-MM-DD]` markers; never invented)

24 markers in print, exactly as core: P1×2, P2×2, P3×1
(`[TO-FILL 2027-01-01]`); P4×13 (`[TO-FILL 2027-01-03]` weekend
scores, `[TO-FILL 2026-12-27]` W52 follow-ups); P5×6
(`[TO-FILL 2027-01-01]` awards winners, `[TO-FILL 2027-01-03]` film
figures). Items as core KIT list 1–6.

## Exceptions

- freeze.py diff --strict-cjk reports 18 added CJK chars, all 德/語：
  furniture 德語講解 in the 8 page footers + P1 subline, replacing
  core 英文講解 (reader-language name in target script). Removed CJK
  is only that furniture plus footer 第/版/共 (→ Seite N von 8).
  No core text added, removed or altered; adjudicated acceptable,
  not a freeze breach.
- style_check palette extras (#34483A, #4D72B4, #4F765D, #7898CD,
  #84A283, #D7B257, #EDD17F, #F1E8D4) are chart/moth colours,
  byte-identical set in core.
- Print PDF >1 MB on CJK font subsets, as core/W52.

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Render under render lock + memory gate (available ≥500 MB) only;
scratch = `hidden_files/w53/scratch-fanout-zh-tw-de/`.

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-tw-de
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
$PY run.py                 # content*.py -> svg/, TOTAL 150, zero warnings
$PY checks.py              # quotes 2x, simplified scan, chart geometry
$PY /home/hatch/workspace/weekly-git/tools/freeze.py baseline --build ../core-zh-tw --core-svg ../core-zh-tw/svg --out <scratch>/freeze-audit
$PY /home/hatch/workspace/weekly-git/tools/freeze.py diff --core-svg ../core-zh-tw/svg --edition-svg svg --strict-cjk
$PY /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 ../core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
$PY /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg
$PY /home/hatch/workspace/weekly-git/tools/boxtitle_check.py .
$PY /home/hatch/workspace/weekly-git/tools/spill_sweep.py .
$PY /home/hatch/workspace/weekly-git/tools/style_check.py Lucerna-VOL10-zh-tw-de.pdf svg
# claim render lock (atomic mkdir + owner.txt, memory gate), then:
$PY render.py              # cards/*.png + Lucerna-VOL10-zh-tw-de.pdf (raw print)
cp Lucerna-VOL10-zh-tw-de.pdf <scratch>/print-raw.pdf
$PY /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
# release own lock, then JPEG passthrough + font dedup (print AND web):
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL10-zh-tw-de.pdf
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf <scratch>/web-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/web-jpeg.pdf Lucerna-VOL10-zh-tw-de-web.pdf
$PY export_zhtw_textmd.py svg 2026-w53-zh-tw-de.text.md "Lucerna — Traditionelle chinesische Wochenzeitung, VOL.10"
```

## Measurements

- Gates: run.py TOTAL 150 zero warnings; checks.py PASS;
  freeze baseline 8/8 byte-identical, diff added CJK = 德/語 furniture
  only (exception above); p8 compare CLEAN 150/150 keydiff=[];
  occlusion 0 flags; boxtitle 46 titles 0/0/0; spill 0 SPILL
  (147 OBSERVE); style_check P8 min 9.75 pt, badges 138 no mismatch.
- PDFs: 8 pages, 1462.5×2025 pts. pdftotext -layout print = web =
  raw stages byte-identical, 104,212 B each. Slimming: print raw
  7,054,519 B → JPEG q80 4,670,377 B → final below; web raw
  2,167,509 B → JPEG q80 1,644,095 B → final below. Sampled render
  diff vs raw ≤0.00015 (gate ≤0.0005).
- P8 answer minimum 13.0 px = 9.75 pt; last answer baseline
  y=2542.16 (footer band 2580, margin 37.84 px).
- 8 cards viewed page by page; no overflow/overlap/footer intrusion.
- SHA-256 / bytes:
  - `2026-w53-zh-tw-de.text.md` a8a6fe30f426926dd768c3ea93a22e1405a2e86262b406add852a25101dc82b6, 49,685 B
  - `Lucerna-VOL10-zh-tw-de.pdf` aca39767d9b1e9e6d87c85195db930fda19e304904ce5f3392b2294ac19f467f, 1,201,327 B
  - `Lucerna-VOL10-zh-tw-de-web.pdf` c315d3de61ed5bd0098857be135e7b1351900e23c8bb6add15e24d78d9849ebf, 965,531 B
  - `ABSTRACT.txt` 65e73efc10b40cc5bc89a5445651a4fda2c8851a2912bff1bc11f085162f9a11, 563 B

## Proofread record

Builder self-proofread round 1 complete, see `proofread-round1.md`.
Independent round 2 NOT FINAL (4 German-layer findings + 3
ambiguities), see `proofread-round2-independent.md`. Round-3 fixer
pass applied the coordinator adjudication item by item — P5 „vor
einer zweijährigen Pause"; P4 „Sporthalle Xinzhuang"; P3 gloss + P8
note 30 „ein Leben lang zusammen"; P5 comma deleted; text.md German
page headings (zh-cn-de precedent); P6 本薪 = „Grundgehalt" vs
基本工資 = „gesetzlicher Mindestlohn" (vs 最低工資 = „Mindestlohn",
all three former „Grundlohn" occurrences split by body context); P2
„24 Uhr am 1. Jan." — whole issue re-rendered, all gates re-run, see
`FIX-LOG-round3.md` + `proofread-round3.md`. Not self-certified
FINAL; fresh independent proofread round required.
