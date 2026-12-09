# SLIM-LOG — 2026-w51-de-ko web PDF (JPEG passthrough, fix round)

- Date: 2026-12-09 ~17:47 UTC. Reason: publish agent stopped at the file-set gate — the web PDF built by webpdf.py carried 5/5 images as FlateDecode raw pixels (1,471,008 B), not JPEG. The builder's and proofreader's "already JPEG/DCTDecode" claims were both wrong; the publish agent's two-tool measurement (pikepdf + pdfimages -list) was right, and the coordinator re-verified it independently before slimming.
- Tool: `tools/flate_to_jpeg.py <input> <output> --quality 80` (re-encodes Flate raw pixels in place at exact same dimensions; text/fonts/vector art/geometry untouched; input never overwritten).
- Result: swapped 5, already JPEG 0, skipped 0. 1,471,008 B -> 624,727 B (42.5%). Per-image: 626x417 783,126 -> 55,442 B; 303x232 210,888 -> 22,181 B; 303x201 182,709 -> 15,152 B; 303x202 183,618 -> 22,793 B; 303x123 L 37,269 -> 10,835 B.
- Verification (coordinator, before replacing the production file):
  - pdfimages -list: 5/5 jpeg (54.1K/21.7K/14.8K/22.3K/10.6K — identical sizes to de-ja's slimmed web PDF).
  - pdftotext (layout): print vs old web vs new web all md5 528ed5da78c66d3e26c167934455d775 — byte-identical.
  - Render diff (pdftoppm 100dpi, old web vs new web): worst page 0.000332 (p1), all pages <= 0.0005 gate; P8 0.000063 — clean.
  - Page counts: 8/8/8 (print/old web/new web).
- New web SHA-256: see run-log (coordinator recorded after replacement). Old Flate file kept as backup in `scratch-fix-de-ko-web-dec09/Die-Lucerna-VOL8-de-ko.web.orig-flate.pdf`.
- No fresh proofread needed: pure re-encode, all checks pass (per the Dec 8 slim-sweep rule). Text/print/ABSTRACT SHAs unchanged.
