# FIX2-LOG — ja-zh-cn CJK font correction (Method C: core JP + reader SC)

**Date:** 2026-12-11 (UTC) · **Agent:** ja-zh-cn fix agent (W51 CJK correction campaign,
coordinator #2) · **Method:** PROVEN Method C, per
`scratch-methodc-ja-zh-cn-proof-dec10/METHOD.md` (read first — it is the specification).
**Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-correction-ja-zh-cn-dec10/`
(`FIX-LOG.md` in this dir is the fan-out build log; this is the correction log.)

## Defect (sweep, reproduced)

Published edition embedded the JP face for all CJK; reader Simplified Chinese
showed Japanese glyph variants. Sweep count reproduced exactly from the
pre-fix sources with the sweep's own script (`sweep_recount.py`, same logic as
`scratch-cjk-font-sweep-dec09/final_counts.py`, ja-zh-cn only):
**89 wrong-glyph occurrences / 26 distinct chars** (lower bound — shared lines
excluded), top: 断 11、与 10、写 10、会 9、号 6、极 6、达 5、数 4、参 4.
Full recount in `scratch-correction-ja-zh-cn-dec10/sweep-recount.json`
(reader_layer_total 758, pdf_cjk_total 6874 — matches the sweep's record).

## Pre-fix SHAs (verified before any edit — matched the brief exactly)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-ja-zh-cn.text.md` | 52,425 | `17e95fec8fd6d94e947c106706dd0897fa7144b49238fce87c51eef257a109ad` |
| `Lucerna-VOL8-ja-zh-cn.pdf` (print) | 930,374 | `472de928eb304fef66d8bbd0d758c6365109b22e7afb838352b1c0e17b39b09b` |
| `Lucerna-VOL8-ja-zh-cn-web.pdf` (web) | 2,626,489 | `efdd28ce3832e2d8632b54d6ede4b29ebb927c8884910f09b9a9830d5117b20f` |
| `ABSTRACT.txt` | 323 | `23f2b6b7afe8e21e7d34847eb61b86398d81c541b355b36c9e807e22275155e8` |

Pre-fix `pdffonts`: JP-only CJK on both PDFs (print: `NotoSansCJKjp` /
`NotoSerifCJKjp` regular+bold; web: `LucernaNotoSansCJKJP` /
`LucernaNotoSerifCJKJP` regular+bold; 0 SC faces). Pre-fix text baselines
(PyMuPDF, whitespace-stripped chars/page): p1 1,982; p2 1,962; p3 1,856;
p4 2,041; p5 1,739; p6 1,809; p7 2,223; p8 5,127 (both PDFs). Full baseline in
`pre-fix-baseline.txt`. Proofread round 3: FINAL — 0 issues. This edition does
NOT carry the KDCA flu-date string; no date fix here.

## The exact change (Method C, no re-derivation)

The 7 source files were copied byte-for-byte from the FINAL separator-fixed
proof build (`scratch-methodc-ja-zh-cn-proof-dec10/build/`, whose PDFs were
rendered 2026-12-11 04:51–04:53 UTC; SHAs `d93af5ec…` print /
`619961db…` web, matching METHOD.md §2.1). Before copying, verified:
`build-pristine/` == edition dir except `__pycache__` `.pyc` files, and the
build-vs-pristine diff is exactly these 7 files (+ generated SVGs/cards/PDFs).
After copying, `diff` edition-vs-proof-build is empty for all 7 files.
No other source file changed. `text.md` / `ABSTRACT.txt` were never re-exported;
`append_answers.py` was never run; core-ja content files were never run directly.

- `svglib.py` — `_sc_index` (L35, mirror of `_jp_index`, matches face names
  ending "SC"), `_SC` (L50, all four TTCs → index 2), `_CMAP` rows
  `serif_sc`/`serif_sc_b`/`sans_sc`/`sans_sc_b` (L95–96), `_is_han` (L103),
  `LAYER_READER` U+E000 / `LAYER_CORE` U+E001 (L117–118), `_FAMILY` SC rows
  (L120–121), `_PATH` SC rows (L128, L131), `_IDX2` SC rows (L137, L139),
  `_char_font(..., layer="core")` with reader-Han → SC branches (serif L170,
  sans L224–225; fix2 quote path L194 passes `layer` through), `_runs()`
  layer tracking + marker consumption (L244), `wrap()` marker merging +
  post-pass re-stamping (L280), `Page.text` letter-spacing by run-character
  count. Only Han ideographs are rerouted; kana/Latin/symbols keep existing
  routing; Han missing from the SC cmap falls through to JP.
- `bslib4.py` — Method C section (L22–183): `_CORE_HAN` (505 chars),
  `_join_marked` / `mark_reader` / `_is_jp_word` / `_seg_title_list` /
  `seg_title` / `_seg_pairs_list` / `seg_pairs` / `_seg_quotes_list` /
  `_seg_note_list` / `seg_note` (with `start="core"`) / `_seg_key_list` /
  `seg_key`, plus wiring in `BSPage4.band` (title_left/sub), `Flow.bridge`
  (U+3000 → `seg_pairs`), `Flow.head`, `Flow.box` title, `Flow.gloss`
  (`译注｜` reader + `seg_pairs`), `Flow.ex` / `Flow.match_set` instr
  (`mark_reader`), `BSPage4.foot` (`日语周报` → READER by position).
  Separator preservation (the 2026-12-11 fix): U+3000 stays attached to each
  segment except the last; the ASCII space stays with the gloss head.
- `content12.py` (16 call sites), `content34.py` (6), `content56.py` (8),
  `content7.py` (9), `content8.py` (6) — `seg_title` / `mark_reader` /
  `seg_key` at the call sites per the census decisions (see METHOD.md §1.3).

Import probe (`probe_svglib.py`, tools venv + PIL): ALL PASS — 会/写/断/与/語
→ `serif_sc`/`sans_sc` in the reader layer (both weights; bold resolves via
`_PATH`/`_IDX2` to the SC Bold TTC, verified: `Noto Serif CJK SC Bold`),
`serif`/`sans` in core; あ stays JP in the reader layer; `A` stays Newsreader;
。 stays JP face; `_runs` consumes markers (never emitted); `text_w` marked ==
unmarked; U+3000 advance 28.0 in both JP and SC sans; ASCII space 6.265625 in
both. (First probe run flagged bold-reader returning `serif_sc`/`sans_sc`
instead of `serif_sc_b`/`sans_sc_b` — that expectation was wrong: the class
name carries no `_b` suffix; boldness is carried by the `bold` parameter at
`_PATH`/`_IDX2` lookup, which resolves to the SC Bold TTC. Probe corrected,
code untouched.)

## Census confirmation (step 3 — reproduced exactly)

Re-ran the proof's `census.py` (v7, copy in fix scratch writing to the fix
scratch; it measures the unmodified sources in proof `build-pristine/`, which
is byte-identical to the pre-fix edition — running it against the modified
edition would corrupt the census, per the v7 docstring):
CORE **4,516 / 505**, READER **2,358 / 477**, overlap **209 chars**
(core 2,671 occ / reader 1,273 occ), **87 overlap chars in the JP–SC
differing set**, reader differing 747/159, core differing 1,842/247,
no PUA chars in source text, no Han missing from either cmap.
`census.json` is byte-for-byte equal to the proof's (`core_han` /
`reader_han` dicts equal). Full log: `census.log`.

