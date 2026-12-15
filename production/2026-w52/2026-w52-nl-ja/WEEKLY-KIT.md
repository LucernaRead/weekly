# WEEKLY-KIT — W52 nl-ja, De Lucerna VOL.9 (21–27 December 2026)

Fan-out edition (target nl x reader ja). 8 pages, 150 exercises, A2-B2.
Built 2026-12-14. Dutch core layer frozen from core-nl; only the
explanation layer is Japanese (glosses, notes, furniture, instructions,
answer notes, band subs, golden-sentence translations), written natively
for Japanese readers. Sanctioned exceptions: translation keys 137/138 in
Japanese, stems 139/140 in Japanese with Dutch keys frozen, writing key
150 in Japanese (registry keydiff [137, 138, 150]; p8 printed-key diff
[137, 138]). TO-FILL markers kept verbatim (9 printed: T1x1, T2x2, T3x2,
T4, T5, T6, T7). Not published; independent proofread required.
Shortened glosses keep their qualifiers (e.g. only F1 / lightest kind,
from age 12, entry from 16:00); tot en met is rendered with the final
day included (1月3日まで（3日を含む） for the Christmas holidays and
the darts worlds).

## Core verification
Core FINAL (proofread-round3-independent.md, zero findings). Four SHA
recomputed at start and matched dispatch: text
0d6a19436e56e4ec1042705b0ae423cb1ae6df8e2c8864d61865f72c108c0e40
(49,537 B); print
bcfa72d20dd3d09723cecc3f84f6c3c2f420d36112d1c714bba4b4f0bd31ccbe
(2,245,521 B); web
fcbff0771a7318386887cf22a387ffd8977b57659f56061439651f5b42c8a507
(833,579 B); ABSTRACT
93bce39772fb265a945aa330058d9385d1b5e5ea5c17c452d844e8fbaca93176
(506 B). Contents, TO-FILL T1-T7, W51 promises and image credits as in
core-nl WEEKLY-KIT (unchanged).

## Contents (same as core)
P1 A2 Glazen Huis closes Thu 24 Dec 20:00, Openingsshow 23:00, Top 2000
from Fri 25 Dec 00:00 (ex 1-10). P2 A2 two Christmas days, gourmetten,
solstice Mon 21 Dec 21:50 (11-28). P3 A2->B1 Top 2000 top 10, Jolene
98->10, markets/Light Festival (29-46). P4 B1 Eredivisie MD16 results,
NK Thialf 27-28 Dec, WK darts (47-64). P5 B1 Winter Efteling evening
ticket, short-film day, Robinson, Winter Vol Liefde (65-82). P6 B2
fireworks ban + Belastingplan, real-data chart (83-100). P7 A2/B1/B2
Christmas words, ordinals, als-sentences, clinic, letters, golden
sentences, VOL.10 preview (101-112). P8 assessment + answers
(113-150); model text 92 words.

## Registry
TOTAL 150. Levels A2 47, B1 71, B2 32. Pages 10/18/18/18/18/18/12/38.
Types: 文の完成 64, 選択問題 45, 語彙の組み合わせ 8, 正誤問題 7,
文の組み立て 8, 穴埋め選択 13, 翻訳 4, 作文 1. Registry vs core:
n/page/level 150/150, keydiff [137, 138, 150] (sanctioned, above).

## TO-FILL (9 printed markers, verbatim from core)
T1 Serious Request final amount, due Thu 24 Dec 20:00, NPO 3FM (P1).
T2 Belastingplan Eerste Kamer vote, due Tue 15 Dec, eerstekamer.nl
37.022 (P1 briefs, P6). T3 Van Dale Woord van het Jaar, due Tue 15 Dec
(P2, P7). T4 Dutch-language songs in full Top 2000, list 14 Dec,
nporadio2.nl (P3). T5 Eredivisie standings after MD17, due Sun 20 Dec,
eredivisie.nl (P4). T6 NK day-1 leaders, due Sun 27 Dec, schaatsen.nl
(P4). T7 Dutch darts players into round 3, due Wed 23 Dec (P4).

## Fonts
JP face only: svglib _jp_index (Noto Serif/Sans CJK JP, never SC/TC/KR),
_D5_READER=cjk (Latin in Newsreader, Japanese in Noto Sans/Serif CJK JP),
CJK measurement with kern off (-kern) matching CairoSVG full-em advance,
kinsoku NO_START/NO_END wrap (small kana, chouonpu, closing marks),
D2 trailing-space fix ported (CJK-Latin junctions re-measured).
pdffonts print/web: Noto Sans/Serif CJK JP only, no SC/TC/KR.

