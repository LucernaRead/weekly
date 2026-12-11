# FIX2-LOG — ja-zh-tw CJK font correction (Method C: core JP + reader TC)

Date: 2026-12-11 (fix agent, coordinator #2). Edition: `2026-w51-ja-zh-tw`
(JA core text, ZH-TW reader explanations). Proof: `scratch-methodc-ja-zh-tw-proof-dec10/METHOD.md`
(PROVEN 2026-12-11 06:43–07:10 UTC). This log is the fix record; the proof
stays the specification. Nothing was committed, pushed, staged, or inserted;
`index.json` untouched; `weekly-direct` not contacted; `append_answers.py`
never run; core content files never run directly; no template or installer
modified.

## Defect (sweep 2026-12-09)

498 wrong-glyph occurrences / 115 distinct characters (lower bound — shared
lines excluded). Reader layer needs TC; the published edition embedded JP
for all CJK. Top wrong glyphs: 賽 39、選 26、語 20. Recount by this agent
(`scratch-correction-ja-zh-tw-dec10/prefix_baseline.py`, same
`final_counts.py` method, production web PDF): **498/115, top 賽 39、選 26、
語 20、週 17、詞 15** — exact reproduction.

## Pre-fix verification (all verified BEFORE any edit)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-ja-zh-tw.text.md` | 52,063 | `fe7251a6a6fded3d657e7145029aec5cbacefef81501ab9c3250ce7d89550922` |
| `Lucerna-VOL8-ja-zh-tw.pdf` (print) | 988,564 | `b7cc5827748aa6992c1c590eec4f295fb6767e0fd936b3e9cbc805281d358118` |
| `Lucerna-VOL8-ja-zh-tw.web.pdf` (web) | 2,735,065 | `22d240f56c34dc6284217fc23904651d341c0cc1910c672d5a75d61b1ec5512c` |
| `ABSTRACT.txt` | 299 | `2d0fe44233d1e66fa65c6afb5bf8ed8e20cba701611bd5de1884f984275c29dd` |

All four match the brief exactly. Pre-fix `pdffonts` on both PDFs: JP-only
CJK (`NotoSansCJKjp` / `NotoSerifCJKjp`, regular + bold; web:
`LucernaNotoSansCJKJP` / `LucernaNotoSerifCJKJP`). Pre-fix text baselines
(PyMuPDF per-page char counts, print = web): 1965/1951/1845/2030/1728/1798/
2212/5116. Edition dir verified byte-identical to proof `build-pristine/`
(`diff -rq`, excluding `__pycache__`/`svg`/`cards`, empty) before the port.

## The change (direct application of the proof's diff — decided port path)

The proof's diff between `build/` and `build-pristine/` (7 files, 45 call
sites) was applied DIRECTLY to the installed copy: the 7 files were copied
from the proof `build/` into the edition dir and verified byte-identical
(`cmp` per file). The template/installer route is NOT viable (installer
`hidden_files/w47/scratch-d5-plan/mechanism/apply_variant.py` was never
landed in `weekly-git/tools/`, contains no TC/layer support, and only ever
patches `svglib.py` while Method C spans 7 files) — see METHOD.md §2. No
template or installer was touched. No other source file changed.
Pre-fix copies of the 7 files kept in the fix scratch (`prefix-sources/`).

- `svglib.py` — `_tc_index` (TTC index 3), `_TC`, `serif_tc`/`serif_tc_b`/
  `sans_tc`/`sans_tc_b` cmap rows, `LAYER_READER`/`LAYER_CORE` markers
  (U+E000/U+E001), `layer` parameter on `_char_font` (reader Han → TC
  cmap), marker consumption in `_runs`/`wrap`, letter-spacing run-count fix.
  112 changed lines.
- `bslib4.py` — Method C section: `_CORE_HAN` (478 chars — the phase-B set
  from `core_set_phaseB.txt`, verified identical set; do NOT use the final
  497-char set), segmentation helpers, refined quote rule (kana quote →
  CORE, no-kana quote in a reader string → base layer), `typ in ("翻译",
  "翻譯")` key rule, `Flow`/`BSPage4` wiring. 206 changed lines.
