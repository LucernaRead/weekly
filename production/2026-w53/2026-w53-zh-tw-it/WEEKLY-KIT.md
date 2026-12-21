# WEEKLY-KIT — W53 zh-tw-it (VOL.10, 2026-12-28–2027-01-03)

## Spec

- Target: Traditional Chinese (`zh-tw`), reader language Italian (`it`).
  Fan-out of core-zh-tw; core layer frozen verbatim, explanation layer
  rewritten natively in Italian. No Simplified↔Traditional conversion.
- Headline: 「一個午夜，兩座城市，三天連假」 (as core).
- 8 pages: P1 front / P2 life / P3 culture / P4 sport / P5 youth /
  P6 deep read + chart / P7 language focus / P8 assessment + keys.
- 150 exercises, continuous 1–150, keys from registry. By page:
  10/18/18/18/18/18/12/38. By level: A2 44 / B1 74 / B2 32. By type:
  單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1. MCQ key
  balance A 27 / B 29 / C 23. P8 writing model 136 chars (120–180).
- CJK font layering: Noto Serif/Sans CJK TC faces for the core layer,
  Newsreader for the Italian layer; pdffonts verified
  (NotoSerifCJKtc / NotoSansCJKtc in print, LucernaNoto*TC subsets in
  web; no SC/JP face; all embedded/subset/unicode). Han characters
  appear only in the Chinese core text and frozen quotations; the
  Italian layer carries no Han residue.
- Furniture (tables.py `furniture it --target zh-tw --week 2026-w53`
  checked; zh-tw family structure as shipped zh-tw-de): P1 subline
  繁體中文正文　義大利語講解 — Testi in cinese tradizionale,
  spiegazioni in italiano; footer Lucerna　繁體中文週報 VOL.10
  繁體中文正文　義大利語講解; page line `Pagina {n} di 8`; gloss
  prefix `Nota — `; P8 separators `— Pagina {n} —`; instruction
  labels Completa / Abbina / Scrittura.
- Italian decisions: dates "31 dic." / "1° gen.", times "20.27",
  thousands dot "30.900 NT$", decimal comma "4,745 per cento",
  "Nuova Taipei" for 新北， pinyin kept in word notes; 本薪 =
  "base" in the payslip gloss vs 最低工資 = "salario minimo"
  (基本工資 = "salario base"); writing key label translated
  "(compito aperto, modello sotto)" — p8 compare still keydiff=[].
- zh-tw excerpt seed (family-fixed, publisher use, exercises=150):
  「12月31日星期四午夜，台北101放360秒煙火，香港維港放15分鐘。一個午夜，兩座城市用兩種煙火迎接2027年；倒數結束，台灣和香港一起放三天連假。」

## Core four SHA (recomputed at start and end, match core KIT)

- `2026-w53-zh-tw-en.text.md` c9fc505a4c7303d3599d828a5f2ef2307297a435b465e65ce39e65f1a599fea8, 48,810 B
- `Lucerna-VOL10.pdf` ff50ce7906e163a23c01415dcf8ee6d4ae875179d2c8eba3bcc2e2ff564f680a, 1,193,368 B
- `Lucerna-VOL10-web.pdf` 778530007bce05ddeaee061ce3b11fdbb491359927cae93bbc1d1a3304fcb43e, 957,561 B
- `ABSTRACT.txt` c087605bec285e5a7542188d95471aba0b1f78a67ef43cc9d9c52422285f691b, 494 B

## Contents

Identical to core-zh-tw (see its KIT for the full contents, trend and
fact sources, image licences and promise fulfilment). Explanation
layer (glosses, furniture, captions, answer notes, ABSTRACT) in
Italian; conventions in SYNC-LOG.md.

## TO-FILL (literal `[TO-FILL YYYY-MM-DD]` markers; never invented)

24 markers in print, exactly as core (SVG count 24 = core 24):
P1×2, P2×2, P3×1 (`[TO-FILL 2027-01-01]`); P4×13
(`[TO-FILL 2027-01-03]` weekend scores, `[TO-FILL 2026-12-27]` W52
follow-ups); P5×6 (`[TO-FILL 2027-01-01]` awards winners,
`[TO-FILL 2027-01-03]` film figures). Items as core KIT list 1–6,
same order, none pre-filled.

## Exceptions

