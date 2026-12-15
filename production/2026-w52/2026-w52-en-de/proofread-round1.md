# Proofread round 1 (builder self-pass) — 2026-w52-en-de, VOL.9

Builder self-proofread, 2026-12-14. NOT a FINAL certification — independent
proofreading is assigned separately by the coordinator.

## Scope checked

- Full visible text P1–P8 read from the text export and against the 8
  rendered cards (opened and looked at each card).
- All 150 answers checked against the articles, chart, golden sentences and
  registry; registry (page, level, key) vs core 150/150, keydiff=[];
  p8.py compare CLEAN, noted set 75/150 = core, printed keys identical.
- German explanation layer read in full: glosses (11 HINWEIS boxes), bridge
  notes, exercise instructions, type names, answer notes, captions,
  furniture/badge/footer, Readers' Corner promise + disclosure, ABSTRACT.
  Glossed words verified present in the English body (fixture, leftovers,
  solstice, daylight, bank holiday, contender, stream, pantomime, blackout,
  wicket, roster, warm-up, fancy dress, permanent, Boxing Day).
- Dates/weekdays verified with date -d (Europe/London): Dec 21 Mon, 22 Tue,
  23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu; Jan 3 Sun, Jan 5
  Tue, Jan 10 Sun. No mismatches in text or German notes (German dates use
  21./25./26./27. Dezember etc., consistent).
- Numbers spot-recalculated: 7 fixtures (4 at 15:00), 628 nm, 81st race,
  London daylight 7h49, Edinburgh 6h58, 24.9M cars, 128 darts players,
  22-player roster, 75th Christmas Number One, model text 90 words.
- Golden sentences: all 8 occur exactly twice in the text export (article +
  P7 list). Adjacent duplicate words: none.
- TO-FILL: 7 markers verbatim (T1×2 P1/P3, T2×2 P1/P4, T3/T4 P4, T5 P5,
  T6 P5); no result invented; no answer depends on them.
- Geometry: occlusion_audit 0 flags (selftest fired all 6 classes),
  boxtitle 0 DEFECT, spill 0 SPILL; cards show no overflow, overlap, footer
  intrusion or clipped German text; P8 keys end above the footer rule.
- PDFs: 8 pages each; pdftotext print/web byte-identical (46,018 B) and
  identical to raw pre-compression text; render diff q80 worst print
  0.000187 / web 0.000293 (≤0.0005); fonts embedded/subset/unicode.

## Findings

Zero issues found in this round; no source changes were needed after the
first build (zero overflow warnings, all gates green first run). Retained
by design (W51 en-de precedent): English furniture headings/section heads/
band subtitles/bylines/contents, P7 teaching paragraphs, example letter,
model text, writing prompt, TO-FILL boxes, chart labels, match right-hand
definitions, credit lines; Q150 key in English with German note; arrow/form
answer notes (e.g. "play → plays") and term+letter match notes unchanged so
the P8 noted set stays exactly the core's 75.

Verdict: builder round 1 clean, ready for independent proofreading.
Not FINAL.
