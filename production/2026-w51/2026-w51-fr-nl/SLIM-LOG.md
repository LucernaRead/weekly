# SLIM-LOG — 2026-w51-fr-nl web PDF

- Source: `La-Lucerna-VOL8-fr-nl-web.tmp.pdf` (webpdf.py output, 1,320,796 B, 8 pages, 51,794 text bytes; kept only in the build scratch `hidden_files/w51/scratch-fanout-fr-nl-dec09/`, NOT shipped into the edition dir).
- Tool: `tools/flate_to_jpeg.py --quality 80` (the webpdf.py trap: webpdf embeds Flate raw pixels, not JPEG — pre-slim pdfimages showed 7/7 `image` (Flate), 374K + 208K + 150K + 53.6K + 19.4K + 82.2K + 180K raw — the same 7 public-domain pictures as core/fr-ja/fr-ko).
- Output: `La-Lucerna-VOL8-fr-nl-web.pdf`, 381,906 B (28.9% of input), < 7 MB.
- Verification (all green):
  - `pdfimages -list`: 7 images, ALL `jpeg` (7/7). Photo count is the actual layout count (7 public-domain pictures, same as core/fr-ja/fr-ko — never assumed).
  - `pikepdf`: 7/7 DCTDecode, 0 FlateDecode.
  - `pdftotext` print vs web: byte-identical, 51,794 bytes each.
  - Render diff (PyMuPDF 100 dpi, pre-slim web vs slimmed web, MAE — the established metric, same as fr-ja/fr-ko): worst 0.000206 (P1), all ≤ 0.0005.
  - P8 minimum font: 11.25 pt print and web (PyMuPDF; SOP §1.1 target).
  - 8 pages, 1462.5 × 2025 pts.
- Note: the slimmed web PDF (381,906 B) is much smaller than fr-ko's (686,203 B) because this is a Latin-reader edition — no CJK font subsets are embedded (fr-ko carries ~300 KB of CJK KR subsets). The JPEG image sizes are byte-identical to fr-ko's (46.9K / 28.3K / 18.0K / 17.9K / 9280B / 9539B / 21.3K) and the file is far below the 7 MB limit.

## Build history (same tool, same verification, each round)

- r3: tmp 1,321,065 B (51,817 text bytes) → slimmed 382,175 B.
- r4 (P3/P4 heading fixes, final): tmp 1,320,796 B (51,794 text bytes) → slimmed 381,906 B. All rounds: 7/7 jpeg, 7/7 DCTDecode, print/web text byte-identical, worst render MAE 0.000206, P8 min font 11.25 pt.
- Unslimmed web PDF kept only in the build scratch (`hidden_files/w51/scratch-fanout-fr-nl-dec09/La-Lucerna-VOL8-fr-nl-web.tmp.pdf`); no tmp web PDF was shipped into the edition dir (fr-ja's stray tmp blocked its publish agent's `find_web_pdf`, which requires exactly one `*web*.pdf`).
