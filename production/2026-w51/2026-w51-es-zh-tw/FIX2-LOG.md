# FIX2-LOG — 2026-w51-es-zh-tw (SC → TC font correction, 2026-12-10)

Fix agent: FIX2 es-zh-tw. Brief:
`hidden_files/w51/brief-fix-es-zh-tw-dec09.md`. Scratch:
`hidden_files/w51/scratch-correction-es-zh-tw-dec09/` (pre-fix backups,
build copy, fat PDFs, scripts, proof figure). No commit, no push, no
`index.json` touch, no text rewording, core-es untouched.

## Pre-fix verification (all four SHAs matched the brief before any edit)

| file | SHA-256 | size |
|---|---|---|
| `2026-w51-es-zh-tw.text.md` | `283a51368149e7363645937dd3be165f8fd15a1e062e6dcf1c34ba873b48ad6a` | 51,085 B |
| `La-Lucerna-VOL8-es-zh-tw.pdf` (print, slim) | `3262252ff52464b4c3d0a01bae810841e53b1ceecf0524ef9e2bd8959eda9271` | 679,072 B |
| `La-Lucerna-VOL8-es-zh-tw-web.pdf` (web, slim) | `7b559bde0f333cc774979be9514a16f31722c97eafe6229244686013eacf6fbb` | 760,911 B |
| `ABSTRACT.txt` | `cc68e72464aca56334312dcbc01bae8ff4f17a3ccedc8b56a5b066587c1ade03` | 266 B |

Pre-fix fonts: print 4 merged CJK SC faces / 0 TC; web 24 CJK SC / 0 TC.
Sweep row: 855 wrong glyphs / 166 chars (top: 空 44, 獎 44, 第 44, 週 41).
Latest proofread `proofread-round3-independent.md`: FINAL — 0 issues.

## The fix (`svglib.py`, edition copy only — same as de/en/nl-zh-tw)

- `svglib.py:11` `def _sc_index` → `def _tc_index`
- `svglib.py:15` `endswith("SC")` → `endswith("TC")`
- `svglib.py:25` `_IDX` built from `_tc_index`
- `svglib.py:49,52` comments "Noto Serif CJK SC" → "Noto Serif CJK TC"
- `svglib.py:76–77` `_FAMILY`: `Noto Serif CJK TC` / `Noto Sans CJK TC`
- Line 114 comment "Noto Sans CJK SC/TC" left as is (generic, mentions both).
- Verified at import (tools venv, PIL 13.0.0): `_IDX` is **3 for all four
  TTCs** (Serif/Sans, Regular/Bold); TTC index 3 confirmed TC by face-name
  listing (`Noto Serif CJK TC` / `Noto Sans CJK TC`, Regular + Bold).
- No other source file changed. `text.md` / `ABSTRACT.txt` were never
  re-exported (no `append_answers.py` run anywhere in this fix).

## Build (scratch copy first, then installed — nl-zh-tw FIX5 method)

- Scratch build copy `scratch-correction-es-zh-tw-dec09/build/` (full edition
  copy minus cards/PDFs; tar ownership warnings only, files copied fine).
- `run.py` (tools venv python): rc=0, TOTAL 150, zero overflow; registry
  by level A2 48 / B1 74 / B2 28, by page {1:10, 2:18, 3:18, 4:18, 5:18,
  6:18, 7:12, 8:38}, MODEL 99 words — identical to the published build.
- SVG diff pre → post: text-node multiset **identical** (2,720 nodes both
  sides); the only changes are `CJK SC` → `CJK TC` family strings
  (743 occurrences across 8 SVGs); byte sizes unchanged per file.
  The font change re-wrapped nothing.
- Render lock: claimed `owner.txt` (FIX2 es-zh-tw, 2026-12-10 ~16:15 UTC),
  free at claim (no fr agent waiting); memory gate: free 339 MB /
  **available 703 MB** (≥ 500 MB available, the measure prior fix logs cite).
  `render.py` rc=0 at ~16:16 UTC; lock released immediately after.
  Fat PDFs: print 3,056,213 B, web 902,530 B; 8 cards rendered.
- Installed into the edition dir: 8 post-fix SVGs, 8 re-rendered cards,
  slim print + web PDFs below.

