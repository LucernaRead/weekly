# SLIM-LOG — 2026-w51-de-pt web PDF

## Why
`tools/webpdf.py` embeds page images as Flate raw pixels by default
(2026-12-09 de-ko lesson: never claim JPEG without measuring).
The unslimmed web PDF carried 5 images as Flate (`pdfimages -list`
enc `image`, 463K + 174K + 117K + 163K + 33.1K raw).

## What was done (2026-12-09 19:37 UTC)
- Input: `Die-Lucerna-VOL8-de-pt.web.pdf` (webpdf.py output),
  1,200,555 B, 8 pages, pdftotext 46,788 B (byte-identical to print).
- Tool: `/home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py
  <web.pdf> <web.slim.pdf> --quality 80` (same-size re-encode).
- Output: `Die-Lucerna-VOL8-de-pt.web.slim.pdf`, 354,274 B (29.5% of
  input). The slim file replaced the shipped web PDF; the unslimmed
  original is kept at
  `scratch-fanout-de-pt-dec09/Die-Lucerna-VOL8-de-pt.web.orig-flate.pdf`.

## Verification (all measured, not assumed)
- `pdfimages -list` on the slim file: 5/5 images enc `jpeg`
  (p1 626×417 54.1K; p3 303×232 21.7K; p4 303×201 14.8K;
  p7 303×202 22.3K; p8 303×123 gray 10.6K), 0 Flate.
- pikepdf: image filters `{'/DCTDecode': 5}`; pages 8.
- `pdftotext` slim vs print: byte-identical (46,788 B each).
- Render diff (pdftoppm 72 dpi, orig vs slim, mean abs diff / 255):
  p1 0.000332, p2 0.000000, p3 0.000123, p4 0.000314, p5 0.000000,
  p6 0.000000, p7 0.000075, p8 0.000064 — WORST 0.000332, gate 0.0005,
  PASS (see `scratch-fanout-de-pt-dec09/renderdiff.log`).
- P8 clean on the slim render (answers legible, no clip); 8 pages.

## Final web PDF
- `Die-Lucerna-VOL8-de-pt.web.pdf`: 354,274 B,
  SHA-256 `993afd831df3871d416ffeb40d021ca51092347b1e9eacf49d241518e1e2717f`
