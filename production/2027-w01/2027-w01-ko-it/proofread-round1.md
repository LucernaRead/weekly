# Proofread round 1 (builder self-proofread) — 2027-w01-ko-it, 2026-12-28

NOT FINAL. A fresh full independent proofreading round must follow.

## Scope checked
- All 8 cards visually inspected (P1–P8): no overflow, overlap,
  truncation, wrong image, or footer intrusion; captions match images;
  TO-FILL markers (11) sit cleanly in flow; masthead badge clear.
- Explanation layer read in full: Italian glosses, furniture, band and
  box-title glosses, And-you prompts, clinic/pattern notes, letter
  disclosures, P7 quote translations, answer-key notes, ABSTRACT.
  No Han ideographs remain (print text + text.md scan: 0); no Chinese
  furniture or internal labels leaked.
- Korean core unchanged vs core-ko except Q137–139 Italian keys,
  Q140 Italian stem, masthead badge (freeze diff adjudicated:
  added CJK 9 = badge U+3000 ×7 + 날/팀 in clinic notes).
- 150 answers recomputed against stems/text/chart: numbering 1–150
  continuous; matching 25–28 b/d/c/a, 43–46 c/d/b/a, 61–64 b/d/c/a,
  141–144 b/c/d/a; past forms 57–60; translations 137–140;
  chart 4.58/3.77/2.50/1.25, Jan−Mar 0.81; car-tax example
  519,740→495,950 (≈23,790); weather 40+40+20=100.
- Dates/weekdays verified with `date -d` (Asia/Seoul): Jan 4 Mon –
  Jan 10 Sun, Jan 15 Fri, 16 Sat, 20 Wed, 31 Sun, Feb 1 Mon, 5 Fri,
  7 Sun, 9 Tue — all match print.
- Gates: run.py TOTAL 150 zero warnings; freeze baseline 8/8;
  p8 extract 150/150, compare CLEAN keydiff=[137,138,139];
  occlusion 0 flags; boxtitle 0 DEFECT; spill 0 SPILL;
  style rc 0; edge 0 TOUCH/NEAR; check_core/check_gloss fails 0,
  P7 quotes 8/8 verbatim; pdftotext print=web byte-identical
  (51,605 B); raster raw-vs-slimmed max 0.000081 print / 0.000303 web.

## Fixes applied during this round
1. P6 glosses shortened — feature flow overflowed (1464 > 1180);
   after shortening ends 1130/1180.
2. Box titles shortened (P1 In cifre, P2 Calendario / Ponte di
   Seollal, P3 Cultura weekend) — boxtitle DEFECT ×4 cleared.
3. P2 date-card Italian lines shortened to one line — occlusion
   TEXTX ×2 and spill ×1 cleared.
Whole issue rebuilt and re-rendered after fixes; gates re-run green.

## Remaining
- Zero findings remaining in this self-round. Independent full
  proofread still required before FINAL / insert.