## Slimming

- Print: `tools/jpeg_passthrough.py` (3,056,213 → 1,797,387 B) then
  `tools/font_dedup.py` (→ **666,662 B**, < 1 MB; 8/8 pages CJK remapped,
  4 merged families).
- Web: `tools/flate_to_jpeg.py --quality 80` (902,530 → **765,856 B**;
  swapped 3, already JPEG 0, skipped 0; NO font_dedup on the web PDF).
- Fat builds kept in scratch (`fat-print-fix2.pdf`, `fat-web-fix2.pdf`).

## Post-fix verification (on the installed files)

### SHAs + sizes

| file | SHA-256 | size |
|---|---|---|
| `2026-w51-es-zh-tw.text.md` | `283a51368149e7363645937dd3be165f8fd15a1e062e6dcf1c34ba873b48ad6a` | 51,085 B — **byte-identical to pre-fix** |
| `La-Lucerna-VOL8-es-zh-tw.pdf` | `05b4a9d06184a6e92e2c90983c37486feb25e0241ddda424ed51a515a691436b` | 666,662 B |
| `La-Lucerna-VOL8-es-zh-tw-web.pdf` | `ab6bd12457e15ab76ecb0a4a898c100655c94c630a4bc722249e539f403ba854` | 765,856 B |
| `ABSTRACT.txt` | `cc68e72464aca56334312dcbc01bae8ff4f17a3ccedc8b56a5b066587c1ade03` | 266 B — **byte-identical to pre-fix** |

### pdffonts — 0 CJK SC, only CJK TC

- Print (slim): 4 merged faces, all TC —
  `NotoSansCJKtc-Regular`, `NotoSerifCJKtc-Bold`,
  `NotoSansCJKtc-Bold`, `NotoSerifCJKtc-Regular`. 0 SC.
- Web (slim): 24 faces, all `LucernaNotoSansCJKTC-*` /
  `LucernaNotoSerifCJKTC-*` (Regular + Bold). 0 SC.
- Fat PDFs (pre-slim) likewise: all CJK faces TC in both.
- SVGs: 0 `CJK SC` in all 8 files; Serif TC 364 + Sans TC 379 occurrences.

### Text layer — byte-identical at every step

- `pdftotext` (default): fat print == fat web == slim print == slim web
  == **pre-fix shipped print text** (48,876 B each); `-layout` mode also
  byte-identical vs pre-fix (111,465 B). No text change.

### Web images — all DCTDecode, 0 Flate

- `pdfimages -list` web: 3/3 jpeg (272x201 gray, 303x92 RGB, 303x299 gray).
- pikepdf filters: web `{'/DCTDecode': 3}`; print `{'/DCTDecode': 3}`.
- Pages: 8 / 8; page size 1462.5 x 2025 pts, both PDFs.

### Render diffs (pdftoppm 100 dpi, mean abs diff / 255)

- Web fat vs slim: p1 0.000149, p2 0.000000, p3 0.000000, p4 0.000000,
  p5 0.000000, p6 0.000000, p7 0.000063, p8 0.000048 — worst **0.000149**,
  ≤ 0.0005 gate. PASS.
- Print fat vs slim, jpeg step only (fat vs `print-jpeg.pdf`): non-photo
  diff 0.000000–0.000004 per page — pixel-identical text.
- Print fat vs slim, font_dedup step: non-photo mean diff 0.000252–0.001116
  per page (p1 0.000681, p2 0.001003, p3 0.000515, p4 0.000567,
  p5 0.000681, p6 0.000252, p7 0.001116, p8 0.000362) — above the 0.0005
  web gate on 6 pages, but this is sub-pixel antialiasing from the merged
  subsets, not a glyph change: dark-ink pixel counts in non-photo areas
  match at ratio **0.9994–1.0001** per page (same range as nl-zh-tw FIX5),
  and **100% of strong-diff pixels (>0.1) sit within 1 px of ink**
  (checked p1, p7) — no missing/altered glyph, no blank glyph.
  Photo rects masked from the post-fix SVGs (`<image>` rects, p1/p7/p8).

## Pixel proof (TC glyphs actually render)

