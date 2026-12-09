# SLIM-LOG — 2026-w51-pt-ja web PDF slim

Date: 2026-12-09 (UTC)
File: `Lucerna-VOL8.web.pdf` (print PDF `Lucerna-VOL8.pdf` untouched)

## Before
- SHA256: `217df9bd45ede17ef3c7bfbd2503b092c6b0b7d7eb5450f3ea8a18a91279a377`
- Size: 1,368,020 B
- `pdfimages -list`: 5 images, all Flate raw pixels (`enc=image`), 0 JPEG.

## Method
- `tools/flate_to_jpeg.py` `--quality 80`, same pixel dimensions, no rescale
  (web-PDF Flate raw pixels re-encoded in place; source JPEGs have different
  dimensions, so `jpeg_passthrough.py` could not match them).
- Swapped 5/5, already JPEG 0, skipped 0:
  - 626x505 L: 316,130 B raw -> 68,869 B JPEG
  - 186x140 RGB: 78,120 B -> 10,955 B
  - 303x202 RGB: 183,618 B -> 20,170 B
  - 186x257 RGB: 143,406 B -> 18,815 B
  - 303x224 RGB: 203,616 B -> 19,895 B

## After
- SHA256: `e55d1396715fd7f2616caf22e4c6b2d128b0fe436ac869bd5e5f75ffd61d8266`
- Size: 789,093 B (57.7% of original; saved 578,927 B)
- `pdfimages -list`: all 5 images now `enc=jpeg` (DCTDecode), same dimensions.

## Verification (all on the slimmed copy, before replacing)
(a) pdftotext vs original: plain BYTE-IDENTICAL, -layout BYTE-IDENTICAL
    (50,806 bytes each).
(b) Render diff (pdftoppm -r 100, numpy mean abs diff, gate 0.0005):
    p-1 0.000252, p-2 0.000000, p-3 0.000287, p-4 0.000000,
    p-5 0.000163, p-6 0.000000, p-7 0.000128, p-8 0.000067 —
    WORST 0.000287, PASS.
(c) P8 compare (`tools/p8.py compare --core-p8 core-pt/svg/p8-avaliacao.svg
    --edition-p8 svg/p8-avaliacao.svg --total 150`):
    CLEAN, 150 noted = 150 noted, missing=[], extra_count=0, keydiff=[98]
    (keydiff is informational per tools README; status CLEAN is the gate).
    Note: p8.py reads SVGs, as in the ko-es slim-fix; the slimmed PDF's text
    layer is byte-identical to the original per (a), which was built from
    these SVGs.

## Scratch
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-slim-pt-ja-dec09/`
(orig.web.pdf, slim.web.pdf, flate_to_jpeg.log, orig/slim .txt + -layout .txt,
renderdiff.py/.log, renderdiff/old+new PNGs, p8-compare.log)
