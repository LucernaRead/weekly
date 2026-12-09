# SLIM-LOG — 2026-w51-zh-cn-ru web PDF (2026-12-09)

Web PDF slimmed with `tools/flate_to_jpeg.py` (Knob C): Flate raw-pixel
images re-encoded to JPEG q80 at their exact current dimensions (no
rescale, no source file needed). Print PDF, text.md and everything else
untouched. No commit, no push, no lint (per brief).

## File

- Web PDF: `Lucerna-VOL8.web.pdf` (same filename before/after)
- Old SHA256: `aef11395c219eae332b9716b63ba9ccb713200bfefab8b2b1d9874ff1eb94371`
- Old size: 2,835,391 B
- New SHA256: `be4c4a25342c92e81fcc4a9f474954db1300b20ed6e50390ddc2dd509fb2fd0b`
- New size: 1,520,874 B (53.6% of original; saved 1,314,517 B)
- Print PDF untouched: `Lucerna-VOL8.pdf`
  SHA256 `acee20ce518c51502746402f3a6f7c4c4780409acebd00bb788875234f96a205`
  (21,760,768 B)

## Before state (not already slim)

`pdfimages -list` on the original: 7 images, all `enc=image` (Flate raw
pixels), 0 JPEG. Dimensions 626x470 (p1), 303x227 (p2/p4/p5), 303x457
(p3), 303x404 (p7), 303x202 (p8).

## Slim run

`flate_to_jpeg.py orig.web.pdf slim.web.pdf --quality 80`:
swapped 7, already JPEG 0, skipped 0.

- 626x470 RGB: Flate raw 882,660 B -> JPEG 46,260 B
- 303x227 RGB: Flate raw 206,343 B -> JPEG 17,123 B
- 303x457 RGB: Flate raw 415,413 B -> JPEG 25,498 B
- 303x227 RGB: Flate raw 206,343 B -> JPEG 14,861 B
- 303x227 RGB: Flate raw 206,343 B -> JPEG 14,041 B
- 303x404 RGB: Flate raw 367,236 B -> JPEG 23,321 B
- 303x202 RGB: Flate raw 183,618 B -> JPEG 11,146 B

`pdfimages -list` on the slimmed file: all 7 images `enc=jpeg`, same
dimensions, same placement (69 x-ppi / y-ppi).

## Verification (all three PASS, on the copy before replacing)

(a) pdftotext — slimmed vs original web PDF:
- plain: byte-identical (`cmp` clean, 53,716 B each)
- `-layout`: byte-identical (`cmp` clean)
- extra: slimmed web text also byte-identical to the print PDF text
  (53,716 B)

(b) Render diff — `pdftoppm -png -r 150` both PDFs, per-page mean abs
diff (ko-es `renderdiff.py` method), gate 0.0005:
- p-1: 0.000297, p-2: 0.000152, p-3: 0.000088, p-4: 0.000084,
  p-5: 0.000079, p-6: 0.000000, p-7: 0.000037, p-8: 0.000069
- WORST = 0.000297 <= 0.0005 — PASS

(c) P8 compare — `tools/p8.py compare --core-p8 core-zh-cn/svg/p8-ceyan.svg
--edition-p8 <edition>/svg/p8-ceyan.svg --total 150`:
- core 150 noted, edition 150 noted, status CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[] — PASS (same result as the
  edition's own gates; P8 lives in the SVGs, untouched by this slim)

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-slim-zh-cn-ru-dec09/`
(`orig.web.pdf`, `slim.web.pdf`, `flate.log`, `renderdiff.log`,
`p8-compare.log`, `orig.txt`/`slim.txt`/`print.txt`,
`orig-layout.txt`/`slim-layout.txt`, `renderdiff/old|new/*.png`)
