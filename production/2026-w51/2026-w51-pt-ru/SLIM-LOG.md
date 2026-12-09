# SLIM-LOG — 2026-w51-pt-ru web PDF (2026-12-09)

Web PDF slimmed with `tools/flate_to_jpeg.py` (q80, same pixel dimensions, no rescale).
Print PDF, text.md and all other files untouched.

## File

- File: `Lucerna-VOL8.web.pdf`
- Old SHA256: `4eb2b64983c3b868369a75c4fdeffb91b801123c9a951c7dacdbd91ad7032bec`
- Old size: 1,181,604 B
- New SHA256: `da7c99c2b7845377b0e99e6c55bd70c0764f191d68ed9639829c2f14dad1090d`
- New size: 602,677 B (51.0% of original)
- Images: 5/5 Flate raw -> JPEG q80, dimensions unchanged
  (626x505 gray, 186x140, 303x202, 186x257, 303x224 RGB);
  `pdfimages -list` on the replaced file confirms all 5 are `jpeg`.

## Verification (all on the slimmed copy, before replacement)

(a) pdftotext byte-identical vs original, plain AND -layout
    (both 55,767 B; `cmp` clean on both).

(b) Render diff (pdftoppm -png -r 150, mean abs diff / 255, gate 0.0005):
    p-1 0.000252, p-2 0.000000, p-3 0.000287, p-4 0.000000,
    p-5 0.000162, p-6 0.000000, p-7 0.000128, p-8 0.000067
    WORST = 0.000287 — PASS.

(c) p8 compare (`tools/p8.py compare --core-dir core-pt --edition-dir
    2026-w51-pt-ru --target pt --total 150`):
    core 150 noted, edition 150 noted, status CLEAN,
    missing=[] extra_count=0 uncertain=[] keydiff=[98]
    (keydiff [98] is the edition's expected deliberate deviation per FIX2-LOG).

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-slim-pt-ru-dec09/`
(orig.web.pdf, slim.web.pdf, orig/slim .txt, renderdiff/, renderdiff.py, renderdiff.log, p8-compare.log)
