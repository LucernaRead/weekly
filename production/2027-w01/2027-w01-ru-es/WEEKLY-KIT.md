# WEEKLY-KIT — 2027-w01-ru-es

Edition: Russian target × Spanish reader, VOL.11, week 4–10 January 2027
(Monday 4 January – Sunday 10 January; weekdays verified with `date -d`,
Europe/Moscow). Slug `2027-w01-ru-es`. Exercises 150.
Excerpt (core P1 lead, first two sentences, verbatim, for insert):
«7 января — Рождество. В четверг страна встречает тихий праздник: без курантов в полночь, но с ёлкой, гостями и горячим чаем.»

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-ru/`
  (FINAL, proofread-round2-independent whole round zero issues).
  Core four SHA re-verified at start, all match core KIT and assignment:
  text `4fc7d22514922f479907944b9b1c555e7cc1664b372f553e2cd55f0c134ccb4e`
  (71,519 B); print `f26197bddd3365b2829a295c77687dfc12c3ab772828a210b8bc378029b6f0bf`
  (523,744 B); web `33f85d54e39dcc9b4401203f67a16060cdf5b7eedbf62e5acdc3c34af43c6fc6`
  (564,865 B); ABSTRACT `0eae913327cd05e858044970aabf76bc4ca10c25483d3c6ce28479def400377b`
  (591 B).
- Reference: W53 ru-es KIT/furniture (badge/footer/type labels,
  NOTE_RIGHT port, bilingual heads). Trend file `hidden_files/w01/trend-ru.md`
  already existed from the core builder; read, not overwritten.
- SOP + fan-out brief read in full. Scratch:
  `hidden_files/w01/scratch-fanout-ru-es/` (map_entries.py, apply_map.py,
  apply.log, gate logs, registry.txt, render_chain.sh, raw PDFs,
  pdftotext outputs, qc_scan.py/qc.log/seam.log, copied-core/).
- Russian core layer frozen: source diff vs core only
  explanation-layer/furniture lines (content12 142, content34 144,
  content56 170, content7 92, content8 110, bslib4 7, svglib 2
  [_D5_READER cjk→latin], render 4, ru_textmd 8 diff lines;
  run.py/dump_reg.py/check_core.py identical). Matching/cloze stems,
  lefts, rights and dates in stems kept Russian verbatim; source
  qualifier «По российским СМИ, январь 2027 г.» kept verbatim.
  TO-FILL markers: 6, preserved verbatim. Not published: no
  insert/commit/push, index.json untouched.

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

    cd production/2027-w01/2027-w01-ru-es
    $PY run.py                      # 8 SVGs, TOTAL 150, 0 warnings
    $PY dump_reg.py                 # registry
    $PY check_core.py .
    $PY ../../../tools/occlusion_audit.py svg
    $PY ../../../tools/boxtitle_check.py .
    $PY ../../../tools/spill_sweep.py .
    $PY ../../../tools/p8.py compare --core-p8 ../core-ru/svg/p8-test.svg \
        --edition-p8 svg/p8-test.svg --total 150
    $PY ../../../tools/freeze.py baseline --build . --core-svg svg --out <scratch>
    $PY ../../../tools/freeze.py diff --core-svg ../core-ru/svg --edition-svg svg
    $PY ru_textmd.py . 2027-w01-ru-es.text.md "VOL.11 · Russian text · Spanish explanations"

Translation applied via scratch `map_entries.py` (288 entries) +
`apply_map.py` (two-phase: verify every [file, old, new, count]
sequentially on in-memory copies, abort writing nothing on any
mismatch, then write; note entries context-anchored on note+stem so
match lefts and keys are never touched).

Render under the shared render lock (`tools/render.lock.d` atomic
mkdir + owner.txt read back, only own lock released; memory gate held
at 358 MB, claimed 2026-12-28T12:50:13Z with MemAvailable 2,254 MB):
render.py (8 cards + raw print PDF 3,233,168 B) →
tools/jpeg_passthrough.py (A4 150 PPI cap, slim 615,242 B) →
tools/font_dedup.py (print final 568,898 B) → tools/webpdf.py
(web raw 1,375,947 B) → tools/flate_to_jpeg.py --quality 80
(web final 594,554 B, 4 images swapped).

## Counts (registry, verified)

- TOTAL exercises: **150**. By page 10/18/18/18/18/18/12/38.
  By level A2 41 / B1 84 / B2 25.
- By type: Completar 54, Opción múltiple 55, Emparejamiento 20,
  Frases 12, Transformación 4, Parafrasear 4, Redacción 1.
- Model text (P8 H): 81 words. Golden phrases 8, each ×2 (8th on
  P7 only, as core), verbatim with Spanish gloss + Página N source.
- run.py: rc 0, zero FLOW OVERFLOW / HEAD TOO WIDE.

## Files — sizes and SHA-256

- Text `2027-w01-ru-es.text.md`: 67,601 B
  `7f908a9c3e8f56c7c460280c4199363b4488cbfdfc46b2bbf84d27ce9c044031`
  (150 exercises, 310 blocks; stems, golden sources, TOC page
  numbers present)
- Print PDF `Lucerna-VOL11-ru-es.pdf`: 568,898 B, 8 pages
  `52e4bf1a781dc15425c6c9ec3fd58565ad7cb5ea4ee5b8f3994d2fd381e5471b`
- Web PDF `Lucerna-VOL11-ru-es.web.pdf`: 594,554 B, 8 pages
  `593656cdfdaa4e27f103d064db501c5128fbd2ef17f1f43da2086375cfc16125`
  (raw webpdf 1,375,947 B → flate q80 594,554 B, 4 images swapped)
- ABSTRACT.txt: 587 B, Spanish, one line, no ASCII double quotes,
  «150 ejercicios hechos a partir de los temas de esta semana»
  `7ee32342b14df32eb3907c5382ab8128eeb1d31f45a8e6652b9623dd25dfd00e`
- Cards: 8 PNGs viewed in full (p1–p8), no overflow, overlap or
  footer collision after the one fix (see proofread-round1.md).

## Gates (2026-12-28, final build)

- run.py: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
- check_core.py: golden 8 ×2 each (8th P7 only, as core), BAD 0,
  gloss fails 0, orphan line-starts [], same-baseline collisions 0,
  P8 svg text chars 9046.
- occlusion_audit.py svg: selftest OK (6 planted classes fired),
  **0 flags** (first run 1 LINEX on P1 word box, fixed, rerun 0).
- boxtitle_check.py: 76 titles, 794 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- spill_sweep.py: 34 boxes, 171 candidates, **0 SPILL**, 171 OBSERVE.
- p8.py compare vs core: **CLEAN, missing=[] extra_count=0
  uncertain=[] keydiff=[]** (noted set 150 of 150 both).
- freeze.py baseline (edition self-reproduction): **8/8
  byte-identical**, core SVGs unchanged.
- freeze.py diff core-vs-edition: added CJK only U+3000 separators
  (47 chars total); added Latin 465 strings are the Spanish
  explanation layer; removed strings are the Russian explanation
  layer and re-wrapped core lines.
- Cyrillic seam scan, both directions, on rendered PDFs: pattern
  scan of pdftotext + text.md (space-before-punct / glued
  Latin↔Cyrillic / paren-space / comma-glued) all 0; geometry scan
  (PyMuPDF chars): 46 Cyrillic↔Latin space seams, gap min 2.340 pt,
  median 3.705 pt, max 4.392 pt, 0 collapsed/glued flags, print
  and web identical.
- .text.md internal-semantics grep: word-boundary serif/sans,
  colour codes, font names (Newsreader/Noto/Unifraktur/CJK),
  `saved,`, `exercises so far`, `TOTAL exercises`, `MODEL words`,
  flow tag, SOP/proofread/lint/scratch/occlusion/freeze: 0 hits.
  TO-FILL ×6; `Пояснение` 0.
- pdftotext: print = web byte-identical (61,892 B each, cmp
  clean), unchanged by JPEG compression.
- Render diff (72 dpi grey, mean abs): web raw vs flate q80 max
  page p1 0.000363 (≤ 0.0005), p7 0.000344, p8 0.000149,
  p2 0.000135, others 0.
- pdffonts: print 53 subsets, web 58 subsets, all embedded;
  Cyrillic in Noto Serif/Sans, Latin reader layer in
  Newsreader/Noto Sans, CJK SC only for U+3000 separators.
- P8 answer minimum font size: 9.75 pt. Last printed answer
  (150.) bbox y 1661.86–1675.87 pt; footer rule 1947 pt; page
  height 2025 pt.
- Footer `Página N de 8` ×8, `SEMANARIO RUSO VOL.11` ×8,
  TO-FILL ×6 in extracted print text. P1 badge
  `TEXTO EN RUSO　EXPLICACIONES EN ESPAÑOL` on masthead strip.

## Translation decisions

Translated into native Spanish (W53 ru-es conventions): gloss
prefix `Пояснение｜` → `Nota — `; type labels Completar / Opción
múltiple / Emparejamiento / Frases / Transformación / Parafrasear /
Redacción; instr Completar / Frases / Transformación /
Parafrasear / Redacción / Une las fechas / Emparejamiento /
Une fechas y acontecimientos; registry notes (`X — definition` →
`X = español`; verb forms `X — Y` → `X → Y`; dates in notes
`7 января` → `7 de enero`; Spanish number format 28.935 rublos;
transliteration in notes only: Vólogda, Masha, Cheburashka);
match-set notes (drop ` — `, Spanish/date headword, keep letter);
bilingual band/box titles with U+3000 where width allows;
exercise-header `Respuestas en la página 8` notes; bylines;
captions + credits; P2 word-list, P4 sports-word and P5
хочу/мечтаю/обещаю definitions (headwords kept Russian); P6
calendar/chart explanation lines; P7 error-clinic explanations,
word-box line, reader-letter disclosure, golden-sentence glosses
(`Página N`); P8 writing bridge/model label, answers head + right
note, `— PÁGINA N —` separators; footer and page line per
tables.py furniture pattern (VOL.11); text.md headings localised
(Página/Respuestas/Diagrama). NOTE_RIGHT = RIGHT − 10 ported from
W52/W53 fan-out. _D5_READER set to "latin".

Qualifiers preserved: `a partir de los seis años` (Q30),
`desde 350 rublos` (Q49/Q53), `hasta las 03:00` (Q52),
`hasta el 10 de enero` (Q146), `todavía no es un hecho`
(запланировано gloss), `Cifras federales fijadas por ley; las
pensiones no cambian en enero`, `Sin cartas ni redacciones
reales: ejemplos de la redacción. VOL.12.`

Kept Russian (byte-identical to core): masthead and banner,
section heads, band subtitles, article paragraphs, side-box
bodies and most side-box titles, contents list, TO-FILL box
bodies, P7 language-column paragraphs, golden quotes themselves,
example letters (labelled пример от редакции) + disclosure
retained in Spanish, model text, match-set lefts and rights,
exercise stems and keys (except the #150 writing label,
translated). Images as core with credits retained: P1/P2 Retired
electrician CC0 (Wikimedia Commons), P7/P8 Ivan Bilibin public
domain (Wikimedia Commons).

## TO-FILL ×6 (carried over verbatim, none filled)

As core KIT list 1–6: P2 official Moscow transport schedule night
6–7 Jan; P3 four films' box office 1–10 Jan; P4 scores of
matches 4–10 Jan (article); P4 table weather/ice 9–10 Jan; P4
table scores of matches 4–10 Jan; P4 note scores of matches
4–10 Jan.

## Proofread record

- Builder self-check round 1: `proofread-round1.md` in this
  directory (full read of the Spanish layer in text.md, 150
  registry notes checked against keys, weekdays verified, 8
  cards viewed, seam scans). Defect found and fixed before final
  render: P1 word-box note wrapped onto the rule (LINEX),
  shortened to one line. NOT independent, NOT FINAL — ready for
  independent proofread.
- No insert, commit or push done by the builder; `index.json`
  untouched.
