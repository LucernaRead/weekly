# WEEKLY-KIT — 2026-w52-ru-es (VOL.9)

Fan-out edition: target Russian (ru), reader Spanish (es). Issue VOL.9,
week of 21–27 December 2026, 8 pages, 150 exercises
(A2 41 / B1 84 / B2 25; by page 10/18/18/18/18/18/12/38).
Russian core layer frozen from core-ru; explanation layer in native
Spanish. Built by predecessor, audited and finished by takeover builder
(predecessor killed by drain during render; see SYNC-LOG.md).

## Core (read-only, verified, not modified)

Core dir: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ru/`
Four SHA recomputed by takeover, match dispatch exactly:

- text `2026-w52-ru-core.text.md` 74,591 B
  `f8295e3261b1a7f9b5f3df1f1a9f317e4e00e6bd14e494b7bdcfdde1cc9e09f5`
- print `Lucerna-VOL9.pdf` 596,250 B
  `4c965ecf258129daf4c1e80f4e26e9a53850d41f7a68c14021f1739b4a187ae2`
- web `Lucerna-VOL9-web.pdf` 569,015 B
  `15ea7954970013a9504dcbd29ef151a4161aaeee9d3731d6084c3e4f2c666fba`
- ABSTRACT 700 B
  `72a2bceb9ea8fed7e6fcf9909c3b4181a0bed7a4486941742bee148903c000dc`

Contents, sources, image licences, W51 promises: see core KIT.
Images reused from core only (PD/CC0): redsquare_snow.jpg (CC0),
rink_bolotnaya.jpg (CC0), morozko.jpg (Bilibin 1932, PD), moth SVG.

## Translation conventions (explanation layer only)

- Badge pairing visible: masthead/footer "TEXTO EN RUSO /
  EXPLICACIONES EN ESPAÑOL", footer "SEMANARIO RUSO VOL.9 …
  Página N de 8" on all 8 pages.
- Russian frozen: articles, headlines, stems, options, keys, TO-FILL
  markers byte-identical; team/proper names keep Russian form in the
  core layer («Локомотив», «Спартак», «Динамо», ЦСКА, «Авангард»,
  «Трактор», «Нефтехимик», СКА). Spanish transliteration only inside
  Spanish notes («Lokomotiv» contra el CSKA, Cheliábinsk, Bolshói,
  Vólogda, Masha, Grigoróvich, Klin).
- Spanish number format in notes (1.200, 1.250, 1.300 rublos/unas);
  Russian keys keep core format (1 200). Deadline/modality semantics
  preserved (hasta el 10 de enero Q146; desde las 9:00 Q55;
  trasladaron el día libre Q111; first/tense wording kept in notes).
- P7 golden-phrase Spanish notes translate the core's Russian notes
  faithfully (related-fact notes by core design, e.g. «Главная ёлка
  будет стоять до 20 января» → "La decoración estará lista el 22 de
  diciembre", core note «Украшение закончат 22 декабря»).

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ru-es/`
(map.json + map_entries.py + apply_map.py, logs; takeover/ subdir with
takeover gate logs and render script)

    cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ru-es
    $PY run.py                       # 8 SVGs, TOTAL 150, 0 warnings
    $PY check_core.py .
    $PY ../../../tools/occlusion_audit.py svg
    $PY ../../../tools/boxtitle_check.py .
    $PY ../../../tools/spill_sweep.py .
    $PY ../../../tools/p8.py compare --core-p8 ../core-ru/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
    $PY ../../../tools/freeze.py diff --core-svg ../core-ru/svg --edition-svg svg
    $PY ru_textmd.py . 2026-w52-ru-es.text.md "VOL.9 · Russian text · Spanish explanations"

Render (shared render lock, atomic mkdir + owner.txt, available
memory ≥500 MB, own lock only, tight polling): render.py →
jpeg_passthrough print; webpdf.py → flate_to_jpeg web.
Web flate quality q85: q80 measured worst page p1 0.000533, above the
0.0005 render-diff guide, so q85 used per pre-authorization (shipped
q85 worst page p1 0.000190). Script: scratch takeover/render_takeover.py.

