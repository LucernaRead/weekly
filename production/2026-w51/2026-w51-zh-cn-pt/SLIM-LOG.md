# SLIM-LOG — W51 zh-cn-pt web PDF slim, 2026-12-09

- Tool: `tools/flate_to_jpeg.py --quality 80` (re-encodes Flate raw pixels in place at identical dimensions; text/fonts/vector/geometry untouched; input never overwritten).
- Before: `Lucerna-VOL8.web.pdf` 2,709,231 B, SHA-256 `d113985cf5b83f5d0ddfb1890c8f246a416601b16d7134957782307ea720ab03`, images 7/7 FlateDecode. Original preserved as `web-before.pdf` in scratch `hidden_files/w51/scratch-slim-zh-cn-pt-dec09/`.
- After: `Lucerna-VOL8.web.pdf` 1,394,714 B, SHA-256 `1e993e18806ae12744b2f0ea8d8411c94f5430f7d11e10db8955276b524673f0`, images 7/7 DCTDecode. Swapped 7, skipped 0.
- Verification (script `verify_slim.py`, log `verify_slim.log` in the scratch dir):
  - pdftotext plain before vs after: byte-identical (45,988 B).
  - pdftotext -layout before vs after: byte-identical (96,921 B).
  - pdftotext print vs slimmed web (plain): byte-identical (45,988 B).
  - P8 answer numbers 1-150: all present in slimmed text.
  - Render diff (100 dpi, mean abs diff / 255, max over 8 pages): 0.000347 on page 1, gate <= 0.0005 PASS.
  - `tools/p8.py compare` (core-zh-cn `svg/p8-ceyan.svg` vs edition `svg/p8-ceyan.svg`, total 150): **CLEAN**, 150 noted = 150 noted, missing=[] extra_count=0 keydiff=[] (log `p8-compare.log` in the scratch dir).
- Standing: pure re-encode; no content change. The publish agent MUST use the NEW web SHA `1e993e18…` at insert time (earlier reports cite the pre-slim SHA `d113985c…`).
- Text/print/ABSTRACT SHAs unchanged: text `b1d4ae47…74b8a8` 48,147 B; print `d8ec3de1…14a84c3` 21,621,048 B; ABSTRACT `a6a03c39…801e7` 366 B.