- `content12.py` 16 sites, `content34.py` 6, `content56.py` 8,
  `content7.py` 9, `content8.py` 6 — 45 call sites total (16/6/8/9/6 as in
  the proof). `text.md` / `ABSTRACT.txt` NEVER re-exported.
- `_D5_READER` left at `"latin"` (as installed).

Import probes (tools venv, PIL — all match the proof §3.2 exactly):
`_TC` = 3 for all four TTCs, `_IDX` (JP) = 0; 語 → `serif_tc` reader /
`serif` core (both weights); 賽 → `sans_tc` reader / `sans` core; kana
and Latin routing unchanged; `text_w` marked == unmarked (120.0 == 120.0);
`seg_title('今すぐ練習　即學即練')`, `seg_pairs`, `seg_note` ×3,
`seg_key` ×2 (翻譯 / 詞彙配對), `mark_reader('來週　下期預告 (VOL.9)')`
all reproduce the proof outputs verbatim.

## Census confirmation

Proof `census.py` v2 re-run (against its pristine `census-run/` copy — the
census must measure ORIGINAL strings, not marked ones; `census-run/`
verified byte-identical to the pre-fix edition sources). Rerun log is
**byte-identical to the proof `census.log`**. FINAL: CORE 4,489/497,
READER 2,460/481, TOTAL 6,949 (= published print PDF Han count),
OVERLAP 254 chars (core 3,260 occ / reader 1,557 occ), 144 overlap chars
in the JP–TC differing set. Phase-B core set 478 chars; `_CORE_HAN` in the
installed `bslib4.py` is exactly that set.

## Build

- Memory gate (parent decision: `available` ≥ 500 MB, NOT free): available
  1,438 MB at start; 1,550 MB after `run.py`; 1,510 MB after `render.py`;
  1,335 MB after `webpdf.py`. Never below the gate during any render step;
  no caches dropped; no polling wait was needed (gate open at first check,
  07:10 UTC).
- Render lock `/home/hatch/workspace/weekly-git/production/.render-lock/`:
  free at every check; claimed with `owner.txt` (agent name + UTC time) for
  `render.py` only and for `webpdf.py` only, released by removing only my
  own `owner.txt` each time; never held across steps; no fr agent waiting.
- `run.py`: TOTAL 150, 0 warnings (A2 48 / B1 75 / B2 27; by page
  10/18/18/18/18/18/12/38; types 完成句子 50, 單選 51, 詞彙配對 12, 造句 8,
  判斷對錯 11, 完形單選 13, 翻譯 4, 寫作 1). Log: `run.log`.
- `render.py`: 8 cards + FAT print PDF, 16,309,868 B, SHA-256
  `2d2b1f607a56cabeb5114fd36f3acdc8a49525145c9e81df194cda26a933d979` —
  **byte-identical to the proof print** (same SHA, same size). Log:
  `render.log`.
- `webpdf.py`: `Lucerna-VOL8-ja-zh-tw.web.pdf`, 2,955,038 B, SHA-256
  `143042e49c8102f2e6685d48ba6e7df669d30dd5df76a410f133e0a3ba0085a1`.
  The proof web PDF is 2,955,042 B, SHA
  `0796856e3d9b4f8fc98f645945f78df5843afd51ee117f627a55acaf9dd8c40e`
  — a 4-byte difference, fully explained, NOT a content difference:
  per-xref comparison (PyMuPDF) finds only 17 differing objects, all
  FlateDecode FontFile2 streams; decompressed, each differs in only 6–7
  bytes — the `head`-table checksum + `checkSumAdjustment` pair, i.e. the
  fontTools subset `head.modified` timestamp (proof built 06:54 UTC, mine
  07:12 UTC). All glyph data, cmaps, text, page content streams, subset
  tags, and face counts are identical; text counts per page identical
  (1965/1951/1845/2030/1728/1798/2212/5116). Log: `webpdf.log`.

