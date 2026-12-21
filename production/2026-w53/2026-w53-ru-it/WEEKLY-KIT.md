# WEEKLY-KIT — 2026-w53-ru-it

Edition: Russian target × Italian reader, VOL.10, week 28 December 2026 –
3 January 2027 (Monday 28 December – Sunday 3 January; weekdays verified
with `date -d`, Europe/Moscow: 28 Mon, 29 Tue, 30 Wed, 31 Thu Dec 2026;
1 Fri, 2 Sat, 3 Sun, 4 Mon, 7 Thu, 9 Sat, 10 Sun, 11 Mon, 14 Thu Jan
2027). Slug `2026-w53-ru-it`. Built 2026-12-21 by the W53 fanout-ru-it
builder. No insert, no commit, no push, `index.json` untouched.

Excerpt seed (ru family, fixed, exercises=150): «В четверг, 31 декабря,
Новый год придёт одиннадцать раз. Сначала полночь наступит на Камчатке.
Последним Новый год встретит Калининград.»

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ru/`
  (FINAL, proofread-round4-independent whole round zero issues).
  Core four SHA re-verified at start and at end, all match core KIT:
  text `9247978c0c68d25428da34af2b84ae7e1ce24beaa8c0e7c91e1b96da5296eaa8`
  (74,218 B); print `27be76c6e078778c0d7684f8e9e24b8c411d83faaf50d491a6fafb7b05c2b04c`
  (524,991 B); web `39fe1c4fb30581a121facf6b2aaf6e40aa38cb520f03ea34c65b5aa78914b79b`
  (566,176 B); ABSTRACT `49f7d5dda06a5423124f6a3bdc44353f5ba2094ce68059d7b0417e08759a92a3`
  (658 B).
- SOP `/home/hatch/workspace/weekly-direct/SOP.md`, fan-out brief and
  core KIT read in full. References: W53 ru-en (same family; explanation
  layer scope, NOTE_RIGHT port, bilingual titles) and W53 es-it / de-it
  (Italian furniture, gloss prefix `Nota — `, type-name conventions).
  Furniture checked with `tools/tables.py furniture it --target ru
  --week 2026-w53`: badge `TESTI IN RUSSO　SPIEGAZIONI IN ITALIANO —
  L'EDIZIONE PER I LETTORI ITALIANI` (masthead uses the short form
  `TESTI IN RUSSO　SPIEGAZIONI IN ITALIANO`, measured-width variant as
  in ru-en), footer `Lucerna　SETTIMANALE RUSSO VOL.10　TESTI IN RUSSO
  SPIEGAZIONI IN ITALIANO`, page line `Pagina {n} di 8`, gloss prefix
  `Nota — `, P8 separators `— PAGINA {n} —`.
- Scratch: `hidden_files/w53/scratch-fanout-ru-it/` (gen_map.py,
  map.json, apply_map.py, render_chain.sh, gate logs, registry dumps,
  freeze logs, raw PDFs, pdftotext outputs, qc/).
- Russian core layer unchanged: source diff vs core only
  explanation-layer lines (content12 140, content34 144, content56 170,
  content7 90, content8 110, bslib4 9, svglib 2 [_D5_READER cjk→latin],
  render 4, ru_textmd 8 [Pagina/Risposte/Diagramma headings];
  run.py/dump_reg.py/check_core.py identical). The map (287 entries,
  476 replacements) simulated on pristine core sources reproduces the
  edition sources byte-for-byte. Registry keys vs core identical except
  #150 writing label `(открытое задание, образец ниже)` →
  `(compito aperto; modello qui sotto)` (ru-en precedent). TO-FILL
  markers: 10, preserved verbatim in the same order, none filled.

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

    cd production/2026-w53/2026-w53-ru-it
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
    $PY ru_textmd.py . 2026-w53-ru-it.text.md "VOL.10 · Testi in russo · Spiegazioni in italiano"
    $PY ../../../tools/style_check.py Lucerna-VOL10-ru-it.pdf svg
    $PY ../../../tools/pdf_edge_scan.py .

Translation applied via scratch `map.json` (287 entries, 476
replacements) + `apply_map.py` (two-phase: verify every
[file, old, new, count] sequentially on in-memory copies, abort writing
nothing on any mismatch, then write). Note/instruction entries are
context-anchored (key + note) so match-set lefts and keys are never
touched; instruction entries precede type entries so `instr=` values
are not swallowed by type replacements.

Render under the shared render lock (`tools/render.lock.d` atomic mkdir
+ owner.txt read back before rendering, only own lock released; claimed
2026-12-21T18:54:47Z, MemAvailable 1,068 MB at claim, 889 MB before
webpdf): render.py (8 cards + raw print PDF 3,233,455 B) →
tools/jpeg_passthrough.py (A4 150 PPI cap, 615,529 B) →
tools/font_dedup.py (print final 569,185 B) → tools/webpdf.py
(web raw 1,376,222 B) → tools/flate_to_jpeg.py --quality 80
(web final 594,829 B). Print route follows core-ru/SOP print rule.
Full chain in scratch `render_chain.sh` / `render.log`.

