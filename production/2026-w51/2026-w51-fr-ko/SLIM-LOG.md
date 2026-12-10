# SLIM-LOG — 2026-w51-fr-ko web PDF

- Source: `La-Lucerna-VOL8-fr-ko-web.tmp.pdf` (webpdf.py output, 1,625,105 B, 8 pages, 52,037 text bytes).
- Tool: `tools/flate_to_jpeg.py --quality 80` (the webpdf.py trap: webpdf embeds
  Flate raw pixels, not JPEG — pre-slim pdfimages showed 7/7 `image` (Flate),
  374K + 208K + 150K + 53.6K + 19.4K + 82.2K + 180K raw).
- Output: `La-Lucerna-VOL8-fr-ko-web.pdf`, 686,215 B (42.2% of input), < 7 MB.
- Verification (all green):
  - `pdfimages -list`: 7 images, ALL `jpeg` (7/7). Photo count is the actual
    layout count (7 public-domain pictures, same as core/fr-ja — never assumed).
  - `pikepdf`: 7/7 DCTDecode, 0 FlateDecode.
  - `pdftotext` print vs web: byte-identical, 52,037 bytes each.
  - Render diff (PyMuPDF 100 dpi, pre-slim web vs slimmed web, MAE — the
    established metric, same as fr-ja): worst 0.000206 (P1), all ≤ 0.0005.
  - P8 minimum font: 11.25 pt print and web (PyMuPDF; SOP §1.1 target).
  - 8 pages, 1462.5 × 2025 pts.
- Note: the slimmed web PDF (686,215 B) is larger than fr-it's (379,606 B)
  because the Korean edition embeds CJK KR font subsets
  (e.g. LucernaNotoSerifCJKKR-Regular alone is 148,192 bytes). That is inherent
  to a Korean text layer, not a slimming failure; the images are
  byte-identical in size to fr-ja's (46.9K / 28.3K / 18.0K / 17.9K / 9280B /
  9539B / 21.3K) and the file is far below the 7 MB limit.

## Build history (same tool, same verification, each round)

- r2: tmp 1,624,646 B (52,049 text bytes) → slimmed 685,756 B.
- r3 (P2 ET VOUS rewording): tmp 1,625,086 B (52,039 text bytes) → slimmed 686,196 B.
- r4 (P8 key-28 note rewording): tmp 1,625,087 B (52,041 text bytes) → slimmed 686,197 B.
- r5 (P8 key-112 note rewording, final): tmp 1,625,105 B (52,037 text bytes) → slimmed
  686,215 B. All rounds: 7/7 jpeg, 7/7 DCTDecode, print/web text byte-identical,
  worst render MAE 0.000206, P8 min font 11.25 pt.
- r6 (P5 `cine_note` rewording, fix round): tmp 1,625,093 B (52,037 text bytes) →
  slimmed 686,203 B. Same verification, all green (7/7 jpeg, 7/7 DCTDecode,
  print/web text byte-identical, worst render MAE 0.000206, P8 min font 11.25 pt).
- Unslimmed web PDF kept only in the build scratch
  (`hidden_files/w51/scratch-fanout-fr-ko-dec09/build/La-Lucerna-VOL8-fr-ko-web.tmp.pdf`);
  no tmp web PDF was shipped into the edition dir (fr-ja's stray tmp blocked its
  publish agent's `find_web_pdf`, which requires exactly one `*web*.pdf`).
