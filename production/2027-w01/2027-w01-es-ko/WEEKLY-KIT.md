# WEEKLY-KIT — 2027-w01-es-ko (VOL.11)

Builder self-check complete; **not FINAL** — independent proofreader
decides. Not inserted, not published, `index.json` untouched.

## Spec
- Spanish target text (frozen verbatim from `core-es`), Korean
  explanation layer rewritten natively (해요체). Issue
  2027-01-04–2027-01-10, 8 pages, 150 exercises (P1 10, P2 18, P3 18,
  P4 18, P5 18, P6 18, P7 12, P8 38; A2 43 / B1 79 / B2 28; types
  문장 완성 51, 객관식 52, 단어 짝짓기 12, 문장 바꾸기 9,
  옳고 그름 판단 4, 빈칸 채우기 13, 문장 만들기 4, 번역 4, 쓰기 1).
  P8 model text 83 words. P8 answers minimum font 10.12 pt; lowest
  answer baseline SVG y=2550.38 px, footer rule y=2596, clearance
  45.62 px.
- Korean furniture verbatim from W53 es-ko, VOL.10 → VOL.11 (see
  SYNC-LOG.md). Writing form: 쓰기 문제(정답 하나 아님);
  모범 답안은 아래에.
- Insert seed (for publisher, not inserted here): `exercises=150`;
  excerpt verbatim: «El martes 5 de enero, los Reyes Magos llegan a
  Madrid.»
- ABSTRACT: Korean single line, frame 「…을 소재로 한 연습 150문제,
  A2–B2 수준으로 스페인어 읽기를 배우는 한국어 독자를 위한 판」,
  no ASCII double quotes, 341 B.
- Images: same licensed files as the core (P1 Velázquez 1619 PD,
  P3 Alcoy CC0 Zarateman, P5 editorial line drawing, P7/P8 PD);
  no new images.
- Trend pool: `hidden_files/w01/trend-es.md` (core builder's, shared
  by all es fan-outs; core KIT §4 maps topics to it).

## Core (read-only, FINAL proofread-round3-independent) four SHA-256
- text `2027-w01-es-es.text.md` 51,131 B
  `be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976`
- print `La-Lucerna-VOL11.pdf` 2,474,576 B
  `7d568f062ac854a046e6f0ce35e160c4200fa408951fe53d80b711de6c41b89c`
- web `La-Lucerna-VOL11-web.pdf` 702,615 B
  `ae987e3ee205de049491b3068f9194dc4b92853603321b744eade2a43e8639d7`
- ABSTRACT 244 B
  `e0fb7a23968bf71b0fec0801b5ee0614e6a7089e4d9b0f52843b6093cd8a2783`

## This edition four SHA-256
- text `2027-w01-es-ko.text.md` 54,314 B
  `c3ee5bb22aac63465dacfc6e4062c0610457a3e135ddb40467b28030268a51c5`
- print `La-Lucerna-VOL11-es-ko.pdf` 599,744 B
  `77585a7affba3fae601a1710069729d504cde2a9b0967c4074aac0a274665b40`
- web `La-Lucerna-VOL11-es-ko-web.pdf` 608,231 B
  `2d79b2ca32f99150f1f042cd556a2d603fe9d5436434096f469bad22a0cc480a`
- ABSTRACT `ABSTRACT.txt` 341 B
  `262d6655f3ee46ca8e627279526e23561602e339db0f935d4e14325ab752cdb8`

