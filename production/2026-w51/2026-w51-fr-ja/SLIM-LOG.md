# SLIM-LOG — 2026-w51-fr-ja web PDF

- Source: `La-Lucerna-VOL8-fr-ja-web.tmp.pdf` (webpdf.py output, 1,792,830 B, 8 pages, 54,006 text bytes).
- Tool: `tools/flate_to_jpeg.py --quality 80` (the webpdf.py trap: webpdf embeds
  Flate raw pixels, not JPEG — pre-slim pdfimages showed 7/7 `image` (Flate),
  374K + 208K + 150K + 53.6K + 19.4K + 82.2K + 180K raw).
- Output: `La-Lucerna-VOL8-fr-ja-web.pdf`, 853,940 B (47.6% of input), < 7 MB.
- Verification (all green):
  - `pdfimages -list`: 7 images, ALL `jpeg` (7/7). Photo count is the actual
    layout count (7 public-domain pictures, same as core/fr-it — never assumed).
  - `pikepdf`: 7/7 DCTDecode, 0 FlateDecode.
  - `pdftotext` print vs web: byte-identical, 54,006 bytes each.
  - Render diff (PyMuPDF 100 dpi, pre-slim web vs slimmed web, MAE — the
    established metric, same as fr-it): worst 0.000206 (P1), all ≤ 0.0005.
    (RMS on the same data reads up to 0.001861 — RMS is NOT the gate metric;
    fr-it's 0.000206 is also MAE. Max single-channel change 41 levels, P2.)
  - P8 minimum font: 11.25 pt print and web (PyMuPDF; SOP §1.1 target).
  - 8 pages, 1462.5 × 2025 pts.
- Note: the slimmed web PDF (853,940 B) is larger than fr-it's (379,606 B)
  because the Japanese edition embeds CJK JP font subsets
  (e.g. LucernaNotoSerifCJKJP-Bold alone is 313,596 bytes). That is inherent
  to a Japanese text layer, not a slimming failure; the images are
  byte-identical in size to fr-it's (46.9K / 28.3K / 18.0K / 17.9K / 9280B /
  9539B / 21.3K) and the file is far below the 7 MB limit.

## Build r5 (fix round, 2026-12-10 — see FIX-LOG.md)

- Source: `La-Lucerna-VOL8-fr-ja-web.tmp.pdf` (webpdf.py output, 1,792,840 B,
  8 pages, 54,004 text bytes — 2 fewer than r4: line-break placement only,
  content identical).
- Tool: `tools/flate_to_jpeg.py --quality 80` (same as r4).
- Output: `La-Lucerna-VOL8-fr-ja-web.pdf`, 853,950 B (47.6% of input), < 7 MB.
- Verification (all green):
  - `pdfimages -list`: 7 images, ALL `jpeg` (7/7).
  - `pikepdf`: 7/7 DCTDecode, 0 FlateDecode.
  - `pdftotext` print vs web: byte-identical, 54,004 bytes each.
  - Render diff (PyMuPDF 100 dpi, pre-slim web vs slimmed web, MAE):
    worst 0.000206 (P1), all ≤ 0.0005 — identical worst to r4.
  - P8 minimum font: 11.25 pt print and web (PyMuPDF; SOP §1.1 target).
  - 8 pages, 1462.5 × 2025 pts.
- Unslimmed web PDF kept only as
  `scratch-fix-fr-ja-dec09/web-orig-flate.pdf`.
