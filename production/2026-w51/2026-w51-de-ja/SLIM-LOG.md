# SLIM-LOG — 2026-w51-de-ja (FIX2, 2026-12-10)

Font fix SC → JP (see FIX2-LOG.md) re-rendered the whole edition; both
PDFs were re-slimmed from the fresh fat outputs. All byte counts and
SHAs below are the FIX2 values.

## Web PDF — `tools/flate_to_jpeg.py --quality 80`

- Input (webpdf.py output, fat): `Die-Lucerna-VOL8-de-ja.web.pdf`
  1,510,809 B, SHA-256
  `360394e4a409c7899b0266884a3cd6f92d8357a40cb2a3cb7b8b725c0d25d62a`
  (kept only as `scratch-correction-de-ja-dec09/web-fat.pdf`).
- 5 images re-encoded in place at identical pixel dimensions
  (626×417 RGB 783,126→55,442 B; 303×232 RGB 210,888→22,181 B;
  303×201 RGB 182,709→15,152 B; 303×202 RGB 183,618→22,793 B;
  303×123 gray 37,269→10,835 B), 0 skipped, 0 already JPEG.
- Output (shipped): **664,528 B (44.0% of input)**, SHA-256
  `9d20b1356033b331459baca172dc3c4be9d83629dc76c51c7ecfebcdb997deb7`.
- Verification: 5/5 DCTDecode (pdfimages + pikepdf), 0 Flate;
  `pdftotext` slim vs fat byte-identical (plain + layout, 47,723 B);
  print slim vs web slim byte-identical; render diff web-vs-slim worst
  **0.000261 ≤ 0.0005** (P1 0.000261, P2 0.000000, P3 0.000098,
  P4 0.000154, P5 0.000000, P6 0.000000, P7 0.000057, P8 0.000063);
  8 pages, 1462.5 × 2025 pts.
- Web PDF fonts (fat and slim): 19 CJKJP subsets, 0 CJKSC.

## Print PDF — `tools/jpeg_passthrough.py` + `tools/font_dedup.py` (print only)

- Input (render.py output, fat): `Die-Lucerna-VOL8-de-ja.pdf`
  9,343,411 B, SHA-256
  `eaab464269e62aa28ef042e8d83a312f57e5d69bbac26b9da87681af6335437d`.
- Passthrough: 9,343,411 → **2,290,018 B (24.5%)**, SHA-256
  `9af81f5d934dc5136e46d992a6af9878e37836812abf157295fdb89724a1aec9`
  (intermediate deleted after verification). Text layer byte-identical
  to the fat print (plain + layout).
- Font dedup (8/8 pages remapped, 4 merged families, 0 skipped):
  2,290,018 → **539,689 B (23.6%)**, SHA-256
  `93008140b18bc6acb4f5232d9626bb21da137bc7f7b0cbc5b6c3cbe50783e2a5`
  (shipped). Text layer byte-identical at each step (plain + layout);
  print slim vs web slim byte-identical; 8 pages, 1462.5 × 2025 pts.
- Print PDF fonts: fat 19 CJKjp / 0 CJKsc; slim 4 merged CJKjp
  (NotoSansCJKjp Regular/Bold, NotoSerifCJKjp Regular/Bold), 0 SC.

## History (build 4, pre-fix — superseded by the FIX2 values above)

- Web slim (build 4): 1,512,169 → 665,888 B (44.0%), 5 images swapped,
  0 skipped; DCTDecode 5. Print was fat only (9,343,023 B, never
  slimmed in build 4).
