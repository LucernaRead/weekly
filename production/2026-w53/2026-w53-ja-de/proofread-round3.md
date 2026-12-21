# Proofread round 3 (fixer self-check) — W53 ja-de VOL.10

Self-check of the round-3 fix against independent round 2's
3 findings. This is not an independent round and does not certify
FINAL (SOP §8): a fresh full independent proofread is still
required, after the 6 TO-FILL bridges are filled.

## Findings re-checked

1. P8 wording — fixed. Printed (card + pdftotext):
   `Schreibaufgabe (keine einzige richtige Lösung); Mustertext
   (150 Zeichen) unten.` Wraps over two lines in section H with
   no overflow; meaning now "no single correct solution".
2. KIT freeze counts — fixed to measured values. My own
   `freeze.py diff --strict-cjk` run: added CJK =
   7 × U+3000 + 予 ×1 + 測 ×1, Latin added 405
   (22/37/30/23/33/29/48/183). KIT now states 7 and 405.
3. P7 typography — fixed. Printed: `Muster: Bitte … bis
   (spätestens) ….` with no space before the full stop
   (card, text.md line 857, pdftotext all agree).

## Regression check

- Only the two German explanation strings changed in source;
  Japanese core frozen (freeze diff added-CJK class unchanged:
  furniture U+3000 separators + the 予測 citation in note 143).
- run.py TOTAL 150, zero overflow warnings; registry levels/
  pages/types unchanged.
- p8 compare CLEAN 150/150, keydiff [137–140] as before;
  occlusion 0 flags; boxtitle 0 DEFECT; spill 0 SPILL;
  ja-core-checks clean (kinsoku 0, PHRASE=1×8, TO-FILL=6,
  VOL.10=10, VOL.9=0).
- pdffonts: JP faces + Newsreader + UnifrakturMaguntia, no SC.
- pdftotext print = web byte-identical, 50,267 B each.
- P7/P8 cards viewed: clean. P1–P6 cards byte-size identical
  to pre-fix render.
- Dates/weekdays re-verified with `date -d` Asia/Tokyo.

## New four SHA-256

- text 37,385 B
  `538f850b8b541bda8fbde5f2ed18134b5cd514339fca34346ba6be8406ad1b9d`
- print 735,851 B
  `a69fe7dcf90ea464160c3abaf6424f0040c915bd7467446e5a0ce74f69c19646`
- web 1,369,199 B
  `20f3abb7d4ee5510ce65388a1b33164f49c31ad74733e8cb029d0aac8ee6d3f8`
- ABSTRACT 383 B (unchanged)
  `7e321129c79589db54d09242f1e8d29fe52346eb6f18711be737724bb45e8af8`

Verdict: all 3 round-2 findings fixed, no regression found in
this self-check. NOT self-certified FINAL.
