# WEEKLY-KIT — 2026-w53-es-ja (VOL.10)

Builder self-check complete; **not FINAL** — independent proofreader decides.
Not inserted, not published, `index.json` untouched.

## Spec
- Spanish target text (frozen verbatim from `core-es`), Japanese explanation
  layer rewritten natively. Issue 2026-12-28–2027-01-03, 8 pages, 150
  exercises (P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38;
  A2 43 / B1 79 / B2 28). P8 model text 83 words.
- Japanese furniture verbatim from W52 es-ja, VOL.9 → VOL.10 (see SYNC-LOG.md).
  Writing form: 「作文問題（正解は一つではない）。モデル文は下記。」
- Insert seed (for publisher, not inserted here): `exercises=150`;
  excerpt verbatim: «El jueves 31 de diciembre, España come doce uvas a
  medianoche. Una uva por cada campanada, un deseo por cada mes.»
- ABSTRACT: Japanese single line, frame 「今週の話題を素材にした150問の練習」,
  no ASCII double quotes.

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
- text `2026-w53-es-ja.text.md` 55,687 B
  `47b8f6f7848020e304ea9641bf7d828421f27d1f78e9881075099d938dacaaca`
- print `La-Lucerna-VOL10-es-ja.pdf` 810,390 B
  `85c78968bb66f982b6cae3182fa27b4dd6c648b7410091e109b5298c21fe7611`
- web `La-Lucerna-VOL10-es-ja-web.pdf` 840,571 B
  `90397a1d0783162632e24d2f2f8b0378dc82a2bad0bcb9ad12e4d9adee832006`
- ABSTRACT `ABSTRACT.txt` 353 B
  `24879eec71021efa98db16b6a403a6fc828e8c86f2f37fa68c1853a6c93d6e41`

## Build / reproduce
- Sources: `content12/34/56/7/8.py`, `bslib4.py`, `svglib.py` (JP faces
  TTC index 0, kern-off measure, kinsoku), `run.py`, `render.py`, `dump_reg.py`.
