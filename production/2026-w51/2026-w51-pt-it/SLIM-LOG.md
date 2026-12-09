# SLIM-LOG — W51 pt-it web PDF slim, 2026-12-09

- Tool: `tools/flate_to_jpeg.py --quality 80` (re-encodes Flate raw pixels in place at identical dimensions; text/fonts/vector/geometry untouched; input never overwritten).
- Before: `Lucerna-VOL8.web.pdf` 934,254 B, SHA-256 `8eeb1ae4309606db9fde22691ba39d03f80c3ea156771592aa2aae2d337a7fd3`, images 5/5 FlateDecode. Original preserved as `web-before.pdf` in scratch `hidden_files/w51/scratch-slim-pt-it-dec09/`.
- After: `Lucerna-VOL8.web.pdf` 355,328 B (38.0% of input), SHA-256 `384f04c157edb6e91d5f9f472af56ded0b52b1b4d39f5daeec56be78924e2e2d`, images 5/5 DCTDecode. Swapped 5, skipped 0, already JPEG 0.
- Verification (script `verify_slim.py`, log `verify_slim.log` in the scratch dir):
  - pdftotext plain before vs after: byte-identical (48,327 B).
  - pdftotext -layout before vs after: byte-identical (104,506 B).
  - pdftotext print vs slimmed web (plain): byte-identical (48,327 B).
  - P8 answer numbers 1–150: all present in slimmed text.
  - Render diff (100 dpi, mean abs diff / 255, max over 8 pages): 0.000333 on page 3, gate ≤ 0.0005 PASS.
  - `tools/p8.py compare --core-dir core-pt --edition-dir 2026-w51-pt-it --target pt --total 150`: **CLEAN**, missing=[] extra_count=0, keydiff=[98] — identical to the edition's own FIX4-LOG result.
- Standing: pure re-encode; R4 FINAL stands — no fresh proofread round. The publish agent MUST use the NEW web SHA `384f04c1…` at insert time (the R4 report cites the pre-slim SHA `8eeb1ae4…`).
- Text/print/ABSTRACT untouched: print `Lucerna-VOL8.pdf` SHA `53794860bb99dab15341f70c3cafd45056515210399150491ca4319b436b1931` (9,426,714 B).
