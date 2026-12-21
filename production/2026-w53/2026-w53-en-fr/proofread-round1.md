# Proofread round 1 (builder self-proofread) — 2026-w53-en-fr

Builder self-proofread, 2026-12-21. NOT a FINAL certification —
independent proofreading is assigned separately by the coordinator.

## Scope read in full
- Full text export P1–P8 (2026-w53-en-fr.text.md) read end to end.
- All 150 answers checked against articles, chart and registry
  (page/level/key identical to core; p8.py compare keydiff=[]).
- French explanation layer read in full: furniture, glosses, captions,
  instructions, AND YOU / YOUR TURN / CHECK YOURSELF, Readers' Corner
  promise + disclosure, all 150 registry notes, P8 header/separators.
- All 8 cards visually inspected (open and look).
- Dates/weekdays verified with `date -d` Europe/London: Dec 21 Mon,
  Dec 25 Fri, Dec 26 Sat, Dec 28 Mon, Dec 29 Tue, Dec 30 Wed, Dec 31 Thu,
  Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue — all match print.
- Gloss headwords checked article-level: all 12 gloss boxes, every
  headword occurs in its article body.
- Golden sentences: all 8 occur exactly twice in the text export.
- TO-FILL T1–T8 verbatim vs core, nothing filled or invented.

## Defect found and fixed in this round
1. P8 answer 128 note left in English: "128. B (the darts final is Sun
   Jan 3)" — a note string outside the translation map (same class as
   the en-de round-2 defect). Fixed in content8.py (exec Python
   replacement, count-verified 1) to "la finale de fléchettes est le
   dim. 3 janv." All 150 registry notes swept before and after: no other
   non-French explanation note (kept classes: arrow notes, match notes,
   English-term = French-gloss notes, Q150 key). Whole issue rebuilt
   (run.py TOTAL 150, zero warnings, P8-keys 2552/2560) and re-rendered
   under the render lock; all gates re-run green (freeze diff added
   Latin 336 / added CJK 16 all U+3000, p8 compare CLEAN 73/150,
   occlusion 0 flags, boxtitle 0/0, spill 0 SPILL, pdftotext print/web
   byte-identical 51,882 B, render diff ≤0.0005). Old English note grep
   zero residual in sources/text/SVG/PDF text.

## Retained, with reasons
- Band titles, section heads, bylines, contents, P7 teaching paragraphs,
  example letter, model text, writing prompt, TO-FILL boxes, chart
  labels, match right-hand definitions, credit lines: English, target
  content per W52 en-fr / W53 en-de precedent.
- "dis-le le 1er janvier / dis-le le 31 décembre": correct French
  (imperative + article), not a duplicate-word defect.
- Q150 key in English, note in French (en-de precedent).

## Conclusion
Zero issues remaining after the Q128 fix. Ready for independent
proofreading. Not self-certified FINAL.