- freeze.py diff --strict-cjk reports 36 added CJK chars, all
  義/大/利/語： furniture 義大利語講解 in the 8 page footers + P1
  subline, replacing core 英文講解 (reader-language name in target
  script, Taiwan usage 義大利）. Removed CJK is only that furniture
  plus footer 第/版/共 (→ Pagina N di 8). No core text added,
  removed or altered; adjudicated acceptable, not a freeze breach
  (same class as shipped zh-tw-de 德語講解）.
- style_check palette extras (#34483A, #4D72B4, #4F765D, #7898CD,
  #84A283, #D7B257, #EDD17F, #F1E8D4) are chart/moth colours,
  byte-identical set in core.
- Print PDF >1 MB on CJK font subsets, as core/W52.

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Render under render lock + memory gate (available ≥500 MB) only;
scratch = `hidden_files/w53/scratch-fanout-zh-tw-it/` (map.json +
pairs.py + apply_map.py, gate logs, qc/ crops).

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-tw-it
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
$PY run.py                 # content*.py -> svg/, TOTAL 150, zero warnings
$PY checks.py              # quotes 2x, simplified scan, chart geometry
$PY /home/hatch/workspace/weekly-git/tools/freeze.py baseline --build ../core-zh-tw --core-svg ../core-zh-tw/svg --out <scratch>/freeze-audit
$PY /home/hatch/workspace/weekly-git/tools/freeze.py diff --core-svg ../core-zh-tw/svg --edition-svg svg --strict-cjk
$PY /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 ../core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
$PY /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg
$PY /home/hatch/workspace/weekly-git/tools/boxtitle_check.py .
$PY /home/hatch/workspace/weekly-git/tools/spill_sweep.py .
$PY /home/hatch/workspace/weekly-git/tools/style_check.py Lucerna-VOL10-zh-tw-it.pdf svg
$PY /home/hatch/workspace/weekly-git/tools/pdf_edge_scan.py .
# claim render lock (atomic mkdir + owner.txt, memory gate), then:
$PY render.py              # cards/*.png + Lucerna-VOL10-zh-tw-it.pdf (raw print)
cp Lucerna-VOL10-zh-tw-it.pdf <scratch>/print-raw.pdf
$PY /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
# release own lock, then JPEG passthrough + font dedup (print AND web):
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL10-zh-tw-it.pdf
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf <scratch>/web-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/web-jpeg.pdf Lucerna-VOL10-zh-tw-it-web.pdf
$PY export_zhtw_textmd.py svg 2026-w53-zh-tw-it.text.md "Lucerna — Settimanale in cinese tradizionale, VOL.10"
```

## Measurements

- Gates: run.py TOTAL 150 zero FLOW OVERFLOW / HEAD TOO WIDE;
  checks.py PASS (8 quotes exactly 2x, SIMP_ONLY_HITS [], chart
  geometry exact); freeze baseline 8/8 byte-identical, diff added
  CJK = 義大利語 furniture only (exception above); p8 compare CLEAN
  150/150 keydiff=[]; occlusion 0 flags (positive control fired);
  boxtitle 46 titles 0 DEFECT / 0 OBSERVE / 0 marginal; spill
  0 SPILL (136 OBSERVE); style_check rc=0, badges 138 no mismatch;
  pdf_edge_scan 8 pages 0 TOUCH / 0 NEAR.
- PDFs: 8 pages, 1462.5×2025 pts. pdftotext -layout print = web =
  raw stages byte-identical, 107,134 B each. Slimming: print raw
  7,038,562 B → JPEG q80 4,654,503 B → final below; web raw
  2,159,261 B → JPEG q80 1,635,917 B → final below. Render diff vs
  raw (72 dpi grey mean abs): print mean 0.000051 max 0.000145;
  web mean 0.000057 max 0.000106 (gate ≤0.0005).
- P8 answer minimum 13.0 px = 9.75 pt; last answer baseline
  y=2542.16 (footer band 2580, margin 37.84 px, SVG text nodes).
- Dates/weekdays verified `date -d` Asia/Taipei (Dec 28 Mon,
  Dec 30 Wed, Dec 31 Thu, Jan 1 Fri, Jan 2 Sat, Jan 3 Sun,
  Jan 5 Tue, Jan 22 Fri, Jan 24 Sun); arithmetic re-checked
  (999-360=639, 13:14=794 s, 30,900-29,500=1,400,
  30,900-20,008=10,892, 1,400/29,500=4.745%, 360 s=6 min,
  106 min=1 h 46).
- 8 cards viewed page by page; no overflow/overlap/footer
  intrusion; captions match images (sunrise file photo, c.1920
  harbour archive, horse basketball, notes, old books).
- SHA-256 / bytes:
  - `2026-w53-zh-tw-it.text.md` 8980094bc450e3fc350c4840fd160c3e5194b345dedaa8a14aef5c2ee95552d3, 49,437 B
  - `Lucerna-VOL10-zh-tw-it.pdf` 46858a1441766fa32be990c59235c8ba98c62fd946a5db9fd5cf36425ad56950, 1,191,513 B
  - `Lucerna-VOL10-zh-tw-it-web.pdf` e61418388cfe3b9d46f9924d013004e5484aef3c34487c6cc300facddcf57378, 955,717 B
  - `ABSTRACT.txt` 67edb43c99c76ef1edd19f67eba29d4af1bbeff5db278207d0d8509d64e7c70a, 551 B

## Proofread record

Builder self-proofread round 1 complete (full Italian layer + all
150 keys/notes + dates/arithmetic + 8 cards), 2 findings fixed with
whole-issue re-renders (P7 A2 head width; P8 key 116 English
residue); see `proofread-round1.md`. Not self-certified FINAL; a
fresh full independent round is required before FINAL (SOP §8),
after the TO-FILL fill. No insert/commit/push performed.
