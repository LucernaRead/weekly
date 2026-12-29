# WEEKLY-KIT — 2027-w01-ru-pt

Edition: Russian target × Portuguese reader, VOL.11, week 4–10 January 2027
(Monday 4 January – Sunday 10 January; weekdays verified with `date -d`,
Europe/Moscow: 4 Mon, 7 Thu Рождество, 9 Sat, 10 Sun, 11 Mon, 14 Thu).
Slug `2027-w01-ru-pt`. Exercises 150. Excerpt (core P1 lead, first two
sentences, verbatim, for insert):
«7 января — Рождество. В четверг страна встречает тихий праздник: без курантов в полночь, но с ёлкой, гостями и горячим чаем.»

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-ru/`
  (FINAL, proofread-round2-independent whole round zero issues).
  Core four SHA re-verified at start, all match core KIT and assignment:
  text `4fc7d22514922f479907944b9b1c555e7cc1664b372f553e2cd55f0c134ccb4e`
  (71,519 B); print `f26197bddd3365b2829a295c77687dfc12c3ab772828a210b8bc378029b6f0bf`
  (523,744 B); web `33f85d54e39dcc9b4401203f67a16060cdf5b7eedbf62e5acdc3c34af43c6fc6`
  (564,865 B); ABSTRACT `0eae913327cd05e858044970aabf76bc4ca10c25483d3c6ce28479def400377b`
  (591 B). TO-FILL ×6 by design, carried verbatim.
- Reference: 2027-w01-ru-de (explanation-layer inventory/map order,
  NOTE_RIGHT, bilingual heads) + Portuguese furniture precedent from
  2027-w01-es-pt/de-pt (SEMANÁRIO … TEXTOS EM … EXPLICAÇÕES EM
  PORTUGUÊS, Página N de 8). Trend file `hidden_files/w01/trend-ru.md`
  already existed from the core builder; not overwritten.
- SOP + fan-out brief read in full. Scratch:
  `hidden_files/w01/scratch-fanout-ru-pt/` (gen_map_pt.py, map.json,
  apply_map.py, fix1.py, gate logs, registry.txt, render_chain.sh,
  raw PDFs, copied-core/).
- Russian core layer frozen: source diff vs core only
  explanation-layer/furniture lines (content12 144, content34 144,
  content56 172, content7 90, content8 110, bslib4 8, svglib 2
  [_D5_READER cjk→latin], render 4, ru_textmd 8 diff lines;
  run.py/dump_reg.py/check_core.py identical). Matching/cloze stems,
  lefts, rights and dates in stems kept Russian verbatim.

## Build / reproduce

```
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
$PY run.py                      # 8 SVGs, TOTAL 150, 0 warnings
$PY dump_reg.py                 # registry
$PY check_core.py .
$PY ../../../tools/occlusion_audit.py svg
$PY ../../../tools/boxtitle_check.py .
$PY ../../../tools/spill_sweep.py .
$PY ../../../tools/p8.py compare --core-p8 ../core-ru/svg/p8-test.svg \
    --edition-p8 svg/p8-test.svg --total 150