## Build

- Memory gate (parent decision: `available` ≥ 500 MB, the `available` column
  of `free -m`): 837 MB at start; 777 MB at lock claim; 795 MB after `run.py`;
  732 MB before `render.py`; 694 MB after `render.py`; 753 MB before
  `webpdf.py`; 843 MB after `webpdf.py`. Never below the gate during any
  render step; no caches dropped. (Available dipped to 426 MB once during the
  post-render `pdftoppm` rasterization for the render-diff measurement — that
  is verification rasterization, not a render step; it completed cleanly.)
- Render lock `/home/hatch/workspace/weekly-git/production/.render-lock/`:
  free at claim; claimed 2026-12-11 05:26:06 UTC (`owner.txt` =
  `ja-zh-cn-fix agent (W51 CJK correction) 2026-12-11T05:26:06Z UTC`); fr grid
  never contested during the build; released 05:42 UTC by removing only my
  own `owner.txt` (lock dir left in place).
- `run.py` (`run.log`): TOTAL **150** (A2 48 / B1 75 / B2 27; by page
  10/18/18/18/18/18/12/38; types 完成句子 50, 单选 51, 词汇配对 12, 造句 8,
  判断对错 11, 完形单选 13, 翻译 4, 写作 1). **0 warnings** (no FLOW OVERFLOW /
  HEAD TOO WIDE).