- `tools/venv/bin/python run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW /
  HEAD TOO WIDE / box-title warnings, MODELO 83 words.
- Render under `tools/render.lock.d` (atomic mkdir, owner.txt marker verified,
  memory gate ≥500 MB: 1,656 / 1,831 / 2,079 MB available on three renders,
  own lock released each time): cards PNG 1950×2700; print flate q80 +
  font_dedup; web via webpdf + flate q80 (measured, see gates).
- Scratch: `hidden_files/w53/scratch-fanout-es-ja/` (logs, registry TSVs,
  freeze/occlusion JSON, QC crops in `qc/`, raw PDFs).

## Mechanical gates (all measured this build)
- freeze baseline core: 8/8 SVG byte-identical, core integrity unchanged.
- freeze diff core→edition: added CJK 3,179 chars = Japanese explanation
  layer; added Latin 157 strings adjudicated as run fragments/digits/reflow
  at CJK boundaries; source-level diff: every changed line in
  content*/bslib4 contains CJK (explanation layer only), Spanish core lines
  untouched.
- p8 compare: CLEAN, 150/150 noted both, missing=[], keydiff=[137,138]
  (reader-language translation keys; registry key diffs exactly 137/138/150).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 49 titles, 0 DEFECT (two initial overflows shortened:
  「数字で見る今週」→「数字」, 「若者のカレンダー」→「若者の予定」).
- spill_sweep: 38 boxes, 0 SPILL.
- style_check: badge mismatches none; P8 min font 10.12 pt; last P8 answer
  (150) baseline y=2424.92 px, footer rule y=2596, clearance 171.08 px.
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical (56,323 B); TO-FILL 11 in
  text/SVG/print/web; both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Serif/Sans CJK
  **JP only**, no SC/TC/KR.
- Render mean-abs-diff vs raw: print q80+dedup worst 0.000261 ≤ 0.0005;
  web q80 worst 0.000156 ≤ 0.0005 (q85 test 0.000023; q80 kept per brief).
- Kinsoku: 9 run-start hits, all mid-line run boundaries (x not at column
  left), no line-start violations. Non-euc_jp kanji: none. Gloss headwords
  29/29 present in core Spanish text. Dates/weekdays verified `date -d`
  Europe/Madrid (12-28 Mon, 12-30 Wed, 12-31 Thu, 01-01 Fri, 01-02 Sat,
  01-03 Sun, 01-05 Tue, 01-06 Wed, 01-07 Thu, 01-14 Thu, 2027-07-25 Sun).
- Seam check: Japanese↔Latin/digit joins enlarged (P1 bridge, P2 gloss,
  all P8 notes read on card); SVG coordinates confirm source-space advance
  present (e.g. 「— la campanada 」→「鐘」 gap ≈4 px at 20.5 pt), same tight
  quarter-space style as shipped W52 es-ja. No gluing, no excess spaces.
- All 8 cards viewed in full; 150 answers checked against stems/body/charts
  (registry keys identical to core except 137/138/150 reader-language).

## TO-FILL (11 markers, 5 groups, same order as core, nothing pre-written)
1. P1 body: campanadas TV audience/share — data 2027-01-01 to 01-02.
2. P3 body: Puerta Santa opening ceremony actuality — after 2026-12-31 11:30.
3. P3 body: New Year films' first-weekend box office — after 2027-01-03.
4. P4 body ×2 + sidebar ×2 + schedule table + table note (6 markers):
   San Silvestre results and LaLiga matchday 18 scores 2027-01-02/01-03.
5. P6 body + timeline (2 markers): December IPC adelantado — INE
   2026-12-30 09:00, label as estimate, final 2027-01-14.

## FIX log — proofread round 2 (4 adjudicated fixes, explanation layer only)
- note 43: 「主語が先、時刻は文末」→「主語が先、曜日は文末」
- note 133: 「時刻が先、動詞は2番目」→「曜日が先、動詞は2番目」
- note 135: 「時刻が先」→「曜日が先」
  (notes 45/80 keep correct clock-time 「時刻」; Spanish frozen layer untouched)
- note 148: `¿dónde está la plaza? 広場はどこですか` →
  `¿dónde está la Puerta del Sol? 太陽の門はどこですか`
  (in-map explanation-layer fix; core frozen, same precedent as es-de/it/nl/ru)
- Count-asserted replaces (each exactly 1) in content34.py/content8.py;
  full rebuild: run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE;
  dump_reg 150; export text (diff vs previous text.md = only the 4 notes);
  render under render.lock.d (MemAvailable 608 MB, own lock released):
  cards PNG, print flate q80 + font_dedup, webpdf + flate q80.
  Scratch: `hidden_files/w53/scratch-fix-es-ja/` (logs, qc/ crops, raw PDFs).
- Gates re-run: freeze baseline core 8/8 byte-identical, core integrity
  unchanged; freeze diff added CJK 3,181, added Latin 158 (explanation
  layer / run fragments); p8 compare CLEAN 150/150, missing=[],
  keydiff=[137,138]; occlusion selftest OK, 0 flags, NEW vs core 0;
  boxtitle 49 titles / 453 body lines, 0 DEFECT; spill 38 boxes, 0 SPILL
  (168 OBSERVE); style badges 141, mismatches none, P8 min font 10.12 pt;
  pdf_edge_scan 8 pages, 0 TOUCH / 0 NEAR; pdftotext print vs web
  byte-identical (56,338 B each), TO-FILL 11 in each; both PDFs 8 pages,
  1462.5x2025 pt; pdffonts JP CJK faces only.
- Render mean-abs-diff vs raw: print q80+dedup worst 0.000261 <= 0.0005;
  web q80 worst 0.000156 <= 0.0005.
- Seam crops at the 4 changed notes enlarged and viewed
  (`qc/note43.png`, `qc/note133-135.png`, `qc/note148.png`): clean,
  no gluing/overflow. Only p8 SVG changed vs previous build (p1-p7
  byte-identical). .text.md: no internal-semantics leak, standalone
  serif/sans lines 0. ABSTRACT unchanged.
- Not inserted, not published; independent proofreader decides.
