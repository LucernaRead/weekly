# WEEKLY-KIT — 2027-w01-nl-ko (VOL.11)

Dutch target x Korean reader edition, issue dates 2027-01-04–01-10.
Fan-out of core-nl (fix round 2); Dutch core layer untouched,
explanation layer fully Korean (native-written 해요체, W53 nl-ko
furniture convention). Trend/facts/images/TO-FILL/promises: core-nl
KIT + hidden_files/w01/trend-nl.md. Weekdays re-verified
TZ=Europe/Amsterdam date -d: 2027-01-04 Mon, 01-06 Wed, 01-08 Fri,
01-09 Sat, 01-10 Sun.

Core text SHA-256 verified at start:
6de5e3af08aeb7beab07b16c9bf789f1cb7360fce7db798bd8f640a2ee41b7ee
(49,933 B). TO-FILL 9 markers retained verbatim (T1 x3, T3–T8);
grep text.md 9, pdftotext print 9, web 9. None filled, no answer
depends on them.

Korean furniture (W53 nl-ko): masthead 네덜란드어 주간지 VOL.11
JANUARI + 네덜란드어 본문, 한국어 해설 — 한국어 독자를 위한 판
(visible pairing badge); footer De Lucerna 네덜란드어 주간지
VOL.11 네덜란드어 본문 한국어 해설 + n / 8 페이지; gloss prefix
해설 — (bridge 해설｜); types 문장 완성 64 / 객관식 45 /
단어 짝짓기 8 / 참/거짓 판단 7 / 문장 만들기 8 / 빈칸 객관식 13 /
번역 4 / 쓰기 1. Exercises 150 (10/18/18/18/18/18/12/38;
A2 46 B1 72 B2 32). Registry vs core: n/page/level identical,
keys identical except translation keys 137/138 and writing label
150; notes 148 differ (Korean).

Fonts: svglib KR face (_kr_index, family names Noto Serif/Sans CJK
KR), _D5_READER cjk, kern-off CJK measurement, D2/D2b trailing-space
advance, D2c CJK per-glyph advance, D2d Hangul junction guard
(ported via fr-ko). pdffonts print/web: CJK KR only, no SC/TC/JP,
embedded/subset/ToUnicode.

## Build reproduction
Python /home/hatch/workspace/weekly-git/tools/venv/bin/python;
tools /home/hatch/workspace/weekly-git/tools/. Translation via
scratch hidden_files/w01/scratch-fanout-nl-ko/map.json (255 literal
rules, 533 replacements, two-phase count-verified apply_map.py +
19 specials: furniture/badge/KR svglib) + 4 shortenings found in
self-proofread (P4 gloss, P1 boxtitle, P2 LICHT note, P4 agenda
note). Build ran in scratch copy (scratch-fanout-nl-ko/build/),
outputs copied back; run.py never run in the edition directory.
  run.py            # TOTAL 150, zero FLOW OVERFLOW/TOO WIDE
  dump_reg.py       # registry.tsv (scratch)
  export_text.py svg 2027-w01-nl-ko.text.md (scratch script,
                    verified byte-exact against core text.md)
  freeze.py baseline --build ../core-nl --core-svg ../core-nl/svg
  freeze.py diff --core-svg ../core-nl/svg --edition-svg svg
  occlusion_audit.py svg/ ; boxtitle_check.py . ; spill_sweep.py .
  p8.py compare --core-dir ../core-nl --edition-dir . --target nl --total 150
  # render under tools/render.lock.d, memory gate available >=500MB:
  render.py ; flate_to_jpeg.py --quality 80 print-raw print-q80
  font_dedup.py print-q80 De-Lucerna-VOL11-nl-ko.pdf
  webpdf.py svg web-raw ; flate_to_jpeg.py --quality 80 web-raw De-Lucerna-VOL11-nl-ko-web.pdf

## Measurements (2026-12-28)
- run.py TOTAL 150, zero warnings after fixes.
- freeze baseline 8/8 core SVGs byte-identical, core integrity OK;
  freeze diff added CJK 3,178 chars = Korean explanation layer
  (reader ko; Han in SVG text 0); added Latin 83 strings = run
  fragments at Hangul boundaries, adjudicated.
- occlusion_audit selftest OK, 0 flags. boxtitle_check 36 titles,
  448 body lines, 0 DEFECT/0 OBSERVE. spill_sweep 26 boxes,
  0 SPILL (127 OBSERVE).
- p8 compare CLEAN: 150/150 noted both, missing=[] extra=0,
  keydiff=[137,138] (translation into Korean, expected).
  P8 answer min font 13.5 SVG units; last answer baseline
  y=2535.6 (footer line 2596).
- Seam scan (scratch seam_scan.py): 475 Hangul-Latin junctions,
  min ink gap 1.12 SVG units = 0.84 pt, none below 0.5 pt gate.
- Print PDF 887,402 B; web PDF 702,119 B; both 8 pages
  1462.5x2025 pt. pdftotext print = web byte-identical 53,672 B.
  Render mean-abs-diff raw vs final worst page print 0.000183,
  web 0.000303 (both <=0.0005).
- Render lock claimed atomically twice (avail 2730/2887 MB,
  >=500 MB gate, 5 s foreground poll), own lock released each time.
- 8 cards viewed in full; P2/P4 re-viewed after fixes: no
  overflow/overlap/footer intrusion, KR glyph forms, badge/footer
  pairing visible, Hangul-Latin seams clean, gloss entries all
  carry Korean definitions.
- ABSTRACT.txt Korean single line, no ASCII double quotes, 544 B.
- SHA-256 / bytes:
  - 2027-w01-nl-ko.text.md ff510961e25fe585d8d4776692c5e2e4fc947966f185e3d14c197c266eb5083c 52,952 B
  - De-Lucerna-VOL11-nl-ko.pdf f4a3a33efd1d5138766c1507c1efd9dd4803a58465e824028048ee3f324ef016 887,402 B
  - De-Lucerna-VOL11-nl-ko-web.pdf cb644e15a8b6a3d5366f6702302602788c50424d01fc25f7134ca368d5b42d41 702,119 B
  - ABSTRACT.txt 9999260d8606188f8457da36469770b27e77a40dc3db17e6492257b69b496aa8 544 B

## Proofread record
Builder self-proofread round 1: proofread-round1.md (4 defects
found and fixed, rebuilt, gates re-run, re-rendered under lock).
Not FINAL — independent proofreading round required before insert.
Not published: no insert/commit/push, index.json untouched.
