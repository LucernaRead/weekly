# WEEKLY-KIT — 2026-w52-ru-fr (VOL.9)

Fan-out edition: target Russian (ru), reader French (fr). Issue VOL.9,
week of 21–27 December 2026, 8 pages, 150 exercises
(A2 41 / B1 84 / B2 25; by page 10/18/18/18/18/18/12/38).
Russian core layer frozen from core-ru; explanation layer in native
French. Built by predecessor, audited and finished by takeover builder
(predecessor killed by restart drain; see SYNC-LOG.md).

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

- Badge pairing visible: masthead/footer "TEXTES EN RUSSE /
  EXPLICATIONS EN FRANÇAIS", footer "HEBDOMADAIRE RUSSE VOL.9 …
  Page N sur 8" on all 8 pages.
- Russian frozen: articles, headlines, stems, options, keys, TO-FILL
  markers byte-identical; team/proper names keep Russian form in the
  core layer («Локомотив», «Спартак», «Динамо», ЦСКА, «Авангард»,
  «Трактор», «Нефтехимик», СКА — no same-string mistranslation).
  French transliteration only inside French notes (Lokomotiv — CSKA,
  Tcheliabinsk, Bolchoï, Vologda, Macha, Grigorovitch, Bilibine,
  Kline for Клин, traditional French spelling).
- French number format (1 200, 1 250, 5 000); deadline/modality
  semantics preserved (jusqu’au 10 janvier inclus; à partir de 9 h;
  jour de repos déplacé). Cyrillic↔Latin gaps positive throughout
  (checked on all 8 cards).
- P7 golden-phrase French notes translate the core's Russian notes
  faithfully (related-fact notes by core design, e.g. «Главная ёлка
  будет стоять до 20 января» → "La décoration se termine le
  22 décembre", core note «Украшение закончат 22 декабря»).

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ru-fr/`
(map.json + gen_map.py + apply_map.py, logs, raw PDFs)

    cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ru-fr
    $PY run.py                       # 8 SVGs, TOTAL 150, 0 warnings
    $PY check_core.py .
    $PY ../../../tools/occlusion_audit.py svg
    $PY ../../../tools/boxtitle_check.py .
    $PY ../../../tools/spill_sweep.py .
    $PY ../../../tools/p8.py compare --core-p8 ../core-ru/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
    $PY ../../../tools/freeze.py diff --core-svg ../core-ru/svg --edition-svg svg
    $PY ru_textmd.py . 2026-w52-ru-fr.text.md "VOL.9 · Russian text · French explanations"

Render (shared render lock, atomic mkdir + owner.txt, available
memory ≥500 MB, own lock only): run.py → render.py (8 cards +
print raw) → flate_to_jpeg q80 print; webpdf.py → flate_to_jpeg
q85 web (q85 retained from predecessor measurement; re-measured
worst page 0.000190 on the fix re-render, see below).

## Measurements / gates (takeover re-run, logs in scratch *-takeover.log)

- run.py rc=0, TOTAL 150, FLOW OVERFLOW 0, HEAD TOO WIDE 0;
  rebuilt 8 SVGs byte-identical to predecessor's.
- check_core: golden 8×2, BAD 0, gloss fails 0, orphan line-starts [],
  same-baseline collisions 0.
- occlusion_audit svg: selftest OK, 0 flags.
- boxtitle_check: 80 titles, 807 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. text.md headings 95 = core 95.
- spill_sweep: 39 boxes, 173 candidates, 0 SPILL.
- p8.py compare: core 150 noted, edition 150 noted, CLEAN,
  missing=[] extra_count=0 keydiff=[] (note-set equal).
- freeze.py diff: added CJK only U+3000 ×51 (furniture separator);
  removed strings audited = explanation-layer fragments only;
  Russian core layer line-audit vs core text.md clean.
- Print PDF 8 pages, web PDF 8 pages (1462.5×2025 pt).
  pdftotext print = web byte-identical, 64,662 B each (text layer OK;
  re-measured on fix re-render 2026-12-14).
- Render diff raw vs compressed (mean abs, 72 dpi, re-measured on
  fix re-render): print q80 worst p1 0.000192; web q85 worst p1
  0.000190; gate 0.0005 PASS both.
- P8 answer minimum font 9.75 pt; last answer baseline 1908.0 pt;
  footer baseline 1968.0 pt; page height 2025 pt.
- pdffonts: Newsreader / Noto Sans / Noto Serif / UnifrakturMaguntia /
  NotoSansCJKSC embedded subsets.
- 8 cards viewed full-page: no overflow/overlap/footer invasion.
- Weekdays date -d verified (21 Dec 2026 Mon … 11 Jan 2027 Mon).
- Fix re-render 2026-12-14 (proofread-round2 blocking defect):
  print PDF, web PDF and 8 cards re-rendered clean from current
  source under the render lock (claimed 22:31:28Z, released
  22:39:00Z, own lock only; MemAvailable ≥867 MB at each step).
  Short byline «Rédaction de Lucerna　Niveau : …» now on p1/2/3/5/6
  («Rédaction sportive … B1» p4), identical print/web per page;
  long form «De la rédaction … Niveau de lecture» absent (0 hits).
  Gates re-run on the re-render: occlusion 0 flags, boxtitle
  0 DEFECT/0 OBSERVE, spill 0 SPILL (39 boxes), p8 compare CLEAN
  keydiff=[] 150/150, 8 cards viewed full-page. See FIX-log.md.

## Final files (SHA-256, lowercase)

- `2026-w52-ru-fr.text.md` 69,674 B
  `c7433b618c7ee01c7fca08e9f16b35cddf1c33bd14be2f84e243496dfe564f3a`
- print `Lucerna-VOL9-ru-fr.pdf` 779,075 B
  `95caef36ce089124ec2903f145c79ac878fa70a52ab1ef1e50152893ad8f00ae`
- web `Lucerna-VOL9-ru-fr.web.pdf` 599,439 B
  `5398d4787678c0c02db1c5469fc69296c6bba070f3968bc2d78c22b72ec468ae`
- `ABSTRACT.txt` 598 B (French, single line, no ASCII double quote)
  `ffe95888893cc162b825affd64aac5e343232dcf3d0252dd1f58165e33ad5317`

Plus content*.py/bslib4.py/svglib.py/render.py/run.py/ru_textmd.py
sources, assets/, svg/ (8), cards/ (8), SYNC-LOG.md,
proofread-round1.md.

## TO-FILL (19, carried verbatim from the core)

Same 19 markers, same positions as core-ru (P1 ×2, P2 ×2, P3 ×4,
P4 champions/medallists/KHL scores ×10, P5 train times ×1).
Fill before print per core KIT list; markers kept in Russian.

## Proofread

Builder self-check in `proofread-round1.md`; independent
`proofread-round2.md` found one blocking defect (stale PDFs/cards,
byline), fixed by clean re-render 2026-12-14 (FIX-log.md). NOT
FINAL — a fresh full independent proofread round is still required.
No insert/commit/push; weekly-direct and index.json untouched.