## Build / repro commands
Scratch: hidden_files/w52/scratch-fanout-nl-ja/ (map.json 254 entries
+ apply_map.py two-phase count-verified; export_text.py stub export;
render_driver.py atomic lock + memory gate, 0.05 s tight poll; gate logs).
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-nl-ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry-edition.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/render_driver.py  # render.py + tools/webpdf.py under lock
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-q80.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-q80.pdf De-Lucerna-VOL9.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 85 <scratch>/web-raw.pdf De-Lucerna-VOL9-web.pdf
cd /home/hatch/workspace/weekly-git/tools
./venv/bin/python freeze.py baseline --build ../production/2026-w52/core-nl --core-svg ../production/2026-w52/core-nl/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w52/core-nl/svg --edition-svg ../production/2026-w52/2026-w52-nl-ja/svg --json <scratch>/freeze-diff.json
./venv/bin/python p8.py compare --core-p8 ../production/2026-w52/core-nl/svg/p8-toets.svg --edition-p8 ../production/2026-w52/2026-w52-nl-ja/svg/p8-toets.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w52/2026-w52-nl-ja/svg --core ../production/2026-w52/core-nl/svg
./venv/bin/python boxtitle_check.py ../production/2026-w52/2026-w52-nl-ja --json-dir <scratch>
./venv/bin/python spill_sweep.py ../production/2026-w52/2026-w52-nl-ja --json-dir <scratch>
```

## Measurements (final build, 2026-12-14)
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flows: P1-headline 1465/1828, P1-quiz 2491/2560, P2-feature 1462/1540,
  P3-feature 1490/1540, P4-feature 1437/1560, P5-main 1387/1560,
  P5-ex 2553/2580, P6-main 1289/1560, P7 col3 ends 1860.0,
  P8-keys cursor 2458/2560.
- P8 last answer baseline MEASURED from SVG text nodes: y=2535.64,
  footer rule y=2596, clearance 60.4 px. Answers min font 13.5 SVG
  units = 10.125 pt.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
  freeze diff: added CJK 3,076 chars = Japanese explanation layer;
  added Latin strings 69, adjudicated run fragments split at CJK
  boundaries (Dutch headwords, numbers, furniture) - no new Dutch
  core text; removed strings are the Chinese explanation layer only.
- p8 extract 150/150; compare CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[137, 138] (sanctioned translation keys).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0 (build 1 had
  5 flags, fixed - see SYNC-LOG). boxtitle: 25 titles, 349 body lines,
  0 DEFECT / 0 OBSERVE. spill: 26 boxes, 0 SPILL, 89 OBSERVE.
- Render lock claimed atomically (mkdir + owner.txt marker
  w52-fanout-nl-ja) at 0.05 s tight poll after 148.1 s,
  MemAvailable 1,141 MB at claim (>=500 MB gate); own lock released
  after marker check; foreign locks never touched.
- Print PDF raw 12,427,799 B -> flate_to_jpeg q80 9,282,573 B ->
  font_dedup (4 CJKjp families merged) 1,058,375 B.
  Web PDF raw 2,299,191 B -> flate_to_jpeg q85 999,849 B
  (q85 recorded here per dispatch).
  Render diff raw vs slim (72 dpi mean-abs): print mean 0.000083,
  worst page 0.000125; web q85 mean 0.000025, worst page 0.000106
  (both <=0.0005).
- pdftotext print == web byte-identical, 54,054 B each; raw vs slim
  text also byte-identical both PDFs; text layer present; TO-FILL 9
  in print, web and text.md; both 8 pages, 1462.5x2025 pt.
- Dates/weekdays verified TZ=Europe/Amsterdam date -d (21 Mon,
  24 Thu, 25 Fri, 26 Sat, 27 Sun, 15 Tue, 14 Mon; 3 Jan Sun,
  4 Jan Mon, 28 Feb Sun) - all match print + ABSTRACT.
- 8 cards viewed: no overflow/overlap/footer intrusion; JP glyph
  forms correct; badge/footer pairing visible every page
  (オランダ語本文　日本語解説 + N / 8 ページ).
- Self-proofread round 1: proofread-round1.md (not FINAL).

## Edition four SHA
- text 2026-w52-nl-ja.text.md 55,945 B
  ed1ec8b74a357e90b9116628631946eb9baf73a8bf0a2a932a26d12894f9e8a0
- print De-Lucerna-VOL9.pdf 1,058,375 B
  6bc1d16c5362bb4b92ce04206bad6c676b8004b7a16e2357978d5afe6a38d6bc
- web De-Lucerna-VOL9-web.pdf 999,849 B
  a3f74c76e6ba46974d794860775f3c1dfc023fb74830656066d9881c6ffd8639
- ABSTRACT.txt 528 B (Japanese, single line, no ASCII double quotes)
  158ff7f6b3c0881cce5e4e7768b6fa43d744a0a6c89c942df77c2c064d7f7cca

## Files
content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, assets/ (8 photos + moth, as core), svg/ (8), cards/ (8),
De-Lucerna-VOL9.pdf, De-Lucerna-VOL9-web.pdf, 2026-w52-nl-ja.text.md,
ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md, proofread-round1.md.
No git operations; index.json untouched; nothing published.
