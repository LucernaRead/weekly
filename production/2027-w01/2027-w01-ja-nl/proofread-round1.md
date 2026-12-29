# Proofread round 1 (builder self-proofread) — 2027-w01 ja-nl

Scope: full visible text (text.md export + SVG), all 150 answer
keys/notes against stems and articles, dates/weekdays, furniture,
8 cards viewed full-size page by page. Japanese core layer is
byte-identical to core-ja (freeze diff, added CJK 0); this round
checked the Dutch explanation layer and layout.

Findings (all fixed in replacements.py, map re-applied from a fresh
core copy, whole issue re-rendered, gates re-run green):
1. P4 FLOW OVERFLOW — Dutch gloss pushed the numbers box past the
   feature bottom; gloss shortened (挑む/準々決勝 pairs dropped).
2. P2 spill_sweep SPILL — word-box gloss wrapped one line below its
   box; gloss shortened to "zevenkruidenpap van 7 januari".
3. P7 boxtitle DEFECT — pattern title over by 14.8 px; shortened to
   "Weekpatroon".
4. freeze --strict-cjk added CJK 4 (ideographic spaces in Dutch
   badge/glosses); four replaced with em dashes → added CJK 0.

Checks with zero findings after fixes: run.py TOTAL 150 zero
warnings; freeze baseline 8/8; p8 compare CLEAN 150/150, keydiff
[137–140] translation keys only; occlusion 0 flags; boxtitle
0 DEFECT; spill 0; ja-core-checks kinsoku [], golden phrases 1
each, TO-FILL 7, VOL.10 0; pdftotext print = web 52,643 B;
pdffonts JP + Newsreader, no SC; Dutch notes read against every
key (dates, numbers, names all match the Japanese articles);
weekdays verified with date -d (Asia/Tokyo).

Not self-certified FINAL. The 7 TO-FILL bridges remain by design;
a fresh full independent proofread round is required (SOP §8),
after the TO-FILL fill, before publication.
