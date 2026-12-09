# SLIM-LOG — 2026-w51-ko-zh-cn web PDF slim (2026-12-09)

Method: `tools/flate_to_jpeg.py` q80, same pixel dimensions, no rescale
(same as the ko-es slim-fix pattern). Print PDF, text.md and all other
files untouched. No commit, no push, no lint run by this agent.
Edition is round-3 FINAL (0 issues, run-log 2026-12-08 23:13 UTC).

## Before (original `Lucerna-VOL8-web.pdf`)

- SHA256: `d2385dc0ca33a89884cb313191ef1909b0e000d58303b438e2567430cb8341c7`
- Size: 2,586,986 bytes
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

- SHA256: `0fa47579e2eabb3a46e6e889b884a7f931f7e1d53f3f7bd68f91b1ba71e59758`
- Size: 1,669,643 bytes (64.5% of original)
- `pdfimages -list`: 6 images, all DCTDecode JPEG (`enc jpeg`)
- Print PDF untouched: `c1b991cb7f14155d938f9b527f58188e445586431f5a6547e0cc17645d97f003`
  (55,071,922 B, matches FIX2-LOG).

## Verification (all three PASS, on the slimmed copy before replacement)

(a) pdftotext byte-identical, plain AND -layout:
    `cmp orig-plain.txt slim-plain.txt` -> identical (51,185 B each);
    `cmp orig-layout.txt slim-layout.txt` -> identical (92,509 B each).
(b) Render diff (pdftoppm -r 100, mean abs diff per page, gate 0.0005):
    p-1 0.000391, p-2 0.000090, p-3 0.000098, p-4 0.000117,
    p-5 0.000000, p-6 0.000000, p-7 0.000328, p-8 0.000078;
    WORST=0.000391 PASS. (Not a degenerate all-zero run: p-1/p-7 are
    nonzero; p-5/p-6 carry no images, so 0.000000 there is genuine.)
(c) p8 compare (`tools/p8.py compare --core-p8 .../core-ko/svg/p8-siheom.svg
    --edition-p8 .../2026-w51-ko-zh-cn/svg/p8-siheom.svg --total 150`):
    CLEAN, 150 noted = 150 noted, missing=[], extra_count=0, keydiff=[].

Scratch (copies, logs, renders):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-slim-ko-zh-cn-dec09/`