- `render.py` (`render.log`): 8 cards + print PDF, rc=0. Installed print
  (FAT, before slimming) is **byte-identical to the proof print**:
  15,909,941 B, SHA `d93af5ece13861861f49b8627cf5e153b023b2f71c6c6baeb01de277cc75bfce`.
- `webpdf.py svg Lucerna-VOL8-ja-zh-cn-web.pdf` (`webpdf.log`): 8 pages,
  1,008 distinct chars; families Newsreader, Noto Sans CJK JP/SC, Noto Serif
  CJK JP/SC, UnifrakturMaguntia; 2,834,312 B, 49,781 text bytes.
  **Not byte-identical to the proof web** (2,834,338 B, `619961db…`): the
  installed web is 26 B shorter. Root cause measured, not assumed: the only
  differing stream is object 10, the LucernaNewsreader-Bold subset — its
  decompressed bytes differ in exactly 6 bytes (the `head.modified`
  timestamp + derived checksums); cmap identical (20 glyphs), glyph order
  identical, numGlyphs 29 = 29. `pdftotext` output is byte-identical and page
  size identical (1462.5 × 2025 pts, 8 pages). Content-equivalent.
- SVGs regenerated by `run.py` are byte-identical to the proof build SVGs
  (`diff -rq` empty); cards byte-identical to the proof build cards. The
  proof's SVG-level gates therefore carry over exactly: freeze-diff core-ja →
  proof 0 added CJK chars / 0 added Latin strings (per-page CJK totals
  exactly equal); occlusion audit 0 flags; boxtitle 41 titles / 548 body
  lines / 0 DEFECT / 0 OBSERVE / 0 marginal.

## Slim

- Print: `tools/jpeg_passthrough.py Lucerna-VOL8-ja-zh-cn.pdf <edition>
  print-slim1.pdf` (A4 × 150 PPI, q80): 15,909,941 → 10,733,339 B; 4 images
  swapped (cinema-opera 960×640 → 553×369; kiyomizu-red-house 960×668 →
  269×187; microphone-blue 960×636 → 278×184; tokyo-tower-illumination
  1200×903 → 268×202), 0 skipped. Log: `slim-print1.log`. Text layer
  byte-identical (`pdftotext` diff empty).
- Print: `tools/font_dedup.py print-slim1.pdf print-slim2.pdf`:
  10,733,339 → **1,046,553 B**. Merged 7 families, 8/8 pages CJK remapped,
  0 skipped: Sans JP Bold 8→1 (174 glyphs), Sans JP Regular 8→1 (231),
  Sans SC Bold 8→1 (75), Sans SC Regular 8→1 (286), Serif JP Bold 7→1 (114),
  Serif JP Regular 8→1 (632), Serif SC Regular 1→1 (365). Log:
  `dedup-print.log`. Text layer byte-identical. Installed as
  `Lucerna-VOL8-ja-zh-cn.pdf`.
- **Print size vs the < 1 MB target — OPEN ITEM, reported honestly:** the
  installed print is **1,046,553 B — 46,553 B (4.7%) over a 1,000,000-byte
  reading of the target**, and 2,023 B under 1 MiB (1,048,576). All prior
  shipped slimmed prints landed below 1,000,000 (es-zh-tw 666,662; ko-ja
  901,858; ru-zh-tw 960,818; ko-zh-tw 962,633), so this is a genuine miss
  against that reading, not a rounding question I can settle myself.
  Breakdown of the 1,046,553 B: merged CJK CFF streams 716,904 B; Latin
  TrueType subsets 64,629 B (16 Newsreader + UnifrakturMaguntia, deliberately
  left untouched by `font_dedup` — see below); content + ToUnicode Flate
  streams ~130,791 B; JPEG images 93,052 B; non-stream objects/xref ~41 KB.
  What was checked before reporting this: zlib level-9 recompression of all
  Flate streams saves only 615 B (measured, not assumed); the 4 images are
  already at the prescribed A4 × 150 PPI q80 (93 KB total — re-encoding lower
  would break the prescribed parameters for ~30 KB at most). Merging the
  Latin subsets is the only structural saving (~40–50 KB) and is explicitly
  warned against by `font_dedup.py` itself (Newsreader embeds two width
  variants under one BaseFont name; merging to the disk font narrows display
  text ~6%) — I did NOT improvise that step. Coordinator to adjudicate:
  accept 1,046,553 B, or direct a further slimming step.
