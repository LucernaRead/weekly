# Web PDF slim — 2026-w51-pt-zh-tw

Date: 2026-12-09 (UTC). Method: same as the ko-es slim-fix
(`scratch-fix-ko-es-slim-dec08`): `tools/flate_to_jpeg.py` q80,
re-encode in place at exact pixel dimensions, no rescale.
Print PDF, text.md and everything else untouched.

## File

- Web PDF: `Lucerna-VOL8.web.pdf`
- Old: 1,426,719 B, sha256 `28ba11ad495b0ddf86b1a6ccb2224c176fb202a3aa93a2edc98e1062dba2763c`
- New: 847,792 B (59.4% of old), sha256 `e68d535d5517e33b1c5681e4a6da8e526dd902b5bc225f300e4ee600acadc549`
- Print PDF untouched: `Lucerna-VOL8.pdf` sha256 `baa31a9248be67e35144d07e952f4543756ae65e8c58feb8cc4db6dd0376b4c9`

## Images swapped (5/5, 0 already JPEG, 0 skipped)

- 626x505 L: Flate raw 316,130 B -> JPEG 68,869 B
- 186x140 RGB: Flate raw 78,120 B -> JPEG 10,955 B
- 303x202 RGB: Flate raw 183,618 B -> JPEG 20,170 B
- 186x257 RGB: Flate raw 143,406 B -> JPEG 18,815 B
- 303x224 RGB: Flate raw 203,616 B -> JPEG 19,895 B

Post-slim `pdfimages -list`: all 5 images `enc jpeg`.

## Verification (all on the slimmed copy, before replacement)

(a) pdftotext: plain AND -layout byte-identical to the original
    (48,368 bytes each; `cmp` clean on both).
(b) Render diff (`pdftoppm -r 100`, per-page mean abs diff, same method
    as ko-es `renderdiff.py`): worst 0.000287 (p-3), gate 0.0005 — PASS.
    p-1 0.000252, p-2 0.000000, p-3 0.000287, p-4 0.000000,
    p-5 0.000163, p-6 0.000000, p-7 0.000128, p-8 0.000067.
(c) p8 gate (`tools/p8.py compare --core-dir core-pt --edition-dir . --target pt --total 150`):
    core 150 noted, edition 150 noted — status CLEAN, missing=[],
    extra_count=0, uncertain=[], keydiff=[98] (informational only,
    same class as ko-es keydiff [137, 138, 139]).

Scratch (logs, renders, copies):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-slim-pt-zh-tw-dec09/`
