# SLIM-LOG — 2026-w51-de-ru web PDF

- Source web PDF (from `tools/webpdf.py`, 8 pages, 52,022 text bytes):
  `Die-Lucerna-VOL8-de-ru.web.pdf`, 1,304,685 B. All 5 images embedded as
  Flate raw pixels (`pdfimages -list` showed `image` encoding; pikepdf
  confirmed `/FlateDecode` on all 5).
- Slimming: `tools/flate_to_jpeg.py --quality 80` → 458,404 B (35.1% of
  input). Swapped 5/5, already JPEG 0, skipped 0:
  - 626x417 RGB: Flate raw 783,126 B -> JPEG 55,442 B (p1 adventskranz4)
  - 303x232 RGB: Flate raw 210,888 B -> JPEG 22,181 B (p3 weihnachtsmarkt1930)
  - 303x201 RGB: Flate raw 182,709 B -> JPEG 15,152 B (p4 kopfball)
  - 303x202 RGB: Flate raw 183,618 B -> JPEG 22,793 B (p7 lesesaal)
  - 303x123 L: Flate raw 37,269 B -> JPEG 10,835 B (p8 fussball1905)
- Verification (all measured, not claimed):
  - `pdfimages -list` on the slim file: 5/5 `jpeg` encoding.
  - pikepdf `Page.get_images()`: **5/5 DCTDecode, 0 FlateDecode**.
  - `pdftotext -layout` print vs slim web: **byte-identical** (109,906 B,
    md5 `467798479aa45ba730c972a2fe81bea4`); same for the unslimmed web PDF.
  - Page counts: 8/8/8 (print / fat web / slim web). Page size 1462.5 x 2025 pts.
  - Render diff (pdftoppm 100dpi, fat web vs slim web): worst page 0.000332
    (p1), all pages <= 0.0005 gate; p3 0.000123, p4 0.000314, p7 0.000076,
    p8 0.000063, p2/p5/p6 0.0 — clean.
- The slim file REPLACES the fat web PDF as `Die-Lucerna-VOL8-de-ru.web.pdf`
  in this edition dir. The fat original is kept as backup in
  `scratch-fanout-de-ru-dec09/Die-Lucerna-VOL8-de-ru.web.orig-flate.pdf`.
- No fresh proofread needed: pure re-encode, all checks pass (per the Dec 8
  slim-sweep rule). Text/print/ABSTRACT SHAs unchanged.
- Final web SHA-256: `a1cab27984fd1c86d9ed356b4e1cbe4bce184ef8ecf09fe75fadfb9bbe23d420`
  (458,404 B).