## Counts (registry, verified)

- TOTAL exercises: **150**, numbering 1–150 continuous. By page
  10/18/18/18/18/18/12/38. By level A2 41 / B1 84 / B2 25.
- By type: Completa la frase 54, Scelta multipla 55, Abbinamento 20,
  Formare frasi 12, Trasformare frasi 4, Parafrasi 4, scrittura 1.
- Model text (P8 H): 89 words. Golden phrases: 8, each ×2 (8th on P7
  only, as core), verbatim.
- run.py: rc 0, zero FLOW OVERFLOW / HEAD TOO WIDE. Flow ends:
  P1-headline col 2/2 y=1819/1838; P1-late y=2229/2300; P1-quiz
  y=2521/2560; P2-feature y=1528/1540; P2-ex y=2341/2580;
  P3-feature y=1494/1540; P3 col3 ends 1538.5; P3-ex y=2044;
  P4-main y=886/960; P4 tables end 1468.2; P4-ex col 2/3 y=2126;
  P5-feature y=1457/1540; P5 col3 ends 1569.0; P5-ex y=1916;
  P6-main y=1062/1180; P6 chart ends 1794; P6-ex y=2378;
  P7-a2 y=1157, b1 y=1092, b2 y=1312 (bottom 1560); P7 col3 ends
  1812.9; P8-ex y=824/1252; P8-keys col 3/3 y=2218/2560; P8 Morozko
  caption ends 2559.4 (footer rule 2596).

## Files — sizes and SHA-256

- Text `2026-w53-ru-it.text.md`: 70,728 B
  `e6fd927a2abaab69cd0e84b9308a8c7add3d018f8b5090d9da58479fb8aff8b9`
  (exported from build sources via ru_textmd.py, 150 exercises, 310 blocks)
- Print PDF `Lucerna-VOL10-ru-it.pdf`: 569,185 B, 8 pages
  `649ecc29e46b16ecfb1a33e381a2363a91870baac0eec4742bc77fd056bff4e8`
- Web PDF `Lucerna-VOL10-ru-it.web.pdf`: 594,829 B, 8 pages
  `d11a806f25596ea13c1ec0578a5bb5b30e0f9304b86be4941aa0e5ef2d79a015`
  (raw webpdf 1,376,222 B → flate q80 594,829 B, 4 images swapped)
- ABSTRACT.txt: 544 B, Italian, one line, no ASCII double quotes
  `7633d887540357b31d5b207bc2dbed3a08992426020ab782ec8fa4dea183ff34`
- Cards (1950×2700 PNG): p1 1,417,383 B, p2 1,341,570 B, p3 1,241,119 B,
  p4 985,284 B, p5 1,197,589 B, p6 921,237 B, p7 1,305,255 B,
  p8 1,286,211 B. All 8 viewed: no overflow, overlap or footer
  collision; captions match images (St Basil's snow / Bolotnaya rink
  pavilion / Bilibin Morozko), credits retained.

## Gates (2026-12-21, final build)

- run.py: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
- check_core.py: golden 8 ×2 each (8th on P7 only, as core), BAD 0,
  gloss fails 0 (every glossed word occurs in the body), orphan
  line-starts [], one same-baseline collision p1 y=1712 'полночь' vs
  '»' (as core; card viewed clean).
- occlusion_audit.py svg: selftest OK (6 planted classes fired),
  **0 flags**.
- boxtitle_check.py: 81 titles, 849 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal (after shortening three Italian box titles, see
  proofread-round1.md).
