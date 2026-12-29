# Proofread round 1 (builder self-check) — 2027-w01-en-it

Scope: full text P1–P8 read (core sources + exported .text.md), all 150
answers checked against articles/chart/registry, Italian explanation
layer read in full, all 8 cards visually inspected. Builder self-check
only — NOT a FINAL certification; independent proofreading is assigned
separately by the coordinator.

## Checks

- Core identity: core-en FINAL (independent round 3, zero findings);
  four SHA recomputed before building, all match dispatch/KIT.
  English body text, stems, numbers, facts and keys frozen; only the
  explanation layer is Italian (map.json 173 entries, 344 replacements,
  count-verified two-phase apply; quoted-literal replacements).
- Answers: registry 150, numbering continuous 1–150, by page
  10/17/18/18/18/18/12/39, levels A2 60 / B1 68 / B2 22. p8.py compare
  vs core CLEAN, noted set 76/150 = core 76, missing=[], extra=0,
  keydiff=[150] (adjudicated Italian Q150 key, W53 en-it precedent).
  All other printed keys identical to core.
- Italian layer: masthead strip/week line/kicker/badge, footer, page
  line, Nota — gloss prefix, bridges, glosses, captions, type names,
  instructions, answer notes, P7 golden attributions, Readers' Corner
  promise + disclosure, CHECK YOURSELF, answers header/separators —
  read in full, tu form throughout, no English explanation residue
  outside the kept-English scope (furniture headings, band subtitles,
  bylines, contents, P7 teaching paragraphs, example letter, model
  text, writing prompt, TO-FILL boxes, chart labels, match definitions,
  credit lines — W53 en-it precedent).
- Dates/weekdays verified with date -d (Europe/Rome): Dec 25 Fri,
  Dec 26 Sat, Dec 27 Sun, Dec 28 Mon, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue,
  Jan 6 Wed, Jan 7 Thu, Jan 8 Fri, Jan 10 Sun, Jan 11 Mon, Jan 17 Sun,
  Jan 25 Mon — all as printed.
- Golden sentences: each occurs exactly twice in the text export;
  attributions Da pagina 1/2/3/4/5/6/1/3 as printed.
- TO-FILL: 5 boxes (T1 darts final P1+P4, T2 FA Cup results P4,
  T3 hockey medal results P5, T4 honours names/total P6, T5 Melbourne
  result P6), markers verbatim; no answer depends on a TO-FILL result.
- Gloss headwords occur in their articles (core-verified set,
  headwords unchanged).
- Gates: run.py TOTAL 150, MODEL 92, zero overflow/title warnings;
  freeze baseline 8/8 byte-identical; freeze diff added Latin 326
  (Italian layer), added CJK 8 all U+3000, removed strings
  explanation-layer only; occlusion 0 flags (selftest OK);
  boxtitle 30 titles/243 body lines 0 DEFECT; spill 46 boxes 0 SPILL.

## Defects found and fixed during build (before this round closed)

1. Q48 note length flip: core note "32 cup ties" (11 chars, printed)
   first translated "32 partite di coppa" (18, filtered out) — p8
   compare SHORT missing=[48]. Shortened to "32 tie coppa" (12);
   compare CLEAN, noted 76 = core.
2. P1 word-of-the-week gloss wrapped to 3 lines in Italian, pushing
   the subline into the rule at y=1862 (occlusion LINEX). Gloss
   shortened to 2 lines ("la stagione scolastica tra le vacanze…")
   and subline to "Nuovo term, nuova pagina."; occlusion 0 flags.

## Cards

All 8 cards visually checked after render (see WEEKLY-KIT.md
Measurements): masthead/kicker/badge fit, Italian notes/glosses/
captions, no overflow/overlap/footer intrusion, P8 keys end above
the footer rule, images correct (SCG 1930s, Edinburgh Castle, Sydney
Harbour, Alexandra Palace, Sky Tower Auckland, Samuel Johnson).

## Verdict

Zero issues remaining in this self-check round. Not FINAL.

## Resume addendum (2026-12-28, second builder)

First builder was killed by a restart before rendering: the cards
then on disk were stale core copies and no PDFs existed, so the card
check above could not have covered the final Italian pages. Resume
agent rendered under the render lock (claimed 14:17:17Z, available
1,435MB), produced print/web PDFs (q80), and visually checked all 8
fresh cards: Italian masthead/badge/notes/glosses/captions/instructions
throughout, no overflow, overlap or footer intrusion, P8 answers end
above the footer (last bbox y=1922.3pt, min font 11.25pt), images
correct. pdftotext print/web/raws byte-identical (49,228 B); render
diff worst print 0.000105, web 0.000346. Zero issues found in this
addendum check. Still not FINAL.
