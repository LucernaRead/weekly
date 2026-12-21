# Proofread round 1 (builder self-check) — 2026-w53-fr-en VOL.10
Not a FINAL certification. Independent proofread still required.

## Scope
SOP + fan-out brief + core KIT + core round-4 FINAL + W52 fr-en KIT read. Core four SHA
recomputed, match KIT. Full visible text checked via text.md (all 8 pages read) + 8 cards
viewed. Registry compared to core programmatically. Dates checked with TZ='Europe/Paris'
date -d (28 Mon, 29 Tue, 30 Wed, 31 Thu, 1 Fri, 2 Sat, 3 Sun, 4 Mon, 6 Wed, 15 Fri,
28 Thu, 18 Apr Sun — all match printed English layer).

## Checks
- Explanation layer fully English: furniture, gloss boxes g1–g6, bridges, word lists,
  grammar points, readers' corner comment/disclosure, P8 labels/notes, footer/badge.
  Remaining French is core layer (articles, stems, captions, match options, section
  names in bilingual headings) — byte-identical to core by construction (content*.py
  unchanged; freeze diff removed strings = French explanation only; added CJK = 26×U+3000).
- All 150 answer keys identical to core (registry diff: 142 notes + #150 label only);
  p8 compare CLEAN 121/150, keydiff=[150].
- TO-FILL 14 markers verbatim in text.md and pdftotext; none filled, none dropped.
- English checked against core meaning per key (309 keys); glossed terms are the same terms
  as core gloss and occur in the articles. « il est prévu que » + indicative correctly
  rendered in gp7/n_d5. 46% intention vs ~12% of drinkers kept distinct in notes
  (n_buts21/n_q3/n_vf5). Serre Chevalier PD credit retained on P2.
- Cards p1–p8: no overflow, overlap, footer intrusion, tofu; badge pairing visible P1,
  footer pairing every page; captions/credits as core.
- Gates: run TOTAL 150 zero warnings; freeze baseline 8/8; occlusion 0; boxtitle 0 DEFECT;
  spill 0; print/web pdftotext byte-identical 47,773 B; q80 render diff print 9.22e-05,
  web 2.39e-04.

## Issues found and fixed during build
1. boxtitle DEFECT ×1 (agenda_sub over by 5.5 px) → shortened to
   "From 28 December to 3 January"; 0 DEFECT.
2. P1 strapline touched the date line on the card → shortened to
   "HEBDOMADAIRE EN FRANÇAIS　EVERY WEEK, REAL LIFE"; re-rendered, clear gap, P1 re-viewed.

## Open items for independent proofreader / coordinator
- Match-exercise options and captions remain French (core layer, same as W52 fr-en).
- P8 note-set 121/150 is the core PRINT_NOTES design (p8 compare CLEAN, sets equal).
