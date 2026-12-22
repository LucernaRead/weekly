# WEEKLY-KIT — W53 nl-ru, De Lucerna VOL.10 (28 December 2026 – 3 January 2027)

Target language nl; explanation layer Russian (reader language ru).
Fan-out of production/2026-w53/core-nl (FINAL, independent
proofread-round6, zero findings); Dutch core frozen verbatim, only
the explanation layer rewritten natively in Russian (see
SYNC-LOG.md). Headline: "Het eerste oud en nieuw zonder eigen
vuurwerk". Word of the week: sterretjes. Masthead article: De.
Russian furniture verbatim from W52 nl-ru (VOL.9 -> VOL.10):
НИДЕРЛАНДСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.10, footer «Страница N из 8»,
gloss prefix «Прим. — », top strip «ELKE WEEK IN HET NEDERLANDS
РАЗ В НЕДЕЛЮ», tagline «ТЕКСТ НА НИДЕРЛАНДСКОМ ПОЯСНЕНИЯ НА
РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ». tables.py has no
ru column (known).

Excerpt seed (Dutch core P1 first three sentences, verbatim from
published donor nl-en frontmatter; exercises=150): "Dit jaar
steekt Nederland zelf geen vuurwerk af. Donderdag 31 december is
oudejaarsavond, de eerste jaarwisseling met het landelijke
vuurwerkverbod. Sinds 1 augustus 2026 mag je als particulier geen
F2-, F3- en F4-vuurwerk meer kopen, bezitten of afsteken."

## Core four SHA (recomputed, match core KIT)
- text 2026-w53-nl-nl.text.md: 51,165 B,
  cfed4e31e428808d49a4fa25b9c22fe8dc921673607b7b9ac1269b1df7daeda0
- print De-Lucerna-VOL10.pdf: 2,299,383 B,
  a3c6c290043c7d8041b8edbf1fb0bdd12d43d325ffeed3cc0224e354b178ec72
- web De-Lucerna-VOL10-web.pdf: 825,757 B,
  370eab49d62cb2e20494ddd696b91dd55b4522373a12ad5232921062924b1857
- ABSTRACT.txt: 531 B,
  5bfda8911e105e3a5092daf04697a2ab601c8f4fac187402f9f6ed1b697bc799

## Registry (run.py)
TOTAL 150. Levels A2 46, B1 72, B2 32. Pages 10/18/18/18/18/18/12/38.
Types: complete-sentence 64, MC 45, matching 8, true/false 7,
sentence building 8, cloze MC 13, translation 4, writing 1.
Model essay 90 words. P8 answer min font 13.5 SVG units (10.12pt),
last baseline y=2553.0 (after round-2 fix). Flows all within bounds, zero FLOW
OVERFLOW / HEAD TOO WIDE (tightest: P3-feature 1517/1540,
P5-main 1541/1560, P8-keys 2521/2560).

## TO-FILL (8 printed markers, same order as core, never pre-written)
- T1 how New Year's Eve/shows went, due 1 Jan, municipalities/
  police (P1, P6)
- T2 Serious Request final amount, due Thu 24 Dec 20:00, NPO 3FM
  (P1, P3)
- T3 Oudejaarstrekking result, due 31 Dec midnight,
  nederlandseloterij.nl (P2)
- T4 oudejaarsconference start times, due 31 Dec, programme guide
  (P3)
- T5 NK Allround & Sprint champions, due Mon 28 Dec, schaatsen.nl
  (P4)
- T6 WK darts quarter-finalists, due 30 Dec (P4)

## Russian layer notes
- Reader address вы throughout (ты/тебя/твой 0 occurrences).
- "No single correct answer" form: единственно верного ответа нет.
- Dates Russian style (31 декабря), 24h colon times; inclusive
  deadline «по 31 января включительно».
- Type labels from W52 nl-ru: Дополните предложение / Выбор ответа
  / Подберите слова / Верно или неверно / Построение предложений /
  Пропуски: выбор / Перевод / Письмо.
- Terminology: oliebol олибол (пончик), sterretjes бенгальские
  огни, carbidschieten стрельба карбидом, Nieuwjaarsduik
  новогодний заплыв, ontheffing разрешение-исключение,
  oudejaarsconference новогоднее кабаре, veldrijden велокросс,
  voornemen намерение.
- svglib: es-ru W53 patch set adopted (_D5_READER="ru", serif
  Cyrillic Noto Serif measured Medium, D2 unkerned advance, serif
  seam fix, closing-bracket merge in Page.text). Serif Cyrillic
  seams magnified-checked both directions (P1 numbers box, P8 all
  notes): ink gaps at Cyrillic/Latin/digit boundaries measured
  normal (e.g. P8 ex10 «в 21:00»); no glued or extra-wide seams.
- Captions/credits Dutch frozen; sole Dutch change vs core is the
  P1 tagline (Russian furniture).

