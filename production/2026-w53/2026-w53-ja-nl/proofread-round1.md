# Proofread round 1 (builder self-proofread) — W53 ja-nl VOL.10

Full read of the Dutch explanation layer against the Japanese core
(gloss headwords all occur in the article text; notes checked item
by item against stems/articles/chart; translation keys 137–140 in
Dutch); all 8 cards viewed full-size incl. Japanese glyph check
(JP face throughout, no Simplified-default forms); dates/weekdays
re-checked with `date -d` Asia/Tokyo; TO-FILL 6 verified verbatim
and in core order; ABSTRACT Dutch single line, no ASCII double
quotes, exercise-framework wording.

Findings fixed during the round:
1. freeze --strict-cjk initially +2 U+3000 (tables furniture carries
   more ideographic spaces than the core footer) — two Dutch title
   separators set with ordinary spaces; added CJK now 0.
2. occlusion TEXTX on P8: matching instruction wrapped into the
   writing model — shortened to `Koppel de woorden`.
3. boxtitle DEFECT on P7 pattern-box title — shortened to
   `Weekpatroon`; now 0 DEFECT.

Retained by design: 6 TO-FILL bridges (post-event fill sweep);
Japanese number formats inside the frozen core (Dutch layer uses
decimal commas / thousand dots, e.g. 69,9%, ¥24.039, 6.50 uur).

Mechanical gates: run.py TOTAL 150 zero warnings; freeze baseline
8/8 + diff added CJK 0; p8 CLEAN keydiff [137–140]; occlusion 0;
boxtitle 0 DEFECT; spill 0; style rc=0; edge 0 TOUCH/NEAR;
pdftotext print=web 51,137 B identical; web q80 diff 0.000052.

Not FINAL: independent proofread round required (SOP §8), after the
TO-FILL fill sweep. Builder does not self-certify FINAL.
