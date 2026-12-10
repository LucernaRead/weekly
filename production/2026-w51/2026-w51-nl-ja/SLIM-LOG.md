# SLIM-LOG — 2026-w51-nl-ja web PDF

Web PDF slimmed (FIX7 re-slim, 2026-12-10: `webpdf.py` output is Flate
raw pixels, not JPEG).

- Tool: `/home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80`
- Input: `Lucerna-VOL8.web.pdf` (unslimmed, from `webpdf.py`),
  2,005,385 B
- Output: `Lucerna-VOL8.web.pdf` (slim, shipped),
  878,804 B (43.8% of input)
- Images swapped: 8, already JPEG: 0, skipped: 0

| Image | Flate raw | JPEG q80 |
|---|---|---:|
| 626x402 gray | 159,904 B | 49,370 B |
| 303x304 gray | 56,151 B | 13,653 B |
| 303x455 gray | 105,922 B | 32,095 B |
| 303x185 gray | 41,382 B | 13,588 B |
| 303x201 RGB | 117,702 B | 12,529 B |
| 303x227 RGB | 154,169 B | 21,465 B |
| 626x412 RGB | 608,984 B | 61,952 B |
| 303x227 RGB | 96,248 B | 9,177 B |

## Verification (all PASS)

- `pdfimages -list` on the slim web PDF: 8/8 jpeg.
- pikepdf image filters: `{'/DCTDecode': 8}`.
- `pdftotext` slim web vs print: byte-identical in default mode AND
  `-layout` mode, 55,810 / 119,371 bytes each.
- Pages: 8, page size 1462.5 x 2025 pts (same as print).
- Render diff (PyMuPDF 100 dpi, mean abs diff / 255 — the established
  method, web vs slim): p1 0.000210, p2 0.000072, p3 0.000111,
  p4 0.000092, p5 0.000106, p6 0.000143, p7 0.000337, p8 0.000064 —
  worst 0.000337 ≤ 0.0005 gate.
- P8 minimum text span in the slim web PDF: 10.12pt (floor 9.75pt holds).

The unslimmed web PDF is kept only in scratch as backup
(`scratch-correction-nl-ja-dec09/web-orig-flate.pdf`); it must not be
shipped.

## Fix round (2026-12-10, FIX7 — Japanese layer SC → JP fonts)

Re-slimmed after the FIX7 re-render (JP fonts; no text changed — the
text layer md5 is identical to build 10, `118aae20…`). Input
2,005,385 B (was 2,024,342 B at build 10) and output 878,804 B (was
897,761 B) — the small change is the JP glyph outlines. All
verification numbers above are from the re-slimmed file.
