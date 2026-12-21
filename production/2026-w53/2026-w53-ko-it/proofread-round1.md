# Proofread round 1 (builder self-proofread) — 2026-w53-ko-it

Date: 2026-12-21. Builder self-pass only; not FINAL. Independent
proofreading still required.

## Method
- Read the full exported text (563 items) and ABSTRACT.txt; extracted
  and re-read every Italian-dominant line (100 lines) plus all 150
  answer notes on the P8 card.
- 150 answers checked against stems/core via registry + p8.py compare
  (CLEAN, keydiff only 137–139 translation keys); numbering 1–150
  continuous; levels A2 50 / B1 73 / B2 27.
- Dates/weekdays `TZ='Asia/Seoul' date -d`; arithmetic rechecked
  (chart 9.5/43, wage 380/3.7%/2,236,300).
- All 8 cards viewed; masthead crop checked in qc/.
- Mechanical gates re-run on final build (see WEEKLY-KIT.md).

## Findings and fixes (each: fix → rebuild → re-render → gates re-run)
1. P5 feature flow overflow 1703/1560: Italian glosses packed 3 lines.
   Shortened P5 glosses; 띠 gloss dropped 제시하다 entry to pack
   2 lines (입춘 kept exact `inizio primavera`). Feature back to
   1550/1560, zero warnings.
2. boxtitle DEFECT: P7 `Struttura della settimana` +24.0px over.
   Changed to `Struttura settimanale`; boxtitle 0 DEFECT.
3. Masthead pairing badge struck by the moth on the rule below.
   Widened the full-width gap twice; crop verified clear.

## Checked, no change
- Italian wording: glosses, furniture (tables.py it/ko footer, page
  line, `Nota — `), exercise type names (es-it convention), P7 quote
  translations, clinic/pattern notes, letter disclosures, And-you
  prompts, answer notes (Italian number formats 10.700 / 48,6).
- Korean layer byte-identical to core except Q137–139 keys, Q140
  stem, masthead badge; freeze added CJK 12 adjudicated (5 quoted
  Korean in P7 notes + 7 U+3000 badge spaces).
- TO-FILL 14 markers identical to core, same order, no results
  pre-written. P7 quotes 8/8 verbatim. Gloss fails 0.
- Captions match images; no internal semantics on reader surfaces;
  Han ideographs 0; ABSTRACT Italian single line, no ASCII quotes.

## Conclusion
Self-proofread complete, zero open findings after fixes. Not
self-certified FINAL; fresh full independent round required.