- Web: `tools/flate_to_jpeg.py Lucerna-VOL8-ja-zh-cn-web.pdf web-slim.pdf
  --quality 80`: 2,834,312 → **1,994,470 B**; 4/4 images swapped, 0 skipped.
  `pdfimages -list`: all 4 `jpeg`, 0 Flate. Log: `flate-web.log`. Text layer
  byte-identical. Installed as `Lucerna-VOL8-ja-zh-cn-web.pdf`.

## Post-fix verification

### Four SHAs + sizes (installed files)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-ja-zh-cn.text.md` | 52,425 | `17e95fec8fd6d94e947c106706dd0897fa7144b49238fce87c51eef257a109ad` (unchanged) |
| `Lucerna-VOL8-ja-zh-cn.pdf` (print, slimmed) | 1,046,553 | `8c4cef3db9cd0dcc64322205d55284b38aa6b142879caad2ff63cb97f87b2251` |
| `Lucerna-VOL8-ja-zh-cn-web.pdf` (web, slimmed) | 1,994,470 | `62488b9eabaf20795751272a905be4ab9c4077d2145aa70895e10e7b04147269` |
| `ABSTRACT.txt` | 323 | `23f2b6b7afe8e21e7d34847eb61b86398d81c541b355b36c9e807e22275155e8` (unchanged) |

### pdffonts (both locales on both PDFs; 0 KR, 0 TC)

- Print: 7 merged CJK faces, all embedded + subset — `NotoSansCJKjp-Bold`,
  `NotoSansCJKjp-Regular`, `NotoSansCJKsc-Regular`, `NotoSerifCJKjp-Bold`,
  `NotoSerifCJKjp-Regular`, `NotoSansCJKsc-Bold`, `NotoSerifCJKsc-Regular`
  — plus 16 Newsreader subsets + UnifrakturMaguntia. (Serif SC Bold has no
  face: there is no bold serif Han in this edition, same as the proof FAT.)
- Web: JP + SC faces in both families and weights
  (`LucernaNotoSansCJKJP` / `LucernaNotoSansCJKSC` /
  `LucernaNotoSerifCJKJP` / `LucernaNotoSerifCJKSC`, regular + bold;
  17 SC subsets, 31 JP subsets — per-page subsetting, as before).
- Full lists in `post-fix-evidence.txt`.

### Pixel / glyph proof (installed slimmed print vs published print)

Re-ran the proof's authoritative `pixel_check.py` (adapted paths only;
19 rows, same targets; the "proof" group is the installed slimmed print,
the "pub" group is the published print from `build-pristine/`):
**PROOF core rows all JP: True. PROOF reader rows all SC: True. PUBLISHED
all JP: True.** Every row reproduces the proof's n and verdict exactly
(`pixel_check.json`, `pixel_check.log`). Same-char-different-face-per-layer,
in the same family: 字/第/流/今/本/高 serif (e.g. 字 core 43/43 JP,
reader 8/8 SC; 第 core 13/17 JP by mean, reader 10/10 SC; 流 core 48/48 JP,
reader 10/10 SC) and 第/版 sans (第 core 20/20 JP, reader 27/27 SC;
版 core 27/27 JP, reader 13/13 SC). Large-n sans reader rows unanimous SC
(空 0/44, 第 0/27, 版 0/13). 部 sans reader n=1 — consistent but weak on its
own, not load-bearing (空/第/版 carry the sans reader case), same as the proof.

### Text identity (PyMuPDF character multisets, installed vs published)

Print and web installed PDFs are character-identical to the published PDFs
on all 8 pages (p1 1,982; p2 1,962; p3 1,856; p4 2,041; p5 1,739; p6 1,809;
p7 2,223; p8 5,127). NO text change in this edition. `pdftotext`
raw/layout may differ by reading order from run-splitting — verified by
multiset instead.

### Line-break scan (`line_scan.py`, installed SVGs vs published SVGs)

