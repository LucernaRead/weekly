# SLIM-LOG — 2026-w51-de-zh-tw web PDF

Web PDF slimmed personally (de-ko lesson, 2026-12-09: `webpdf.py` output
is Flate raw pixels, not JPEG).

- Tool: `/home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80`
- Input: `Die-Lucerna-VOL8-de-zh-tw.web.pdf` (unslimmed, from `webpdf.py`),
  1,571,343 B
- Output: `Die-Lucerna-VOL8-de-zh-tw.web.pdf` (slim, shipped),
  725,062 B (46.1% of input)
- Images swapped: 5, already JPEG: 0, skipped: 0

| Image | Flate raw | JPEG q80 |
|---|---|---:|
| 626x417 RGB | 783,126 B | 55,442 B |
| 303x232 RGB | 210,888 B | 22,181 B |
| 303x201 RGB | 182,709 B | 15,152 B |
| 303x202 RGB | 183,618 B | 22,793 B |
| 303x123 L | 37,269 B | 10,835 B |

## Verification (all PASS)

- `pdfimages -list` on the slim web PDF: 5/5 jpeg.
- pikepdf image filters: `{'/DCTDecode': 5}`.
- `pdftotext` slim web vs print: byte-identical in default mode AND
  `-layout` mode, 45,941 / 101,556 bytes each.
- Pages: 8, page size 1462.5 x 2025 pts (same as print).
- Render diff (pdftoppm 100 dpi, mean abs diff / 255 — the established
  method, web vs slim): p1 0.000261, p2 0.000000, p3 0.000098,
  p4 0.000154, p5 0.000000, p6 0.000000, p7 0.000057, p8 0.000063 —
  worst 0.000261 ≤ 0.0005 gate.
- Note: print-vs-slim render diff is larger (worst p1 0.001903) because
  webpdf.py downscales the photos to placement size; that is the webpdf
  downscale, not the slim re-encode, and the gate above (web vs slim)
  is the one that measures the slimming (same note as the de-nl
  SLIM-LOG; print-vs-unslimmed-web p1 is 0.001855, so the slim step
  itself adds only 0.000261).
- P8 minimum text span in the slim web PDF: 9.75pt (floor holds).

The unslimmed web PDF is kept only in scratch as backup
(`scratch-fix-de-zh-tw-dec09/web-orig-flate.pdf`); it must not be
shipped.

## Fix round (2026-12-09, proofread round 2 — 3 issues)

Re-slimmed after the fix-round re-render (TC fonts + 2 text fixes).
Same 5 photos, same JPEG sizes as the first slim (photos unchanged);
input grew 1,570,477 → 1,571,343 B and output 724,196 → 725,062 B
from the TC glyph outlines. All verification numbers above are from
the re-slimmed file; the first slim's numbers were input 1,570,477 B,
output 724,196 B, render diff worst 0.000332.
