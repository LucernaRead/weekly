# WEEKLY-KIT — 2027-w01-zh-tw-ru, VOL.11 (2027-01-04–01-10)

## Spec
- Target: Traditional Chinese (Taiwan/Hong Kong), native production,
  never converted from Simplified; zh-cn not consulted.
- Explanation layer: Russian (glosses with meanings, vocabulary with
  Russian definitions, answer notes, furniture, ABSTRACT),
  native-written; core layer byte-identical except translation
  notes / masthead badge (繁體中文正文　Текст на традиционном
  китайском, пояснения по-русски). Footer: Пояснения по-русски;
  page line Страница {n} из 8; gloss prefix Прим.｜.
- 8 pages, 150 exercises 1–150 (10/18/18/18/18/18/12/38;
  A2 44 / B1 74 / B2 32). P8 writing model 126 chars.

## Contents / trend / licences / TO-FILL / promises
Identical to core-zh-tw WEEKLY-KIT.md (trend-zh-tw.md). TO-FILL 31
visible markers preserved verbatim (source and text.md both count
31; none filled, no answer depends on them). P6 sentence
「比連假前多兩天、後多一天，共多三天」 in place verbatim.
Core text SHA
4da8b7f99be6fbef477c225143a6709c2e26cd73e7e6cef1d1b1f6ce043cbf9d
(48,154 B); core print 894,051 B, web 901,529 B, ABSTRACT 471 B
re-verified before building.

## Build reproduction
Python = /home/hatch/workspace/weekly-git/tools/venv/bin/python.
Never run run.py in the edition dir: tools/run_build.py --build
<edition> --out <scratch> --steps run, then --steps render under
render lock + memory gate (available ≥500 MB; measured 1,990 MB,
own lock released), then tools/webpdf.py under lock (1,808 MB),
flate_to_jpeg.py --quality 80 and font_dedup.py on web;
jpeg_passthrough + font_dedup on print (inside run_build render).
export_zhtw_textmd.py svg 2027-w01-zh-tw-ru.text.md
"Lucerna — Еженедельник на традиционном китайском, VOL.11".
Translation: scratch map.json (265 entries, count-checked
two-phase apply_map.py) + overflow trims (P6 glosses, P7/P8 heads).
svglib: _D5_READER="ru" (Latin+Cyrillic sans → Noto Sans Medium/
Bold), serif Cyrillic → Noto Serif (ported from zh-cn-ru),
word-integrity repair extended to Cyrillic; CJK faces TC only
(TTC index via _tc_index), D2 boundary pads retained.

## Measurements
- Print PDF 1,067,459 B, web PDF 1,072,383 B, 8 pages,
  1462.5×2025 pts. (Over 1 MB: added Noto Sans Cyrillic subsets;
  images already jpeg_passthrough A4 150 PPI q80 / flate q80.)
- pdftotext -layout print vs web byte-identical, 106,107 B;
  web raw vs final text identical. Flate step render diff
  (72 dpi grey) mean 0.000050, max page 0.000106 (≤0.0005).
- Fonts: print Noto Serif/Sans CJK TC + Noto Sans + Newsreader
  (+DejaVu bold, CairoFont); web Lucerna*TC + LucernaNotoSans +
  LucernaNewsreader. pdffonts: no SC/JP/KR CJK face, TC only.
- Gates: run TOTAL 150 zero FLOW OVERFLOW/HEAD TOO WIDE
  (head_check PASS); checks.py PASS (SIMP_ONLY_HITS []);
  freeze baseline 8/8 byte-identical, core untouched;
  freeze diff --strict-cjk added CJK 0;
  p8 compare --total 150 CLEAN missing=[] extra=0 keydiff=[]
  (150/150); occlusion_audit 0 flags, NEW vs core 0
  (positive control fired); boxtitle_check 46 titles, 582 body
  lines, 0 DEFECT/0 OBSERVE/0 marginal; spill_sweep 46 boxes,
  0 SPILL (169 OBSERVE, core class).
- P8 keys min font 13.0; last answer baseline y=2542.16,
  footer 2624, margin 81.8 px.
- Dates/weekdays verified date -d Asia/Taipei: Jan 4 Mon,
  5 Tue, 9 Sat, 10 Sun, 17 Sun, 20 Wed, 21 Thu, 22 Fri,
  23 Sat, 31 Sun, Feb 4 Thu, 5 Fri, 6 Sat, 10 Wed.
- SHA-256 / bytes:
  - 2027-w01-zh-tw-ru.text.md 56,430 B
    007e5e6634ac96a0930ded908f1b1301e732786a00418cbd1b86405eb8607730
  - Lucerna-VOL11.pdf 1,067,459 B
    d73354d2ca326be50346ec74bf3d40145ec4196ea34bf2dac3d38cbc5d443485
  - Lucerna-VOL11-web.pdf 1,072,383 B
    0e5cd11fbb7e8f439654d1f79690f359856c43b18512aab905d907c575c24082
  - ABSTRACT.txt 832 B
    f31f79bf91fc8c4c50314a9f6cb354e2e06df1cea36be252b013e44a88b07ffd

## Proofread record
Builder self-proofread round 1 complete: proofread-round1.md
(8 cards viewed, Russian layer read in full, Latin leftovers
only proper names/pinyin/TO-FILL, answers vs registry via
p8 CLEAN). Not self-certified FINAL; independent proofread
pending coordinator assignment.
No insert/commit/push/index change.
