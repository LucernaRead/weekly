# WEEKLY-KIT — 2026-w53-es-ko (VOL.10)

Builder self-check complete; **not FINAL** — independent proofreader
decides. Not inserted, not published, `index.json` untouched.

## Spec
- Spanish target text (frozen verbatim from `core-es`), Korean
  explanation layer rewritten natively (해요체). Issue
  2026-12-28–2027-01-03, 8 pages, 150 exercises (P1 10, P2 18, P3 18,
  P4 18, P5 18, P6 18, P7 12, P8 38; A2 43 / B1 79 / B2 28; types
  문장 완성 51, 객관식 52, 단어 짝짓기 12, 문장 바꾸기 9,
  옳고 그름 판단 4, 빈칸 채우기 13, 문장 만들기 4, 번역 4, 쓰기 1).
  P8 model text 83 words. P8 answers minimum font 10.12 pt; lowest
  answer baseline SVG y=2537.3 px, footer rule y=2596, clearance
  58.7 px.
- Korean furniture verbatim from W52 es-ko, VOL.9 → VOL.10 (see
  SYNC-LOG.md); de-ko Korean-column precedent followed for register.
  Writing form: 쓰기 문제(정답 하나 아님); 모범 답안은 아래에.
- Insert seed (for publisher, not inserted here): `exercises=150`;
  excerpt verbatim: «El jueves 31 de diciembre, España come doce uvas a
  medianoche. Una uva por cada campanada, un deseo por cada mes.»
- ABSTRACT: Korean single line, frame 「…을 소재로 한 연습 150문제,
  A2–B2 수준으로 스페인어 읽기를 배우는 한국어 독자를 위한 판」,
  no ASCII double quotes, 333 B.
- Images: same licensed files as the core (P1 Paret 1773 PD, P3 Holy
  Door CC0 August Dominus, P5 editorial line drawing, P7/P8 PD);
  no new images.

## Known correction (carried in)
P8 note 148: core gloss «¿dónde está la plaza? 广场在哪» is wrong for
the frozen stem «— ¿Dónde está la ___ del Sol? (A. Puerta · B. Liga)»;
this edition prints «¿dónde está la Puerta del Sol? 태양의 문은
어디예요» (explanation-layer in-map fix, frozen Spanish untouched;
same precedent as es-de/it/nl/ru/ja). Verified on the P8 answers crop
(scratch qc/p8-answers-crop.png); «la plaza?» grep = 0 edition-wide.

## Core (read-only, FINAL round 6) four SHA-256
- text `2026-w53-es-es.text.md` 51,241 B
  `d4e937a0a0d109f972ad16dbed5f4562b83ccd6772f33c363b5b2b6a3cb8d58f`
- print `La-Lucerna-VOL10.pdf` 2,087,228 B
  `27a784aaa089b18b1f5bc589abf5a64b8174de3803c0899ca9fa7722c671d361`
- web `La-Lucerna-VOL10-web.pdf` 675,636 B
  `aef7041d6d0e9ff646b8a7f5885e02b9e8e43cdbfb518fb2dc1e8b08e5de13cd`
- ABSTRACT 270 B
  `14518432373d90e7f7579b2b70b1462fc87e3d977d214b808955f297cd6361ac`

## This edition four SHA-256
- text `2026-w53-es-ko.text.md` 54,601 B
  `3e080e37638d02e9dd892c7324be1b812916d2afec1b5f1578f980ee119436f9`
- print `La-Lucerna-VOL10-es-ko.pdf` 603,818 B
  `53495a88d86e1febe0665c7020f15389c553487b0581dde9de5c78e136ca5299`
- web `La-Lucerna-VOL10-es-ko-web.pdf` 612,757 B
  `e9f029e19bddc547ffc60419aed1949349ea46b54b5fc33b5fe68fe3e5417b34`
- ABSTRACT `ABSTRACT.txt` 333 B
  `c6d6fb1e6205ecc58cd6c3c60b94e7609bb97c57783f26caa62ea7128745996c`

## Build / reproduce
```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-es-ko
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
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w53/core-es --core-svg production/2026-w53/core-es/svg --out <scratch>/freeze-base
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w53/core-es/svg --edition-svg production/2026-w53/2026-w53-es-ko/svg --json <scratch>/freeze-diff.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w53/2026-w53-es-ko/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w53/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w53/2026-w53-es-ko/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w53/2026-w53-es-ko/svg --core production/2026-w53/core-es/svg --json <scratch>/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w53/2026-w53-es-ko --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2026-w53/2026-w53-es-ko --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2026-w53/2026-w53-es-ko/La-Lucerna-VOL10-es-ko.pdf production/2026-w53/2026-w53-es-ko/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2026-w53/2026-w53-es-ko
pdftotext La-Lucerna-VOL10-es-ko.pdf print.txt
pdftotext La-Lucerna-VOL10-es-ko-web.pdf web.txt   # byte-identical
```
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-es-ko/
(map.json 279 entries, apply_map.py, tr1-4.py, export_text.py,
seam_scan.py, render_driver.sh, qc/ crops, raw PDFs, gate logs).

