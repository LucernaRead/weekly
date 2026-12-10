# SLIM-LOG — W51 es-ja, FIX3 re-press (2026-12-10)

Re-press after the FIX3 kinsoku correction (pull-down ported into
`wrap()`). Same slimming steps as FIX2/build 7: print via
`jpeg_passthrough.py` + `font_dedup.py`; web via
`flate_to_jpeg.py --quality 80`, NO font_dedup on web.

## Print PDF (`La-Lucerna-VOL8-es-ja.pdf`)

- Fat (CairoSVG + pypdf merge): 7,541,295 B, 8 pages.
- After `jpeg_passthrough.py`: 6,282,469 B (83.3%).
- After `font_dedup.py`: **560,460 B** (8.9% of fat). The 24 per-page CJK
  subsets merged to 4 (one per family: NotoSansCJKjp Regular/Bold,
  NotoSerifCJKjp Regular/Bold), all JP, 0 SC.
- Text layer byte-identical at each step (plain + layout `pdftotext`);
  print slim vs web slim byte-identical (53,201 B each).
- SHA-256: `8fcbf15fa237382da02d3ae5fb340b8e635421002c163220a991c663d743682a`
- Note: the FIX2 slim print was 560,437 B; the 23 B difference is the
  reflowed text layer (one extra line on P2). The small size is
  expected: the fat print is font-dominated, and dedup removes the
  per-page subset overhead.

## Web PDF (`La-Lucerna-VOL8-es-ja-web.pdf`)

- Fat (webpdf.py): 877,005 B, 8 pages, 53,201 text bytes.
- After `flate_to_jpeg.py --quality 80`: **740,331 B** (84.4%).
  Swapped: 3 images (272×201 gray, 303×92 RGB, 303×299 gray); already
  JPEG: 0; skipped: 0. All 3 images DCTDecode (pdfimages + pikepdf),
  0 Flate image streams.
- Text layer byte-identical to the fat web PDF (plain + layout);
  print slim vs web slim byte-identical.
- Render diff web fat vs web slim (100 dpi, mean abs diff / 255): P1
  0.000149, P2 0.000000, P3 0.000000, P4 0.000000, P5 0.000000,
  P6 0.000000, P7 0.000105, P8 0.000048 — worst **0.000149 ≤ 0.0005**.
- 8 pages. Fonts: 24 CJKJP subsets, 0 CJKSC.
- SHA-256: `f6c7bb1830c200471e200c9053ba9b4de313c30638a5b1a94806da29965f6e86`

## Intermediates (scratch only, not shipped)

`scratch-fix-es-ja-kinsoku-dec09/print-fat.pdf` (7,541,295 B),
`print-passthrough.pdf` (6,282,469 B), `web-fat.pdf` (877,005 B).

---

# FIX2 re-press (2026-12-10, superseded by FIX3 above)

## Print PDF (`La-Lucerna-VOL8-es-ja.pdf`)

- Fat (CairoSVG + pypdf merge): 7,541,283 B, 8 pages.
- After `jpeg_passthrough.py`: 6,282,457 B (83.3%).
- After `font_dedup.py`: **560,437 B** (8.9% of fat). The 24 per-page CJK
  subsets merged to 4 (one per family: NotoSansCJKjp Regular/Bold,
  NotoSerifCJKjp Regular/Bold), all JP, 0 SC.
- Text layer byte-identical at each step (plain + layout `pdftotext`);
  print slim vs web slim byte-identical.
- SHA-256: `242769f349b0dd4c0a269b41a4dc05859e255356925dd3651d792431634ba74a`
- Note: the pre-FIX2 slim print was 560,781 B; the 344 B difference is the
  JP font subsets (different glyph coverage than the SC subsets). The
  small size is expected: the fat print is font-dominated, and dedup
  removes the per-page subset overhead.

## Web PDF (`La-Lucerna-VOL8-es-ja-web.pdf`)

- Fat (webpdf.py): 876,984 B, 8 pages, 53,204 text bytes.
- After `flate_to_jpeg.py --quality 80`: **740,310 B** (84.4%).
  Swapped: 3 images (272×201 gray, 303×92 RGB, 303×299 gray); already
  JPEG: 0; skipped: 0. All 3 images DCTDecode (pdfimages + pikepdf),
  0 Flate image streams.
- Text layer byte-identical to the fat web PDF (plain + layout);
  print slim vs web slim byte-identical.
- Render diff web fat vs web slim (72 dpi, mean abs diff / 255): P1
  0.000148, P2 0.000000, P3 0.000000, P4 0.000000, P5 0.000000,
  P6 0.000000, P7 0.000105, P8 0.000047 — worst **0.000148 ≤ 0.0005**.
- 8 pages. Fonts: 24 CJKJP subsets, 0 CJKSC.
- SHA-256: `891c9a0ba1025e83e7cbdc3578ece0e3afb16528f84ad51e592c8eb9eb7f17bf`

## Intermediates (scratch only, not shipped)

`scratch-correction-es-ja-dec09/print-fat.pdf` (7,541,283 B),
`print-passthrough.pdf` (6,282,457 B), `web-fat.pdf` (876,984 B).
