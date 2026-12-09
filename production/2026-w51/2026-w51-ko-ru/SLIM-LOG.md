# SLIM-LOG — 2026-w51-ko-ru web PDF slim (2026-12-09)

Method: `tools/flate_to_jpeg.py` q80, same pixel dimensions, no rescale
(same as the ko-es slim-fix pattern). Print PDF, text.md and all other
files untouched. No commit, no push, no lint run by this agent.

Source: ko-ru round-3 FINAL (0 issues), 2026-12-08 23:39 UTC, publish queue #19.
Original web PDF SHA matches FIX2-LOG.md
(`9a06b4c36c0e82ce3753f0f21f48c3402c4a22350b43cea66f2ec22f3035cddf`).

## Before (original `Lucerna-VOL8-web.pdf`)

- SHA256: `9a06b4c36c0e82ce3753f0f21f48c3402c4a22350b43cea66f2ec22f3035cddf`
- Size: 2,349,462 bytes
- `pdfimages -list`: 6 images, all Flate raw (`enc image`)

## Slimming

- `flate_to_jpeg.py orig.web.pdf slim.web.pdf --quality 80`
- Swapped: 6, already JPEG: 0, skipped: 0
  - 626x470 RGB: 882,660 B raw -> 73,402 B JPEG
  - 303x260 L: 78,780 B -> 16,599 B
  - 303x170 RGB: 154,530 B -> 13,472 B
  - 303x221 L: 66,963 B -> 20,487 B
  - 950x521 L: 494,950 B -> 81,912 B
  - 303x94 RGB: 85,446 B -> 6,169 B

## After (replaced `Lucerna-VOL8-web.pdf` in this dir)

- SHA256: `ce132e49fd6920e6cc1bdc506be64d32d1ff49ad68aa19254b87f9892665f7fb`
- Size: 1,432,119 bytes (61.0% of original)
- `pdfimages -list`: 6 images, all DCTDecode JPEG (`enc jpeg`)
- `pdfinfo`: 8 pages (unchanged)

## Verification (all three PASS, on the slimmed copy before replacement)

(a) pdftotext byte-identical, plain AND -layout:
    `cmp orig-plain.txt slim-plain.txt` -> identical (61,244 B each);
    `cmp orig-layout.txt slim-layout.txt` -> identical (110,412 B each).
(b) Render diff (pdftoppm -r 100, mean abs diff per page, gate 0.0005):
    p-1 0.000391, p-2 0.000090, p-3 0.000098, p-4 0.000117,
    p-5 0.000000, p-6 0.000000, p-7 0.000328, p-8 0.000078;
    WORST=0.000391 PASS. (p-5/p-6 are image-free pages; worst is non-zero,
    same per-page pattern as ko-it — not a suspicious all-zero run.)
(c) p8 compare (`tools/p8.py compare --core-dir core-ko --edition-dir
    2026-w51-ko-ru --target ko --total 150`): CLEAN, 150 noted = 150 noted,
    missing=[], extra_count=0, keydiff=[137, 138, 139] (same informational
    translation re-aim as ko-es / ko-it).

Scratch (copies, logs, renders):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-slim-ko-ru-dec09/`
