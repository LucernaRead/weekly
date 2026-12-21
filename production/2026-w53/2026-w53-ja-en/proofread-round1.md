# Proofread round 1 (builder self-proofread) — W53 ja-en VOL.10

Not FINAL. Independent proofread required (SOP §8); 6 TO-FILL
bridges remain by design (see WEEKLY-KIT).

## Scope checked

- Core FINAL verdict + four SHA recomputed and matched dispatch.
- All 8 cards viewed full-size page by page; print PDF P1/P8 also
  viewed from the final slimmed file.
- English explanation layer read in full (glosses, furniture,
  instructions, 150 answer notes via registry dump, golden-phrase
  glosses, ABSTRACT); answer keys unchanged from core except
  translation items 137–140 in English; numbering continuous
  1–150, levels A2 48 / B1 75 / B2 27.
- Dates/weekdays re-verified with `date -d` Asia/Tokyo.
- Mechanical gates: run.py TOTAL 150 zero warnings; freeze
  baseline 8/8; freeze diff --strict-cjk added CJK 0; p8 compare
  CLEAN 150/150 keydiff [137–140]; occlusion 0 flags;
  boxtitle 0 DEFECT; spill 0 SPILL; ja-core-checks clean
  (TO-FILL=6, VOL.10=10, VOL.9=0); pdftotext print=web
  byte-identical 50,632 B; web q80 render diff 0.000049.

## Findings fixed during the round

1. Footer added 2 ideographic spaces vs core (freeze strict-cjk
   FAIL) → em dash separator; added CJK now 0.
2. P1 `Sources and dates in each article; figures not exact.`
   overflowed its box by 42.5 px (boxtitle DEFECT) → shortened to
   `Sources and dates in each article.`
3. P2 lucky-bag gloss wrapped one word below its fixed-height box
   (spill SPILL) → shortened glosses; 0 SPILL.

## Retained / notes

- 6 TO-FILL bridges verbatim Japanese, unfilled by design.
- Print raw vs slim render diff 0.003319 (font_dedup subset
  rendering); final print pages viewed, no glyph damage, text
  layer byte-identical to web. Web q80 diff 0.000049 ≤ 0.0005.
- Large white space in some columns is core template geometry,
  unchanged.
- Zero other findings in this self round; not self-certified FINAL.
