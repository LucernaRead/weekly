# WEEKLY-KIT — 2027-w01-ru-ja (VOL.11)

Builder self-check complete; **not FINAL** — independent proofreader decides.
Not inserted, not published, `index.json` untouched, no git operations.

## Spec
- Russian target text (frozen verbatim from `core-ru`), Japanese explanation
  layer rewritten natively. Issue 2027-01-04–01-10, 8 pages, 150 exercises
  (P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38;
  A2 41 / B1 84 / B2 25). P8 model text 81 words.
- Insert seed (for publisher, not inserted here): `exercises=150`;
  excerpt verbatim: «7 января — Рождество. В четверг страна встречает тихий праздник: без курантов в полночь, но с ёлкой, гостями и горячим чаем.»
- ABSTRACT: Japanese single line, frame 「今週の話題を素材にした150問の練習問題」,
  no ASCII double quotes, 669 B.

## Core (read-only) four SHA-256 — verified on disk 2026-12-28
- text `2027-w01-ru-core.text.md` 71,519 B
  `4fc7d22514922f479907944b9b1c555e7cc1664b372f553e2cd55f0c134ccb4e`
- print `Lucerna-VOL11.pdf` 523,744 B
  `f26197bddd3365b2829a295c77687dfc12c3ab772828a210b8bc378029b6f0bf`
- web `Lucerna-VOL11-web.pdf` 564,865 B
  `33f85d54e39dcc9b4401203f67a16060cdf5b7eedbf62e5acdc3c34af43c6fc6`
- ABSTRACT 591 B
  `0eae913327cd05e858044970aabf76bc4ca10c25483d3c6ce28479def400377b`

## This edition four SHA-256
- text `2027-w01-ru-ja.text.md` 66,805 B
  `35c87a3fb62f4d12fe1eb2eb07373ac9520cc025061ac14200968a542356d1ba`
- print `Lucerna-VOL11-ru-ja.pdf` 754,054 B
  `cabbb184791470f18c43c6bb858134a63c19d101163ce9bfb8a8a16f6bb528b9`
- web `Lucerna-VOL11-ru-ja-web.pdf` 976,970 B
  `5e700602996a47fd3204a17a88041b4ba48c7681c07018f9daf7210c531aefe4`
- ABSTRACT `ABSTRACT.txt` 669 B
  `9b9d052b016390c377a46e3db86403ba642a1c11bbdcc63ebd5ead2c6882d353`

## Build / reproduce
- Sources: `content12/34/56/7/8.py`, `bslib4.py`, `svglib.py` (JP faces
  TTC index 0, kinsoku wrap, D2 trailing-space advance), `run.py`,
  `render.py`, `dump_reg.py`, `ru_textmd.py`, `check_core.py`.
- Translation: count-asserted literal map, 304 entries
  (`hidden_files/w01/scratch-fanout-ru-ja/map.json` + `apply_map.py`,
  two-phase verify-then-write) + `fix1.py` (9 layout fixes: P1 note
  shortened off footer rule, 3 box titles shortened, P8 note heads
  given Russian head form so wrap cannot hide the note).
- `tools/venv/bin/python run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW /
  HEAD TOO WIDE warnings, model 81 words.
- Render under `tools/render.lock.d` (atomic mkdir, owner.txt; claimed
  with 2,607 MB available after queue wait; own lock released):
  `render.py` cards + raw print → `jpeg_passthrough.py` (A4×150 PPI cap,
  4 images swapped) → `font_dedup.py` (3 JP families merged) =
  print PDF; `webpdf.py svg` → `flate_to_jpeg.py --quality 80` = web PDF.
- Scratch: `hidden_files/w01/scratch-fanout-ru-ja/` (map, gate logs
  `*2.txt`, pipeline log, raw/slim PDFs, registry).

## Mechanical gates (all measured this build, 2026-12-28)
- freeze baseline core: 8/8 SVG byte-identical, core integrity unchanged.
- freeze diff core→edition: added CJK 3,149 chars = Japanese explanation
  layer; added Latin 71 strings adjudicated as run fragments/reflow at
  CJK boundaries; Russian core text untouched (removed strings are the
  Russian explanation layer only).
- p8 compare: CLEAN, 150/150 noted both, missing=[], keydiff=[].
- occlusion_audit: selftest OK, 0 flags (initial LINEX P1 + EDGE P3
  fixed by fix1.py, re-audited clean).
- boxtitle_check: 91 titles / 837 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal (initial 3 DEFECT titles shortened).
- spill_sweep: 34 boxes, 0 SPILL, 168 OBSERVE.
- check_core: GOLDEN 8 all ×2, BAD 0, gloss fails 0, same-baseline
  collisions 0; 14 orphan run-starts adjudicated mid-line run
  boundaries (x far from column lefts), no kinsoku line-start violations.
- pdftotext print vs web byte-identical (61,913 B each); TO-FILL 6 in
  text/SVG/print/web; both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Serif/Sans
  (Cyrillic) + Noto Serif/Sans CJK **JP only**, no SC/TC/KR.
- Render mean-abs-diff: web q80 vs raw worst 0.000356 at A4 scale
  (≤0.0005); print font_dedup step diff 0; print image downscale is the
  core A4×150 PPI recipe (555/269/555/395 px).
- P8 answers minimum font 9.75 pt.
- Dates/weekdays verified `date -d` Europe/Moscow (01-04 Mon, 01-07 Thu,
  01-09 Sat, 01-10 Sun, 01-11 Mon, 01-14 Thu).
- All 8 cards viewed in full; 150 answers checked against stems/body/
  chart (registry identical to core in n/page/level/key).

## TO-FILL (6 markers, same order/text as core, nothing pre-written)
1. P2 official Moscow transport schedule night 6–7 Jan — before print.
2. P3 four films' box office 1–10 Jan — after 10 Jan.
3. P4 article: scores of matches 4–10 Jan — after matches.
4. P4 table: weather/ice 9–10 Jan.
5. P4 table: scores of matches 4–10 Jan.
6. P4 note: scores of matches 4–10 Jan — after matches.