- Sweep-count reproduction (sweep method: each distinct CJK char in the
  pre-fix web text rendered with Noto Serif CJK Regular TTC index 2 vs 3
  at 100 pt, bbox-normalized; any pixel difference counts):
  **855 occurrences / 166 distinct chars — exact match with the sweep**
  (855/166). Top chars identical: 第 44, 空 44, 獎 44, 週 41, 班 26,
  牙 26, 聖 25, 答 21, 誕 20, 案 20. Full list in
  `differing-chars-web.json`. (Same differing set in text.md: 809 occ /
  163 distinct chars present.)
- SC-vs-TC reference diffs (Noto Serif CJK Regular, 60 pt, mean abs
  diff / 255): 空 0.0337, 獎 0.0669, 第 0.0352, 週 0.0674.
- High-res visual + numeric proof (`tc-proof-final.png` in scratch):
  largest occurrence of each high-frequency char cropped from a 4x
  (7800 px) re-render of the post-fix SVGs, located via PyMuPDF char
  bboxes in the slim web PDF, compared against SC/TC references in the
  SAME family/weight at matched pixel size (background-relative
  normalization, so white-on-black chips compare correctly):
  - 週 U+9031, p1 Serif Bold 27.0 pt: card-vs-SC 0.2506, card-vs-TC
    **0.1432 → TC** (margin 0.107). The card 週 shows the Taiwan-standard
    **two-dot 辶**, matching the TC reference, not the one-dot SC form.
  - 獎 U+734E, p1 Sans Bold 20.2 pt: SC 0.2190, TC **0.1901 → TC**.
  - 第 U+7B2C, p2 Sans Bold 21.0 pt: SC 0.1953, TC **0.1715 → TC**.
  - 空 U+7A7A, p2 Sans Regular 14.6 pt: SC 0.2140, TC **0.1504 → TC**.
  - All four high-frequency chars match TC, not SC.
- Method notes (for the next agent): the naive comparisons failed first —
  100 pt Serif references vs 13–20 pt card glyphs are dominated by
  hinting; PyMuPDF char bboxes are ~1.44x the font size (webpdf text
  matrix), so raw bbox crops include neighbouring lines; and the target
  chars sit on dark chips (white glyph on black), which must be normalized
  background-relative before comparing. The final method (matched size +
  matched family + background-relative + full-ink-bbox isolation) is what
  produced the numbers above. An earlier clipped 空 crop (band isolation
  cut at the glyph's internal gap) leaned SC and was discarded, not
  reported as evidence.
- Decisive evidence, as in de/en/nl-zh-tw: embedded TC-only font subsets
  + TC SVG families + the visual two-dot 辶 check above.

## Line-break scan (Traditional Chinese reader layer)

- Method (nl-zh-tw FIX5 port): parse the post-fix SVGs, group `<text>`
  runs by y into visual lines using PIL-measured run widths (column
  gutters split on > 30 px gaps), check every CJK-bearing line segment:
  must not START with `。、，．！？：；）」』】}),.:;!?`, must not END with
  `（(［｛〈《「『【`. Script `linebreak.py` in scratch.
- Result: **383 segments scanned, 0 violations** — identical pre-fix and
  post-fix (re-ran on the backup SVGs with SC font mapping: 383 segments,
  0 violations). The font change re-wrapped nothing.
- Note: a first pass with `—` (em dash) added to the no-start set flagged
  8 P8 lines `— 第 N 頁 —`. These are NOT violations: they are deliberate
  centered separator paragraphs (`content8.py:132`,
  `af.para(f"— 第 {pg} 頁 —", …, split=False)`), the whole line is the
  separator, and the dash is symmetric decoration, not stranded closing
  punctuation. The JP kinsoku precedent does not apply here; **no
  pull-down fix needed; nothing unresolved.**

## What was NOT changed

- `text.md`, `ABSTRACT.txt`: byte-identical (SHAs above).
- Core (`core-es`): untouched. No other `.py` file touched.
- No commit, no push, no `git add`, no `insert.py`, no `index.json` touch.
- Render lock released (own `owner.txt` removed only; lock dir left intact).

## Unresolved items

None. All brief gates pass (see the font_dedup rasterization note above —
recorded as a measured observation, not a defect: ink counts match,
no glyph change).