$PY ../../../tools/freeze.py baseline --build . --core-svg svg --out <scratch>/freeze-base
$PY ../../../tools/freeze.py diff --core-svg ../core-ru/svg --edition-svg svg
$PY ru_textmd.py . 2027-w01-ru-pt.text.md "VOL.11 · Russian text · Portuguese explanations"
# render only under shared render lock + MemAvailable >= 500 MB (render_chain.sh):
$PY render.py                   # 8 cards + raw print PDF
$PY ../../../tools/jpeg_passthrough.py <raw-print> . <slim>
$PY ../../../tools/font_dedup.py <slim> Lucerna-VOL11-ru-pt.pdf
$PY ../../../tools/webpdf.py svg <web-raw>
$PY ../../../tools/flate_to_jpeg.py --quality 80 <web-raw> Lucerna-VOL11-ru-pt.web.pdf
```

Translation applied via scratch `gen_map_pt.py` (278 entries, 485
replacements; Portuguese written natively against the Russian
explanation layer, inventory/order from ru-de) + `apply_map.py`
(two-phase: verify every [file, old, new, count] sequentially on
in-memory copies, abort writing nothing on any mismatch, then write),
then `fix1.py` self-check fixes (bilingual box titles that overflowed
dropped to the Russian core title or shortened — В ЭТОМ НОМЕРЕ SUMÁRIO;
P1 word-box note shortened after occlusion LINEX; P8 answer notes
shortened/abbreviated so the Morozko image fits, caption/credit
shortened; fix1.py is idempotent and part of the chain).

Render under the shared render lock (`tools/render.lock.d` atomic
mkdir + owner.txt read back, only own lock released; claimed
2026-12-28T18:01:10Z with MemAvailable 1,706,980 kB): render.py
(8 cards + raw print PDF 3,236,079 B) → tools/jpeg_passthrough.py
(slim 618,153 B) → tools/font_dedup.py (print final 571,806 B) →
tools/webpdf.py (web raw 1,378,911 B) → tools/flate_to_jpeg.py
(web final 636,936 B). Web JPEG quality 90 instead of 80: q80 render
diff max 0.000533 exceeded the ≤0.0005 gate, q90 max 0.000308, text
layer byte-identical either way (same adjudication as other editions).

## Counts (registry, verified)

- TOTAL exercises: **150**. By page 10/18/18/18/18/18/12/38.
  By level A2 41 / B1 84 / B2 25.
- By type: Completar 54, Escolher 55, Ligar 20, Formar frases 12,
  Reescrever 4, Parafrasear 4, Redação 1.
- Model text (P8 H): 81 words. Golden phrases 8, each ×2 (8th on
  P7 only, as core), verbatim with Portuguese gloss + Página N source.
- run.py: rc 0, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
  P8 keys end col 3 y 2231.27, Morozko image ends 2552.72 (< 2560).

## Files — sizes and SHA-256

- Text `2027-w01-ru-pt.text.md`: 67,045 B
  `f831045e44a8b728d3ad630e281db882aece1e957ad5b3f64fa9198f440e74f0`
  (150 exercises, 310 blocks)
- Print PDF `Lucerna-VOL11-ru-pt.pdf`: 571,806 B, 8 pages
  `1ef6fe3a0d6b44d484dfcffc39d7e4d09fda7b8728098da7a440dc3040b344e6`
- Web PDF `Lucerna-VOL11-ru-pt.web.pdf`: 636,936 B, 8 pages
  `ef695c4e441d5f0f74c34fa00405d1962944a184bf9e603d73ede8cb060df515`
  (raw webpdf 1,378,911 B → flate q90 636,936 B)
- ABSTRACT.txt: 491 B, Portuguese, one line, no ASCII double quotes,
  «150 exercícios feitos a partir dos temas desta semana»
  `71d92441139f842affada17212575ac64897a03eac5d206bb7315a59cb6f57c0`
- Cards: 8 PNGs viewed in full (p1–p8), no overflow, overlap or
  footer collision after the fixes (see proofread-round1.md).

## Gates (2026-12-28, final build)

- run.py: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
- check_core.py: golden 8 ×2 each (8th P7 only, as core), BAD 0,
  gloss fails 0, orphan line-starts [], same-baseline collisions 0,
  P8 svg text chars 8906.
- occlusion_audit.py svg: selftest OK (6 planted classes fired),
  **0 flags** (first run 1 LINEX on P1 word box, fixed, rerun 0).
- boxtitle_check.py: 80 titles, 792 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal (first run 5 DEFECT bilingual titles, fixed).
- spill_sweep.py: 34 boxes, 170 candidates, **0 SPILL**, 170 OBSERVE.
- p8.py compare vs core: **CLEAN, missing=[] extra_count=0
  uncertain=[] keydiff=[]** (noted set 150 of 150 both).
- freeze.py baseline (edition self-reproduction): **8/8
  byte-identical**.
- freeze.py diff core-vs-edition: added CJK only U+3000 separators
  (51 chars total); added Latin 436 strings are the Portuguese
  explanation layer; removed strings are the Russian explanation
  layer and re-wrapped core lines.
- pdftotext print vs web: byte-identical, 61,809 B each; flate text
  byte-identical to web-raw; web render diff vs raw (72 dpi mean
  abs) max 0.000308 at q90 (q80 was 0.000533, over gate).
- Both PDFs 8 pages, 1462.5×2025 pt; pdffonts print 53 subsets,
  web 58 subsets (Newsreader, Noto Sans, Noto Serif, CJK SC subsets,
  UnifrakturMaguntia, all embedded). P8 minimum font 9.75 pt.
- Cyrillic↔Latin seam scan on pdftotext: glued Lat-Cyr 0, Cyr-Lat 0,
  paren-space 0; space-before-punct 4, all cloze blanks «___ .»
  from the core.

## TO-FILL (6, carried verbatim from core, by design)

1. P2 official Moscow transport schedule night 6–7 Jan.
2. P3 four films' box office 1–10 Jan.
3. P4 scores of matches 4–10 Jan (article).
4. P4 table: weather/ice 9–10 Jan.
5. P4 table: scores of matches 4–10 Jan.
6. P4 note: scores of matches 4–10 Jan.

## Proofread record

- Builder self-check: `proofread-round1.md` (not independent, not FINAL).
- A fresh independent proofread round with zero findings is still
  required (SOP §8) before insert. Not published: no insert/commit/
  push, index.json untouched.
