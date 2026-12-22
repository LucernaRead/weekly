# WEEKLY-KIT — 2026-w53-ru-de

Edition: Russian target × German reader, VOL.10, week 28 December 2026 –
3 January 2027 (Monday 28 December – Sunday 3 January; weekdays verified
with `date -d`, Europe/Moscow). Slug `2026-w53-ru-de`. 8 pages, A2–B2,
150 exercises. Russian core text with German explanations
(badge `TEXT AUF RUSSISCH　ERKLÄRUNGEN AUF DEUTSCH`, footer
`RUSSISCHE WOCHENZEITUNG VOL.10`, page line `Seite N von 8`).
Donor excerpt (for insert, verbatim from ru-en frontmatter):
В четверг, 31 декабря, Новый год придёт одиннадцать раз. Сначала полночь наступит на Камчатке. Последним Новый год встретит Калининград.
Exercises: 150.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ru/`
  (FINAL, proofread-round4-independent whole round zero issues).
  Core four SHA re-verified at start, all match core KIT:
  text `9247978c0c68d25428da34af2b84ae7e1ce24beaa8c0e7c91e1b96da5296eaa8`
  (74,218 B); print `27be76c6e078778c0d7684f8e9e24b8c411d83faaf50d491a6fafb7b05c2b04c`
  (524,991 B); web `39fe1c4fb30581a121facf6b2aaf6e40aa38cb520f03ea34c65b5aa78914b79b`
  (566,176 B); ABSTRACT `49f7d5dda06a5423124f6a3bdc44353f5ba2094ce68059d7b0417e08759a92a3`
  (658 B).
- Reference: W52 ru-de fan-out (German furniture: gloss prefix
  `HINWEIS　`, types Ausfüllen/Ankreuzen/Zuordnen/Sätze bilden/
  Umschreiben/Umformulieren/Aufsatz, NOTE_RIGHT port) and W53 ru-en
  fan-out (same core, explanation-layer locations).
- SOP: `/home/hatch/workspace/weekly-direct/SOP.md` read in full;
  fan-out brief read; core KIT read in full.
- Scratch: `hidden_files/w53/scratch-fanout-ru-de/` (pairs.json,
  gen_map.py, map.json 323 entries, apply_map.py, seam_scan.py, qc/
  crops, build/gate/render logs, registry dumps, freeze logs, raw PDFs).
- Russian core layer unchanged: source diff only explanation-layer
  lines (content12 138, content34 140, content56 168, content7 90,
  content8 108, bslib4 8, svglib 2 [_D5_READER cjk→latin], render 4
  diff lines; run.py/dump_reg.py/ru_textmd.py/check_core.py
  identical). Registry keys vs core identical except #150 writing
  label; page/level identical. Matching/cloze stems and matching
  answer notes kept Russian verbatim (dates not translated in stems).
  Source-limit qualifiers retained (e.g. P6 federal figures by law,
  pensions unchanged in January; box-office figures as in core).
  TO-FILL markers: 10, preserved verbatim. Not published: no
  insert/commit/push, index.json untouched.

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

    cd production/2026-w53/2026-w53-ru-de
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
    $PY ru_textmd.py . 2026-w53-ru-de.text.md "VOL.10 · Russian text · German explanations"

Translation applied via scratch `map.json` (323 entries, 328
replacements) + `apply_map.py` (two-phase line-sequence: verify every
[file, old, new, count] on in-memory copies, abort writing nothing on
any mismatch, then write), plus NOTE_RIGHT insert and five layout
fixes (P1 head 25→22 pt, P1 badge shortened, P7 error-clinic/
disclosure lines shortened, P8 answers head shortened, P2 word-card
example shortened, P7 word-box title shortened to DAS WORT).

Render under the shared render lock (`tools/render.lock.d` atomic
mkdir + owner.txt read back, only own lock released; final claim
2026-12-22T14:43:36Z, MemAvailable 1,424 MB at claim):
render.py (8 cards + raw print PDF 3,238,153 B) →
tools/jpeg_passthrough.py (620,227 B) → tools/font_dedup.py
(print final 573,883 B) → tools/webpdf.py (web raw 1,380,988 B) →
tools/flate_to_jpeg.py --quality 80 (web final 599,595 B).

## Counts (registry, verified)

- TOTAL exercises: **150**. By page 10/18/18/18/18/18/12/38.
  By level A2 41 / B1 84 / B2 25.
- By type: Ausfüllen 54, Ankreuzen 55, Zuordnen 20, Sätze bilden 12,
  Umschreiben 4, Umformulieren 4, Aufsatz 1.
- Model text (P8 H): 89 words.
- run.py: rc 0, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE.
  Flow ends within bottoms on all pages (P7 col3 ends 1759.8,
  golden-phrases rule at 1802; P8 keys end y=2174.9/2560,
  Morozko caption ends 2516.5, footer rule 2596).

## Files — sizes and SHA-256

- Text `2026-w53-ru-de.text.md`: 70,026 B
  `76710856e2a3628e2bd90b06e4f22b729628a323ff0e2973a210c854f1736a97`
  (150 exercises, 310 blocks; internal-semantics grep 0: serif/sans/
  font names/colour values/SOP/proofread/occlusion/excerpt/lint/
  cover/W53/build-log fragments; stems, golden-phrase sources
  Seite 1–7 and TOC page numbers present)
- Print PDF `Lucerna-VOL10-ru-de.pdf`: 573,883 B, 8 pages
  `2b50ea0672913e53ab0e495d58efbfa1a34cae3cf876943e5ea785c5116cc855`
- Web PDF `Lucerna-VOL10-ru-de.web.pdf`: 599,595 B, 8 pages
  `dc3bdc3976ced346edffe157a844b64b4f73b0f28ea111b5318b99da4a3a8ec8`
- ABSTRACT.txt: 573 B, German, one line, no ASCII double quotes,
  framework „150 Übungen zu den Themen dieser Woche“
  `d12316f6fc53bb985d86279dbf6646b808c2f7e2bd1ee648c28322f65b7f8cde`
- Cards (1950×2700 PNG): p1 1,431,152 B, p2 1,364,342 B,
  p3 1,253,247 B, p4 993,981 B, p5 1,215,768 B, p6 941,912 B,
  p7 1,320,469 B, p8 1,301,827 B. All 8 viewed: no overflow,
  overlap or footer collision (defects found and fixed, see
  proofread-round1.md).

## Gates (2026-12-22, final build)

- run.py: TOTAL 150, 0 warnings.
- check_core.py: golden 8 ×2 each (8th on P7 only, as core), BAD 0,
  gloss fails 0, orphan line-starts [], one same-baseline collision
  p1 y=1712 'полночь' vs '»' (as core; card viewed clean).
- occlusion_audit.py svg: selftest OK (6 planted classes fired),
  **0 flags**.
- boxtitle_check.py: 81 titles, 848 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep.py: 37 boxes, 188 candidates, **0 SPILL**, 188 OBSERVE.
- p8.py compare vs core: **CLEAN, missing=[] extra_count=0
  uncertain=[] keydiff=[]** (noted set 150 of 150 both sides).
- freeze.py baseline (edition self-reproduction): **8/8
  byte-identical**, core SVGs unchanged.
- freeze.py diff core-vs-edition: added CJK is only U+3000
  separators (55 chars); added Latin strings are the German
  explanation layer; removed strings are the Russian explanation
  layer and re-wrapped core lines.
- Cyrillic↔Latin seam scan (scratch seam_scan.py, both directions,
  rendered SVG runs): 247 junctions, 1 flagged (p1 quiz option
  spacing, core-identical stem, crop-viewed clean); zoom crops in
  scratch qc/ (badge, HINWEIS gloss, quiz, P7 word title, P8 head).
- pdftotext: print = web byte-identical (64,940 B each, cmp clean).
- Render diff (72 dpi grey, mean abs): web raw vs flate q80 max page
  p1 0.000363 (≤ 0.0005), mean 0.000124; text layer byte-identical.
- pdffonts: print 53 subsets, web 58 subsets (Newsreader / Noto Sans /
  Noto Serif / UnifrakturMaguntia / NotoSansCJKsc / NotoSerifCJKsc;
  Cyrillic in Noto Serif/Sans, Latin in Newsreader/Noto Sans, CJK SC
  only for U+3000 separators).
- P8 answer minimum font size: 9.75 pt. Last printed answer (150.)
  baseline y=1619.77 pt; footer rule 1947 pt; page height 2025 pt.
- Footer `Seite N von 8` ×8, `RUSSISCHE WOCHENZEITUNG VOL.10` ×8,
  TO-FILL ×10 in extracted print text; no `Пояснение` in reader text.
  P1 badge `TEXT AUF RUSSISCH　ERKLÄRUNGEN AUF DEUTSCH` visible.

## Translation decisions

Translated into German (W52 ru-de precedent): gloss prefix
`Пояснение｜` → `HINWEIS　`; exercise types and instructions
(Ausfüllen/Ankreuzen/Zuordnen/Sätze bilden/Umschreiben/
Umformulieren/Aufsatz; Daten zuordnen, Daten und Städte zuordnen);
registry notes (German dates `31. Dezember`, transliterated names
Wologda/Jaroslawl/Kamtschatka/Kaliningrad/Nowosibirsk, `X = …`,
verb forms `X → Y`); box/band titles bilingual with U+3000 separator;
exercise-header answers notes; bylines; captions + credits
(Foto/Illustration, gemeinfrei); P2 word cards; P4 sports words and
P5 хочу/мечтаю/обещаю lines (headwords kept Russian); P6
calendar/chart lines; P7 error-clinic explanations, word verb line,
reader-letter disclosure, golden-phrase glosses (`Seite N`); P8
writing bridge/model label, answers head + right note,
`— SEITE N —` separators; footer and page line. NOTE_RIGHT =
RIGHT − 10 ported from W52. _D5_READER set to "latin".

Kept Russian (byte-identical to core): masthead and banner, section
heads, band subtitles, article paragraphs, side-box bodies and most
side-box titles, contents list, TO-FILL box bodies, P7 language
columns, golden quotes themselves, example letters (labelled
пример от редакции) + disclosure retained, model text, match-set
lefts/rights and matching answer notes, exercise stems and keys
(except the #150 writing label, translated). Images as core with
credits retained in German form: P1/P2 Retired electrician CC0
(Wikimedia Commons), P7/P8 Ivan Bilibin public domain
(Wikimedia Commons).

## TO-FILL ×10 (carried over verbatim, none filled)

As core KIT list 1–10: P2 Vologda 3 Jan festival place/time; P2
official Moscow transport schedule night 31 Dec–1 Jan; P2 «Ледовая
Москва» final ticket prices; P3 four films' box office 1–3 Jan; P3
exact TV programme 31 Dec; P4 how many people ran 1 Jan; P4 table
number of participants 1 Jan; P4 table scores 30 Dec and 3 Jan; P4
scores of matches 30 Dec and 3 Jan; P5 exact Ded Moroz train stop
times this week.

## Proofread record

- Builder self-check round 1: `proofread-round1.md` in this directory
  (full read of the German layer in text.md, 150 registry notes
  checked against keys, weekdays verified, 8 cards viewed, seam
  crops viewed). Defects found and fixed before final render: P1
  badge overlap, P1 head too wide, P7 clinic/disclosure crossing the
  golden-phrases rule, P8 answers-head overlap, P2 word-card spill,
  P7 word-box title past box edge. NOT independent, NOT FINAL —
  ready for independent proofread.
- No insert, commit or push done by the builder; `index.json`
  untouched.
