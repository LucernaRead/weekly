# SLIM-LOG — 2026-w51-fr-zh-tw web PDF

## Input

- Pre-slim web PDF: `La-Lucerna-VOL8-fr-zh-tw-web.tmp.pdf`, 1,791,735 B
  (built by `tools/webpdf.py` from the final r2 SVGs; the tmp file remains in
  the edition dir — it is reproducible from `svg/` and must be removed before
  publish, since `find_web_pdf` requires exactly one `*web*.pdf`).
- 7 images, all Flate (raw pixels) before slimming.

## Tool

`tools/flate_to_jpeg.py --quality 80` (JPEG passthrough, q80, current dimensions).

## Output

- Final web PDF: `La-Lucerna-VOL8-fr-zh-tw-web.pdf`, 852,845 B (47.6% of input).
- 7/7 images JPEG, 0 Flate remaining:
  - 626×506 RGB: Flate 950,268 B → JPEG 48,037 B
  - 303×390 RGB: Flate 354,510 B → JPEG 28,967 B
  - 215×335 RGB: Flate 216,075 B → JPEG 18,447 B
  - 303×219 L: Flate 66,357 B → JPEG 18,355 B
  - 186×140 L: Flate 26,040 B → JPEG 9,280 B
  - 186×225 RGB: Flate 125,550 B → JPEG 9,539 B
  - 303×369 RGB: Flate 335,421 B → JPEG 21,801 B
- (Same 7 images as fr-zh-cn; per-image sizes identical.)

## Verification

- Text layer: print PDF vs slimmed web PDF byte-identical (`cmp` clean),
  51,149 B each.
- Render diff (PyMuPDF, 100 dpi, pre-slim tmp vs slimmed, mean absolute
  difference per page): p1 0.000206, p2 0.000181, p3 0.000070, p4 0.000129,
  p5 0.000095, p6 0.000000, p7 0.000031, p8 0.000106. Max 0.000206 ≤ 0.0005.
- P8 compare re-run on the slimmed web PDF's source SVGs: CLEAN (see KIT §4).
- Re-running flate_to_jpeg on a copy of the tmp PDF reproduces the same
  852,845 B output; the copy differs from the shipped file only at one byte
  (PDF metadata timestamp), not content.
- No fresh proofread needed for a pure re-encode (all checks pass; text layer
  identical, render diff within gate).
