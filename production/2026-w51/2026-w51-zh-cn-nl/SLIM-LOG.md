# SLIM-LOG — 2026-w51-zh-cn-nl web PDF (2026-12-09)

File: `Lucerna-VOL8.web.pdf` (print PDF `Lucerna-VOL8.pdf` untouched)

Method: `tools/flate_to_jpeg.py` q80, re-encode in place at exact same
pixel dimensions, no rescale. (jpeg_passthrough cannot apply: the web
PDF's images are web-resolution downscales with no byte-exact source
JPEG — same situation as pt-zh-tw, per flate_to_jpeg.py docstring.)

## Before
- SHA256: b36748f81aa96f0d282ec97cb3d2ef65f4a047bb681feca0b328749838ef70ac
- Size: 2,699,095 B
- pdfimages -list: 7 images, all enc=image (Flate raw pixels), 0 JPEG

## Slim run
- swapped: 7 (626x470, 303x227, 303x457, 303x227, 303x227, 303x404, 303x202 — all RGB)
- already JPEG: 0; skipped: 0
- Output: 1,384,578 B (51.3% of input)

## After
- SHA256: f77009c89a5f1c0283f2d8418bd52f12dd15261ab91930a18acba2990ac25446
- Size: 1,384,578 B
- pdfimages -list: 7 images, all enc=jpeg, dimensions unchanged

## Verification (all on the slimmed copy, before replacement)
- (a) pdftotext plain: BYTE-IDENTICAL (45,635 B both)
- (a) pdftotext -layout: BYTE-IDENTICAL
- (b) render diff (pdftoppm 100 DPI, mean abs diff per page, gate 0.0005):
  p1 0.000297, p2 0.000151, p3 0.000089, p4 0.000084, p5 0.000078,
  p6 0.000000, p7 0.000037, p8 0.000069 — WORST 0.000297 PASS
- (c) p8 compare core-zh-cn vs edition (tools/p8.py, total 150):
  CLEAN, 150 noted = 150 noted, missing=[], extra_count=0, keydiff=[]

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-slim-zh-cn-nl-dec09/`
