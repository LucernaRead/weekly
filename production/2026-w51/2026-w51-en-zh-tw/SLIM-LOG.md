# SLIM-LOG — 2026-w51-en-zh-tw web PDF

Web PDF slimmed (correction fix, 2026-12-10: `webpdf.py` output is
Flate raw pixels, not JPEG — the published web PDF shipped unslimmed
at 2,127,148 B).

- Tool: `/home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80`
- Input: `The-Lucerna-VOL8-en-zh-tw.web.pdf` (unslimmed, from `webpdf.py`),
  2,130,319 B
- Output: `The-Lucerna-VOL8-en-zh-tw.web.pdf` (slim, shipped),
  806,513 B (37.9% of input)
- Images swapped: 7, already JPEG: 0, skipped: 0

| Image | Flate raw | JPEG q80 |
|---|---|---:|
| 626x376 L | 235,376 B | 80,634 B |
| 303x316 RGB | 287,244 B | 29,951 B |
| 303x388 L | 117,564 B | 37,364 B |
| 303x338 L | 102,414 B | 31,967 B |
| 303x188 RGB | 170,892 B | 15,970 B |
| 303x372 RGB | 338,148 B | 16,260 B |
| 626x418 RGB | 785,004 B | 88,728 B |

## Verification (all PASS)

- `pdfimages -list` on the slim web PDF: 7/7 jpeg.
- pikepdf image filters: `{'/DCTDecode': 7}`.
- `pdftotext` slim web vs print: byte-identical in default mode AND
  `-layout` mode, 46,512 / 100,250 bytes each.
- Pages: 8, page size 1462.5 x 2025 pts (same as print).
- Render diff (pdftoppm 100 dpi, mean abs diff / 255 — the established
  method, web vs slim): p1 0.000327, p2 0.000187, p3 0.000231,
  p4 0.000217, p5 0.000187, p6 0.000000, p7 0.000058, p8 0.000105 —
  worst 0.000327 ≤ 0.0005 gate.
- Web PDF fonts are TC subsets only: `LucernaNotoSansCJKTC-*` /
  `LucernaNotoSerifCJKTC-*`, 0 CJKsc.
- P8 minimum text span: 11.25pt (SVG-level min font; floor 9.75pt holds).

The unslimmed web PDF is kept only in scratch as backup
(`scratch-correction-en-zh-tw-dec09/web-orig-flate.pdf`); it must not be
shipped.

---

# Re-slim — correction fix round 2 (2026-12-10)

Taiwan-usage fix (搜尋 / 機率 / 帳號・帳單); web PDF re-rendered and
re-slimmed.

- Tool: `/home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80`
- Input: `The-Lucerna-VOL8-en-zh-tw.web.pdf` (unslimmed, from `webpdf.py`),
  2,130,104 B
- Output: `The-Lucerna-VOL8-en-zh-tw.web.pdf` (slim, shipped),
  806,298 B (37.9% of input)
- Images swapped: 7, already JPEG: 0, skipped: 0

| Image | Flate raw | JPEG q80 |
|---|---|---:|
| 626x376 L | 235,376 B | 80,634 B |
| 303x316 RGB | 287,244 B | 29,951 B |
| 303x388 L | 117,564 B | 37,364 B |
| 303x338 L | 102,414 B | 31,967 B |
| 303x188 RGB | 170,892 B | 15,970 B |
| 303x372 RGB | 338,148 B | 16,260 B |
| 626x418 RGB | 785,004 B | 88,728 B |

## Verification (all PASS)

- `pdfimages -list` on the slim web PDF: 7/7 jpeg.
- pikepdf image filters: `{'/DCTDecode': 7}`.
- `pdftotext` slim web vs print: byte-identical in default mode AND
  `-layout` mode, 46,512 / 100,250 bytes each.
- Pages: 8, page size 1462.5 x 2025 pts (same as print).
- Render diff (pdftoppm 100 dpi, mean abs diff / 255 — the established
  method, web vs slim): p1 0.000327, p2 0.000187, p3 0.000231,
  p4 0.000217, p5 0.000187, p6 0.000000, p7 0.000058, p8 0.000105 —
  worst 0.000327 ≤ 0.0005 gate.
- Web PDF fonts are TC subsets only: `LucernaNotoSansCJKTC-*` /
  `LucernaNotoSerifCJKTC-*`, 0 CJKsc.

The unslimmed web PDF is kept only in scratch as backup
(`scratch-correction-en-zh-tw-r2-dec09/web-orig-flate.pdf`); it must not be
shipped.