## Slim

- Print `tools/jpeg_passthrough.py` (A4 × 150 PPI, q80):
  16,309,868 → 11,133,266 B; 4 images swapped (cinema-opera 960×640 →
  553×369; kiyomizu-red-house 960×668 → 269×187; microphone-blue 960×636
  → 278×184; tokyo-tower-illumination 1200×903 → 268×202), 0 skipped.
  Text layer byte-identical. Log: `print-slim1.pdf` (kept in fix scratch).
- Print `tools/font_dedup.py`: 11,133,266 → **1,143,228 B**. Merged 7
  families, 8/8 pages CJK remapped, 0 skipped: Sans JP Bold 8→1 (174
  glyphs, CFF 66,313 B), Sans JP Regular 8→1 (230, 85,869 B), Sans TC
  Bold 8→1 (76, 37,697 B), Sans TC Regular 8→1 (284, 143,584 B),
  Serif JP Bold 7→1 (114, 61,342 B), Serif JP Regular 8→1 (630,
  370,382 B), Serif TC Regular 1→1 (366, 239,529 B). Installed as
  `Lucerna-VOL8-ja-zh-tw.pdf`.
- **Print size vs the < 1 MB target — OPEN ITEM, reported honestly:** the
  installed print is **1,143,228 B — 143,228 B (14.3%) over a 1,000,000-byte
  reading of the target, and 94,652 B over 1 MiB (1,048,576)**. This is the
  same open-item situation as ja-zh-cn FIX2 (1,046,553 B, reported as an
  open item for coordinator adjudication), but further over: the TC faces
  are inherently larger than the SC faces — same glyph counts, TC CFF
  totals 1,004,716 B vs ja-zh-cn's SC 888,801 B (+115,903 B uncompressed;
  Traditional forms carry more strokes). What was checked before
  reporting: zlib level-9 recompression of all Flate streams saves only
  ~661 B (measured); the 4 images are already at the prescribed A4 × 150
  PPI q80 (93 KB total); merging the Latin subsets is the only structural
  saving and is explicitly warned against by `font_dedup.py` itself
  (Newsreader embeds two width variants under one BaseFont name; merging
  to the disk font narrows display text ~6%) — I did NOT improvise that
  step. Coordinator to adjudicate: accept 1,143,228 B, or direct a
  further slimming step.
- Web `tools/flate_to_jpeg.py --quality 80`: 2,955,038 → **2,115,196 B**;
  4/4 images swapped, 0 skipped. `pdfimages -list`: all 4 `jpeg`,
  0 Flate. Installed as `Lucerna-VOL8-ja-zh-tw.web.pdf`.

## Post-fix verification

### Four SHAs + sizes (installed files)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-ja-zh-tw.text.md` | 52,063 | `fe7251a6a6fded3d657e7145029aec5cbacefef81501ab9c3250ce7d89550922` (unchanged) |
| `Lucerna-VOL8-ja-zh-tw.pdf` (print, slimmed) | 1,143,228 | `952ab4f1e1f453405ec2bba789ab9b1597a85187bdf6d2632b95b0d63daf1944` |
| `Lucerna-VOL8-ja-zh-tw.web.pdf` (web, slimmed) | 2,115,196 | `8cfc9a3e4efab148e8a1e71d9f6a8915b61249c871494bddd701040c7a97440b` |
| `ABSTRACT.txt` | 299 | `2d0fe44233d1e66fa65c6afb5bf8ed8e20cba701611bd5de1884f984275c29dd` (unchanged) |

### pdffonts (both locales on both PDFs; 0 KR, 0 SC)

- Print: 7 merged CJK faces, all embedded + subset — `NotoSansCJKjp-Bold`,
  `NotoSansCJKjp-Regular`, `NotoSansCJKtc-Bold`, `NotoSansCJKtc-Regular`,
  `NotoSerifCJKjp-Bold`, `NotoSerifCJKjp-Regular`, `NotoSerifCJKtc-Regular`
  — plus 16 Newsreader subsets + UnifrakturMaguntia. (Serif TC Bold has no
  face: there is no bold serif reader content in this edition, same as the
  proof FAT.)
