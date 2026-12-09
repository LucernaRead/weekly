# Web PDF slim log — 2026-w51-pt-fr

- Date: 2026-12-09
- File: `Lucerna-VOL8.web.pdf` (print PDF `Lucerna-VOL8.pdf` untouched)
- Method: `tools/flate_to_jpeg.py --quality 80` (re-encode in place, same pixel dimensions, no rescale)

## Size / SHA256

- Old: 936,688 B, SHA256 `1dcfdc529d2ceb8738eee231ceef7ea32ad7d86b197e637bde07506a9ea83e6c`
- New: 357,762 B, SHA256 `8bc85360fce65ebe764baeb200ca8f5b13a0ef4439c33f6d6993f0191c07af46`
- Ratio: 38.2% of original

## Images

5/5 Flate raw-pixel images re-encoded to JPEG q80, 0 already-JPEG, 0 skipped:

- 626x505 gray: 316,130 B -> 68,869 B
- 186x140 RGB: 78,120 B -> 10,955 B
- 303x202 RGB: 183,618 B -> 20,170 B
- 186x257 RGB: 143,406 B -> 18,815 B
- 303x224 RGB: 203,616 B -> 19,895 B

## Verification (all on the slimmed copy, before replacement)

(a) pdftotext byte-identical, plain AND -layout: PASS (48,937 B each, `cmp` clean)
(b) Render diff vs original (pdftoppm -r 100, mean abs diff / 255): PASS, worst 0.000287 (gate 0.0005)
    - pg-1: 0.000252, pg-2: 0.000000, pg-3: 0.000287, pg-4: 0.000000,
      pg-5: 0.000163, pg-6: 0.000000, pg-7: 0.000128, pg-8: 0.000067
(c) P8 compare (core-pt `p8-avaliacao.svg` vs edition `p8-avaliacao.svg`, --total 150): CLEAN, 150=150, keydiff=[98], exit 0

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-slim-pt-fr-dec09/` (orig.pdf, slim.pdf, text extracts, renderdiff/)
