# SLIM-LOG — 2026-w51-fr-pt web PDF

- Source: `La-Lucerna-VOL8-fr-pt-web.tmp.pdf` (webpdf.py output, 1,322,852 B,
  8 pages, 52,148 text bytes; kept only in the build scratch
  `hidden_files/w51/scratch-fanout-fr-pt-dec09/`, NOT shipped into the
  edition dir).
- Tool: `tools/flate_to_jpeg.py --quality 80` (the webpdf.py trap: webpdf
  embeds Flate raw pixels, not JPEG — pre-slim pdfimages showed 7/7
  `image` (Flate), the same 7 public-domain pictures as core/fr-ja/fr-ko).
- Output: `La-Lucerna-VOL8-fr-pt-web.pdf`, 383,962 B (29.0% of input),
  < 7 MB.
- Verification (all green):
  - `pdfimages -list`: 7 images, ALL `jpeg` (7/7). Photo count is the
    actual layout count (7 public-domain pictures, same as core/fr-ja/fr-ko
    — never assumed).
  - `pikepdf`: 7/7 DCTDecode, 0 FlateDecode.
  - `pdftotext` print vs web: byte-identical, 52,148 bytes each.
  - Render diff (PyMuPDF 100 dpi, pre-slim web vs slimmed web, MAE — the
    established metric, same as fr-ja/fr-ko/fr-nl): worst 0.000206 (P1),
    all ≤ 0.0005.
  - P8 minimum font: 11.25 pt print and web (PyMuPDF; SOP §1.1 target).
  - 8 pages, 1462.5 × 2025 pts.
- Note: the slimmed web PDF (383,962 B) is close to fr-nl's (381,906 B)
  because this is a Latin-reader edition — no CJK font subsets are
  embedded (fr-ko carries ~300 KB of CJK KR subsets). The file is far
  below the 7 MB limit.

## Build history (same tool, same verification)

- r1 (final): tmp 1,322,852 B (52,148 text bytes) → slimmed 383,962 B.
  7/7 jpeg, 7/7 DCTDecode, print/web text byte-identical, worst render
  MAE 0.000206, P8 min font 11.25 pt.
- Unslimmed web PDF kept only in the build scratch
  (`hidden_files/w51/scratch-fanout-fr-pt-dec09/La-Lucerna-VOL8-fr-pt-web.tmp.pdf`);
  no tmp web PDF was shipped into the edition dir (fr-ja's stray tmp
  blocked its publish agent's `find_web_pdf`, which requires exactly one
  `*web*.pdf`).
