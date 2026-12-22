# Proofread round 1 (builder self-proofread) — W53 ja-ru, VOL.10

Scope: full Russian explanation layer read in full (scratch
russian-layer.txt, every Cyrillic string in content*.py/bslib4.py);
all 150 answer keys compared with core (identical except Q137–140
translation keys in Russian, p8 keydiff [137,138,139,140]);
gloss headwords checked present in body; dates/weekdays verified
with `date -d` Asia/Tokyo; TO-FILL 6 bridges byte-identical to
core, same order, nothing pre-written; reader surface scanned for
internal semantics (none); all 8 cards viewed full-size, P8
re-viewed after the final render.

Defects found and fixed (whole issue rebuilt + re-rendered after
fixes, all gates re-run green):
1. P8 answer flow overflow: keys ended y=2547 > bottom 2540
   (Russian notes longer than Chinese). Long notes shortened;
   flow now ends 2442/2540, max answer baseline y=2530.48.
2. Occlusion LINEX on P1: word-of-week gloss wrapped onto the
   rule at y=1884. Gloss shortened to one line; audit 0 flags.
3. Spill on P2: lucky-bag word gloss wrapped below its box.
   Glosses shortened; spill_sweep 0 SPILL.
4. Freeze --strict-cjk added CJK = 2 (footer third U+3000).
   Separator changed to an em dash; added CJK = 0.
5. P7 otoshidama note kept the long form and the spelling
   отосйдама while P5 was shortened to отосидама. Aligned.

Retained as-is, with reasons:
- Band titles スポーツ　体育 / 若者・エンタメ　青年 (Japanese
  section names, core + W52 ja-ru precedent).
- freeze added Latin strings 29: Latin/digit fragments inside
  Russian notes/furniture (JTB, VOL.11, dates), adjudicated.
- Print render diff max page 0.000522: font-dedup hinting class
  (same value as W52 ja-ru), text layer byte-identical, cards
  visually clean; web q80 diff mean 0.000076 / max 0.000213.

Gates (final): run.py TOTAL 150 zero warnings; freeze baseline
8/8 + diff added CJK 0; p8 CLEAN 150/150; occlusion 0 flags;
boxtitle 0 DEFECT; spill 0 SPILL; ja-core-checks kinsoku [],
PHRASE=1×8, TO-FILL=6, VOL.10=10/VOL.9=0; pdftotext print=web
59,447 B byte-identical; pdffonts JP only, no SC.

Conclusion: builder self-proofread round 1, zero remaining issues
found. NOT FINAL — independent proofread required (SOP §8), and
the 6 TO-FILL bridges must be filled after their events with a
full re-proofread before publication.
