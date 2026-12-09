# SLIM-LOG — 2026-w51-pt-de web PDF slim (2026-12-09)

Method: `tools/flate_to_jpeg.py --quality 80` (Knob C) on a copy in
`hidden_files/w51/scratch-slim-pt-de-dec09/`; re-encoded the 5 Flate raw-pixel
images in place at exact same pixel dimensions (no rescale). Print PDF,
text.md and everything else untouched. Same pattern as the ko-es slim-fix
(`scratch-fix-ko-es-slim-dec08/`).

## File

- Web PDF: `Lucerna-VOL8.web.pdf`
- Old SHA256: `b875ebfe83d3834636ccad5d45f308aaf822832dc08aa119e4746ba826f8349f`
- Old size: 937917 bytes
- New SHA256: `9246b824ff09d7d22604535661f58e98c39a9a98adb92ce26b5842945479e976`
- New size: 358991 bytes (38.3% of original)
- Images: 5/5 swapped Flate -> JPEG q80, 0 already JPEG, 0 skipped
  (626x505 gray, 186x140, 303x202, 186x257, 303x224 RGB — dimensions unchanged)
- Print PDF SHA256 unchanged: `f3dbd0021ab5549264755b3ac8f25c19461c7b5a5801dd145ca63f3202178e2f`

## Verification (all three pass, on the slimmed copy before replacement)

(a) pdftotext slim vs original: plain byte-identical, `-layout` byte-identical.
    Slim web text also byte-identical to print PDF text.
(b) Render diff (pdftoppm -r 100, mean abs diff per page, gate 0.0005):
    p-1 0.000252, p-2 0.000000, p-3 0.000287, p-4 0.000000,
    p-5 0.000163, p-6 0.000000, p-7 0.000128, p-8 0.000067 —
    WORST=0.000287 PASS.
(c) `p8.py compare --core-dir core-pt --edition-dir 2026-w51-pt-de --target pt --total 150`:
    rc=0, `status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[98]`
    (keydiff=[98] is the documented deliberate Q98 plural deviation from FIX4-LOG).
