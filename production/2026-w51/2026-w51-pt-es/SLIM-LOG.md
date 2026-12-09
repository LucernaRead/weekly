# SLIM-LOG — 2026-w51-pt-es web PDF slim (2026-12-09)

Method: `tools/flate_to_jpeg.py` (Knob C), JPEG q80, same pixel dimensions,
no rescale. Only the 5 image XObjects in the web PDF were re-encoded;
text, fonts, vector art, page geometry untouched. Print PDF, text.md and
all other files untouched. No commit, no push, no lint (per brief).

## File

- Web PDF: `Lucerna-VOL8.web.pdf` (same filename before/after)

## Before / after

- Old SHA256: `4ec7c79caa06c46f3d9efb7b4a36aeba320c36370a1b7824f1abad817c7a2a24`
- Old size: 937,142 B
- New SHA256: `444926c01896066efb1be590aec802fcf365eb102ef3232c391eea652285b2aa`
- New size: 358,216 B (38.2% of original; saved 578,926 B)

## Images (`pdfimages -list`)

Before: 5 images, all Flate raw (`enc image`):
626x505 gray, 186x140 rgb, 303x202 rgb, 186x257 rgb, 303x224 rgb.
After: all 5 `enc jpeg`, same dimensions, same placement (69/34 ppi unchanged).

Per-image re-encode (from `flate_to_jpeg.py` output):
- 626x505 L: Flate raw 316,130 B -> JPEG 68,869 B
- 186x140 RGB: Flate raw 78,120 B -> JPEG 10,955 B
- 303x202 RGB: Flate raw 183,618 B -> JPEG 20,170 B
- 186x257 RGB: Flate raw 143,406 B -> JPEG 18,815 B
- 303x224 RGB: Flate raw 203,616 B -> JPEG 19,895 B
- already JPEG: 0; skipped: 0

## Verification (all three PASS, on the slimmed copy before replacing)

(a) `pdftotext` slimmed vs original — byte-identical, plain AND `-layout`
    (50,058 B each). Also byte-identical to the print PDF
    (`Lucerna-VOL8.pdf`) text. Re-checked after replacement in place:
    `FINAL-TEXT-IDENTICAL`.
(b) Render diff (pdftoppm -r 100, ko-es `renderdiff.py` method, gate 0.0005):
    p-1 0.000252, p-2 0.000000, p-3 0.000287, p-4 0.000000,
    p-5 0.000163, p-6 0.000000, p-7 0.000128, p-8 0.000067.
    WORST = 0.000287 — PASS.
(c) P8 gate: `tools/p8.py compare --core-dir .../core-pt --edition-dir
    .../2026-w51-pt-es --target pt --total 150` — CLEAN, 150 = 150 noted,
    missing=[], extra_count=0, keydiff=[98], exit 0.
    (p8.py reads the edition SVGs; the slimmed PDF's page-8 text was
    additionally verified byte-identical to the original web PDF's page 8.)

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-slim-pt-es-dec09/`
(orig.web.pdf, slim.web.pdf, slim.log, orig/slim plain+layout txt,
print-plain.txt, renderdiff/ old+new PNGs, renderdiff.py/log,
p8-compare.log/json, orig/slim-p8.txt, final-plain.txt)
