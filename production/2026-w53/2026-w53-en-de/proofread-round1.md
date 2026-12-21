# Proofread round 1 (builder self-proofread) — 2026-w53-en-de, VOL.10

Date: 2026-12-21. Builder self-proofread; NOT a FINAL certification —
independent proofreading is assigned separately by the coordinator.

## Scope read

- Full text export `2026-w53-en-de.text.md` P1–P8 plus the 150-answer
  registry appendix, read in full.
- German explanation layer read in full against the English it explains:
  masthead kicker/badge, furniture, HINWEIS glosses (countdown, fireworks,
  vantage point, resolution, challenge, bank holiday, Hogmanay, the bells,
  first footing, ceilidh, fixture, transfer window, quarter-final, comeback,
  tie, vineyard, honour, citation, medal, service, will, past simple vs
  present perfect, passive, second conditional), instructions, captions,
  answer notes, Readers' Corner promise + editor's-example disclosure,
  golden-sentence attributions, AND YOU / YOUR TURN prompts, CHECK YOURSELF.
  Every glossed term occurs in the body text (unchanged from core).
- All 150 answers checked against stems, articles and chart; keys identical
  to core (p8.py compare keydiff=[], registry page/level/key identical to
  core source; the core scratch registry.json is stale at Q139 — edition key
  "In Britain, days grow longer after Dec 21." matches core source and core
  P8 SVG verbatim). No answer depends on a TO-FILL result.
- Dates/weekdays re-verified with `date -d` Europe/London: Dec 21 Mon,
  Dec 25 Fri, Dec 26 Sat, Dec 28 Mon, Dec 29 Tue, Dec 30 Wed, Dec 31 Thu,
  Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue — all as printed.
  German date forms checked (Silvester = Dec 31, Neujahr = Jan 1,
  13 Uhr = 1 p.m., 21 Uhr = 9 p.m., 1.157 = 1,157 in the chart note).
- TO-FILL: 8 boxes, markers T1/T2 + T7 (P1), T2 (P3), T1 + T6/T7 + T3/T4
  (P4), T5 (P5), T8 (P6), verbatim from core, no result pre-written.
  Reader-letter disclosure kept in German; example letter unchanged, no
  name/city. Zero US-news framing (word-boundary scan clean); no internal
  structure semantics in reader-facing text.
- Golden sentences: all 8 occur exactly twice in the text export.
  Adjacent duplicate words: none.

## Visual inspection (all 8 cards)

P1 masthead kicker/badge fit, top line no overlap, Sky Tower caption
matches image; P2 English Bay postcard caption, phrase panels and lexicon
fit; P3 Edinburgh Castle caption; P4 Alexandra Palace caption with German
quotes „Ally Pally“; P5 Sydney summer-sky caption matches what is visible
(bridge at edge); P6 chart and honours text fit, flow ends inside column;
P7 Johnson caption, HINWEIS boxes, Readers' Corner German text fit;
P8 answers end above the footer rule (last baseline 1919.09 pt of 2025,
minimum answer font 11.25 pt). No overflow, overlap or footer intrusion
on any card.

## Mechanical gates

run.py TOTAL 150 / MODEL 94, zero warnings; freeze baseline 8/8
byte-identical; freeze diff added Latin 365 strings (all German
explanation layer), added CJK 30 all U+3000, removed strings verified
explanation-layer only; p8 extract noted 73/150, compare CLEAN
keydiff=[]; occlusion 0 flags (selftest OK); boxtitle 0 DEFECT/0 OBSERVE;
spill 0 SPILL; pdftotext print/web/raw byte-identical (51,736 B);
render diff raw vs q80 worst print 0.000102, web 0.000293 (≤0.0005).

## Result

Zero issues found in this round. No fixes were needed after the first
build; the rendered files are the first-build files. This is a builder
self-proofread only and does not certify FINAL.
