# WEEKLY-KIT — 2026-w53-ru-es

Edition: Russian target × Spanish reader, VOL.10, week 28 December 2026 –
3 January 2027 (Monday 28 December – Sunday 3 January; weekdays verified
with `date -d`, Europe/Moscow). Slug `2026-w53-ru-es`. Exercises 150.
Excerpt (donor ru-en frontmatter, verbatim, for insert):
«В четверг, 31 декабря, Новый год придёт одиннадцать раз. Сначала полночь наступит на Камчатке. Последним Новый год встретит Калининград.»

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ru/`
  (FINAL, proofread-round4-independent whole round zero issues).
  Core four SHA re-verified at start, all match core KIT:
  text `9247978c0c68d25428da34af2b84ae7e1ce24beaa8c0e7c91e1b96da5296eaa8`
  (74,218 B); print `27be76c6e078778c0d7684f8e9e24b8c411d83faaf50d491a6fafb7b05c2b04c`
  (524,991 B); web `39fe1c4fb30581a121facf6b2aaf6e40aa38cb520f03ea34c65b5aa78914b79b`
  (566,176 B); ABSTRACT `49f7d5dda06a5423124f6a3bdc44353f5ba2094ce68059d7b0417e08759a92a3`
  (658 B).
- Reference: W52 ru-es furniture (badge/footer/type labels) and W53
  ru-en/ru-pt fan-out geometry (NOTE_RIGHT port, bilingual heads).
- SOP + fan-out brief read in full. Scratch:
  `hidden_files/w53/scratch-fanout-ru-es/` (map_entries.py, apply_map.py,
  apply.log, gate logs, registry.txt, render_chain.sh, raw PDFs,
  pdftotext outputs, seam_scan.py, qc/ zoom crops).
- Russian core layer frozen byte-identical: source diff vs core only
  explanation-layer/furniture lines (content12 140, content34 144,
  content56 170, content7 90, content8 110, bslib4 7, svglib 2
  [_D5_READER cjk→latin], render 4, ru_textmd 8 diff lines;
  run.py/dump_reg.py/check_core.py identical). Registry keys vs core
  identical except #150 writing label. Matching/cloze stems, lefts,
  rights and dates in stems kept Russian verbatim; source qualifier
  «По российским СМИ, декабрь 2026 г.» kept verbatim. TO-FILL markers:
  10, preserved verbatim. Not published: no insert/commit/push,
  index.json untouched.

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

    cd production/2026-w53/2026-w53-ru-es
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
    $PY ru_textmd.py . 2026-w53-ru-es.text.md "VOL.10 · Russian text · Spanish explanations"

Translation applied via scratch `map_entries.py` (301 entries) +
`apply_map.py` (two-phase: verify every [file, old, new, count]
sequentially on in-memory copies, abort writing nothing on any
mismatch, then write; note entries context-anchored so match lefts
and keys are never touched).

Render under the shared render lock (`tools/render.lock.d` atomic
mkdir + owner.txt read back, only own lock released; claimed
2026-12-22T14:33:30Z, MemAvailable 986,776 kB at claim):
render.py (8 cards + raw print PDF) → tools/jpeg_passthrough.py
(A4 150 PPI cap) → tools/font_dedup.py (print final 571,327 B) →
tools/webpdf.py (web raw 1,378,387 B) → tools/flate_to_jpeg.py
--quality 80 (web final 596,994 B).

## Counts (registry, verified)

- TOTAL exercises: **150**. By page 10/18/18/18/18/18/12/38.
  By level A2 41 / B1 84 / B2 25.
- By type: Completar 54, Opción múltiple 55, Emparejamiento 20,
  Frases 12, Transformación 4, Parafrasear 4, Redacción 1.
- Model text (P8 H): 89 words. Golden phrases 8, each ×2 (8th on
  P7 only, as core), verbatim with Spanish gloss + Página N source.
- run.py: rc 0, zero FLOW OVERFLOW / HEAD TOO WIDE.

## Files — sizes and SHA-256

- Text `2026-w53-ru-es.text.md`: 70,507 B
  `60287ce339740d0118422c2ca9417beb25e76dc31f88daaba4d8e3fe9281d60c`
  (150 exercises, 310 blocks; stems, golden sources, TOC page
  numbers present)
- Print PDF `Lucerna-VOL10-ru-es.pdf`: 571,327 B, 8 pages
  `f007137ecb23aa4cfde818952ae2aab27ab9aff6877617256faf6434d4735ce8`
- Web PDF `Lucerna-VOL10-ru-es.web.pdf`: 596,994 B, 8 pages
  `612e0eb35a8049fbe1688742d226fb790f2bbe8c46f3ee59d2bfd3f332f8a99b`
  (raw webpdf 1,378,387 B → flate q80 596,994 B, 4 images swapped)
- ABSTRACT.txt: 637 B, Spanish, one line, no ASCII double quotes,
  «150 ejercicios hechos a partir de los temas de esta semana»
  `c5cfd513644ebcea522f31d7e769f50bd3127f63d29abbfff995d80b651331b7`
- Cards: 8 PNGs viewed in full (p1–p8), no overflow, overlap or
  footer collision after fixes (see proofread-round1.md); zoom
  crops in scratch qc/ (qc-p1-top, qc-p2-wordbox, qc-p8-answers).

## Gates (2026-12-22, final build)

- run.py: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
- check_core.py: golden 8 ×2 each (8th P7 only, as core), BAD 0,
  gloss fails 0, orphan line-starts [], one same-baseline collision
  p1 y=1712 'полночь' vs '»' (as core; card viewed clean).
- occlusion_audit.py svg: selftest OK (6 planted classes fired),
  **0 flags**.
- boxtitle_check.py: 81 titles, 847 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- spill_sweep.py: 37 boxes, 188 candidates, **0 SPILL**, 188 OBSERVE.
- p8.py compare vs core: **CLEAN, missing=[] extra_count=0
  uncertain=[] keydiff=[]** (noted set 150 of 150 both).
- freeze.py baseline (edition self-reproduction): **8/8
  byte-identical**, core SVGs unchanged.
- freeze.py diff core-vs-edition: added CJK only U+3000 separators
  (47 chars total); added Latin 454 strings are the Spanish
  explanation layer; removed strings are the Russian explanation
  layer and re-wrapped core lines.
- Cyrillic seam scan, both directions, on rendered PDFs: pattern
  scan of pdftotext + text.md (space-before-punct / glued
  Latin↔Cyrillic / paren-space / comma- or period-glued) all 0
  except 2 frozen core `___ .` fill-blank stems (identical in
  core); geometry scan (PyMuPDF chars): 48 Cyrillic↔Latin space
  seams, gap min 2.369 pt, median 3.721 pt, max 4.696 pt, 0
  collapsed/glued flags, print and web identical. Zoom crops
  viewed (qc/).
- .text.md internal-semantics grep: word-boundary serif/sans,
  colour codes, font names (Newsreader/Noto/Unifraktur/CJK),
  `saved,`, `exercises so far`, `TOTAL exercises`, `MODEL words`,
  flow tag, SOP/proofread/lint/scratch/occlusion/freeze: 0 hits.
  TO-FILL ×10; `Пояснение` 0.
- pdftotext: print = web byte-identical (64,896 B each, cmp
  clean), unchanged by JPEG compression.
- Render diff (72 dpi grey, mean abs): web raw vs flate q80 max
  page p1 0.000363 (≤ 0.0005), p7 0.000344, others ≤0.000149.
- pdffonts: print 53 subsets, web 58 subsets, all embedded;
  Cyrillic in Noto Serif/Sans, Latin reader layer in
  Newsreader/Noto Sans, CJK SC only for U+3000 separators.
- P8 answer minimum font size: 9.75 pt. Last printed answer
  (150.) baseline y=1673.08 pt; footer rule 1947 pt; page
  height 2025 pt.
- Footer `Página N de 8` ×8, `SEMANARIO RUSO VOL.10` ×8,
  TO-FILL ×10 in extracted print text. P1 badge
  `TEXTO EN RUSO　EXPLICACIONES EN ESPAÑOL` on masthead strip.

## Translation decisions

Translated into native Spanish (W52 ru-es conventions): gloss
prefix `Пояснение｜` → `Nota — `; type labels Completar / Opción
múltiple / Emparejamiento / Frases / Transformación / Parafrasear /
Redacción; instr Completar / Frases / Transformación /
Parafrasear / Redacción / Une las fechas / Emparejamiento /
Une fechas y ciudades; registry notes (`X — definition` →
`X = español`; verb forms `X — Y` → `X → Y`; dates in notes
`31 декабря` → `31 de diciembre`; Spanish number format
28.935 rublos / 5,2 millones; transliteration in notes only:
Kamchatka, Kaliningrado, Vólogda, Yaroslavl, Novosibirsk, Masha,
Cheburashka, Abuelo del Frío); match-set notes (drop ` — `,
Spanish/date headword, keep letter); bilingual band/box titles
with U+3000 where width allows (three shortened after boxtitle
DEFECTs: SUMARIO, ERRORES, LA PALABRA); exercise-header
`Respuestas en la página 8` notes; bylines; captions + credits;
P2 word-list, P4 sports-word and P5 хочу/мечтаю/обещаю
definitions (headwords kept Russian); P6 calendar/chart
explanation lines; P7 error-clinic explanations, word verb line,
reader-letter disclosure, golden-sentence glosses (`Página N`);
P8 writing bridge/model label, answers head + right note,
`— PÁGINA N —` separators; footer and page line per tables.py;
text.md headings localised (Página/Respuestas/Diagrama).
NOTE_RIGHT = RIGHT − 10 ported from W52/W53 fan-out.
_D5_READER set to "latin".

Qualifiers preserved: `unos 5,2 millones` (Q65), `a partir de
los seis años` (Q30), `hasta el 27 de junio` / `hasta el 10 de
enero` (Q33/Q146), `más tarde de lo habitual` (P2 caption),
`un día de descanso trasladado`, `todavía no es un hecho`
(запланировано gloss), `Cifras federales fijadas por ley; las
pensiones no cambian en enero`, `Sin cartas reales: ejemplos de
la redacción. VOL.11.`, ABSTRACT `más de cinco millones`.

Kept Russian (byte-identical to core): masthead and banner,
section heads, band subtitles, article paragraphs, side-box
bodies and most side-box titles, contents list, TO-FILL box
bodies, P7 language-column paragraphs, golden quotes themselves,
example letters (labelled пример от редакции) + disclosure
retained, model text, match-set lefts and rights, exercise stems
and keys (except the #150 writing label, translated). Images as
core with credits retained: P1/P2 Retired electrician CC0
(Wikimedia Commons), P7/P8 Ivan Bilibin public domain
(Wikimedia Commons).

## TO-FILL ×10 (carried over verbatim, none filled)

As core KIT list 1–10: P2 Vologda 3 Jan festival place/time; P2
official Moscow transport schedule night 31 Dec–1 Jan; P2
«Ледовая Москва» final ticket prices; P3 four films' box office
1–3 Jan; P3 exact TV programme 31 Dec; P4 how many people ran
1 Jan; P4 table number of participants 1 Jan; P4 table scores
30 Dec and 3 Jan; P4 scores of matches 30 Dec and 3 Jan; P5
exact Ded Moroz train stop times this week.

## Proofread record

- Builder self-check round 1: `proofread-round1.md` in this
  directory (full read of the Spanish layer in text.md, 150
  registry notes checked against keys, weekdays verified, 8
  cards viewed, seam scans). Defects found and fixed before final
  render: P1 badge overlap, three bilingual box titles over
  width, P2 word-box spill, P7 disclosure line crossing the rule
  (clinic note shortened one line), Q1 note grammar. NOT
  independent, NOT FINAL — ready for independent proofread.
- No insert, commit or push done by the builder; `index.json`
  untouched.