- Web: JP + TC faces in both families and weights
  (`LucernaNotoSansCJKJP` / `LucernaNotoSansCJKTC` /
  `LucernaNotoSerifCJKJP` / `LucernaNotoSerifCJKTC`, regular + bold;
  8 subsets each, Serif JP Bold 7, Serif TC Regular 1 subset on p8 only).

### Pixel proof (installed slimmed print vs pre-fix published print)

Reused the proof's `pixel_check.py` repointed at the installed print
(PROOF) and the pre-fix print (`build-pristine/`, PUB); face filter
`"cjktc"`, never a bare `"tc"` test. **PROOF core rows all JP: True |
PROOF reader rows all TC: True | PUBLISHED all JP: True.** Decisive
chars 100%: serif 字 core 43/43 JP / reader 8/8 TC; 第 17/17 JP / 10/10
TC; 流 48/48 JP / 10/10 TC; 語 12/12 JP / 13/13 TC; sans 第 core 20/20
JP / reader 27/27 TC; 版 27/27 JP / 13/13 TC; 語 5/5 JP / 20/20 TC;
空 reader 44/44 TC; 賽 reader serif 31/31 TC, sans 5/5 TC; 部 reader
1/1 TC. Published reads JP in every row (the defect, confirmed). Same
two handled rows as the proof: 賽 serif core DROP-n0 (no core-serif 賽
in this edition — all 31 serif 賽 are p8 reader notes); 今/本/高 serif
core are noisy in BOTH installed and published (e.g. 高 14/20 vs pub
22/28, mean still JP) — near-identical JP–TC references for these
chars, while their reader rows are clean TC (0/x JP wins).
Log: `pixel_check.log`, `pixel_check.json`.

Contact sheet (`make_contact_sheet.py`, repointed at the installed print):
**EYE-CHECK: PASS** — 字/第/流/語: core instance matches the JP ref,
reader instance matches the TC ref, and the two instances of the same
char visibly differ per layer; 賽 reader matches the TC ref, core cell
blank as expected (no core serif 賽). File: `pixel_contact_sheet.png`.

### Line-break scan

1,172 lines in both (installed SVG vs published `build-pristine/` SVG),
**0 mismatched lines. VERDICT: PASS.** Family distribution shows the
re-facing: sans JP 407 / TC 339, serif JP 1,522 / TC 350 (p8 only),
Newsreader 2,104. No kinsoku oidashi movement occurred. The installed
SVGs are byte-identical to the proof `build/` SVGs. Log: `line_scan.log`.

### Text identity

PyMuPDF whitespace-stripped per-page character multisets, installed
print + web vs pre-fix baselines: **identical on all 8 pages** —
1965/1951/1845/2030/1728/1798/2212/5116. Core text unchanged; only
rendered font face selection changed. SVG CJK multisets installed vs
published are also identical on all 8 pages (731/652/699/716/537/673/
804/2137 = 6,949).

### Gates

- P8 extract: noted set **150/150**. P8 compare core-ja vs edition:
  **CLEAN** (missing=[], extra=0, keydiff=[137, 138, 139, 140] — the 4
  翻譯 keys). Logs: `p8-extract.json`, `p8-compare.json`.
- Occlusion audit: selftest OK; **0 flags** on the installed `svg/`.
  Log: `occlusion.json`.
- Boxtitle check: **41 titles, 546 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal**. Log: `boxtitle/`.
- Freeze baseline: `tools/freeze.py baseline` — **8/8 SVGs byte-identical**
  to shipped core-ja; core integrity re-hashed unchanged. Log:
  `core-baseline/`, `freeze-baseline.log`.
- Three-way check: (a) edition registry vs core-ja registry **145/150**
  — the 5 diffs are exactly the SC→TC renderings of reader-facing
  strings, verified key by key: 137–140 type 翻譯 and 150 type 寫作.
  Same content, reader script — legitimate by construction, not a
  failure. (b) registry vs printed P8 keys **150/150**. (c) noted set
  150/150 both. My edition registry is byte-identical to the proof
  `registry.json`. Log: `three-way.log`, `registry.json`.
