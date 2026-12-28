# Proofread round 1 (builder self-check) — 2027-w01-fr-en VOL.11
Not a FINAL certification. Independent proofread still required.

## Scope
SOP + fan-out brief + core KIT + core round-3 FINAL + W53 fr-en KIT read. Core four SHA
recomputed, match KIT/dispatch. Changed-line diff core text.md vs edition text.md read in
full (521 added lines, all explanation layer); 8 cards viewed. Registry compared to core
programmatically. Dates checked with TZ='Europe/Paris' date -d (2 Sat, 4 Mon, 5 Tue,
6 Wed, 7 Thu, 8 Fri, 9 Sat, 10 Sun, 15 Fri, 21 Thu, 9 Feb Tue, 11/25 Apr Sun — all match
printed English layer).

## Checks
- Explanation layer fully English: furniture, gloss boxes g1–g6, bridges, word lists,
  grammar points, readers' corner comment/disclosure, P8 labels/notes, footer/badge.
  Remaining French is core layer (articles, stems, captions, match options, section
  names in bilingual headings) — byte-identical to core by construction (content*.py
  unchanged; freeze diff removed strings = French explanation only; added CJK = 26×U+3000).
- All 150 answer keys identical to core (registry diff: 141 notes + #150 label only);
  p8 compare CLEAN 121/150, keydiff=[150].
- TO-FILL 9 markers verbatim in text.md and pdftotext print/web; none filled, none dropped.
- English checked against core meaning per key (309 keys); glossed terms are the same terms
  as core gloss and occur in the articles. « il est prévu que » + indicative correctly
  rendered in gp7/n_d5. Five-week sales / Lorraine Saturday 2 correction kept distinct in
  notes (n_buts21, n_vf2); présidentielle 11/25 April in notes (n_chart6/n_micro6e).
  Serre Chevalier and Concarneau PD credits retained on P2/P4.
- Cards p1–p8: no overflow, overlap, footer intrusion, tofu; badge pairing visible P1,
  footer pairing every page; captions/credits as core.
- Gates: run TOTAL 150 zero warnings; freeze baseline 8/8; occlusion 0; boxtitle 0 DEFECT;
  spill 0; print/web pdftotext byte-identical 48,379 B; q80 render diff print 0.000164,
  web 0.000466.

## Issues found and fixed during build
- None in content. Render lock: first attempts timed out behind a stale fr-de lock
  (pid dead; cleared by another waiter under the 30-minute stale rule) and queue
  contention; claimed once at avail 981 MB, own lock released after render.

## Open items for independent proofreader / coordinator
- Match-exercise options, captions, and P8 section heads A/B/E (TEXTE À TROUS /
  CHOIX MULTIPLE / REFORMULATION) remain French (core layer, same as W53 fr-en).
- P8 note-set 121/150 is the core PRINT_NOTES design (p8 compare CLEAN, sets equal).