**1,172 lines in both, 0 mismatched lines.** Family distribution shows the
re-facing: sans JP 392 / SC 323 elements, serif JP 1,522 / SC 350 (published:
sans JP only, serif JP only). Newsreader element count identical (2,074).
Serif SC appears ONLY on p8 (350 elements — the P8 keys' Chinese notes),
exactly as the census predicts. No new violations, no moved lines; the known
kinsoku-oidashi edge (METHOD.md §3) did not occur. Report:
`svg-line-report.txt`.

### P8 gate

- P8 extract on the installed p8 SVG (`tools/p8.py extract --total 150`):
  noted set **150/150** (`p8-extract.json` — keys/noted_set identical to the
  proof's; only the recorded file path differs).
- P8 compare core-ja vs installed edition (`tools/p8.py compare --total 150`):
  **CLEAN** (missing=[], extra=0, keydiff=[]) (`p8-compare.json`).
- Three-way check (adapted `three_way_check.py`): (a) registry vs core-ja
  registry **150/150** (my registry is byte-identical to the proof's
  `registry.json`); (b) registry vs printed P8 keys **150/150** (Q150 prints
  `✓` by design); (c) noted set 150/150 both.
- `run.py` TOTAL **150**, zero overflow (see Build above).

### Render diffs (pdftoppm -r 100, mean |diff| / 255, per page)

- Web slim (FAT web → slimmed web): pg-1 0.000311, pg-2 0.000000, pg-3
  0.000106, pg-4 0.000000, pg-5 0.000048, pg-6 0.000000, pg-7 0.000000,
  pg-8 0.000124. **Worst 0.000311 ≤ 0.0005 — PASS.**
- Print jpeg step (FAT → slim1): pg-1 0.002730, pg-2 0.000000, pg-3 0.000735,
  pg-4 0.000000, pg-5 0.000368, pg-6 0.000000, pg-7 0.000000, pg-8 0.001034.
  Image-only by construction (the jpeg step only re-encodes images): pages
  without images score exactly 0.000000; the non-zero pages are exactly the
  four photo pages (p1/p3/p5/p8) — same pattern as ko-ja FIX2 (pg-1 0.002154,
  lead-photo downscale). Text untouched.
- Print dedup step (slim1 → slim2): pg-1 0.005127, pg-2 0.005144, pg-3
  0.004822, pg-4 0.005425, pg-5 0.004188, pg-6 0.004854, pg-7 0.005649,
  pg-8 0.000824. **Above the 0.0005 gate, in the ko-ja FIX2 range
  (0.0041–0.0058). Adjudicated antialiasing-only, with evidence (not
  asserted):**
  - No positional shift: pg-5 ±1px shift tests all score worse (0.0097–0.0241
    vs 0.0042 unshifted).
  - Total ink conserved: pg-5 mean gray 231.5290 (slim1) vs 231.5289 (slim2) —
    a 0.0001-gray-level difference; all pages' ink diff ≤ 0.003.
  - Diff is edge antialiasing only: 1.89–2.69% of pixels differ by >10, max
    155, spread at glyph edges (ko-ja FIX2: 2.4%).
  - Text extraction identical (multiset + `pdftotext` byte-identical).
  - Eye check at 200 dpi (`dedup-eye-pg5.png` in the fix scratch, slim1 vs
    slim2 same region): identical — same text, same JP glyphs, no
    missing/blank glyphs, no visible change.
  - Script: `dedup_adjudicate.py`; rasters under `rd/`.
  - **Open item for the coordinator:** the dedup render diff is above the
    gate; the evidence says antialiasing-only, but the coordinator may want
    an independent eye check on more pages before publishing (same open item
    ko-ja FIX2 left).

## Unresolved items

1. **Print size 1,046,553 B vs the < 1 MB target** (see Slim above):
   46,553 B over a 1,000,000-byte reading; under 1 MiB by 2,023 B. Needs the
   coordinator's call — accept, or direct a further (non-prescribed) step.
2. **Dedup render diff above the 0.0005 gate** (0.0042–0.0056, pgs 1–7):
   adjudicated antialiasing-only with the evidence above; independent eye
   check by the coordinator/proofreader is the remaining confirmation.
3. Web PDF differs from the proof web by 26 B — explained (font-subset
   `head.modified` timestamp only; text byte-identical). Not a defect.

## What was NOT done (per the brief)

No commit, no push, no `git add`, no `insert.py`, no `index.json` touch, no
`weekly-direct` contact, no proofreader dispatched. `append_answers.py` never
ran. Core-ja content files never ran directly (core-ja registry reused
read-only from the proof scratch; P8 compare only reads core-ja's p8 SVG).
The render lock was claimed and released by removing only my own `owner.txt`.