## Measurements / gates (takeover re-run, logs in scratch takeover/)

- run.py rc=0, TOTAL 150, FLOW OVERFLOW 0, HEAD TOO WIDE 0;
  rebuilt 8 SVGs byte-identical to predecessor's.
- check_core: golden 8×2, BAD 0, gloss fails 0, orphan line-starts [],
  same-baseline collisions 0.
- occlusion_audit svg: selftest OK, 0 flags.
- boxtitle_check: 92 titles, 854 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. text.md headings 96 = core 96 (box titles complete;
  95 content headings + title line).
- spill_sweep: 39 boxes, 198 candidates, 0 SPILL.
- p8.py compare: core 150 noted, edition 150 noted, CLEAN,
  missing=[] extra_count=0 keydiff=[] (note-set equal).
- freeze.py diff: added CJK only U+3000 ×62 (furniture separator);
  removed strings audited = explanation-layer fragments only;
  Russian core layer line-audit vs core text.md clean (495/889 lines
  byte-identical; diff lines are explanation layer only).
- Print PDF 8 pages, web PDF 8 pages (1462.5×2025 pt).
  pdftotext print = web byte-identical, 65,070 B each (text layer OK).
  TO-FILL markers in extracted text: 19.
- Render diff raw vs compressed (mean abs, 72 dpi): web q80 worst
  p1 0.000533 (>0.0005 guide) → q85 worst p1 0.000190, p2 0.000051,
  p7 0.000116, others 0; gate PASS. Print passthrough (A4 150 PPI
  cap, same method as core): worst p1 0.001573, mean 0.000422.
- P8 answer minimum font 9.75 pt; last answer baseline 1900.3 pt
  (118. B — 31 de diciembre); footer baseline 1968.0 pt;
  page height 2025 pt.
- pdffonts: Newsreader / Noto Sans / Noto Serif / UnifrakturMaguntia /
  NotoSansCJKSC embedded subsets.
- 8 cards viewed full-page: no overflow/overlap/footer invasion;
  badge/footer Spanish on all 8 pages.
- Weekdays date -d verified (21 Dec 2026 Mon … 25 Fri, 26 Sat,
  27 Sun, 30 Wed, 31 Thu, 10 Jan 2027 Sun, 11 Jan Mon, 6 Feb Sat).

## Final files (SHA-256, lowercase)

- `2026-w52-ru-es.text.md` 70,389 B
  `2ac14c5ac427f24d3bb5db46019bf5a83ff12a75a8b5dfa91b1cdbabdaaf3661`
- print `Lucerna-VOL9-ru-es.pdf` 601,333 B
  `4a718fcc064f1342a39f965d2fa87a8c244e12bb90bdb6b076dbc7a410885890`
- web `Lucerna-VOL9-ru-es.web.pdf` 599,612 B (flate q85, see above)
  `7d6e75de638df35cecd9a2b243f6463d546ecdda5b9281922918b325300c36c6`
- `ABSTRACT.txt` 619 B (Spanish, single line, no ASCII double quote)
  `b2951abcbfb8a6777be1027b6aeb6f32e23785ae95a4f9ca52ef84b6228684cb`

Plus content*.py/bslib4.py/svglib.py/render.py/run.py/ru_textmd.py
sources, assets/, svg/ (8), cards/ (8), SYNC-LOG.md,
proofread-round1.md.

## TO-FILL (19, carried verbatim from the core)

Same 19 markers, same positions as core-ru (P1 ×2, P2 ×2, P3 ×4,
P4 champions/medallists/KHL scores ×10, P5 train times ×1).
Fill before print per core KIT list; markers kept in Russian.

## Proofread

Builder self-check in `proofread-round1.md` (full read, 150 answers
re-derived). NOT independent, NOT FINAL — coordinator to assign an
independent proofreader. No insert/commit/push; weekly-direct and
index.json untouched.