## Mechanical gates (builder, 2026-12-21/22)
- freeze baseline: core SVGs byte-identical, 8 files re-hashed OK.
- freeze diff core->edition: added CJK 9, all U+3000 separators;
  added Latin 140, all run-split fragments of frozen Dutch
  headwords/keys or Russian explanation lines (adjudicated);
  removed Latin = run fragments + replaced furniture
  (LUCERNA DUTCH WEEKLY, English tagline).
- p8 compare --total 150: CLEAN, missing=[] extra=0 uncertain=[],
  keydiff=[137, 138] (nl->ru translation keys; 139/140 Russian
  stem, Dutch key frozen; 150 writing note-set equal).
- occlusion_audit: edition 0 flags, core 0, NEW vs core 0.
- boxtitle_check: 25 titles, 0 DEFECT, 0 OBSERVE, 0 marginal.
- spill_sweep: 26 boxes, 0 SPILL, 67 OBSERVE.
- style_check: 8 pages, P8 min font 10.12pt, CJK visible 0,
  badges 144 Latin-only, no mismatches.
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- PDFs flate_to_jpeg q80: print 2,933,962 -> 1,162,620 B, web
  1,332,889 -> 748,108 B; pdftotext print vs web byte-identical
  (61,928 B); render mean-abs-diff print 0.000085, web 0.000141
  (worst page 0.000303), both <= 0.0005; pdfinfo 8 pages both;
  pdffonts all embedded + ToUnicode.
- Gloss headwords present in page body: 0 misses.
- Weekdays Europe/Amsterdam verified: 28 Dec Mon, 31 Dec Thu,
  1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 4 Jan Mon, 8 Jan Fri.
- Cards P1-P8 viewed full-size; P7 letters box + golden-sentence
  overflow found and fixed (shortened Russian), re-rendered and
  re-checked.

## Deliverables (four SHA)
- text 2026-w53-nl-ru.text.md: 63,898 B,
  65475c601cb536a8e0f064331a32a5e29b95b91bd8a6e96f07b93a454d000fde
- print De-Lucerna-VOL10.pdf: 1,166,063 B,
  e63011a9fb47b21607ad102656fa37ed01c39049c54ca4d70b30b7a610167111
- web De-Lucerna-VOL10-web.pdf: 751,595 B,
  a3d402a013439c6ccaba879f273d5f1e2dc76ba4f0aa1bfeb32a1ec72b5c08e3
- ABSTRACT.txt: 1,023 B,
  7dc229a5e8a830a11b6965873d961acabc3a38b0065b35eff24f785938fe602e

## Repro
tools/venv/bin/python run.py (zero warnings), render under render
lock (cards + print + webpdf), tools/flate_to_jpeg.py --quality 80
both PDFs. Scratch: hidden_files/w53/scratch-fanout-nl-ru/.

NOT FINAL: builder self-proofread only (proofread-round1.md);
independent proofreader decides. No git/insert/publish done.

## Round-2 fix (2026-12-21, see FIX-LOG.md)
Independent proofread-round2 NOT FINAL (18 findings, 3 classes)
fixed: (A) general Cyrillic seam fix in svglib Page.text (es-ru
rounds 2-3 mechanism) — whole-book seam scan 1,329 space pairs
min 0.250 em, zero glued/extra-wide, all flagged spots
crop-verified; (B) P7 golden translations completed (F1
trektouwtjes/het hele jaar door/vanaf 12 jaar; NK Allround &
Sprint/Heerenveen/finaledag), golden gaps tightened 14->10 /
13->9 px, .text.md re-exported from final print source
(letters box + golden word-identical print vs text);
(C) note 149 first person, note 100 adverb label,
carbidschieten activity gloss + notes 13/21/92, titelverdediger
действующий чемпион, 3 style fixes. All gates re-run green:
run.py zero warnings TOTAL 150, freeze baseline 8/8 + diff added
CJK 9xU+3000, p8 CLEAN keydiff=[137,138], occlusion 0/NEW 0,
boxtitle 25/0, spill 26 boxes 0 SPILL, style rc=0 P8 min
10.12pt, edge 0 TOUCH/0 NEAR, pdftotext print==web 62,307 B,
TO-FILL 8 unchanged, 150 keys unchanged (6 notes corrected),
8 cards viewed. Four SHA above are post-fix. Fresh independent
full round required; no git/insert/publish done.

## Round-3 fix (2026-12-21, see FIX2-LOG.md)
Independent proofread-round3 NOT FINAL (1 finding): .text.md leaked
17 standalone font-role lines serif/sans. Root cause in the AST
exporter: its text/para handler emits the first literal argument,
so when the visible string is a variable the font-role argument
("serif"/"sans") was exported; only the box handler filtered them.
Fixed at the source with an emit() guard in the exporter
(scratch-fix2-nl-ru/export_text.py; cf. sibling exporters' global
serif/sans skip), re-exported .text.md only — diff vs previous is
exactly the 17 font-role lines plus their blank separators
(112 B), no other wording change, grep ^(serif|sans)$ = 0.
Print/web PDF and ABSTRACT byte-identical (SHA above unchanged);
no re-render. Fresh independent full round required; no
git/insert/publish done.
