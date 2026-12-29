# WEEKLY-KIT — 2027-w01-ru-ko (VOL.11)

Builder self-check complete; **not FINAL** — independent proofreader decides.
Not inserted, not published, `index.json` untouched, no git operations.

## Spec
- Russian target text (frozen verbatim from `core-ru`), Korean explanation
  layer rewritten natively (해요체). Issue 2027-01-04–01-10, 8 pages, 150
  exercises (P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38;
  A2 41 / B1 84 / B2 25; types 빈칸 채우기 54, 선택 55, 짝짓기 20,
  문장 만들기 12, 바꿔 쓰기 4, 바꿔 말하기 4, 쓰기 1). P8 model 81 words;
  P8 answers minimum font 9.75 pt.
- Insert seed (for publisher, not inserted here): `exercises=150`;
  excerpt verbatim: «7 января — Рождество. В четверг страна встречает тихий праздник: без курантов в полночь, но с ёлкой, гостями и горячим чаем.»
- ABSTRACT: Korean single line, frame 「…을 소재로 한 연습 150문제,
  A2–B2 수준으로 러시아어 읽기를 배우는 한국어 독자를 위한 판」,
  no ASCII double quotes, 351 B.
- Trend pool: `hidden_files/w01/trend-ru.md` (core builder's, shared by
  all ru fan-outs). Images: same licensed files as core (P1 Red Square
  snow CC0, P2 Bolotnaya rink CC0, P7/P8 Bilibin Morozko PD); no new images.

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
- text `2027-w01-ru-ko.text.md` 66,521 B
  `922ee900aba44fce57c720abcff4d8f1c0a1bfe288b543af1fcbfb2a39fc0f13`
- print `Lucerna-VOL11-ru-ko.pdf` 601,841 B
  `a9e53ca2d920e640db373010db082dfcab52e9b731340a8d5b0f2ef14e64c37c`
- web `Lucerna-VOL11-ru-ko-web.pdf` 848,299 B
  `c4a6fc47724eeac98b3c346e4bfc6abef26b37dac69bbf98438100cb77734ce3`
- ABSTRACT `ABSTRACT.txt` 351 B
  `d7770469024e20d9fa1daca69f2ff29f9e0dd1f7da40aa1bbe56401965316b4a`

## Build / reproduce
- Sources: `content12/34/56/7/8.py`, `bslib4.py`, `svglib.py` (KR faces
  TTC index 1, Hangul eojeol wrap, D2 Hangul trailing-space advance
  inherited from core), `run.py`, `render.py`, `dump_reg.py`,
  `ru_textmd.py`, `check_core.py` (KR family check).
- Translation: count-asserted literal map, 305 entries / 537 replacements
  (`hidden_files/w01/scratch-fanout-ru-ko/map.json` + `apply_map.py`,
  two-phase verify-then-write; old-string list from the ru-ja fan-out of
  the same core, Korean written natively) + `fix1.py` (P6 box title
  사실인가 계획인가 → 사실/계획, boxtitle DEFECT fix).
- `tools/venv/bin/python run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW /
  HEAD TOO WIDE warnings, model 81 words.
- `tools/venv/bin/python dump_reg.py`; `tools/venv/bin/python
  ru_textmd.py . 2027-w01-ru-ko.text.md "VOL.11 · Russian text · Korean
  explanations"` (66,521 B, 150 exercises, 310 blocks).
- Render under `tools/render.lock.d` (atomic mkdir, owner.txt; claimed
  with 2,599 MB available after queue wait, tight 0.2 s polling; own
  lock released): `render.py` cards + raw print → `jpeg_passthrough.py`
  (A4×150 PPI cap, 4 images swapped) → `font_dedup.py` (3 KR families
  merged) = print PDF; `webpdf.py svg` → `flate_to_jpeg.py --quality 80`
  = web PDF. Scratch: `hidden_files/w01/scratch-fanout-ru-ko/` (map,
  build_map.py, fix1.py, pipeline.sh/log, gate logs, raw/slim PDFs,
  registry, core-copies).

## Mechanical gates (all measured this build, 2026-12-28)
- freeze baseline core: 8/8 SVG byte-identical, core integrity unchanged.
- freeze diff core→edition: added CJK 2,639 chars = Korean explanation
  layer (adjudicated per SOP for ko reader); added Latin 65 strings
  adjudicated as run fragments/reflow at Hangul boundaries (digits,
  quoted Russian headwords); Russian core text untouched (removed
  strings are the Russian explanation layer only).
- p8 extract 150/150; p8 compare CLEAN, 150/150 noted both, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit: selftest OK (6 planted classes), 0 flags, NEW vs core 0.
- boxtitle_check: 108 titles / 947 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal (initial 1 DEFECT title shortened, re-checked clean).
- spill_sweep: 34 boxes, 223 candidates, 0 SPILL, 223 OBSERVE.
- check_core: GOLDEN 8 all ×2, BAD 0, gloss fails 0, orphan line-starts
  [], same-baseline collisions 0, P8 svg text chars 7,424.
- pdftotext print vs web byte-identical (61,159 B each); TO-FILL 6 in
  text/SVG/print/web; both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Serif/Sans
  (Cyrillic) + Noto Serif/Sans CJK **KR only**, no SC/TC/JP; all
  emb/sub/uni yes.
- Render mean-abs-diff: web q80 vs raw worst 0.000318 at A4 scale
  (≤0.0005); print font_dedup step diff 0; print image downscale is the
  core A4×150 PPI recipe (555/269/555/395 px).
- Dates/weekdays verified `date -d` Europe/Moscow (01-04 Mon, 01-07 Thu,
  01-09 Sat, 01-10 Sun, 01-11 Mon, 01-14 Thu).
- All 8 cards viewed in full; 150 answers checked against stems/body/
  chart (registry n/page/level/key identical to core via p8 keydiff=[]).

## TO-FILL (6 markers, same order/text as core, nothing pre-written)
1. P2 official Moscow transport schedule night 6–7 Jan — before print.
2. P3 four films' box office 1–10 Jan — after 10 Jan.
3. P4 article: scores of matches 4–10 Jan — after matches.
4. P4 table: weather/ice 9–10 Jan.
5. P4 table: scores of matches 4–10 Jan.
6. P4 note: scores of matches 4–10 Jan — after matches.
