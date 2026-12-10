# SLIM-LOG — W51 it-ja (FIX2 + FIX3 re-presses, 2026-12-10)

## FIX3 re-press (kinsoku pull-down + one gloss 19 → 18.5 pt)

Re-press after the FIX3 kinsoku fix. Same slimming steps as FIX2:
print via `jpeg_passthrough.py` + `font_dedup.py`; web via
`flate_to_jpeg.py --quality 80`, NO font_dedup on web.

### Print PDF (`La-Lucerna-VOL8-it-ja.pdf`)

- Fat (CairoSVG + pypdf merge): 18,430,210 B, 8 pages.
- After `jpeg_passthrough.py`: 7,784,175 B (42.2%). Swapped: 7 images
  (same 7 as FIX2, same target sizes: dune 1280×720 → 554×312;
  mercatino 1200×919 → 268×205; mina1960 949×1442 → 165×251; stadio
  545×300 → 268×148; concerto 960×640 → 315×210; manzoni 960×1266 →
  165×218; lettera 960×1166 → 269×327); already JPEG: 0; skipped: 0.
- After `font_dedup.py`: **576,328 B** (7.4% of fat). The 21 per-page
  CJK subsets merged to 4 (one per family: NotoSansCJKjp Regular/Bold,
  NotoSerifCJKjp Regular/Bold), all JP, 0 SC.
- Text layer byte-identical at each step (plain + layout `pdftotext`);
  print slim vs web slim byte-identical (50,129 B each).
- SHA-256: `d7cd3ed5905bef039fd4cb2bbee1507ff4aa70e239fa7fc7cb2f56d6ec36fafc`
- Note: the FIX2 slim print was 576,324 B; the 4 B difference is the
  reflowed text (one extra Sans font run split) — same cause as the
  2 B fat difference (18,430,210 vs 18,430,208).

### Web PDF (`La-Lucerna-VOL8-it-ja.web.pdf`)

- Fat (webpdf.py): 1,393,096 B, 8 pages, 50,129 text bytes.
- After `flate_to_jpeg.py --quality 80`: **747,221 B** (53.6%).
  Swapped: 7 images (626×352 RGB, 303×232 RGB, 186×283 RGB, 303×166
  gray, 186×124 RGB, 186×246 RGB, 303×368 RGB); already JPEG: 0;
  skipped: 0. All 7 images DCTDecode (pdfimages + pikepdf),
  0 Flate image streams.
- Text layer byte-identical to the fat web PDF (plain + layout);
  print slim vs web slim byte-identical.
- Render diff web fat vs web slim (100 dpi, mean abs diff / 255): P1
  0.000104, P2 0.000153, P3 0.000089, P4 0.000047, P5 0.000087,
  P6 0.000000, P7 0.000059, P8 0.000077 — worst **0.000153 ≤ 0.0005**
  (identical to FIX2).
- 8 pages. Fonts: 21 CJKJP subsets, 0 CJKSC.
- SHA-256: `c90d93f64c74e6400aa68a6ce07eca5208a15d58fbb4803938f0fa3a2a997282`

### Intermediates (scratch only, not shipped)

`scratch-fix-it-ja-kinsoku-dec09/print-fat.pdf` (18,430,210 B),
`print-passthrough.pdf` (7,784,175 B), `web-fat.pdf` (1,393,096 B) —
kept in scratch during verification, then removed to save disk
(reproducible from sources; all text-identity checks logged in
FIX3-LOG.md).

## FIX2 re-press (font SC → JP)

Re-press after the FIX2 font correction (SC → JP). Same slimming steps
as build 7: print via `jpeg_passthrough.py` + `font_dedup.py`; web via
`flate_to_jpeg.py --quality 80`, NO font_dedup on web.

### Print PDF (`La-Lucerna-VOL8-it-ja.pdf`)

- Fat (CairoSVG + pypdf merge): 18,430,208 B, 8 pages.
- After `jpeg_passthrough.py`: 7,784,173 B (42.2%). Swapped: 7 images
  (dune 1280×720 → 554×312; mercatino 1200×919 → 268×205; mina1960
  949×1442 → 165×251; stadio 545×300 → 268×148; concerto 960×640 →
  315×210; manzoni 960×1266 → 165×218; lettera 960×1166 → 269×327);
  already JPEG: 0; skipped: 0.
- After `font_dedup.py`: **576,324 B** (7.4% of fat). The 21 per-page
  CJK subsets merged to 4 (one per family: NotoSansCJKjp Regular/Bold,
  NotoSerifCJKjp Regular/Bold), all JP, 0 SC.
- Text layer byte-identical at each step (plain + layout `pdftotext`);
  print slim vs web slim byte-identical (50,129 B each).
- SHA-256: `dc5668f7d005468996734f9e36db0cac48d4fbfcf4c7db755a75ae9c0f7bf110`
- Note: the pre-FIX2 slim print was 576,653 B; the 329 B difference is
  the JP font subsets (different glyph coverage than the SC subsets).
  The small size is expected: the fat print is font-dominated, and
  dedup removes the per-page subset overhead.

### Web PDF (`La-Lucerna-VOL8-it-ja.web.pdf`)

- Fat (webpdf.py): 1,393,091 B, 8 pages, 50,129 text bytes.
- After `flate_to_jpeg.py --quality 80`: **747,216 B** (53.6%).
  Swapped: 7 images (626×352 RGB, 303×232 RGB, 186×283 RGB, 303×166
  gray, 186×124 RGB, 186×246 RGB, 303×368 RGB); already JPEG: 0;
  skipped: 0. All 7 images DCTDecode (pdfimages + pikepdf),
  0 Flate image streams.
- Text layer byte-identical to the fat web PDF (plain + layout);
  print slim vs web slim byte-identical.
- Render diff web fat vs web slim (100 dpi, mean abs diff / 255): P1
  0.000104, P2 0.000153, P3 0.000089, P4 0.000047, P5 0.000087,
  P6 0.000000, P7 0.000059, P8 0.000077 — worst **0.000153 ≤ 0.0005**.
- 8 pages. Fonts: 21 CJKJP subsets, 0 CJKSC.
- SHA-256: `a6ec5708ef2a194679bb85fc3813306a4903413a9f7847f86060f0d6acc4493e`

### Intermediates (scratch only, not shipped)

`scratch-correction-it-ja-dec09/print-fat.pdf` (18,430,208 B),
`print-passthrough.pdf` (7,784,173 B), `web-fat.pdf` (1,393,091 B).
