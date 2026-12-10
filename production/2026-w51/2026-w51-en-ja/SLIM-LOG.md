# SLIM-LOG — W51 en-ja (FIX2, 2026-12-10)

Edition `2026-w51-en-ja` (English target × Japanese reader, VOL.8).
Font fix SC → JP (see FIX2-LOG.md). Both shipped PDFs were slimmed from
the FIX2 fat renders; the text layer is byte-identical at every step.

## Web PDF (`The-Lucerna-VOL8-en-ja.web.pdf`)

Tool: `tools/flate_to_jpeg.py --quality 80` (re-encodes Flate raw pixels
in place at the same pixel dimensions; text, fonts, vectors untouched).

| step | bytes | sha256 |
|---|---|---|
| webpdf.py output (fat) | 2,136,496 | `594f161fceefe788583fd70fef7321fdac808f4eac4316ec99a53a8f0ca8d02c` |
| after flate_to_jpeg q80 (shipped) | 812,690 (38.0%) | `16345d30285104ce1da2f912c7609936e599f46526da35ae1b74fce8843e958e` |

- 7 images re-encoded, 0 skipped; 7/7 DCTDecode (pdfimages + pikepdf),
  0 Flate.
- `pdftotext` slim vs fat byte-identical (plain 47,816 B + layout).
- Print slim vs web slim byte-identical (plain + layout).
- Render diff web-fat vs web-slim (pdftoppm 72dpi, mean abs diff / 255):
  P1 0.000330, P2 0.000187, P3 0.000230, P4 0.000218, P5 0.000187,
  P6 0.000000, P7 0.000058, P8 0.000104 — worst **0.000330 ≤ 0.0005**.
- 8 pages. `pdffonts` (fat and slim): 19 CJKJP subsets, 0 CJKSC.

## Print PDF (`The-Lucerna-VOL8-en-ja.pdf`)

Tools: `tools/jpeg_passthrough.py` (JPEG passthrough + A4 150 PPI q80
cap) then `tools/font_dedup.py` (merge per-page CJK subsets). Print only.

| step | bytes | sha256 |
|---|---|---|
| render.py output (fat) | 23,332,256 | `31c536261632aec87f307635dba87fe7c1c028b562bc58f2193ae9c5890dfb78` |
| after jpeg_passthrough | 7,242,542 (31.0%) | (intermediate, deleted after verification) |
| after font_dedup (shipped) | 597,451 (8.2% of passthrough) | `10737662924536bafe4162065917235ac39b815867154fae47124310c0485bea` |

- Text layer byte-identical at each step (plain 47,816 B + layout);
  print slim vs web slim byte-identical.
- `pdffonts` (fat): 19 CJKjp subsets, 0 CJKsc. After font_dedup
  (shipped): **4 merged CJKjp subsets** (NotoSansCJKjp Regular/Bold,
  NotoSerifCJKjp Regular/Bold), 0 SC.
- 8 pages, 1462.5×2025 pts. Target < ~1 MB met (597,451 B).
- Fat and passthrough intermediates were deleted after verification;
  only the shipped slim PDF and `scratch-correction-en-ja-dec09/web-fat.pdf`
  are retained.

## Pre-fix reference (for the correction record)

| file | bytes | sha256 |
|---|---|---|
| print PDF (fat, pre-fix) | 23,335,594 | `fba6d021fda55e9893dadf48fddc303be73ac87b980a889b7dbbca9b5e2511f5` |
| web PDF (fat, pre-fix, shipped) | 2,139,768 | `ecdac8dd30f6ded66a310a0c765ab1b34e4f75e4a75f180b7a40bbda71daea15` |

# SLIM-LOG — W51 en-ja (FIX3, 2026-12-10)

Kinsoku pull-down fix (see FIX3-LOG.md). Both shipped PDFs were slimmed
from the FIX3 fat renders; the text layer is byte-identical at every step.

## Web PDF (`The-Lucerna-VOL8-en-ja.web.pdf`)

Tool: `tools/flate_to_jpeg.py --quality 80` (same as FIX2).

| step | bytes | sha256 |
|---|---|---|
| webpdf.py output (fat) | 2,136,493 | `908819a9c956576a6f3452344911ee039c379fe563269f904816384eb4b7295a` |
| after flate_to_jpeg q80 (shipped) | 812,687 (38.0%) | `0a12ae418b346e88a9adf483a47b200da5e367375dcaa1bace496d6abd2a4b13` |

- 7 images re-encoded, 0 skipped; 7/7 DCTDecode (pdfimages + pikepdf),
  0 Flate.
- `pdftotext` slim vs fat byte-identical (plain 47,816 B + layout).
- Print slim vs web slim byte-identical (plain + layout).
- Render diff web-fat vs web-slim (pdftoppm 72dpi, mean abs diff / 255):
  P1 0.000330, P2 0.000187, P3 0.000230, P4 0.000218, P5 0.000187,
  P6 0.000000, P7 0.000058, P8 0.000104 — worst **0.000330 ≤ 0.0005**
  (identical to FIX2).
- 8 pages. `pdffonts` (fat and slim): 19 CJKJP subsets, 0 CJKSC.

## Print PDF (`The-Lucerna-VOL8-en-ja.pdf`)

Tools: `tools/jpeg_passthrough.py` then `tools/font_dedup.py` (same as
FIX2). Print only.

| step | bytes | sha256 |
|---|---|---|
| render.py output (fat) | 23,332,262 | `b413124949e3c1e3f8424a172453409925f96b60076dfc5893d2e08b2d107e33` |
| after jpeg_passthrough | 7,242,548 (31.0%) | (intermediate, deleted after verification) |
| after font_dedup (shipped) | 597,454 (8.2% of passthrough) | `c4b3c6b6471c6614b600782b9418c576daddab3e536e29a5ba95227806b78399` |

- Text layer byte-identical at each step (plain 47,816 B + layout);
  print slim vs web slim byte-identical.
- `pdffonts` (fat): 19 CJKjp subsets, 0 CJKsc. After font_dedup
  (shipped): **4 merged CJKjp subsets** (NotoSansCJKjp Regular/Bold,
  NotoSerifCJKjp Regular/Bold), 0 SC.
- 8 pages, 1462.5×2025 pts. Target < ~1 MB met (597,454 B).
- Fat and passthrough intermediates were deleted after verification;
  only the shipped slim PDFs and `scratch-fix-en-ja-kinsoku-dec09/web-slim.pdf`
  + `print-slim.pdf` copies are retained in scratch.
