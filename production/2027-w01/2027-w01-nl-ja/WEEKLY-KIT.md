# WEEKLY-KIT — 2027-w01-nl-ja (VOL.11)

Dutch target x Japanese reader edition, issue dates 2027-01-04-01-10.
Fan-out of core-nl (fix round 2); Dutch core layer untouched,
explanation layer fully Japanese (native-written, polite style as
W53 nl-ja). Trend/facts/images/TO-FILL/promises: core-nl KIT +
hidden_files/w01/trend-nl.md. Weekdays re-verified
TZ=Europe/Amsterdam date -d: 2027-01-04 Mon, 01-06 Wed, 01-08 Fri,
01-09 Sat, 01-10 Sun.

Core text SHA-256 verified at start:
6de5e3af08aeb7beab07b16c9bf789f1cb7360fce7db798bd8f640a2ee41b7ee
(49,933 B). TO-FILL 9 markers retained verbatim (T1 x3, T3-T8);
grep text.md 9, pdftotext print 9, web 9. None filled, no answer
depends on them.

Japanese furniture (W53 nl-ja convention): masthead
オランダ語週刊 VOL.11 JANUARI + オランダ語テキスト・日本語解説 —
日本語話者向けエディション (visible pairing badge); footer
De Lucerna オランダ語週刊 VOL.11 オランダ語本文 日本語解説 +
N / 8 ページ; gloss prefix 注 — ; types 穴埋め 64 / 選択問題 58 /
組み合わせ 8 / 正誤問題 7 / 文の組み立て 8 / 翻訳 4 / 作文 1.
Exercises 150 (10/18/18/18/18/18/12/38; A2 46 B1 72 B2 32).

Fonts: svglib JP face (TTC index via _jp_index, family names
Noto Serif/Sans CJK JP), _D5_READER cjk, kern-off CJK measurement,
D2 trailing-space advance, kinsoku wrap (no line-start closing
punctuation/small kana, no line-end opening bracket). Round2 D2
fix (2026-12-28): CJK-face measurement scaled by
round-half-up(size)/size (Cairo card raster rounds CJK pitch to
whole px: 13.5->14, 19.5->20, 20.5->21) + junction extras
(Latin->CJK unkerned delta + 2.5%, en-ja port; CJK->Latin/digit
no-space 0.15em pad) in svglib _measure/_junction_extras;
P4 gloss winterstop 冬の中断->冬休み (pitch-scaled rewrap
3->4 lines / FLOW OVERFLOW, back to 3). Dutch core untouched. pdffonts
print/web: CJK JP only, no SC/TC/KR, embedded/subset/ToUnicode.

## Build reproduction
Python /home/hatch/workspace/weekly-git/tools/venv/bin/python;
tools /home/hatch/workspace/weekly-git/tools/. Translation via
scratch hidden_files/w01/scratch-fanout-nl-ja/map.json (257 literal
rules, 535 replacements, two-phase count-verified apply_map.py +
17 specials: furniture/badge/JP svglib) + 3 shortenings found in
self-proofread (P4 gloss, P1 boxtitle, matching label). Build ran
in scratch copy (scratch-fanout-nl-ja/build/), outputs copied back;
run.py never run in the edition directory.
  run.py            # TOTAL 150, zero FLOW OVERFLOW/TOO WIDE
  dump_reg.py       # registry.tsv (scratch)
  export_text.py svg 2027-w01-nl-ja.text.md (scratch script)
  freeze.py baseline --build ../core-nl --core-svg ../core-nl/svg
  freeze.py diff --core-svg ../core-nl/svg --edition-svg svg
  occlusion_audit.py svg/ ; boxtitle_check.py . ; spill_sweep.py .
  p8.py compare --core-dir ../core-nl --edition-dir . --target nl --total 150
  # render under tools/render.lock.d, memory gate available >=500MB:
  render.py ; flate_to_jpeg.py --quality 80 print-raw print-q80
  font_dedup.py print-q80 De-Lucerna-VOL11-nl-ja.pdf
  webpdf.py svg web-raw ; flate_to_jpeg.py --quality 80 web-raw De-Lucerna-VOL11-nl-ja-web.pdf

## Measurements (2026-12-28)
- run.py TOTAL 150, zero warnings after fixes.
- freeze baseline 8/8 core SVGs byte-identical, core integrity OK;
  freeze diff added CJK 2,978 chars = Japanese explanation layer
  (reader ja; --strict-cjk applies to zh/ja target editions);
  added Latin 59 strings = run fragments at CJK boundaries
  (numbers/Dutch headwords re-wrapped), adjudicated.
- occlusion_audit selftest OK, 0 flags. boxtitle_check 25 titles,
  341 body lines, 0 DEFECT/0 OBSERVE. spill_sweep 26 boxes,
  0 SPILL (77 OBSERVE).
- p8 compare CLEAN: 150/150 noted both, missing=[] extra=0,
  keydiff=[137,138] (translation into Japanese, expected).
  P8 answer min font 13.5 SVG units; last answer baseline y=2551.3
  (footer line 2596).
- Print PDF 1,068,346 B; web PDF 907,823 B; both 8 pages
  1462.5x2025 pt. pdftotext print = web byte-identical 54,472 B.
  Render mean-abs-diff raw vs final worst page print 0.000080,
  web 0.000235 (both <=0.0005; measured pre-kinsoku-fix build,
  same pipeline).
- Render lock claimed atomically (avail 2398/1581 MB on the two
  round2-fix renders, >=500 MB gate), own lock released each time.
- 8 cards viewed in full after round2 fix; P8 flagged junctions
  (49/50/51/61/64/89/128/133) native-pixel crops re-checked:
  clear air at every CJK<->Latin/digit seam, no overflow/overlap/
  footer intrusion, JP glyph forms, badge/footer pairing visible.
- ABSTRACT.txt Japanese single line, no ASCII double quotes, 654 B.
- SHA-256 / bytes:
  - 2027-w01-nl-ja.text.md 84d776c27ab93c5a86f6eed6c0b36a538d2ea9dc27e67758ba4b3014cabb3838 53,513 B
  - De-Lucerna-VOL11-nl-ja.pdf 629c099edaa62d76113a0e5d5093548184c5d1f66e32b4fae2b2704308bad056 1,068,346 B
  - De-Lucerna-VOL11-nl-ja-web.pdf 5e998dba610fbd897059184e41a000a8f740c7ee3e85b3da208ce288b931b110 907,823 B
  - ABSTRACT.txt a30ef1ebdd2284c981eb6e70e26f67dbae3bff0b55e1582d3005a2fdfbac1a10 654 B

## Proofread record
Builder self-proofread round 1: proofread-round1.md (3 defects
found and fixed, rebuilt, gates re-run, re-rendered under lock).
Independent round 2 (proofread-round2.md): 1 defect class, cards
PNG CJK<->Latin/digit junction overlap (D2); fixed 2026-12-28
(see FIX-LOG.md), rebuilt in scratch, all gates re-run, 8 cards
re-viewed. Not FINAL — independent re-proofread of the fix
required before insert.
Not published: no insert/commit/push, index.json untouched.
