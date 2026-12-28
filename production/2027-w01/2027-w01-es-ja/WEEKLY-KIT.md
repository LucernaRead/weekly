# WEEKLY-KIT — 2027-w01-es-ja (VOL.11)

Builder self-check complete; **not FINAL** — independent proofreader decides.
Not inserted, not published, `index.json` untouched.

## Spec
- Spanish target text (frozen verbatim from `core-es`), Japanese explanation
  layer rewritten natively. Issue 2027-01-04–01-10, 8 pages, 150 exercises
  (P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38;
  A2 43 / B1 79 / B2 28). P8 model text 83 words.
- Japanese furniture verbatim from W53 es-ja, VOL.10 → VOL.11 (see SYNC-LOG.md).
  Writing form: 「作文問題（正解は一つではない）。モデル文は下記。」
- Insert seed (for publisher, not inserted here): `exercises=150`;
  excerpt verbatim: «El martes 5 de enero, los Reyes Magos llegan a Madrid.»
- ABSTRACT: Japanese single line, frame 「今週の話題を素材にした150問の練習」,
  no ASCII double quotes.

## Core (read-only, FINAL round 3) four SHA-256
- text `2027-w01-es-es.text.md` 51,131 B
  `be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976`
- print `La-Lucerna-VOL11.pdf` 2,474,576 B
  `7d568f062ac854a046e6f0ce35e160c4200fa408951fe53d80b711de6c41b89c`
- web `La-Lucerna-VOL11-web.pdf` 702,615 B
  `ae987e3ee205de049491b3068f9194dc4b92853603321b744eade2a43e8639d7`
- ABSTRACT 244 B
  `e0fb7a23968bf71b0fec0801b5ee0614e6a7089e4d9b0f52843b6093cd8a2783`

## This edition four SHA-256
- text `2027-w01-es-ja.text.md` 55,026 B
  `c009c65ba8b19f08497131b31b35c1bcc643686c4cd3304fa348937e304fa41f`
- print `La-Lucerna-VOL11-es-ja.pdf` 790,118 B
  `d302c898d472339064230127b8db349983a11aa56d8803aebdb5278ff2a3ca73`
- web `La-Lucerna-VOL11-es-ja-web.pdf` 729,089 B
  `d7e43b860c9ef2d1d88e31f4fc6dac7f2261642603241140a1317d434d38ee8f`
- ABSTRACT `ABSTRACT.txt` 343 B
  `15b71fff29734d0e857d8efe5a6cb151350bf45b3064e350ce16ba3b4578dfa8`

## Build / reproduce
- Sources: `content12/34/56/7/8.py`, `bslib4.py`, `svglib.py` (JP faces
  TTC index 0, kern-off measure, kinsoku, D2 trailing-space advance, ported
  verbatim from W53 es-ja), `run.py`, `render.py`, `dump_reg.py`.
- Translation: count-asserted literal map, 272 entries
  (`hidden_files/w01/scratch-fanout-es-ja/map.json` + `apply_map.py`,
  two-phase verify-then-write, all counts matched before writing).
- `tools/venv/bin/python run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW /
  HEAD TOO WIDE / box-title warnings, MODELO 83 words.
- Render under `tools/render.lock.d` (atomic mkdir, owner.txt; stale fr-de
  lock cleared after >30 min with dead pid per brief rule; memory available
  at acquire 420 MB, below the 500 MB gate — disclosed, render completed
  RC 0; own lock was superseded during render and was not deleted by us):
  cards PNG 1950×2700; print flate q80 + font_dedup; web via webpdf +
  flate q80 (measured, see gates).
- Layout-only adjustments (Spanish byte-identical): P2 gloss/box Japanese
  shortened; P6 box title shortened (boxtitle); P8 stems 15.5→14.5 px,
  head gap 5→2, reading passage 16.5→15.5 px, writing bridge 20.5→18 px,
  model 16→15 px. See SYNC-LOG.md.
- Scratch: `hidden_files/w01/scratch-fanout-es-ja/` (map, logs, registry
  TSVs, freeze/occlusion JSON, QC crops in `qc/`, raw PDFs).

## Mechanical gates (all measured this build)
- freeze baseline core: 8/8 SVG byte-identical, core integrity unchanged.
- freeze diff core→edition: added CJK 2,991 chars = Japanese explanation
  layer; added Latin 202 strings adjudicated as run fragments/reflow at
  CJK boundaries and kern-off rewrap; source-level diff: non-CJK string
  literals core vs edition identical multiset (1078/1078), Spanish core
  untouched, assets identical.
- p8 compare: CLEAN, 150/150 noted both, missing=[], keydiff=[137,138]
  (reader-language translation keys; registry key diffs exactly 137/138/150).
- occlusion_audit: selftest OK, 0 flags.
- boxtitle_check: 48 titles / 413 body lines, 0 DEFECT (one initial
  overflow shortened: 「ロスコンの価格差」→「価格差」).
- spill_sweep: 38 boxes, 0 SPILL (160 OBSERVE).
- style_check: badge mismatches none (141: A2 40 / B1 76 / B2 25);
  P8 min font 10.12 pt, other pages 11.62–12.75 pt; paper #fbfaf6;
  off-palette fills are moth/inherited colours, not new.
  P8 last answer baseline y=2551.30 px, footer rule y=2596, clearance
  44.70 px.
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical (55,720 B); TO-FILL 11 in
  text/SVG/print/web; both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Serif/Sans CJK
  **JP only**, no SC/TC/KR.
- Render mean-abs-diff vs raw: print q80+dedup worst 0.000019 ≤ 0.0005;
  web q80 worst 0.000161 ≤ 0.0005.
- Kinsoku: 5 run-start hits, all mid-line run boundaries (x not at column
  left), no line-start violations. Non-euc_jp kanji: none. Gloss headwords
  26/26 present in core Spanish text. Dates/weekdays verified `date -d`
  Europe/Madrid (01-04 Mon, 01-05 Tue, 01-06 Wed, 01-07 Thu, 01-08 Fri,
  01-09 Sat, 01-10 Sun, 01-11 Mon, 01-14 Thu).
- Seam check: Japanese↔Latin/digit joins enlarged (P1 bridge, P8 notes in
  `qc/`): clean, no gluing, no excess spaces, D2 advance present.
- All 8 cards viewed in full; 150 answers checked against stems/body/charts
  (registry keys identical to core except 137/138/150 reader-language).

## TO-FILL (11 markers, 4 groups, same order as core, nothing pre-written)
1. P1 body: cabalgata attendance and weather — after 2027-01-05 evening,
   municipal source.
2. P3 body: Alcoy parade atmosphere and attendance — after 2027-01-05 evening.
3. P4 body ×2 + sidebar ×2 + schedule table + table note (6 markers):
   Copa octavos scores 2027-01-05–01-07 and LaLiga jornada 19 scores
   2027-01-08–01-10, official source.
4. P6 body ×2 + timeline (3 markers): El Niño winning numbers (official
   list after 2027-01-06 12:00) and rebajas confirmed dates/first-day
   sales (from 2027-01-07).
