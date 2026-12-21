# Proofread round 1 (builder self-proofread) — 2026-w53-en-it

NOT a FINAL certification. Independent proofreading is assigned separately
by the coordinator.

## Scope read in full

- All 8 cards visually inspected page by page (masthead/kicker/badge fit,
  Italian glosses/notes/captions, « … » quotes P2/P4, no overflow, overlap,
  footer intrusion or caption/image mismatch; P8 keys end above the footer
  rule; images match captions: Sky Tower Auckland, English Bay postcard,
  Edinburgh Castle, Alexandra Palace, Sydney summer sky with bridge at
  edge, Samuel Johnson).
- Full text export read P1–P8; Italian explanation layer read in full
  (tu form throughout; dates in Italian form; 1° gennaio / 107° ordinals;
  1.157 thousands separator in the chart note).
- All 150 registry entries swept: every answer note is Italian or a
  language-neutral arrow/match note (kept classes per KIT Translation
  scope); no English explanation note remains. Q150 key kept in English as
  in en-fr, note Italian.
- All 150 answers checked against articles/chart/registry; keys identical
  to core (p8.py compare keydiff=[]; levels/pages identical; the one
  registry.json key difference vs scratch-core-en is a stale core scratch
  registry — core source content8.py line 88 matches this edition byte for
  byte on Q139).
- Gloss headwords: 12 gloss boxes, every headword occurs in its article
  body (core-verified set, headwords unchanged).
- Golden sentences: 8/8 occur exactly twice in the text export.
- Weekdays verified with date -d (Europe/Rome): Dec 21 Mon, Dec 25 Fri,
  Dec 26 Sat, Dec 28 Mon, Dec 29 Tue, Dec 30 Wed, Dec 31 Thu, Jan 1 Fri,
  Jan 2 Sat, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue — all printed weekday/date
  pairs agree.
- TO-FILL: 8 boxes verbatim (T1/T2, T7, T2, T1, T6/T7, T3/T4, T5, T8);
  no result pre-written; no answer depends on a TO-FILL result.
- Residual-English sweep of the text export: no "Note:", "Answers on
  page", English type names, "Options:", "Levels:" or "All answers"
  remain; internal labels appear only in the export header lines, not on
  reader pages.
- Gates re-run on the final build: run.py TOTAL 150 zero warnings;
  freeze baseline 8/8, diff added Latin 332 / added CJK 15 all U+3000;
  p8 extract 73/150, compare CLEAN; occlusion 0 flags (selftest OK);
  boxtitle 0 DEFECT/0 OBSERVE; spill 0 SPILL; pdftotext print/web/raw
  byte-identical (51,494 B); pdffonts all embedded/subset/unicode;
  render diff q80 worst print 0.000102 / web 0.000293.

## Findings

Zero issues found in this round; no fix round needed. Retained-by-design
items (not defects): English furniture headings/section heads/bylines/
contents/P7 teaching paragraphs/example letter/model/writing prompt/
TO-FILL boxes/chart labels/match definitions/credit lines, per W52 en-it
and W53 en-fr precedent; arrow/match answer notes language-neutral.
