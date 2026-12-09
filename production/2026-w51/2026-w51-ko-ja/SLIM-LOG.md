# SLIM-LOG — 2026-w51-ko-ja web PDF slim (2026-12-09)

Method: `tools/flate_to_jpeg.py --quality 80` (re-encode Flate raw pixels to
JPEG q80 at current dimensions, no rescale). Print PDF, text.md and all
other files untouched (print SHA `5118027a…5038`, text.md SHA `7f211548…5033`
both still match the run-log FINAL SHAs). No commit / push / lint run by
this agent.

## File

- Web PDF: `Lucerna-VOL8-web.pdf`
- Old: SHA256 `9d053485f65d0bb72b0a5d50756114266850637d8f401c8f2d0b30eab8440969`, 2769958 B
- New: SHA256 `0c91ce5302f77ab4b36748596a38c5e8263941176da9420e754c4156cd3d7078`, 1852615 B (66.9% of original)

## Tool output

- Swapped 6/6 images (626x470 RGB, 303x260 L, 303x170 RGB, 303x221 L,
  950x521 L, 303x94 RGB); already JPEG 0, skipped 0.
- Post-slim `pdfimages -list`: all 6 images `enc jpeg`, same dimensions.

## Verification (all on the slimmed copy, before replacing)

(a) pdftotext vs original: plain `cmp` identical, `-layout` `cmp` identical — PASS
(b) Render diff (pdftoppm -r 100, mean abs diff / 255, per page):
    pg-1 0.000391, pg-2 0.000090, pg-3 0.000098, pg-4 0.000117,
    pg-5 0.000000, pg-6 0.000000, pg-7 0.000328, pg-8 0.000078;
    WORST 0.000391 ≤ 0.0005 — PASS
    (pg-5/pg-6 are 0.000000 because they carry no images — `pdfimages -list`
    shows images only on pages 1, 2, 3, 4, 7, 8; the six image pages all
    show non-zero diffs, so the script is not returning a false all-zero.)
(c) p8 compare `--total 150` (core-ko `svg/p8-siheom.svg` vs edition
    `svg/p8-siheom.svg`): CLEAN, 150 noted = 150 noted, missing=[],
    extra_count=0, keydiff=[137, 138, 139] (informational only) — PASS

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-slim-ko-ja-dec09/`
(orig.pdf, slim.pdf, text extracts, renderdiff/, renderdiff.py, renderdiff.log, p8-compare.log)
