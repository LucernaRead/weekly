# WEEKLY-KIT — 2026-w52-ru-it

Edition: Russian target × Italian reader, VOL.9, week 21–27 December 2026
(Monday 21 – Sunday 27 December; weekdays verified with `date -d`,
Europe/Moscow). Slug `2026-w52-ru-it`. Takeover build: the previous
builder was killed by a restart drain after the Italian layer, gates
and ABSTRACT were done but before rendering; this builder verified the
existing work, fixed four Italian items (below), re-ran every gate and
rendered.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ru/`
  (FINAL, proofread-round4-independent whole round zero issues).
  Core four SHA re-verified at takeover, all match core KIT:
  text `f8295e3261b1a7f9b5f3df1f1a9f317e4e00e6bd14e494b7bdcfdde1cc9e09f5`
  (74,591 B); print `4c965ecf258129daf4c1e80f4e26e9a53850d41f7a68c14021f1739b4a187ae2`
  (596,250 B); web `15ea7954970013a9504dcbd29ef151a4161aaeee9d3731d6084c3e4f2c666fba`
  (569,015 B); ABSTRACT `72a2bceb9ea8fed7e6fcf9909c3b4181a0bed7a4486941742bee148903c000dc`
  (700 B).
- SOP: `/home/hatch/workspace/weekly-direct/SOP.md` read in full;
  core KIT read in full; fan-out brief read in full.
- Scratch: `hidden_files/w52/scratch-fanout-ru-it/` (gen_map_it.py,
  map.json, apply_map.py, build logs, registry.txt, freeze logs,
  p8-extract/compare.json, occlusion/boxtitle/spill/check_core logs,
  render_all.sh/log, raw + q80/q85 PDFs, pdftotext outputs, diffs).
- Russian core layer frozen: source diff vs core confined to
  explanation-layer lines (content12/34/56/7/8, bslib4 NOTE_RIGHT +
  footer + gloss prefix, render.py naming; svglib.py/run.py identical).
  New Year countdown week as core: main tree decorated by 22 Dec,
  Kremlin children's tree 25 Dec, 28–30 Dec work/school days.
  TO-FILL markers: 19, preserved verbatim. Not published: no
  insert/commit/push, index.json untouched, weekly-direct untouched.

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

    cd production/2026-w52/2026-w52-ru-it
    $PY run.py                      # 8 SVGs, TOTAL 150, 0 warnings
    $PY dump_reg.py                 # registry
    $PY check_core.py .
    $PY ../../../tools/occlusion_audit.py svg
    $PY ../../../tools/boxtitle_check.py .
    $PY ../../../tools/spill_sweep.py .
    $PY ../../../tools/p8.py extract --p8 svg/p8-test.svg --total 150
    $PY ../../../tools/p8.py compare --core-p8 ../core-ru/svg/p8-test.svg \
        --edition-p8 svg/p8-test.svg --total 150
    $PY ../../../tools/freeze.py baseline --build . --core-svg svg --out <scratch>
    $PY ../../../tools/freeze.py diff --core-svg ../core-ru/svg --edition-svg svg
    $PY ru_textmd.py . 2026-w52-ru-it.text.md "VOL.9 · Russian text · Italian explanations"

Translation applied by the previous builder via scratch `map.json`
(286 entries, 471 replacements) + `apply_map.py` (two-phase
count-verified). Takeover fixes (script-applied, counts asserted):
P6 note `con il pesce rosso` → `con il salmone` (красная рыба; pesce
rosso is a goldfish); P1 note `dieci giorni a Capodanno` → `dieci
giorni prima di Capodanno`; P5 note `ритуал = ogni anno` → `ритуал =
un rito di ogni anno`; ABSTRACT rewritten with the 22 Dec main-tree
qualifier restored. Only the P8 SVG changed; all gates re-run green.

Render under the shared render lock (`tools/render.lock.d` atomic
mkdir + owner.txt, tight poll; claimed 2026-12-15T04:37:31Z,
MemAvailable 1,431,124 kB at claim, 1,444,796 kB before render.py,
1,003,012 kB before webpdf; only own lock released):
render.py (8 cards + print raw 2,509,512 B) → tools/webpdf.py (web
raw 1,299,131 B) → tools/flate_to_jpeg.py print q80, web q80 and q85.
Web q80 render diff p1 0.000533 > 0.0005 guide, so the final web PDF
is the **q85** version (max page diff 0.000190); q80 kept in scratch.

## Counts (registry, verified)

- TOTAL exercises: **150**. By page 10/18/18/18/18/18/12/38.
  By level A2 41 / B1 84 / B2 25.
- By type: Completamento di frasi 54, Scelta multipla 55, Abbinamento
  di parole 20, Costruzione di frasi 12, Riscrittura 4, Parafrasi 4,
  Tema 1.
- Model text (P8 H): 84 words.
- run.py: rc 0, zero FLOW OVERFLOW / HEAD TOO WIDE.

## Files — sizes and SHA-256

- Text `2026-w52-ru-it.text.md`: 70,894 B
  `e4f3bb7430aa0db7f2ac9b56b2c5678fb7d1061ab817b73d2df4fef9e46182ad`
  (150 exercises, 304 blocks)
- Print PDF `Lucerna-VOL9-ru-it.pdf`: 777,993 B, 8 pages
  `e5046b77b34548f998c17cf6f75bd9b02e6e2f9c4033e7a1eb4e9380f984c668`
  (raw 2,509,512 B → flate q80 777,993 B, 3 images swapped, < 1 MB)
- Web PDF `Lucerna-VOL9-ru-it.web.pdf`: 598,286 B, 8 pages
  `14e638fab8a6220fc901eb483dd71b5279f51e072946baf9f3ec8d2a5e3b0989`
  (raw webpdf 1,299,131 B → flate **q85** 598,286 B, 3 images swapped;
  q80 candidate 587,161 B rejected on p1 diff, see Gates)
- ABSTRACT.txt: 629 B, Italian, one line, no ASCII double quotes
  `12436fb040aaa55553cea367e555ee142df04d0ebb3938f97041fc429a61a250`
- SVGs: p1 `bc2f7110…c6a2a8`, p2 `e4523c4d…09aca`, p3 `4ae9e00e…0fb786a3`,
  p4 `94cd4e53…0cd86e91`, p5 `4ea6b2fe…dd649ff66d8`, p6 `f75b662b…451824f9a`,
  p7 `893aea5a…870010f3`, p8 `f5c2289c…f7d44063` (full hashes in
  scratch freeze-baseline.log).
- Cards (1950×2700 PNG): p1 1,433,067 B, p2 1,382,914 B, p3 1,176,240 B,
  p4 1,013,453 B, p5 1,139,721 B, p6 951,429 B, p7 1,321,276 B,
  p8 1,075,035 B. All 8 viewed: no overflow, overlap or footer collision.

## Gates (2026-12-14/15, final build)

- run.py: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
- check_core.py: golden 8 ×2 each (8th on P7 only, as core), BAD 0,
  gloss fails 0, orphan line-starts [], same-baseline collisions 0.
- occlusion_audit.py svg: selftest OK, **0 flags**.
- boxtitle_check.py: 80 titles, 805 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep.py: 39 boxes, 174 candidates, **0 SPILL**, 174 OBSERVE.
- p8.py extract: noted set **150 of 150**. p8.py compare vs core:
  **CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[]**
  (note-set equal, printed keys identical to core).
- freeze.py baseline (edition self-reproduction): **8/8 byte-identical**.
- freeze.py diff core-vs-edition: adjudicated PASS — added CJK is only
  U+3000 separators (51 chars total); added Latin 457 strings are the
  Italian explanation layer; removed strings are the Russian
  explanation layer and re-wrapped core lines.
- dump_cjk.py: 76 hit lines, CJK only U+3000. Cyrillic↔Latin direct
  junctions in SVG text: 0 (word-distance parity kept).
- pdftotext: print raw = print q80 = web raw = web q80 = web q85,
  byte-identical, 64,336 B each (text layer present).
- Render diff (72 dpi, mean abs): web raw vs flate q80 max p1 0.000533
  (above the 0.0005 guide) → final web is flate **q85**: p1 0.000190,
  p2 0.000051, p7 0.000116, others 0, max 0.000190, mean 0.000045
  (≤ 0.0005). Print raw vs flate q80 max p1 0.000192, mean 0.000040.
- pdffonts (web): Newsreader / Noto Sans / Noto Serif /
  UnifrakturMaguntia / NotoSansCJKSC / NotoSerifCJKSC subsets embedded
  (Cyrillic in Noto Serif/Sans, Latin in Newsreader/Noto Sans, CJK SC
  only for U+3000 separators — no reader-CJK layer in this edition).
- P8 answer minimum font size: 9.75 pt. Last printed answer (150.)
  baseline 1716.3 pt; footer rule 1947 pt; page height 2025 pt.
- Footer `Pagina N di 8` ×8, `SETTIMANALE RUSSO VOL.9` ×8, TO-FILL ×19
  in extracted print text; no `2026-w52` / `TODO` / `Пояснение` in
  reader text.

## Translation decisions

Italian explanation layer, native phrasing; shortened notes keep their
qualifiers (dates, prices, circa/più di, method labels); preposition +
article/partitive forms checked (dalle 9:00, fino al 10 gennaio, a
pagina 8, delle pagine 1–2, dell’anno, della torre, dei bambini).
Gloss prefix `Пояснение｜` → `Nota — `; exercise types Completamento di
frasi / Scelta multipla / Abbinamento di parole / Costruzione di frasi
/ Riscrittura / Parafrasi / Tema; instructions Completa / Forma la
frase / Riscrivi / Parafrasa / Collega le date/le coppie; registry
notes `headword = Italian`, verb forms `infinitive → form`, dates and
names in Italian form (Vologda, Grigorovič, Čeljabinsk, Maša, teatro
Bol’šoj, l’abete del Caucaso for пихта Нордмана, con il salmone for
красная рыба); bilingual band/box titles with U+3000 separator;
captions, word lists, P7 clinic notes/etymology/disclosure/golden
glosses (`Pagina N`), P8 answers furniture (`— PAGINA N —`), footer
(`Lucerna SETTIMANALE RUSSO VOL.9 TESTI IN RUSSO SPIEGAZIONI IN
ITALIANO`, `Pagina {n} di {total}`). NOTE_RIGHT = RIGHT − 10 ported.

Kept Russian (byte-identical to core): masthead and banner, section
heads, band subtitles, article paragraphs, side-box bodies and most
side-box titles, contents list, TO-FILL box bodies, P7 language-column
paragraphs and error-clinic correction lines, golden quotes, example
letters, model text, match-set lefts/rights, exercise stems and keys
(except the #150 writing label, translated).

## TO-FILL ×19 (carried over verbatim, none filled)

As core KIT list 1–19: main-tree decoration confirmation 22 Dec;
Moscow weather 21–27 Dec; tree-market opening day; GUM-rink holiday
prices; Nutcracker lowest regular price + auction results; Navka ice
show reviews/box office; «Ёлки 13» weeks 1–2 box office; «Зима в
Простоквашино» opening weekend; figure-skating nationals four
champions (article) + results table champion names ×4 + all
medallists; Grand Prix Final + Channel One Cup results; KHL scores
22 & 24 Dec (table and article) + standings; Dynamo–Spartak 15 Dec
score; Ded Moroz train exact stop times.

## Proofread record

- Builder self-check round 1: `proofread-round1.md` in this directory
  (full read of the Italian layer via source diffs + exported text,
  150 registry notes checked against keys, weekdays verified, 8 cards
  viewed). Four defects found and fixed before final render (above).
  NOT independent, NOT FINAL — ready for independent proofread.
- No insert, commit or push done by the builder; `index.json`
  untouched; weekly-direct untouched.
