# SLIM-LOG — 2026-w51-de-zh-cn web PDF

Web PDF slimmed personally (de-ko lesson, 2026-12-09: `webpdf.py` output
is Flate raw pixels, not JPEG).

- Tool: `/home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80`
- Input: `Die-Lucerna-VOL8-de-zh-cn.web.pdf` (unslimmed, from `webpdf.py`),
  1,480,486 B
- Output: `Die-Lucerna-VOL8-de-zh-cn.web.pdf` (slim, shipped),
  634,205 B (42.8% of input)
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
  `-layout` mode, 45,941 bytes each.
- Pages: 8, page size 1462.5 x 2025 pts (same as print).
- Render diff (pdftoppm 100 dpi, mean abs diff / 255 — the established
  method): worst page 0.000332 (p1), all pages ≤ 0.0005 gate.
- P8 minimum text span in the slim web PDF: 9.75pt (floor holds).

The unslimmed web PDF is kept only in scratch as backup
(`scratch-fanout-de-zh-cn-dec09/web-orig-flate.pdf`); it must not be
shipped.
