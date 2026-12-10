# SLIM-LOG — 2026-w51-fr-ru web PDF

- Source: `La-Lucerna-VOL8-fr-ru-web.tmp.pdf` (webpdf.py output, 1,582,906 B,
  8 pages, 59,167 text bytes; kept only in the build scratch
  `hidden_files/w51/scratch-fanout-fr-ru-dec09/`, NOT shipped into the
  edition dir).
- Tool: `tools/flate_to_jpeg.py --quality 80` (the webpdf.py trap: webpdf
  embeds Flate raw pixels, not JPEG — pre-slim pdfimages showed 7/7
  `image` (Flate), the same 7 public-domain pictures as core/fr-pt).
- Output: `La-Lucerna-VOL8-fr-ru-web.pdf`, 644,016 B (40.7% of input),
  < 7 MB. SHA-256 `ff5cc46222da453d235aa1122b20a0f5f8998ccc585f6dc8486936cfb48944ab`.
- Verification (all green):
  - `pdfimages -list`: 7 images, ALL `jpeg` (7/7). Photo count is the
    actual layout count (7 public-domain pictures, same as core/fr-pt
    — never assumed).
  - `pikepdf`: 7/7 DCTDecode, 0 FlateDecode.
  - `pdftotext` print vs web: byte-identical, 59,167 bytes each
    (116,438 bytes each with `-layout`).
  - Render diff (PyMuPDF 100 dpi, pre-slim web vs slimmed web, MAE — the
    established metric, same as fr-pt/fr-ja/fr-ko/fr-nl): worst 0.000206 (P1),
    all ≤ 0.0005.
