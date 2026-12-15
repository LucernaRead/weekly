# WEEKLY-KIT — 2026-w52-ru-de

Edition: Russian target × German reader, VOL.9, week 21–27 December 2026
(Monday 21 – Sunday 27 December; weekdays verified with `date -d`,
Europe/Moscow). Slug `2026-w52-ru-de`. 8 pages, A2–B2, 150 exercises.
Russian core text with German explanations
(`TEXT AUF RUSSISCH　ERKLÄRUNGEN AUF DEUTSCH`, footer
`RUSSISCHE WOCHENZEITUNG VOL.9`, page line `Seite N von 8`).

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ru/`
  (FINAL, proofread-round4-independent whole round zero issues).
  Core four SHA re-verified before and after the fix round, unchanged:
  text `f8295e3261b1a7f9b5f3df1f1a9f317e4e00e6bd14e494b7bdcfdde1cc9e09f5`
  (74,591 B); print `4c965ecf258129daf4c1e80f4e26e9a53850d41f7a68c14021f1739b4a187ae2`
  (596,250 B); web `15ea7954970013a9504dcbd29ef151a4161aaeee9d3731d6084c3e4f2c666fba`
  (569,015 B); ABSTRACT `72a2bceb9ea8fed7e6fcf9909c3b4181a0bed7a4486941742bee148903c000dc`
  (700 B). Core was not modified by this edition or the fix round.
- SOP: `/home/hatch/workspace/weekly-direct/SOP.md` read in full.
- Fan-out record: `SYNC-LOG.md` in this directory (translation map
  275 entries / 482 replacements in scratch
  `hidden_files/w52/scratch-fanout-ru-de/`, patch_code.py, map
  collisions caught and restored). Fix record: `FIX-LOG.md`.
- Russian core layer byte-identical: articles, headlines, exercise
  bodies/options, matching left/right items, keys, image captions
  (target-language captions per SOP §6), TO-FILL markers (19, verbatim,
  list-identical to core in text.md and PDF text layer).
- Not published: no insert, commit or push; `index.json` untouched;
  `weekly-direct` untouched.

## German explanation layer

Translated for German readers (W51 ru-de pattern): glosses
(`HINWEIS　…`), bridge notes, exercise instructions/types (Ausfüllen /
Ankreuzen / Zuordnen / Sätze bilden / Umschreiben / Umformulieren /
Aufsatz), answer notes (incl. transliterated names, e.g. answer 50
`Lokomotive gegen ZSKA`, dates in German format `25. Dezember`,
`17.–20. Dezember`), word-card example lines, error-clinic
explanations, golden-phrase comments (`Seite N`), reader-letter
disclosure, band/box heads (Russian head + German append, U+3000
separator), P6 chart/calendar appends, answers head and right note,
`— SEITE N —` separators, footer and page line. `bslib4.py`: footer +
`Seite {n} von {total}`, gloss prefix HINWEIS, NOTE_RIGHT anchor.
`svglib.py`: `_D5_READER = "latin"`. ABSTRACT.txt written in German
(single line, no ASCII double quote, 560 B).

Kept Russian: masthead/banner, article text, exercise stems and
options, matching items, table cells (incl. KHL table
`Чт 24.12. «Локомотив» — ЦСКА`), captions + credits, TO-FILL bodies.

## Counts (registry, verified)

- TOTAL exercises: **150**. By page 10/18/18/18/18/18/12/38.
  By level A2 41 / B1 84 / B2 25.
- By type: Ausfüllen 54, Ankreuzen 55, Zuordnen 20, Sätze bilden 12,
  Umschreiben 4, Umformulieren 4, Aufsatz 1. Model text (P8): 84 words.
- P8 answer minimum font size: 9.75 pt.

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

    cd production/2026-w52/2026-w52-ru-de
    $PY run.py                      # 8 SVGs, TOTAL 150, 0 warnings
    $PY check_core.py .
    $PY ../../../tools/occlusion_audit.py svg
    $PY ../../../tools/boxtitle_check.py .
    $PY ../../../tools/spill_sweep.py .
    $PY ../../../tools/p8.py compare --core-p8 ../core-ru/svg/p8-test.svg \
        --edition-p8 svg/p8-test.svg --total 150
    $PY ../../../tools/freeze.py diff --core-svg ../core-ru/svg --edition-svg svg
    $PY ru_textmd.py . 2026-w52-ru-de.text.md "VOL.9 · Russian text · German explanations"

Render under the shared render lock
(`/home/hatch/workspace/weekly-git/tools/render.lock.d`, atomic mkdir +
owner.txt, MemAvailable ≥ 500 MB at claim, only own lock released):
render.py (8 cards 1950×2700 + print raw 2,512,709 B) →
tools/jpeg_passthrough.py (print final) → tools/webpdf.py (web raw
1,302,413 B, real text layer) → tools/flate_to_jpeg.py on the web PDF.
Web flate quality: q80 gave page-1 render diff 0.000533 (> 0.0005
guide; p2 0.000176, p7 0.000430, others 0), so the shipped web PDF is
**q85**: p1 0.000190, p2 0.000051, p7 0.000116, others 0, max 0.000190,
mean 0.000045 (72 dpi mean abs vs raw webpdf).

## Files — sizes and SHA-256 (fix-round build, 2026-12-15)

- Text `2026-w52-ru-de.text.md`: 69,896 B
  `572953df373470b6fb41e5b5f1479948435219fb548d0e1af335da2e4cbf449d`
  (150 exercises, 285 blocks, 51 `###` headings = core parity)
