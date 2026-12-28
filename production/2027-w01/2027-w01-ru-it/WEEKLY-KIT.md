# WEEKLY-KIT — 2027-w01-ru-it

Edition: Russian target × Italian reader, VOL.11, week 4–10 January 2027
(Monday 4 – Sunday 10 January; weekdays verified with `date -d`:
4 Mon, 6 Wed, 7 Thu Рождество, 9 Sat, 10 Sun, 11 Mon, 14 Thu).
Slug `2027-w01-ru-it`. Built 2026-12-28 by the W01 fanout-ru-it builder.
No insert, no commit, no push, `index.json` untouched.

Excerpt seed (ru family): «7 января — Рождество. В четверг страна
встречает тихий праздник: без курантов в полночь, но с ёлкой, гостями
и горячим чаем.» (exercises=150).

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-ru/`
  (FINAL, proofread-round2-independent whole round zero issues).
  Core four SHA re-verified at start and end, all match assignment/KIT:
  text `4fc7d22514922f479907944b9b1c555e7cc1664b372f553e2cd55f0c134ccb4e`
  (71,519 B); print `f26197bddd3365b2829a295c77687dfc12c3ab772828a210b8bc378029b6f0bf`
  (523,744 B); web `33f85d54e39dcc9b4401203f67a16060cdf5b7eedbf62e5acdc3c34af43c6fc6`
  (564,865 B); ABSTRACT `0eae913327cd05e858044970aabf76bc4ca10c25483d3c6ce28479def400377b`
  (591 B).
- SOP, fan-out brief, core KIT read in full. References: W53 ru-it
  (Italian furniture, gloss prefix `Nota — `, type-name conventions,
  bilingual titles) and W01 ru-en sibling (map structure, NOTE_RIGHT).
  Furniture per tables.py (it × ru): badge short form
  `TESTI IN RUSSO　SPIEGAZIONI IN ITALIANO` (measured-width variant as
  W53), footer `Lucerna　SETTIMANALE RUSSO VOL.11　TESTI IN RUSSO
  SPIEGAZIONI IN ITALIANO`, page line `Pagina {n} di 8`, gloss prefix
  `Nota — `, P8 separators `— PAGINA {n} —`.
- Scratch: `hidden_files/w01/scratch-fanout-ru-it/` (gen_map.py,
  map.json, apply_map.py, render_chain.sh, gate logs, registry dump,
  freeze logs, raw PDFs, pdftotext outputs).
- Russian core layer unchanged: translation via map.json (278 entries,
  464 replacements, two-phase count-verified apply; two later
  length fixes also written back into gen_map.py). Registry keys vs
  core identical except #150 writing label
  `(открытое задание, образец ниже)` → `(compito aperto; modello qui sotto)`.
  TO-FILL markers: 6, preserved verbatim in core order, none filled.

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

    cd production/2027-w01/2027-w01-ru-it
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
    $PY ru_textmd.py . 2027-w01-ru-it.text.md "VOL.11 · Testi in russo · Spiegazioni in italiano"
    $PY ../../../tools/style_check.py Lucerna-VOL11-ru-it.pdf svg
    $PY ../../../tools/pdf_edge_scan.py .

Render under the shared render lock (atomic mkdir + owner.txt, only own
lock released; claimed 2026-12-28T13:45:29Z, MemAvailable 772 MB at
claim; a stale fr-de lock, owner pid dead >30 min, was cleared at
13:32Z during the wait): render.py (8 cards + raw print PDF) →
tools/jpeg_passthrough.py (A4 150 PPI cap) → tools/font_dedup.py
(print final 566,065 B) → tools/webpdf.py (web raw 1,373,073 B) →
tools/flate_to_jpeg.py --quality 80 (web final 591,680 B, 4 images
swapped). Full chain in scratch `render_chain.sh` / `render.log`.

## Counts (registry, verified)

- TOTAL exercises: **150**, numbering 1–150 continuous. By page
  10/18/18/18/18/18/12/38. By level A2 41 / B1 84 / B2 25.
- By type: Completa la frase 54, Scelta multipla 55, Abbinamento 20,
  Formare frasi 12, Trasformare frasi 4, Parafrasi 4, scrittura 1.
- Model text (P8 H): 81 words. Golden phrases: 8, each ×2, verbatim.

## Files — sizes and SHA-256

- Text `2027-w01-ru-it.text.md`: 67,581 B
  `468eafde9aeaf04865c2259fcf16419283d188747879c1ad71879609ae587c82`
  (150 exercises, 310 blocks)
- Print PDF `Lucerna-VOL11-ru-it.pdf`: 566,065 B, 8 pages
  `6d549a34b3b4f2cb55d34c4d66d73fa94d92630dab9318242384942d3f8c7308`
- Web PDF `Lucerna-VOL11-ru-it.web.pdf`: 591,680 B, 8 pages
  `b0ad3e1ac62f7d289e484a018a1453b75e11fb46a928cf0bb40e6d1957f66e38`
- ABSTRACT.txt: 489 B, Italian, one line, no ASCII double quotes
  `c3dc9bf8a463c13d3fdf4778688b5a58e94f4c3c7c53f3176759897f9e3f79bd`
- Cards (1950×2700 PNG): p1 1,358,900 B, p2 1,280,779 B, p3 1,146,315 B,
  p4 935,075 B, p5 1,085,369 B, p6 873,094 B, p7 1,323,736 B,
  p8 1,264,968 B. All 8 viewed: no overflow, overlap or footer
  collision; captions match images (St Basil's snow / Bolotnaya rink
  pavilion / Bilibin Morozko), credits retained.

## Gates (2026-12-28, final build)

- run.py: rc 0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE.
- check_core.py: golden 8 ×2, BAD 0, gloss fails 0, orphan line-starts
  [], same-baseline collisions 0, P8 svg text chars 8,980.
- occlusion_audit.py svg: selftest OK (6 planted classes fired),
  **0 flags** (after shortening the P1 word-box note, see proofread).
- boxtitle_check.py: 76 titles, 790 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep.py: 34 boxes, 173 candidates, **0 SPILL**, 173 OBSERVE.
- p8.py compare vs core: **CLEAN, missing=[] extra_count=0
  uncertain=[] keydiff=[]** (noted set 150 of 150 both).
- freeze.py baseline: **8/8 byte-identical**, core SVGs unchanged.
- freeze.py diff core-vs-edition: adjudicated PASS — added CJK only
  U+3000 separators (47 chars total, as W53 ru-it); added Latin 447
  strings are the Italian explanation layer.
- style_check.py: **rc=0**, 8 pages, paper #fbfaf6, CJK visible 0,
  badges 135 mismatch 0; font minima p1/p2/p7 11.62pt, p3–p6 12.75pt,
  p8 9.75pt.
- pdf_edge_scan.py: 8 pages, **0 TOUCH, 0 NEAR**.
- pdftotext: print = web byte-identical (61,617 B each, cmp clean).
- Render diff (72 dpi grey, mean abs) web raw vs flate q80: max page
  p1 0.000363 (≤ 0.0005); text layer byte-identical.
- pdffonts: print 53 subsets, web 58 subsets, all embedded/subset
  (Newsreader / Noto Sans / Noto Serif / UnifrakturMaguntia /
  NotoSansCJKsc / NotoSerifCJKsc; CJK SC only for U+3000 separators).
- P8 answer minimum font size: 9.75 pt.
- Footer `Pagina N di 8` ×8, `SETTIMANALE RUSSO VOL.11` ×8, TO-FILL ×6
  in extracted print text; no `Пояснение`. P1 badge
  `TESTI IN RUSSO　SPIEGAZIONI IN ITALIANO` visible. No internal
  semantics on reader surface (TO-FILL by design).

## Translation decisions

Italian natively (W53 ru-it conventions): gloss prefix `Nota — `;
type names (Completa la frase / Scelta multipla / Abbinamento /
Formare frasi / Trasformare frasi / Parafrasi / scrittura); instr
(Completa / Metti in ordine / Riscrivi / Parafrasa / Scrivi / Abbina
le date / Abbina le coppie / Abbina date ed eventi); registry notes
(`X = italiano`, verb forms `X → Y`, dates `7 gennaio`, Italian number
format 28.935 rubli); match-set notes (Italian/date headword, letter
kept); bilingual box/band titles with U+3000; bylines; captions +
credits; word-list definitions; error-clinic explanations; reader
disclosure in Italian (example letters kept Russian, labelled);
golden-sentence glosses (`Pagina N`); P8 writing bridge/model label,
answers head, `— PAGINA N —`; footer/page line per tables.py.
NOTE_RIGHT = RIGHT − 10 ported; _D5_READER = "latin"; text.md headings
Pagina/Risposte/Diagramma.

Kept Russian (byte-identical to core): masthead/banner, section heads,
band subtitles, articles, side-box bodies/titles, contents, TO-FILL
bodies, P7 language columns, golden quotes, model text, match-set
lefts/rights, stems and keys (except #150 label). Images as core:
P1/P2 Retired electrician CC0, P7/P8 Ivan Bilibin public domain
(Wikimedia Commons).

## TO-FILL ×6 (carried over verbatim, core order, none filled)

1. P2 official Moscow transport schedule night 6–7 Jan.
2. P3 four films' box office 1–10 Jan.
3. P4 scores of matches 4–10 Jan (article).
4. P4 table: weather/ice 9–10 Jan.
5. P4 table: scores of matches 4–10 Jan.
6. P4 note: scores of matches 4–10 Jan.

## Proofread record

- Builder self-check round 1: `proofread-round1.md` (full Italian layer
  read, 150 notes vs keys, weekdays/arithmetic re-checked, 8 cards
  viewed; one occlusion LINEX + caption length fixed before render).
  NOT independent, NOT FINAL — ready for independent proofread.
- No insert, commit or push; `index.json` untouched.
