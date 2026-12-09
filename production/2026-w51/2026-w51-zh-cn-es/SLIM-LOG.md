# SLIM-LOG — 2026-w51-zh-cn-es web PDF (2026-12-09)

Web PDF slimmed with `tools/flate_to_jpeg.py --quality 80` (re-encode Flate
raw pixels to JPEG q80 in place, same pixel dimensions, no rescale).
Print PDF, text.md and all other files untouched. No commit / push / lint.

## File

- `Lucerna-VOL8.web.pdf`

## Before / after

- Old SHA256: `0cb2a8327af93287dbfc70fbcfb0e0f0e90c583444841f46e09169f4098937c0`
- Old size: 2,688,481 bytes
- New SHA256: `e21090d73f09e2edd5ea0ee21a4de363bd2c050e17696d2592c93269062cb1c8`
- New size: 1,373,964 bytes (51.1% of original)

## What changed

- 7 image XObjects, all FlateDecode raw pixels → DCTDecode JPEG q80,
  dimensions unchanged:
  - p1 626x470: 882,660 B → 46,260 B
  - p2 303x227: 206,343 B → 17,123 B
  - p3 303x457: 415,413 B → 25,498 B
  - p4 303x227: 206,343 B → 14,861 B
  - p5 303x227: 206,343 B → 14,041 B
  - p7 303x404: 367,236 B → 23,321 B
  - p8 303x202: 183,618 B → 11,146 B
- Skipped: 0, already JPEG: 0.

## Verification (all on the slimmed copy, before replacement)

(a) pdftotext, slimmed vs original: plain byte-identical AND -layout
    byte-identical (46,869 bytes each). PASS
(b) Render diff (pdftoppm -r 150, per-page mean abs diff, ko-es method):
    p1 0.000297, p2 0.000152, p3 0.000088, p4 0.000084, p5 0.000079,
    p6 0.000000, p7 0.000037, p8 0.000069 — WORST 0.000297, gate 0.0005. PASS
(c) `tools/p8.py compare --core-dir production/2026-w51/core-zh-cn
    --edition-dir production/2026-w51/2026-w51-zh-cn-es --target zh-cn
    --total 150`: CLEAN, 150 noted = 150 noted, missing=[], extra_count=0,
    uncertain=[], keydiff=[]. PASS

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-slim-zh-cn-es-dec09/`
(orig.web.pdf, slim.web.pdf, flate.log, orig/slim-plain.txt, orig/slim-layout.txt,
renderdiff/old+new PNGs, renderdiff.py, renderdiff.log, p8-compare.log)
