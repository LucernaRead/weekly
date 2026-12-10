# SLIM-LOG — 2026-w51-fr-it web PDF (JPEG passthrough)

- Date: 2026-12-10 ~01:46 UTC (build r1). Reason: `tools/webpdf.py` embeds the photos as FlateDecode raw pixels (1,318,496 B), not JPEG — the builder must slim and measure the web PDF itself, never assume webpdf.py already did it.
- Tool: `tools/flate_to_jpeg.py La-Lucerna-VOL8-fr-it-web.pdf La-Lucerna-VOL8-fr-it-web-pressed.pdf --quality 80` (re-encodes Flate raw pixels in place at exact same dimensions; text/fonts/vector art/geometry untouched; input never overwritten). The pressed file then replaced the production web PDF; the pre-slim Flate file is kept as backup in `scratch-fanout-fr-it-dec09/web-preslim.pdf` (regenerated, 1,318,489 B — 7 bytes of metadata differ from the original 1,318,496 B, text bytes identical).
- Result: swapped 7, already JPEG 0, skipped 0. 1,318,496 B -> 379,606 B (28.8%). Per-image (pdfimages -list, slimmed): P1 626×506 374K -> 46.9K; P2 303×390 208K -> 28.3K; P3 215×335 150K -> 18.0K; P4 303×219 gray 53.6K -> 17.9K; P5 186×140 gray 19.4K -> 9,280 B; P7 186×225 82.2K -> 9,539 B; P8 303×369 180K -> 21.3K. (This edition has 7 photos, not 5 — do not assume 5/5; count them.)
- Verification (builder, before replacing the production file):
  - pdfimages -list: 7/7 jpeg, 0 image (Flate).
  - pikepdf: 7 images, filters `{'/DCTDecode': 7}`.
  - pdftotext: print vs slimmed web byte-identical (51,920 bytes each, `cmp` clean).
  - Render diff (PyMuPDF 100 dpi, pre-slim web vs slimmed web): worst page 0.000206 (P1), all pages <= 0.0005 gate.
  - Page counts: 8/8 (print/slimmed web); P8 min font 11.25 pt in both (PyMuPDF, SOP §1.1 target met).
- New web SHA-256: see WEEKLY-KIT §3 (recorded after replacement). Print PDF / .text.md / ABSTRACT SHAs unchanged by slimming.
