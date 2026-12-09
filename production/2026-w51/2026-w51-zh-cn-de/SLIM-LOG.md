# SLIM-LOG — 2026-w51-zh-cn-de web PDF slim (2026-12-09)

Method: `tools/flate_to_jpeg.py --quality 80` (Knob C) — re-encoded the
Flate raw-pixel images in place at their exact pixel dimensions (no
rescale, no source file needed). Print PDF, text.md and everything else
untouched. Work done on a copy in
`hidden_files/w51/scratch-slim-zh-cn-de-dec09/`; original kept there as
`orig.web.pdf`.

## File

- Web PDF: `Lucerna-VOL8.web.pdf`
- Old: SHA256 `a4cbd39ce3a393b713856ee9bc2dfe00f9874c3e359f415c5063d097caa19c64`, 2,707,607 B
- New: SHA256 `eb1cf866a1c939dd1561324c5cb5b00211d2577a84720b7aeb74eedf35f1bb48`, 1,393,090 B (51.5% of old)
- Images: 7/7 swapped Flate raw → JPEG q80, same dimensions
  (626×470, 303×227, 303×457, 303×227, 303×227, 303×404, 303×202);
  0 already JPEG, 0 skipped. `pdfimages -list` on the replaced file
  confirms all 7 are `jpeg`.

## Verification (all on the slimmed copy, before replacing)

(a) Text extraction — PASS
- `pdftotext` plain: slimmed byte-identical to original (`cmp` clean)
- `pdftotext -layout`: slimmed byte-identical to original (`cmp` clean)
- Bonus: web text also byte-identical to the print PDF text
  (`Lucerna-VOL8.pdf`), 45,307 bytes each.

(b) Render diff — PASS
- `pdftoppm -r 100` both PDFs, per-page mean abs diff (ko-es
  `renderdiff.py` method), gate 0.0005:
  p-1 0.000297, p-2 0.000151, p-3 0.000089, p-4 0.000084,
  p-5 0.000078, p-6 0.000000, p-7 0.000037, p-8 0.000069
- WORST = 0.000297 ≤ 0.0005 PASS

(c) P8 gate — CLEAN
- `tools/p8.py compare --core-dir production/2026-w51/core-zh-cn
  --edition-dir production/2026-w51/2026-w51-zh-cn-de --target zh-cn
  --total 150`: core 150 noted, edition 150 noted,
  status CLEAN, missing=[], extra_count=0, uncertain=[],
  keydiff=[]
- Direct check on the slimmed PDF: page 8 text byte-identical to the
  original page 8; all 150 note numbers (1–150) present, none missing.
