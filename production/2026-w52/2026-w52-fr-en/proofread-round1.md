# Proofread round 1 (builder self-check) — 2026-w52-fr-en VOL.9
Not a FINAL certification. Independent proofread still required.

## Scope
SOP + fan-out brief + trend-fr + core KIT + W51 fr-en KIT read. Core four SHA recomputed,
match dispatch. Full visible text checked via text.md + 8 cards viewed. Registry compared
to core programmatically. Dates checked with TZ='Europe/Paris' date -d
(21 Mon, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 6 Jan Wed — all match printed English layer).

## Checks
- Explanation layer fully English: furniture, gloss boxes g1–g6, bridges, word lists,
  grammar points, readers' corner comment/disclosure, P8 labels/notes, footer/badge.
  Remaining French is core layer (articles, stems, captions, match options, section
  names in bilingual headings) — byte-identical to core by construction (content*.py
  unchanged; freeze diff removed strings = French explanation only; added CJK = 21×U+3000).
- All 150 answer keys identical to core (registry diff: notes + #150 label only);
  p8 compare CLEAN 121/150, keydiff=[150].
- TO-FILL 10 markers verbatim in text.md/SVG/pdftotext; none filled, none dropped.
- English spot-verified against core meaning per key (309 keys); glossed terms occur in
  articles (same terms as core gloss). « il est prévu que » + indicative correctly rendered
  in gp7/n_d5. Boxing Day gloss keeps 27 December clarification.
- Cards p1–p8: no overflow, overlap, footer intrusion, tofu; badge pairing visible P1,
  footer pairing every page; captions/credits as core.
- Gates: run TOTAL 150 zero warnings; freeze baseline 8/8; occlusion 0; boxtitle 0 DEFECT;
  spill 0; print/web pdftotext byte-identical 47,820 B.

## Issues found and fixed during build
1. P1-headline FLOW OVERFLOW (g1 gloss too long) → shortened g1; ends y=1825 as core.
2. HEAD TOO WIDE head_budget3 → CHRISTMAS IN 3 SENTENCES.
3. boxtitle DEFECT ×3 (CONTENTS/FESTIVAL/FIGURES) → shortened titles; 0 DEFECT.
4. Web q80 render diff 0.000526 > 0.0005 → web recompressed q85 (0.000141); see KIT.

## Open items for independent proofreader / coordinator
- Web q85 deviation from brief q80 (gate-driven, documented in KIT).
- Match-exercise options and captions remain French (core layer, same as W51 fr-en).