- Freeze diff core-ja → edition: **TOTAL added CJK characters: 872;
  TOTAL added Latin strings: 0.** Per page net added:
  42/66/52/41/54/38/87/492. As in the proof, this is the reader layer
  itself (TC codepoints core-ja lacks), NOT new content — verified
  independently: installed SVG CJK multiset == published SVG CJK
  multiset on all 8 pages, and every net-added char is a TC form
  (週 語 體 數 頭 電 賽 決 圓 億 萬 獎 …) with zero net-removed chars.
  Log: `freeze-diff.json`.
- `run.py` TOTAL 150, zero overflow (see Build).

### Render diff (dedup step) — above gate, adjudicated antialiasing-only

`render_diff.py` (pdftoppm 100 dpi, mean |diff|/255): slim1 vs slim2
(dedup step) pg-1 0.005119, pg-2 0.005166, pg-3 0.004836, pg-4 0.005439,
pg-5 0.004200, pg-6 0.004873, pg-7 0.005682, pg-8 0.000857 — **worst
0.005682, ABOVE the 0.0005 gate**, in the same range as ko-ja FIX2's
0.0041–0.0058. FAT vs slim2 (full slim): worst 0.007848 on pg-1 (the
jpeg step's photo). Adjudication (`dedup_adjudicate.py`, ko-ja FIX2
method): (1) ±1px shift test on pg-5 — every shift scores MUCH worse
than unshifted (0.0097–0.0241 vs 0.0042), so no positional shift;
glyphs are in exactly the same place. (2) Total ink conserved — mean
gray identical to 4 decimal places on every page (diff 0.0000–0.0002).
(3) Diff pixels: only 1.90–2.72% of pixels differ by >10 gray levels
(p8: 0.43%), max diff 155–156. (4) Eye check by this agent: 200-dpi
side-by-side of pg-2 slim1 vs slim2 — text, line breaks, and glyphs
visually identical in both halves, including the TC reader lines;
diff heatmap of pg-5 shows differences only as thin outlines hugging
glyph edges, no solid glyph-shaped blocks, nothing in photo areas.
**Adjudicated antialiasing-only** (same signature as ko-ja FIX2). The
coordinator and the proofreader should still do their independent eye
checks. Files: `rd/print-dedup/`, `eyecheck-pg2.png`.

## Unresolved items

1. **Print size 1,143,228 B vs the < 1 MB target** (see Slim) — for
   coordinator adjudication: accept, or direct a further slimming step.
   No step was improvised.
2. **Dedup render diff 0.005682 worst, above the 0.0005 gate** — adjudicated
   antialiasing-only with shift/ink/pixel evidence + my eye check (see
   above); coordinator + proofreader independent eye checks still owed.
3. Web PDF differs from the proof web PDF by 4 bytes — explained in full
   (font `head`-table timestamps only); no action needed.

## Fix scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-correction-ja-zh-tw-dec10/`
— `methodc.diff`, `prefix-sources/`, `prefix_baseline.py`,
`prefix_text_baseline.json`, `census_rerun.log`, `census_rerun.json`,
`run.log`, `render.log`, `webpdf.log`, `print-FAT.pdf`, `print-slim1.pdf`,
`print-slim2.pdf`, `web-slim.pdf`, `p8-extract.json`, `p8-compare.json`,
`occlusion.json`, `boxtitle/`, `core-baseline/`, `registry.json`,
`core-registry.json`, `three-way.log`, `freeze-diff.json`,
`pixel_check.py`, `pixel_check.json`, `pixel_check.log`,
`pixel_contact_sheet.png`, `line_scan.py`, `line_scan.log`,
`render_diff.py`, `dedup_adjudicate.py`, `rd/`, `eyecheck-pg2.png`,
`dump_reg.py`, `three_way_check.py`, `make_contact_sheet.py`.
