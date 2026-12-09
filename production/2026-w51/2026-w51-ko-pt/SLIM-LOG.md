# SLIM-LOG — 2026-w51-ko-pt web PDF slim (2026-12-09)

Method: `tools/flate_to_jpeg.py` q80, same pixel dimensions, no rescale
(same as the ko-es slim-fix pattern). Print PDF, text.md and all other
files untouched. No commit, no push, no lint run by this agent.

Source: round-2 FINAL (0 issues), 2026-12-08 22:54 UTC (run-log.md:3788);
web SHA at FINAL matches the pre-slim file on disk.

## Before (original `Lucerna-VOL8-web.pdf`)

- SHA256: `5a52cb8543920c2d89bf8df1fc72a4cf9063b0023afa8adfadd6917435680e14`
- Size: 2,253,365 bytes
- `pdfimages -list`: 6 images, all Flate raw (`enc image`)

## Slimming

- `flate_to_jpeg.py orig.web.pdf slim.web.pdf --quality 80`
  (run with `tools/venv/bin/python`; system python3 lacks pikepdf)
- Swapped: 6, already JPEG: 0, skipped: 0
  - 626x470 RGB: 882,660 B raw -> 73,402 B JPEG
  - 303x260 L: 78,780 B -> 16,599 B
  - 303x170 RGB: 154,530 B -> 13,472 B
  - 303x221 L: 66,963 B -> 20,487 B
  - 950x521 L: 494,950 B -> 81,912 B
  - 303x94 RGB: 85,446 B -> 6,169 B

## After (replaced `Lucerna-VOL8-web.pdf` in this dir)

- SHA256: `fc662432381397ebf2c10f04506965ab672d1d6a9f0cd6e76aa793a2bb41de6d`
- Size: 1,336,022 bytes (59.3% of original)
- `pdfimages -list`: 6 images, all DCTDecode JPEG (`enc jpeg`)
- Post-replacement re-check on the file in this dir: SHA and size match
  the slimmed copy above; 8 pages.

## Verification (all three PASS, on the slimmed copy before replacement)

(a) pdftotext byte-identical, plain AND -layout:
    `cmp orig-plain.txt slim-plain.txt` -> identical (53,526 B each);
    `cmp orig-layout.txt slim-layout.txt` -> identical (106,093 B each).
(b) Render diff (pdftoppm -r 100, mean abs diff per page, gate 0.0005):
    p-1 0.000391, p-2 0.000090, p-3 0.000098, p-4 0.000117,
    p-5 0.000000, p-6 0.000000, p-7 0.000328, p-8 0.000078;
    WORST=0.000391 PASS. (p-5/p-6 are 0.000000 because those pages carry
    no images — only the 6 recompressed images differ; the per-page values
    match ko-it exactly because both editions share the same 6 core-ko
    images at the same positions, and all vector text renders identically.)
(c) p8 compare (`tools/p8.py compare --core-p8 core-ko/svg/p8-siheom.svg
    --edition-p8 2026-w51-ko-pt/svg/p8-siheom.svg --total 150`): CLEAN,
    150 noted = 150 noted, missing=[], extra_count=0,
    keydiff=[137, 138, 139] (same informational translation re-aim as
    ko-es / ko-it).

Scratch (copies, logs, renders):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-slim-ko-pt-dec09/`