- spill_sweep.py: 37 boxes, 190 candidates, **0 SPILL**, 190 OBSERVE.
- p8.py compare vs core: **CLEAN, missing=[] extra_count=0
  uncertain=[] keydiff=[]** (noted set 150 of 150 both; printed keys
  identical to core, incl. #150 writing label form). P8 note-set
  equality holds.
- freeze.py baseline (edition self-reproduction): **8/8
  byte-identical**, core SVGs unchanged.
- freeze.py diff core-vs-edition: adjudicated PASS — added CJK is only
  U+3000 separators (47 chars total, as ru-en); added Latin 454 strings
  are the Italian explanation layer; removed strings are the Russian
  explanation layer and re-wrapped core lines (source diff + map
  reproduction prove no article, headline, stem, key, match left/right
  or TO-FILL line changed).
- style_check.py: **rc=0**, 8 pages, paper #fbfaf6, CJK visible 0,
  badges 135 mismatch 0; font minima p1/p2/p7 11.62pt, p3–p6 12.75pt,
  p8 9.75pt.
- pdf_edge_scan.py: 8 pages, **0 TOUCH, 0 NEAR**.
- pdftotext: print = web byte-identical (64,849 B each, cmp clean),
  unchanged by JPEG compression.
- Render diff (72 dpi grey, mean abs): web raw vs flate q80 max page
  p1 0.000363 (≤ 0.0005), mean 0.000124. Print raw vs final
  (jpeg_passthrough A4-150PPI downscale + font_dedup, core route) max
  page p1 0.001359, other image pages 0.000485/0.001126/0.000818,
  text pages 0; text layer byte-identical.
- pdffonts: print 53 subsets, web 58 subsets, all embedded/subset
  (Newsreader / Noto Sans / Noto Serif / UnifrakturMaguntia /
  NotoSansCJKsc / NotoSerifCJKsc; Cyrillic in Noto Serif/Sans, Latin
  in Newsreader/Noto Sans, CJK SC only for U+3000 separators — no
  font-subset explosion, print ~0.57 MB).
- P8 answer minimum font size: 9.75 pt. Last printed answer baseline
  (150.) y=1651.93 pt; footer rule 1947 pt; page height 2025 pt.
- Arithmetic re-checked: 28,935 − 27,093 = 1,842 (+6.8%); 11 time
  zones / 10-hour wave; holidays 31 Dec–10 Jan = 11 days; week
  28 Dec–3 Jan = 3 working + 4 holiday days.
- Footer `Pagina N di 8` ×8, `SETTIMANALE RUSSO VOL.10` ×8, TO-FILL
  ×10 in extracted print text; no `Пояснение` in reader text. P1 badge
  `TESTI IN RUSSO　SPIEGAZIONI IN ITALIANO` visible on masthead strip.
  No internal semantics on reader surface (SOP/proofread/occlusion/
  cover/excerpt/lint absent from text.md; TO-FILL by design).

## Translation decisions

Translated into Italian natively (es-it/de-it conventions): gloss
prefix `Пояснение｜` → `Nota — `; exercise type names (Дополните→
Completa la frase, Выберите→Scelta multipla, Сопоставьте→Abbinamento,
Составьте→Formare frasi, Перепишите→Trasformare frasi,
Перефразируйте→Parafrasi, Сочинение→scrittura); `instr` values
(Вставьте→Completa, Составьте→Metti in ordine, Перепишите→Riscrivi,
Перефразируйте→Parafrasa, Сочинение→Scrivi, Соедините даты→Abbina le
date, Соедините пары→Abbina le coppie, Соедините даты и города→Abbina
date e città); registry notes (`X — definition` → `X = italiano`;
verb forms `X — Y` → `X → Y`; dates `31 декабря`→`31 dicembre`;
names: Vologda, Jaroslavl, Kamchatka, Kaliningrad, Novosibirsk;
Italian number format 28.935 rubli / 5,2 milioni); match-set notes
(drop ` — `, Italian/date headword, keep letter); box/band titles
bilingual with U+3000 separator where width allows (three shortened
after boxtitle DEFECTs: NOTIZIE, SOMMARIO, GLI ERRORI); exercise-header
`Risposte a pagina 8` notes; bylines; captions + credits; P2 word-list
definitions and examples; P4 sports-word and P5 хочу/мечтаю/обещаю
definitions (headwords kept Russian); P6 calendar/chart explanation
lines; P7 error-clinic explanations, word etymology line, reader-letter
disclosure, golden-sentence glosses (`Pagina N`); P8 writing
bridge/model label, answers head + right note, `— PAGINA N —`
separators; footer and page line per tables.py. NOTE_RIGHT = RIGHT − 10
ported from ru-en. _D5_READER set to "latin". text.md headings
localised (Pagina/Risposte/Diagramma) in ru_textmd.py.

Kept Russian (byte-identical to core): masthead and banner, section
heads, band subtitles, article paragraphs, side-box bodies and most
side-box titles, contents list, TO-FILL box bodies, P7 language-column
paragraphs, golden quotes themselves, example letters (labelled
пример от редакции) + disclosure retained in Russian example text with
Italian disclosure line, model text, match-set lefts and rights,
exercise stems and keys (except the #150 writing label, translated).
Images as core with credits retained: P1/P2 Retired electrician CC0
(Wikimedia Commons), P7/P8 Ivan Bilibin public domain (Wikimedia
Commons).

## TO-FILL ×10 (carried over verbatim, same order, none filled)

As core KIT list 1–10: P2 Vologda 3 Jan festival place/time; P2
official Moscow transport schedule night 31 Dec–1 Jan; P2 «Ледовая
Москва» final ticket prices; P3 four films' box office 1–3 Jan; P3
exact TV programme 31 Dec; P4 how many people ran 1 Jan; P4 table
number of participants 1 Jan; P4 table scores 30 Dec and 3 Jan; P4
scores of matches 30 Dec and 3 Jan; P5 exact Ded Moroz train stop
times this week.

## Proofread record

- Builder self-check round 1: `proofread-round1.md` in this directory
  (full read of the Italian layer in text.md, 150 registry notes
  checked against keys, weekdays verified, arithmetic re-checked,
  8 cards viewed). Defects found and fixed before final render: three
  bilingual box titles over width (boxtitle DEFECTs), one note
  punctuation. NOT independent, NOT FINAL — ready for independent
  proofread.
- No insert, commit or push done by the builder; `index.json`
  untouched.
