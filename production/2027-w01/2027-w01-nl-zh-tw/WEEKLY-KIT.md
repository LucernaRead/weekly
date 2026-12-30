# WEEKLY-KIT — 2027-w01-nl-zh-tw (VOL.11)

Dutch target x Traditional Chinese reader edition, issue dates
2027-01-04–01-10. Fan-out of core-nl (fix round 2); Dutch core layer
untouched, explanation layer authored natively in Traditional Chinese
(Taiwan usage: 週/計畫/克漏字/是非判斷/範例信/醫療補助/越野單車)
directly from the Dutch core — never referred to or converted from the
zh-cn edition. Trend/facts/images/TO-FILL/promises: core-nl KIT +
hidden_files/w01/trend-nl.md. Weekdays re-verified
TZ=Europe/Amsterdam date -d: 2027-01-04 Mon, 01-06 Wed, 01-08 Fri,
01-09 Sat, 01-10 Sun.

Core text SHA-256 verified at start:
6de5e3af08aeb7beab07b16c9bf789f1cb7360fce7db798bd8f640a2ee41b7ee
(49,933 B). TO-FILL 9 markers retained verbatim (T1 x3, T3–T8);
grep text.md 9, pdftotext print 9, web 9. None filled, no answer
depends on them.

Traditional Chinese furniture: masthead 荷蘭語週報 VOL.11 JANUARI +
荷蘭語正文　繁體中文講解 — 給繁體中文讀者的版本 (visible pairing
badge); footer De Lucerna　荷蘭語週報 VOL.11　荷蘭語正文　繁體中文講解
+ 第{n}版／共{total}版; gloss prefix 譯註｜ (every headword with a
Traditional gloss); types 完成句子 64 / 單選 45 / 詞彙配對 8 /
是非判斷 7 / 造句 8 / 克漏字單選 13 / 翻譯 4 / 寫作 1.
Exercises 150 (10/18/18/18/18/18/12/38; A2 46 B1 72 B2 32).

Fonts: svglib TC face (TTC index via _tc_index, family names
Noto Serif/Sans CJK TC; kern-off CJK measurement + card pitch scaling,
Latin↔CJK junction pad, D2 trailing-space advance, kinsoku wrap —
nl-ja svglib ported JP→TC). pdffonts print/web: CJK TC only, no SC,
embedded/subset/ToUnicode.

## Build reproduction
Python /home/hatch/workspace/weekly-git/tools/venv/bin/python;
tools /home/hatch/workspace/weekly-git/tools/. Translation via
scratch hidden_files/w01/scratch-fanout-nl-zh-tw/map.json (257 literal
rules, 501 replacements, two-phase count-verified apply_map.py +
9 specials: badge/render name/TC svglib) + 2 shortenings found by
boxtitle_check (P1 box title/body). Build ran in scratch copy
(scratch-fanout-nl-zh-tw/build/), outputs copied back; run.py never
run in the edition directory.
  run.py            # TOTAL 150, zero FLOW OVERFLOW/TOO WIDE
  dump_reg.py       # registry.tsv (scratch)
  export_text.py svg 2027-w01-nl-zh-tw.text.md (scratch script)
  freeze.py baseline --build ../core-nl --core-svg ../core-nl/svg
  freeze.py diff --core-svg ../core-nl/svg --edition-svg svg
  occlusion_audit.py svg/ ; boxtitle_check.py . ; spill_sweep.py .
  p8.py compare --core-dir ../core-nl --edition-dir . --target nl --total 150
  # render under tools/render.lock.d, memory gate available >=500MB:
  render.py ; flate_to_jpeg.py --quality 80 print-raw print-q80
  font_dedup.py print-q80 De-Lucerna-VOL11-nl-zh-tw.pdf
  webpdf.py svg web-raw ; flate_to_jpeg.py --quality 80 web-raw De-Lucerna-VOL11-nl-zh-tw-web.pdf

## Measurements (2026-12-28)
- run.py TOTAL 150, zero warnings after fixes.
- freeze baseline 8/8 core SVGs byte-identical, core integrity OK;
  freeze diff added CJK 1,199 chars = Traditional Chinese explanation
  layer (reader zh-tw; --strict-cjk applies to zh/ja target editions);
  added Latin 6 strings = run fragments at CJK boundaries
  (Dutch headwords re-wrapped in glosses), adjudicated.
- occlusion_audit selftest OK, 0 flags. boxtitle_check 25 titles,
  325 body lines, 0 DEFECT/0 OBSERVE. spill_sweep 26 boxes,
  0 SPILL (71 OBSERVE).
- p8 compare CLEAN: 150/150 noted both, missing=[] extra=0,
  keydiff=[137,138] (translation into Traditional Chinese, expected).
  P8 answer min font 13.5 SVG units; last answer baseline y=2535.6
  (footer line 2596).
- Print PDF 1,153,613 B; web PDF 900,113 B; both 8 pages
  1462.5x2025 pt. pdftotext print = web byte-identical 51,792 B.
  Render mean-abs-diff (72 dpi grey) raw vs final worst page
  print 0.000184, web 0.000303 (both <=0.0005).
- Render lock claimed atomically (avail 1,619 MB, >=500 MB gate),
  own lock released after render.
- 8 cards viewed in full: no overflow/overlap/footer intrusion, TC
  glyph forms, badge/footer pairing visible, CJK–Latin seams clean.
- ABSTRACT.txt Traditional Chinese single line, no ASCII double
  quotes, 583 B.
- SHA-256 / bytes:
  - 2027-w01-nl-zh-tw.text.md de7629733e0a40094654e7219c1eb059570b949ad8a8f835b260145508ff17f9 50,739 B
  - De-Lucerna-VOL11-nl-zh-tw.pdf 95da4d73bc4bf327512025f757c800677e9f1705a0b6a698b847b9dc868f8a12 1,153,613 B
  - De-Lucerna-VOL11-nl-zh-tw-web.pdf 0cd34c14304c541eae57bd2886c1570845c5c8ee1e0f8ef0cca0a847caeb0d8a 900,113 B
  - ABSTRACT.txt 6734ea8687bdcc11ffa393345e53c83ea5c77360214cfec54cc8ce5ae1c6e751 583 B

## Proofread record
Builder self-proofread round 1: proofread-round1.md (2 boxtitle
defects found and fixed, rebuilt, gates re-run, rendered under lock).
Not FINAL — independent proofreading round required before insert.
Not published: no insert/commit/push, index.json untouched.
