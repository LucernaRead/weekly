# SLIM-LOG — 2026-w51-pt-nl web PDF (2026-12-09)

File: `Lucerna-VOL8.web.pdf` (print PDF `Lucerna-VOL8.pdf` untouched)

Method: `tools/flate_to_jpeg.py --quality 80` — Flate raw pixels re-encoded
to JPEG q80 at exact same pixel dimensions (no rescale). Work done on a copy
in `hidden_files/w51/scratch-slim-pt-nl-dec09/`; original replaced only after
all three verifications passed.

## Before (not already slim — all 5 images FlateDecode raw)
- SHA256: `3cc3aee389af946f4a605b82b4e1b313cd2f9f7b9f4ed3aee96602b99bc6ab6c`
- Size: 935,741 B
- Images: 5 Flate (626x505 gray, 186x140, 303x202, 186x257, 303x224 RGB)

## After
- SHA256: `3f2c68abbe9bac267d3b01692191b2c72054c7d95098d452e6f91a6a68aef209`
- Size: 356,815 B (38.1% of original)
- Swapped: 5, already JPEG: 0, skipped: 0
- `pdfimages -list` on the replaced file: all 5 images now `jpeg` enc.

## Verification (all three PASS, on the slimmed copy before replacement)
(a) pdftotext byte-identical, plain AND -layout:
    plain SHA256 `4319bde5fa42dff8251e3da4bee95e27873f5454c644f1e81510f7dc00353e0f`
    layout SHA256 `fcc9a71d6fc822d5132be696672d1ff90ec49e84ed65af15c0d8a39123d7705f`
(b) Render diff (pdftoppm -r 100, mean abs diff / 255, ko-es method):
    p-1 0.000252, p-2 0.000000, p-3 0.000287, p-4 0.000000,
    p-5 0.000163, p-6 0.000000, p-7 0.000128, p-8 0.000067
    WORST = 0.000287, gate 0.0005 — PASS
(c) P8 compare (`tools/p8.py compare --total 150`,
    core `core-pt/svg/p8-avaliacao.svg` vs edition `svg/p8-avaliacao.svg`):
    core 150 noted, edition 150 noted — status CLEAN, missing=[],
    extra_count=0, uncertain=[], keydiff=[98] (informational only), exit 0

## Post-replacement check
- In-place SHA256 re-verified: `3f2c68abbe9bac267d3b01692191b2c72054c7d95098d452e6f91a6a68aef209`
- Print PDF SHA unchanged: `5b9931684a167f2d6e66d3c7430bc47480ef91e81caceda2ae29ea569383c61c`
- No commit, push, or lint run (per task scope).
