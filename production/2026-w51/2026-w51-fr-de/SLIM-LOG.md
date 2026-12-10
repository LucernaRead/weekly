# SLIM-LOG — 2026-w51-fr-de web PDF (JPEG passthrough)

- Date: 2026-12-09 ~19:41 UTC (build r4, after the P6 chart_note fix and the P5 bridge_match5 widow fix). Reason: `tools/webpdf.py` embeds the 7 photos as FlateDecode raw pixels (1,324,486 B), not JPEG — the de-ko lesson (2026-12-09): the builder must slim and measure the web PDF itself, never assume webpdf.py already did it.
- Tool: `tools/flate_to_jpeg.py La-Lucerna-VOL8-fr-de.web.pdf La-Lucerna-VOL8-fr-de.web.slim.pdf --quality 80` (re-encodes Flate raw pixels in place at exact same dimensions; text/fonts/vector art/geometry untouched; input never overwritten). The slim file then replaced the production web PDF; the pre-slim Flate file is kept as backup in `scratch-fanout-fr-de-dec09/web-preslim.pdf`.
- Result: swapped 7, already JPEG 0, skipped 0. 1,324,486 B -> 385,596 B (29.1%). Per-image (pdfimages -list, slim): P1 626×506 374K -> 46.9K; P2 303×390 208K -> 28.3K; P3 215×335 150K -> 18.0K; P4 303×219 gray 53.6K -> 17.9K; P5 186×140 gray 19.4K -> 9,280 B; P7 186×225 82.2K -> 9,539 B; P8 303×369 180K -> 21.3K. (This edition has 7 photos, not 5 — the de-ko 5/5 count was that edition's photo count.)
- Verification (builder, before replacing the production file):
  - pdfimages -list: 7/7 jpeg, 0 image (Flate).
  - pikepdf: 7 images, filters `{'/DCTDecode': 7}`.
  - pdftotext: print vs slimmed web byte-identical (52,039 bytes each, `cmp` clean).
  - Render diff (pdftoppm 100 dpi, pre-slim web vs slimmed web): worst page 0.000204 (P1), all pages <= 0.0005 gate.
  - Page counts: 8/8 (print/slimmed web); P8 min font 11.25 pt in both (PyMuPDF, SOP §1.1 target met).
- New web SHA-256: see WEEKLY-KIT §3 (recorded after replacement). Print PDF / .text.md / ABSTRACT SHAs unchanged by slimming.
