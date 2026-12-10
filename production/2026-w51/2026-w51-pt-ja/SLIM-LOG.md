# SLIM-LOG — 2026-w51-pt-ja web PDF slim (FIX6, 2026-12-10 UTC)

Date: 2026-12-10 (UTC)
File: `Lucerna-VOL8.web.pdf` (print PDF `Lucerna-VOL8.pdf` untouched)

## Before (FIX6 webpdf.py output, pre-slim)
- SHA256: `815e892a799753f5cceb667db6500297b864f4f02697c4c2ae1c71b311a6a54c`
- Size: 1,365,829 B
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
- SHA256: `dea954f449f6bb699c274f27d35e566aef6e36058de2bd29adddb4f9698789b5`
- Size: 786,902 B (57.6% of the pre-slim web PDF; saved 578,927 B)
- `pdfimages -list`: all 5 images now `enc=jpeg` (DCTDecode), same dimensions.

## Verification (all on the slimmed copy, before replacing)
(a) pdftotext vs print: plain BYTE-IDENTICAL, -layout BYTE-IDENTICAL
    (50,818 B / 107,492 B each; md5 plain `e27217d7824dc25f91c72f022159ca74`).
(b) pikepdf: 5/5 DCTDecode, 0 Flate.
(c) Render diff (PyMuPDF 100 DPI, numpy mean abs diff, gate 0.0005):
    p-1 0.000252, p-2 0.000000, p-3 0.000333, p-4 0.000000,
    p-5 0.000176, p-6 0.000000, p-7 0.000135, p-8 0.000070 —
    WORST 0.000333, PASS.
(d) `pdffonts` on the slimmed web PDF: 18 CJKJP subsets, 0 CJKSC.
(e) P8 compare (`tools/p8.py compare`, reads the SVGs the slimmed PDF was
    built from): CLEAN, 150 noted = 150 noted, missing=[], extra_count=0,
    keydiff=[98] (deliberate Q98 fix; see FIX4-LOG.md).

## Scratch
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-pt-ja-r6-dec09/slim/`
(orig.web.pdf, flate_to_jpeg log, print/slim .txt + -layout .txt,
renderdiff log)

## Previous slim (FIX5, 2026-12-10, superseded by the FIX6 re-render)
- Before: `566b12fd456f76a58b7bcf67fbfc8ea44f77c0855b7a48b11fa415aba8821d38`
  (1,364,743 B, Flate web PDF from the FIX5 build).
- After: `49a19cb0012fee617dbc5d87d2fe5e37093d33f7cd674eab06478000a07a818a`
  (785,816 B, 57.6%). Same 5 images, same q80 method, worst render diff
  0.000287. That web PDF was the published one; the FIX6 web PDF above
  replaces it (correction publish is a separate agent's job).

## Earlier slim (2026-12-09, superseded by FIX5)
- Before: `217df9bd45ede17ef3c7bfbd2503b092c6b0b7d7eb5450f3ea8a18a91279a377`
  (1,368,020 B, Flate web PDF from the FIX4 build).
- After: `e55d1396715fd7f2616caf22e4c6b2d128b0fe436ac869bd5e5f75ffd61d8266`
  (789,093 B, 57.7%). Same 5 images, same q80 method, worst render diff
  0.000287.
