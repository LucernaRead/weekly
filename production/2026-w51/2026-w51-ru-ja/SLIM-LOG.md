# SLIM-LOG — 2026-w51-ru-ja (FIX3, 2026-12-10)

Slimming record for the FIX3 re-render (kinsoku pull-down, P8 key 138).
All steps verified with `pdftotext` (plain + `-layout`) byte-identical at
each step; both shipped PDFs are 8 pages, 1462.5×2025 pts.

## Web PDF (`Lucerna-VOL8-ru-ja-web.pdf`) — FIX3

Tool: `tools/flate_to_jpeg.py --quality 80`.

| stage | bytes | sha256 |
|---|---|---|
| fat (webpdf.py output) | 3,066,577 | `ebbdc5a7d9cfcf773b3abbc665825cfa2dd7cf41081f6fa28b3facf6b14ab06a` |
| slim (shipped) | 1,056,725 (34.5%) | `8f9f40677142810e60341e182c028266eae48308a69f257f2fc00072dea536a2` |

- Images: 4 re-encoded, 0 skipped; 4/4 DCTDecode (pdfimages + pikepdf),
  0 Flate.
- `pdftotext` slim vs fat: byte-identical (plain + layout), 59,906 B.
- Render diff web-fat vs web-slim (72 dpi, mean abs diff / 255):
  worst **0.000350 ≤ 0.0005** (P1 0.000350, P2 0.000132, P7 0.000255,
  P8 0.000138, P3–P6 0.000000).
- FIX2 shipped web PDF (for reference): 1,056,706 B,
  `05c52e9403d91a76ed66a848effc914baa1e42359017f34c64e9a613023030e4`
  (fat 3,066,558 B, `1b9feb10…`, 59,907 text bytes).

## Print PDF (`Lucerna-VOL8-ru-ja.pdf`) — FIX3

Tools: `tools/jpeg_passthrough.py` (JPEG passthrough + A4 × 150 PPI cap,
q80) then `tools/font_dedup.py` (print only — merges the per-page CJK
subsets into one per family).

| stage | bytes | sha256 |
|---|---|---|
| fat (render.py / CairoSVG output) | 25,028,094 | `ed9237814e2b32fe82f473e808e4a2f476f41589c72c8190e807b41a8191ed92` |
| after jpeg_passthrough | 6,047,639 (24.2%) | — (intermediate, deleted after verification) |
| after font_dedup (shipped) | 856,602 (3.4% of fat) | `5223ef62a2338bb63b915779f698f6fb4ea672380b8724d398717177090d3115` |

- `pdftotext` byte-identical at each step (plain + layout), 59,906 B.
- Print slim vs web slim: byte-identical (plain + layout).
- Print slim `pdffonts`: 3 merged CJKjp subsets (NotoSansCJKjp
  Regular/Bold, NotoSerifCJKjp Regular — no Serif Bold CJK subset exists
  in this edition), 0 SC. (Fat print: 16 CJKjp, 0 CJKsc.)
- Target < 1 MB met: 856,602 B.
- FIX2 shipped print PDF (for reference): 856,600 B,
  `664515a1a3206aa662029fc90ff2837b4222b5477ba2f270dece0b2094747e98`
  (fat 25,028,093 B, `4dfd9a07…`, 59,907 text bytes).

## Text layer (both PDFs, all stages) — FIX3

59,906 B plain text, byte-identical across fat print / fat web /
slim print / slim web (plain + `-layout`). (FIX2: 59,907 B — the 1-byte
difference is the key 138 reflow: the 「 moved from the end of line 1
to the start of line 2, so `pdftotext` emits the line break one
character later; character content unchanged, confirmed by the 0-line
`.text.md` diff and the 0-entry registry diff in FIX3-LOG.md.)

---

Slimming record for the FIX2 re-render (Japanese layer SC → JP fonts).
All steps verified with `pdftotext` (plain + `-layout`) byte-identical at
each step; both shipped PDFs are 8 pages, 1462.5×2025 pts.

## Web PDF (`Lucerna-VOL8-ru-ja-web.pdf`)

Tool: `tools/flate_to_jpeg.py --quality 80` (re-encodes the Flate raw
pixels in place at the exact same dimensions; text, fonts, vectors and
page geometry untouched).

| stage | bytes | sha256 |
|---|---|---|
| fat (webpdf.py output) | 3,066,558 | `1b9feb101438ef149fe3b6d7c99e5f25b7f904db7101030aca379927b686537d` |
| slim (shipped) | 1,056,706 (34.5%) | `05c52e9403d91a76ed66a848effc914baa1e42359017f34c64e9a613023030e4` |

- Images: 4 re-encoded, 0 skipped; 4/4 DCTDecode (pdfimages + pikepdf),
  0 Flate.
- `pdftotext` slim vs fat: byte-identical (plain + layout), 59,907 B.
- Render diff web-fat vs web-slim (72 dpi, mean abs diff / 255):
  worst **0.000350 ≤ 0.0005** (P1 0.000350, P2 0.000132, P7 0.000255,
  P8 0.000138, P3–P6 0.000000).
- Pre-fix shipped web PDF (fat, for reference): 3,069,379 B,
  `bebd368b…` (16 CJKSC, 0 JP).

## Print PDF (`Lucerna-VOL8-ru-ja.pdf`)

Tools: `tools/jpeg_passthrough.py` (JPEG passthrough + A4 × 150 PPI cap,
q80) then `tools/font_dedup.py` (print only — merges the per-page CJK
subsets into one per family).

| stage | bytes | sha256 |
|---|---|---|
| fat (render.py / CairoSVG output) | 25,028,093 | `4dfd9a074f5b4efe98ed4d8d9117eadb333cf059a01c1b94accafd6a7a017ffb` |
| after jpeg_passthrough | 6,047,638 (24.2%) | — (intermediate, deleted after verification) |
| after font_dedup (shipped) | 856,600 (3.4% of fat) | `664515a1a3206aa662029fc90ff2837b4222b5477ba2f270dece0b2094747e98` |

- `pdftotext` byte-identical at each step (plain + layout), 59,907 B.
- Print slim vs web slim: byte-identical (plain + layout).
- Print slim `pdffonts`: 3 merged CJKjp subsets (NotoSansCJKjp
  Regular/Bold, NotoSerifCJKjp Regular — no Serif Bold CJK subset exists
  in this edition), 0 SC. (Fat print: 16 CJKjp, 0 CJKsc. Pre-fix fat
  print: 25,029,896 B, `eb588dfe…`, 16 CJKsc, 0 JP.)
- Target < 1 MB met: 856,600 B.

## Text layer (both PDFs, all stages)

59,907 B plain text, byte-identical across fat print / fat web /
slim print / slim web (plain + `-layout`).