## Build / reproduce
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-es-ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python checks.py
# render: memory gate (available >= 500 MB) + atomic mkdir
# tools/render.lock.d with owner.txt; release only own lock.
# render.py does cards PNG, print raw -> flate_to_jpeg q80 ->
# font_dedup, webpdf.py web raw -> flate_to_jpeg q80.
sh <scratch>/render_driver.sh
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2027-w01/core-es --core-svg production/2027-w01/core-es/svg --out <scratch>/freeze-base
tools/venv/bin/python tools/freeze.py diff --core-svg production/2027-w01/core-es/svg --edition-svg production/2027-w01/2027-w01-es-ko/svg --json <scratch>/freeze-diff.json
tools/venv/bin/python tools/p8.py extract --p8 production/2027-w01/2027-w01-es-ko/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2027-w01/core-es/svg/p8-ejercicios.svg --edition-p8 production/2027-w01/2027-w01-es-ko/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2027-w01/2027-w01-es-ko/svg --core production/2027-w01/core-es/svg --json <scratch>/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2027-w01/2027-w01-es-ko --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2027-w01/2027-w01-es-ko --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2027-w01/2027-w01-es-ko/La-Lucerna-VOL11-es-ko.pdf production/2027-w01/2027-w01-es-ko/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2027-w01/2027-w01-es-ko
pdftotext La-Lucerna-VOL11-es-ko.pdf print.txt
pdftotext La-Lucerna-VOL11-es-ko-web.pdf web.txt   # byte-identical
```
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-es-ko/
(map.json 275 entries, apply_map.py, tr.py, fix1.py, export_text.py,
seam_scan.py, render_driver.sh, registry.tsv, gate logs, raw PDFs).

## Measurements / gates (final build)
- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings; TOTAL
  150; MODELO 83. Flow ends P1-headline 1715/1828, P1-quiz 2491/2560,
  P2-feature 1535/1540, P3-main 1537/1560, P4-main 970/1080,
  P4-ex col3 y=1865, P5-main 1373/1560, P6-main 1322/1540,
  P6-ex 2434/2580, P7 a2/b1/b2 1388/1355/1477 (bottom 1850),
  P8-ex 941/1252, P8-keys 2396/2560.
- freeze baseline: core 8/8 SVG byte-identical, core integrity
  intact. freeze diff core→edition rc=0: added CJK 3,145 chars =
  Korean explanation layer (adjudicated per SOP for ko reader);
  added Latin 131 strings adjudicated as run fragments split at
  Hangul boundaries (Spanish headwords in glosses, digits, quoted
  phrases) — no new Spanish core text; source-level diff: every
  changed line in content*/bslib4 contains Hangul (2 bare `])`
  closers in content12 from diff matching), Spanish core lines
  untouched.
- Registry vs fresh core registry (freeze-base build copy):
  n/page/level diffs 0; key diffs exactly [137, 138, 150]
  (reader-language); notes changed 141/150.
- p8 extract 150/150; p8 compare CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[137, 138] — note-set equality holds.
- occlusion_audit: selftest OK (6 planted classes), 0 flags, NEW vs
  core 0. boxtitle_check: 64 titles, 628 body lines, 0 DEFECT.
  spill_sweep: 38 boxes, 230 candidates, 0 SPILL.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 141 (A2 40 /
  B1 76 / B2 25) mismatch 0; font minima P1/P3/P5/P7 11.62 pt,
  P2/P4/P6 12.75 pt, P8 10.12 pt. pdf_edge_scan: 8 pages, 0 TOUCH,
  0 NEAR.
- checks.py PASS: 8 golden sentences verbatim ×2 (body + P7; #5 ×3
  with P8 translation stem), badge ×1, footer ×8, page lines
  제 n 면 / 총 8 면 ×1 each, TO-FILL 11, Han 0, kana 0.
- Seam scan (bidirectional, whole book, SVG run coordinates, true-ink
  bearings): 434 Hangul↔Latin/digit/punctuation junctions, minimum
  ink gap 1.12 px = 0.84 pt, none below the 0.5 pt gate, none
  negative; D2/D2c/D2d active in svglib (W53 es-ko verbatim).
- .text.md internal-semantics grep: serif/sans/SOP/proofread/lint/
  scratch/cover all 0 (only the `# 2027-w01-es-ko` title line carries
  the slug, as W53 es-ko).
- Dates/weekdays verified `TZ='Europe/Madrid' date -d`: 01-04 Mon,
  01-05 Tue, 01-06 Wed, 01-07 Thu, 01-08 Fri, 01-09 Sat, 01-10 Sun,
  01-11 Mon, 01-14 Thu.
- pdftotext print vs web byte-identical, 54,862 B; TO-FILL 11 in
  text.md / print / web; both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto
  Serif/Sans CJK **KR only** (kr subsets; web Lucerna*KR), every font
  emb/sub/uni = yes/yes/yes; no SC/TC/JP face anywhere.
- Print PDF 599,744 B: raw 4,154,413 → flate q80 2,523,464 →
  font_dedup (4 KR families merged) 599,744; render mean-abs-diff
  raw vs final worst page 0.000039, mean 0.000012 (≤0.0005).
- Web PDF 608,231 B: webpdf raw 1,014,787 → flate q80 608,231;
  render diff worst page 0.000215, mean 0.000065 (≤0.0005); text
  layer byte-identical to print.
- 8 cards viewed in full: no overflow, overlap or footer intrusion;
  KR glyph forms correct; badge/footer pairing visible every page;
  images credited as core.
- Render lock: claimed atomically (mkdir + owner.txt
  `w01-es-ko-builder pid=50215`), MemAvailable 1,091 MB at claim
  (≥500 MB gate), render rc=0, own lock released after marker check;
  foreign locks never touched.

## TO-FILL (11 markers, 4 groups, same order as core, nothing pre-written)
1. P1 body ×1: cabalgata attendance and weather — after 2027-01-05
   evening, municipal source.
2. P3 body ×1: Alcoy parade atmosphere and attendance — after
   2027-01-05 evening.
3. P4 body ×2 + sidebar ×2 + schedule table + table note (6 markers):
   Copa round-of-16 results 2027-01-05–01-07 and LaLiga matchday 19
   scores 2027-01-08–01-10, official sources.
4. P6 body ×2 + timeline (3 markers): El Niño winning numbers (after
   2027-01-06 12:00, official list) and rebajas confirmed dates /
   first-day sales (from 2027-01-07).

## Proofread
proofread-round1.md: builder self-check (3 layout findings, fixed;
not FINAL). proofread-round2-independent.md NOT FINAL 1 item
(P8 note 91 boundary) fixed — see FIX-LOG.md; SHA/bytes above are
post-fix. Fresh full independent round still required before FINAL
(SOP §8.4). No insert/commit/push; index.json and weekly-direct
untouched.
