# SLIM-LOG — 2026-w51-ko-fr web PDF slim (2026-12-09)

File: `Lucerna-VOL8.web.pdf` (print PDF, text.md and everything else untouched)

## Before
- SHA256: `f8b297ffcdb4336fedf7c25b22145dc49edd9f03c3dc3ae1e231f1979b9bd036`
- Size: 2,268,725 bytes
- Images: 6 × Flate raw pixels (pdfimages `enc=image`), 0 JPEG

## Method
- `tools/flate_to_jpeg.py orig.web.pdf slim.web.pdf --quality 80`
  (re-encode in place at exact same pixel dimensions, no rescale)
- Swapped 6/6, skipped 0, already-JPEG 0:
  - 626x470 RGB: 882,660 B -> 73,402 B
  - 303x260 L: 78,780 B -> 16,599 B
  - 303x170 RGB: 154,530 B -> 13,472 B
  - 303x221 L: 66,963 B -> 20,487 B
  - 950x521 L: 494,950 B -> 81,912 B
  - 303x94 RGB: 85,446 B -> 6,169 B

## After
- SHA256: `e20b19b66bf7a891b4901205512f433f30e0bda39becbc0a8f45e499686e346e`
- Size: 1,351,382 bytes (59.6% of original)
- Images: 6/6 JPEG (DCTDecode), 0 Flate remaining

## Verification (all on the slimmed copy, before replacement)
- (a) pdftotext plain: byte-identical (`cmp` clean); pdftotext -layout: byte-identical
- (b) Render diff (pdftoppm -r 100, mean abs diff / 255, ko-es renderdiff.py method):
  p-1 0.000391, p-2 0.000090, p-3 0.000098, p-4 0.000117, p-5 0.000000,
  p-6 0.000000, p-7 0.000328, p-8 0.000078 — WORST 0.000391, gate 0.0005, PASS
- (c) p8 compare (`tools/p8.py compare --core-p8 core-ko/svg/p8-siheom.svg
  --edition-p8 2026-w51-ko-fr/svg/p8-siheom.svg --total 150`):
  core 150 noted, edition 150 noted, status CLEAN, missing=[], extra_count=0,
  keydiff=[137, 138, 139] (translation re-aims, informational)

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-slim-ko-fr-dec09/`