## Measurements / gates (final build)
- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings; TOTAL
  150; MODELO 83. Flow ends P1-headline 1745/1828, P1-quiz 2491/2560,
  P2-feature 1519/1540, P3-main 1430/1560, P4-main 1043/1080,
  P5-main 1438/1560, P6-main 1288/1540, P6-ex 2434/2580, P7
  a2/b1/b2 1322/1447/1480 (bottom 1850), P8-ex 870/1252,
  P8-keys 2441/2560.
- freeze baseline: core 8/8 SVG byte-identical, core integrity
  intact. freeze diff core→edition rc=0: added CJK 3,227 chars =
  Korean explanation layer (adjudicated per SOP for ko reader);
  added Latin 131 strings adjudicated as run fragments split at
  Hangul boundaries (Spanish headwords in glosses, digits, quoted
  phrases) plus note-148 «Puerta del Sol» — no new Spanish core text;
  source-level diff: every changed line in content*/bslib4 contains
  Hangul (2 bare `])` closers in content12 from re-wrapped box lists),
  Spanish core lines untouched.
- Registry vs fresh core registry: n/page/level diffs 0; key diffs
  exactly [137, 138, 150] (reader-language); notes changed 141/150.
- p8 extract 150/150; p8 compare CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[137, 138] — note-set equality holds.
- occlusion_audit: selftest OK (6 planted classes), 0 flags, NEW vs
  core 0. boxtitle_check: 75 titles, 656 body lines, 0 DEFECT
  (1 initial P1 caption DEFECT fixed, see proofread-round1.md).
  spill_sweep: 38 boxes, 226 candidates, 0 SPILL.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 141 (A2 40 /
  B1 76 / B2 25) mismatch 0; font minima P1/P3/P5/P7 11.62 pt,
  P2/P4/P6 12.75 pt, P8 10.12 pt. pdf_edge_scan: 8 pages, 0 TOUCH,
  0 NEAR.
- checks.py PASS: 8 golden sentences verbatim ×2 (body + P7), badge
  ×1, footer ×8, page lines 제 n 면 / 총 8 면 ×1 each, TO-FILL 11,
  Han 0, kana 0, note-148 correction ×1, «la plaza?» 0.
- Seam scan (bidirectional, whole book, SVG run coordinates, true-ink
  bearings): 393 Hangul↔Latin/digit/punctuation junctions, minimum
  ink gap 1.11 px = 0.83 pt, none below the 0.5 pt gate, none
  negative; D2/D2c/D2d active in svglib (W52 es-ko verbatim).
- .text.md internal-semantics grep: serif/sans/colour-code/font-name/
  SOP/proofread/lint/scratch/cover/W53 all 0; standalone serif/sans
  lines 0 (only the `# 2026-w53-es-ko` title line carries the slug,
  as es-ja).
- Dates/weekdays verified `TZ='Europe/Madrid' date -d`: 12-28 Mon,
  12-30 Wed, 12-31 Thu, 01-01 Fri, 01-02 Sat, 01-03 Sun, 01-05 Tue,
  01-06 Wed, 01-07 Thu, 01-14 Thu, 2027-07-25 Sun.
- pdftotext print vs web byte-identical, 55,139 B; TO-FILL 11 in
  text.md / print / web; both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto
  Serif/Sans CJK **KR only** (kr subsets; web Lucerna*KR), every font
  emb/sub/uni = yes/yes/yes; no SC/TC/JP face anywhere.
- Print PDF 603,818 B: raw 4,398,866 → flate q80 2,575,818 →
  font_dedup (4 KR families merged) 603,818; render mean-abs-diff
  raw vs final worst page 0.000144, mean 0.000023 (≤0.0005).
- Web PDF 612,757 B: webpdf raw 1,016,153 → flate q80 612,757;
  render diff worst page 0.000162, mean 0.000057 (≤0.0005); text
  layer byte-identical to print.
- 8 cards viewed in full + P8 answers/note-148 crops: no overflow,
  overlap or footer intrusion; KR glyph forms correct; badge/footer
  pairing visible every page; images credited as core.
- Render lock: claimed atomically (mkdir + owner.txt
  `w53-es-ko-builder pid=42125`), MemAvailable 1,264,476 kB at claim
  (≥500 MB gate), render rc=0, own lock released after marker check;
  foreign locks never touched (waited behind pt-ko/fr-ko holders).

## TO-FILL (11 markers, 5 groups, same order as core, nothing pre-written)
1. P1 body: campanadas TV audience/share — data 2027-01-01 to 01-02.
2. P3 body: Puerta Santa opening ceremony actuality — after
   2026-12-31 11:30, cathedral source.
3. P3 body: New Year films' first-weekend box office — after
   2027-01-03, distributor figures.
4. P4 body ×2 + sidebar ×2 + schedule table + table note (6 markers):
   San Silvestre results and LaLiga matchday 18 scores
   2027-01-02/01-03, official sources.
5. P6 body + timeline (2 markers): December IPC adelantado — INE
   2026-12-30 09:00, label as estimate, final 2027-01-14.

## Proofread
proofread-round1.md: builder self-check (1 finding, fixed; not
FINAL). Fresh full independent round still required before FINAL
(SOP §8.4). No insert/commit/push; index.json and weekly-direct
untouched.