- Print PDF `Lucerna-VOL9-ru-de.pdf`: 603,258 B, 8 pages
  `8f37aa155db44f5d3091d4455021145483f5dc5830b06d1e42e4361f475d65c7`
- Web PDF `Lucerna-VOL9-ru-de.web.pdf`: 601,568 B, 8 pages (flate q85)
  `26eb93bf7a4c287648fe1f75e3c5b6355cd058bdf47f429700570766b925062e`
- ABSTRACT.txt: 560 B, German, one line, no ASCII double quote
  `71e285667ee7da1f56dbebc2089c9389be16a112037467a63028ae57a1d64250`
- Cards (1950×2700 PNG): p1 1,448,055 B, p2 1,406,916 B,
  p3 1,203,247 B, p4 1,034,625 B, p5 1,144,531 B, p6 980,961 B,
  p7 1,352,030 B, p8 1,079,153 B. All 8 viewed after the fix render:
  no overflow, overlap or footer collision; P1 head
  `СЕЙЧАС ВЫ　JETZT SIND SIE DRAN` fits its column; P4 KHL table reads
  `«Локомотив» — ЦСКА`.

## Gates (fix round, 2026-12-14/15)

- run.py: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE (the corrected
  P1 head is set at 22 pt; at 25/24/23 pt it measured
  466.2/447.5/428.9 px against column width 422.5 px, at 22 pt
  410.2 px).
- check_core.py: golden 8, BAD 0, gloss fails 0, orphan line-starts
  [], same-baseline collisions 0.
- occlusion_audit.py svg: selftest OK, **0 flags**.
- boxtitle_check.py: 82 titles, 868 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep.py: 39 boxes, 200 candidates, **0 SPILL**, 200 OBSERVE.
- p8.py compare vs core: **CLEAN, missing=[] extra_count=0
  keydiff=[]** (150 noted both sides).
- freeze.py diff core-vs-edition: added CJK 71 chars, all U+3000;
  added Latin strings are the German explanation layer.
- pdftotext print vs web: byte-identical, 65,116 B each.
  `Lokomotive gegen ZSKA` occurs once (P8 answer-50 note, correct);
  `JETZT SIND SIE DRAN` once, `JETZT SIE DRAN` zero; the seven box
  titles restored to text.md each occur once in text.md (at the same
  line numbers as core text.md: 238/311/321/392/491/509/519) and once
  in the PDF text layer; TO-FILL ×19.
- Fonts embedded (web): Newsreader / Noto Sans / Noto Serif /
  UnifrakturMaguntia / NotoSansCJKSC / NotoSerifCJKSC subsets.

## TO-FILL ×19 (carried over verbatim, none filled)

As core KIT list 1–19: main-tree decoration confirmation (22 Dec);
Moscow weather 21–27 Dec; tree-market opening day; GUM-rink holiday
prices from 26 Dec; Nutcracker lowest regular price + auction
results; Navka ice show first-week reviews/box office; «Ёлки 13»
weeks 1–2 box office; «Зима в Простоквашино» opening weekend;
figure-skating nationals four champions (article) + results table
champion names ×4 + all medallists; Grand Prix Final + Channel One
Cup results; KHL scores 22 & 24 Dec (table and article) + standings;
Dynamo–Spartak 15 Dec score; Ded Moroz train exact stop times.
Distribution: P1 ×2, P2 ×2, P3 ×4, P4 ×10, P5 ×1.

## Proofread record

- Builder self-check: `proofread-round1.md` (not independent).
- Independent round 2: `proofread-round2.md` — NOT FINAL, 4 issues
  (stale cards/PDFs with KHL table mistranslation, P1 `JETZT SIE
  DRAN`, this KIT missing/core copy, 7 box titles dropped from
  text.md). All four fixed in the fix round; see `FIX-LOG.md`.
- Print surface changed, so a fresh full independent round is
  required before insert (SOP §8.4). This KIT does not claim FINAL.
