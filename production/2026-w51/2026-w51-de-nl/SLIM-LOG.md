# SLIM-LOG — 2026-w51-de-nl web PDF (Flate → JPEG re-encode)

- Date: 2026-12-09 ~18:29 UTC. Builder: de-nl fan-out (W51).
- Reason: `tools/webpdf.py` embeds the 5 photos as FlateDecode raw pixels
  (1,193,792 B web PDF), not JPEG — the de-ko lesson (2026-12-09): never
  claim JPEG without measuring with `pdfimages -list` + pikepdf.
- Measured before slimming (both tools agree):
  - `pdfimages -list Die-Lucerna-VOL8-de-nl.web.pdf`: 5/5 `enc: image`
    (Flate), 463K/174K/117K/163K/33.1K; pikepdf filter census: 5/5
    `/FlateDecode`, 0 DCTDecode.
- Tool: `tools/flate_to_jpeg.py Die-Lucerna-VOL8-de-nl.web.pdf
  Die-Lucerna-VOL8-de-nl.web.slim.pdf --quality 80` (same pixel
  dimensions, no resize; only image streams change).
- Result: swapped 5/5, skipped 0 —
  626×417 RGB 783,126 B → 55,442 B; 303×232 RGB 210,888 B → 22,181 B;
  303×201 RGB 182,709 B → 15,152 B; 303×202 RGB 183,618 B → 22,793 B;
  303×123 L 37,269 B → 10,835 B. Input 1,193,792 B → output 347,511 B
  (29.1% of input, < 7 MB).
- Measured after slimming (shipped file is the slimmed one):
  - `pdfimages -list`: 5/5 `enc: jpeg` (54.1K/21.7K/14.8K/22.3K/10.6K);
    pikepdf filter census: 5/5 `/DCTDecode`, 0 Flate.
  - 8 pages, 1462.5 × 2025 pts, same as print.
  - `pdftotext` print vs slim: byte-identical, default mode 46,545 B each,
    `-layout` mode 103,394 B each.
  - P8 minimum span 9.75pt on BOTH print and slimmed web PDFs (321 spans each).
  - Render diff (pdftoppm 100 dpi grayscale, mean abs diff, web vs slim):
    p1 0.000259, p2 0.000000, p3 0.000098, p4 0.000153, p5 0.000000,
    p6 0.000000, p7 0.000057, p8 0.000063 — worst 0.000259 ≤ 0.0005 gate.
  - Note: print-vs-slim render diff is larger (worst p1 0.001499 at 72 dpi)
    because webpdf.py downscales the photos to placement size
    (1200×800 → 626×417); that is the webpdf downscale, not the slim
    re-encode, and the gate above (web vs slim) is the one that measures
    the slim step, per the de-ko precedent.
- The unslimmed web PDF is kept only in scratch
  (`scratch-fanout-de-nl-dec09/web-unslimmed.pdf`); the edition dir ships
  the slimmed file as `Die-Lucerna-VOL8-de-nl.web.pdf`.
