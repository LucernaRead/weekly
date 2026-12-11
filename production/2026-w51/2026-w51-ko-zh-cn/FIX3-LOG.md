# FIX3-LOG — W51 ko-zh-cn per-layer CJK font correction (Method A, target SC) (2026-12-10)

Fix agent: fix-ko-zh-cn-dec10. Applies the PROVEN Method A per-layer font
method from the Phase 2 ko-ja proof
(`scratch-phase2-ko-ja-proof-dec10/METHOD.md`) to this edition: Korean core
text stays in KR fonts, the Simplified Chinese reader layer moves to SC
fonts (TTC index 2). No commit / push / staging / `insert.py` /
`index.json` work by this agent. No proofreader dispatched (coordinator
does that after verifying the SHAs and font evidence in this log).

## Pre-fix verification (2026-12-10 ~22:5x UTC, before any edit)

Four SHAs + sizes from the edition dir:

| File | SHA-256 | Size |
|---|---|---|
| `2026-w51-ko-zh-cn.text.md` | `3d65551010eeb50023a1b309199c05da96d749703f4d09d952503fdbb4239a73` | 39,859 B |
| `Lucerna-VOL8.pdf` (print, FAT) | `c1b991cb7f14155d938f9b527f58188e445586431f5a6547e0cc17645d97f003` | 55,071,922 B |
| `Lucerna-VOL8-web.pdf` (slimmed 2026-12-09) | `0fa47579e2eabb3a46e6e889b884a7f931f7e1d53f3f7bd68f91b1ba71e59758` | 1,669,643 B |
| `ABSTRACT.txt` | `79900d17efca58b0603d502de1957e49d00ff613cebda4b33a9233fb767e718c` | 422 B |

Pre-fix `pdffonts` on both published PDFs: KR-only CJK faces
(`NotoSansCJKkr` / `NotoSerifCJKkr`, Regular+Bold; web:
`LucernaNotoSansCJKKR` / `LucernaNotoSerifCJKKR`). No SC face anywhere.
Full listings saved in scratch: `pdffonts-print-pre.txt`,
`pdffonts-web-pre.txt`. The published web PDF in `weekly-direct` hashes
identically (`0fa47579…`, read-only check, not touched).

Sweep count reproduced exactly (same logic as
`scratch-cjk-font-sweep-dec09/final_counts.py`, ko-zh-cn only):
**87 wrong-glyph occurrences / 25 distinct chars** in the reader layer
(KR→SC differing set), top chars 版 19、写 8、确 7、与 7、号 6. Script:
`repro_sweep.py`, log `repro_sweep.log`. The sweep's "core layer" residual
(1,728 occ / 340 distinct) is its lower-bound estimator's remainder, NOT
evidence of Korean Hanja — see the census below (same caveat as METHOD.md
§2(c) for ko-ja).

Pre-fix text baseline (PyMuPDF per-page non-whitespace character
multisets, published print): 19,040 chars total, per page
[2030, 2032, 2105, 1785, 2194, 1935, 1911, 5048] — identical counts for
the published web PDF. Saved as `published-print.pdf.multiset.json` /
`published-web.pdf.multiset.json` in scratch.

## Census gate (PASSED — Method A applies)

Dynamic rendered-text census (`census.py`, original svglib, scratch build;
`census.json`, `han_lines.json`):

- **2,439 Han occurrences / 504 distinct chars rendered**; kana 0,
  Hangul 9,647.
- Han by (file, kind): P1–P7 (`content12/34/56/7.py`) — **all sans**
  (265+249+271+228 = 1,013), **0 serif Han**; P8 (`content8.py`) — sans 80
  + **serif 1,346** (Chinese answer keys). So the Korean core (P1–P7
  serif) has **0 Han**; all Han is reader-layer Chinese.
- SC cmap coverage: **0 missing** in all 4 SC cmaps (serif/sans,
  regular+bold, TTC index 2). 171 distinct rendered Han chars are in the
  KR–SC differing set (845 occurrences).
- Source-literal scan (AST, all 465 Han-containing literals in
  `content*.py` + `bslib4.py`; `source_literal_scan.txt`): 86 mixed
  literals are all Korean-word + Chinese-gloss pairs (separated by U+3000
  / `·` / `＝` / `=`) or Chinese grammar notes quoting Korean forms
  (e.g. `이기다的过去式이겼어요`); the other 379 are pure Chinese reader
  strings (exercise keys, labels, instructions); `bslib4.py`'s 5 are
  Chinese masthead/labels (`韩语周报`, `译注｜`, `第`, `版／共`, `版`).
  **Zero Korean Hanja.** `svglib.py`'s 20 Han chars are all in
  comments/docstrings, never rendered.

Gate verdict: core Han = 0, all Han is reader-layer Chinese — Method A
(per-character Han → SC) is correct; no Method C territory.

## The exact svglib.py change

`svglib-sc.py` in scratch, built from the proof's `build/svglib.py` by a
mechanical JP→SC transform (`_jp_index` → `_sc_index` returning 2,
`serif_jp`/`sans_jp` → `serif_sc`/`sans_sc`, `Noto…CJK JP` →
`Noto…CJK SC`, comments reworded to Simplified Chinese with this
edition's census numbers 2,439/504 and P8-keys note). The transform was
reviewed line by line: `diff` vs the pre-fix original is exactly the ~35
-line routing change described in METHOD.md §4 — nothing else. Saved in
scratch: `svglib-diff.txt` (reviewed), `svglib-orig.py` (pre-fix copy),
`svglib-applied-diff.txt`.

What the change does (METHOD.md §4, target SC): `_sc_index()` mirrors
`_kr_index` (TTC index 2 = SC); SC cmaps `serif_sc`/`serif_sc_b`/
`sans_sc`/`sans_sc_b`; `_is_han(cp)` (U+3400–U+4DBF, U+4E00–U+9FFF,
U+20000–U+2A6DF); `_FAMILY` / `_PATH` / `_IDX2` rows for the SC classes;
two `_char_font` insertions (serif branch after the Newsreader check, sans
branch before the final KR check) routing Han to the SC face when present
in the SC cmap, falling through to KR otherwise. Hangul / Latin routing
unchanged. No other source file changed. `text.md` / `ABSTRACT.txt` were
NEVER re-exported (no `append_answers.py` anywhere); their mtimes are
still 2026-12-08.

One transform catch, fixed before installing: the first draft's
`return 0 → return 2` replace hit `_kr_index`'s fallback instead of the
new `_sc_index` (the proof's JP fallback is 0, which equals the JP index,
so the same slip was invisible there). The final file was regenerated with
a whole-function replacement; `_kr_index` fallback verified intact
(`return 0`), `_sc_index` returns 2.

Import probe (tools venv, PIL; `probe.log`) after applying: 語 / 版 / 栏 /
月 → `serif_sc` / `sans_sc` in both kinds and both weights; 한 / 서 stay
KR; `A` / `1` stay Newsreader; 。 stays KR; Han width 28.0 at 28pt
(= 1em, same as KR); Hangul pixel-identical SC vs KR (sum|diff| = 0 for
한 서 울 가, both families). `_SC` indices all 2, `_IDX` all 1.

## Build

- Memory gate (parent decision: `available` ≥ 500 MB): 1,085 MB at start;
  535 MB at lock claim, then fell to 408–487 MB → lock released, polled
  (the poll loop was cut short by a service restart at ~23:08 UTC; the
  lock had already been released and the scratch was intact); after the
  restart available was **1,554 MB** — re-claimed the lock 23:08:53Z,
  1,650 MB before `run.py`, 1,257 MB before `render.py`, 1,094 MB before
  `webpdf.py` — never below the gate during the build, no cache dropping.
- Render lock `/home/hatch/workspace/weekly-git/production/.render-lock/`:
  free at claim; claimed 23:08:53Z (`owner.txt` = `fix-ko-zh-cn-dec10
  2026-12-10T23:08:53Z`); released 23:15 UTC by removing only my own
  `owner.txt`. No fr agent was waiting; lock dir left in place. (An
  earlier claim at 23:05:40Z was released at ~23:07 when memory fell
  below the gate, before any render step ran.)
- `run.py` (tools venv): rc=0, TOTAL 150 (A2 50 / B1 73 / B2 27; by page
  10/18/18/18/18/18/12/38), 0 FLOW OVERFLOW, 0 HEAD TOO WIDE. Log:
  `run.log`.
- `render.py`: rc=0, print PDF 55,126,245 B. `webpdf.py svg
  Lucerna-VOL8-web.pdf` (default `--page-px 1400`): rc=0, 2,630,867 B,
  51,149 text bytes; SC subsets built alongside KR
  (`LucernaNotoSansCJKSC` / `LucernaNotoSerifCJKSC`). Logs: `render.log`,
  `webpdf.log`.
- FAT print SHA `02df3f134f1b1e905ebe102c740fa3dda81302406011098aca8c576a58b31278`
  (55,126,245 B). FAT web SHA
  `144e8364c68cf118a4ddc36c11ed959d68956f6e3ef40691c472c322363fbb91`
  (2,630,867 B). Saved in scratch as `print-fat.pdf` / `web-fat.pdf`.

## Slim

Print (target < 1 MB, text layer byte-identical):
- `tools/jpeg_passthrough.py print-fat.pdf <edition> print-slim1.pdf`
  (A4 × 150 PPI, q80): 55,126,245 → 8,941,047 B; 6 images swapped
  (battery/flu/christmas/soccer/rink1893/ski), 0 skipped. Log:
  `jpeg-print.log`.
- `tools/font_dedup.py print-slim1.pdf print-slim2.pdf`: 8,941,047 →
  843,322 B. Merged 7 families (Sans KR Reg+Bold, Sans SC Reg+Bold, Serif
  KR Reg+Bold, Serif SC Regular); Serif SC Bold has 0 subsets — there is
  no bold serif Han in this edition (same as the ko-ja proof FAT). Pages
  with CJK remapped: 8/8. Log: `fontdedup-print.log`.
- Installed as `Lucerna-VOL8.pdf`.

Web (Flate → JPEG q80 at current dimensions, per the 2026-12-09 published
SLIM-LOG precedent — `flate_to_jpeg.py`, not `jpeg_passthrough.py`, so web
images keep their dimensions):
- `tools/flate_to_jpeg.py web-fat.pdf web-slim.pdf --quality 80`:
  2,630,867 → 1,713,524 B; 6/6 images swapped, 0 skipped. `pdfimages
  -list`: all 6 `enc jpeg`, 0 Flate. Log: `flate-web.log`.
- Installed as `Lucerna-VOL8-web.pdf`.

## Post-fix verification

### Four SHAs + sizes (installed files; scratch copies hash identically)

| File | SHA-256 | Size |
|---|---|---|
| `2026-w51-ko-zh-cn.text.md` | `3d65551010eeb50023a1b309199c05da96d749703f4d09d952503fdbb4239a73` | 39,859 B (unchanged) |
| `Lucerna-VOL8.pdf` (print, slimmed) | `c034db6cda30dcac4be086f7974afa66e8284b0b8136699944c403d73aed6d77` | 843,322 B |
| `Lucerna-VOL8-web.pdf` (slimmed) | `3d9fa616e1460f372b572b4ff68794c4caa610fac9f3ffe6a311da4b09990b25` | 1,713,524 B |
| `ABSTRACT.txt` | `79900d17efca58b0603d502de1957e49d00ff613cebda4b33a9233fb767e718c` | 422 B (unchanged) |

### pdffonts — BOTH SC and KR faces on both PDFs

Print FAT face counts (identical on web FAT): Sans SC Regular 8, Sans SC
Bold 8, Serif SC Regular 1, Serif SC Bold 0, Sans KR Regular 8, Sans KR
Bold 8, Serif KR Regular 8, Serif KR Bold 7. **0 JP, 0 TC faces** on
either PDF.

Installed print (merged subsets, all embedded+subset): `NotoSansCJKsc-
Regular`, `NotoSansCJKsc-Bold`, `NotoSerifCJKsc-Regular`,
`NotoSansCJKkr-Regular`, `NotoSansCJKkr-Bold`, `NotoSerifCJKkr-Regular`,
`NotoSerifCJKkr-Bold` (+ Newsreader, UnifrakturMaguntia). Full list:
`pdffonts-print-post.txt`. No `NotoSerifCJKsc-Bold` — 0 glyphs, same as
the ko-ja proof.

Installed web (per-page subsets, all embedded+subset):
`LucernaNotoSansCJKSC` ×16, `LucernaNotoSerifCJKSC` ×1,
`LucernaNotoSansCJKKR` ×16, `LucernaNotoSerifCJKKR` ×15 — counts
identical to the FAT web. Full list: `pdffonts-web-post.txt`.

### Pixel / glyph check (authoritative method, `pixel_check_authoritative.py`)

Reused the proof's script, repointed to SC (index 2) vs KR (index 1):
PUB = saved published print, PROOF = installed slimmed print. Targets:
16 KR–SC differing chars ranked by 100pt pixel diff (serif+sans); the
original 16th row (言 sans, bold) had 0 light-background instances — its
only instance is a dark band title on P7 (page 7, y=66.5, 34.5pt bold),
excluded by design — so it was dropped and replaced by 空 sans (43
instances) and 冬 sans (4 instances). Final table: **17 rows, 17/17 vote
SC in the fixed print, 17/17 vote KR in the published print** (e.g. 空
sans 43/43 SC; 翻 sans 4/4 SC; 述 serif 1/1 SC; 判 serif 3/3 SC). Full
table: `pixel_check.json`, `pixel_check.log`. ("PROOF all SC: True |
PUBLISHED all KR: True".)

Span-font census on the FAT print (debug-confirmed, `span_census.py`):
**all 2,439 Han chars sit in SC spans, 0 in KR spans.** KR faces now
carry only Hangul/punctuation.

SVG font-family census: new SVGs — Newsreader 5,115 (= published),
Sans SC 361, Serif SC 370, Sans KR 719, Serif KR 3,286 (published: Sans
KR 834, Serif KR 3,596; element counts grew only by run-splitting).

### Text identity (PyMuPDF per-page character multisets)

- New FAT print vs published: IDENTICAL on all 8 pages (19,040 chars).
- Slimmed print vs published: IDENTICAL on all 8 pages.
- New FAT web vs published web: IDENTICAL on all 8 pages.
- Slimmed web vs published web: IDENTICAL on all 8 pages.
- `pdftotext` raw is byte-identical between FAT print and slimmed print,
  and between FAT web and slimmed web. (The known proof-vs-published
  `pdftotext` reading-order artifact from METHOD.md §6 does not apply
  here — the slim steps do not re-split runs.)

### Line-break scan

My SVGs vs published SVGs (`line_scan.py`, `line-scan.json`): **1,202
lines both sides, 0 text differences, 0 y-set differences, 0 line-start
x differences** — zero layout shifts (expected: Han advances are 1em in
both faces). **No new layout violations, no moved lines.** Element
counts differ only by run-splitting (e.g. P8 1,913 → 1,985 text
elements).

### P8 gate

`tools/p8.py extract` (150/150 noted) + `compare` vs core-ko:
**CLEAN, missing=[] extra_count=0, keydiff=[]** — identical to the
resume reference (proofread-round3.md). Logs: `p8-extract.log`,
`p8-compare.log`, `p8-compare.json`.

### Freeze diff + three-way + occlusion + boxtitle (re-run, all green)

- `tools/freeze.py diff` (core-ko → edition SVGs): TOTAL added CJK **1**
  — exactly the deliberate one-character divergence from the round-3
  reference (P6 「延期、暂缓」 vs core 「猝期、暂缓」, {延: 1}); all other
  pages added CJK 0, added Latin 0. Logs: `freeze-diff.json` /
  `freeze-diff.log`. (Per-page +N/−N string counts differ from the
  ko-ja proof's because run-splitting changed; the CJK counts are the
  check and they match the reference.)
- Three-way check (`three_way_check.py`, `registry.json` dumped from the
  fixed build): (a) registry vs core 150/150, diff=[]; (b) registry vs
  printed keys 150/150; (c) noted set edition 150/150, core 150/150.
- Occlusion audit: selftest OK (all 6 planted classes fired, clean
  controls silent); **0 flags** on the edition SVGs. Logs:
  `occlusion.json` / `occlusion.log`.
- Boxtitle check: **0 DEFECT, 0 OBSERVE, 0 marginal** (111 titles, 1181
  body lines). Log: `boxtitle.log`.

### Render diffs (pdftoppm -r 100, mean |diff| / 255, per page)

- Web slim (FAT web → slimmed web): pg-1 0.000275, pg-2 0.000090,
  pg-3 0.000067, pg-4 0.000117, pg-5 0.000000, pg-6 0.000000,
  pg-7 0.000328, pg-8 0.000063. **Worst 0.000328 ≤ 0.0005 — PASS.**
  (Numbers identical to ko-ja FIX2's web step — same images/pipeline.)
- Print jpeg step (FAT → slim1): pg-1 0.002154, pg-2 0.000568,
  pg-3 0.000396, pg-4 0.000647, pg-5 0.000000, pg-6 0.000000,
  pg-7 0.000241, pg-8 0.000292. The pg-1 diff is entirely in the
  bottom-left quadrant (the lead photo, 0.008615 there, 0.0000 in the
  other three quadrants) — the prescribed A4 × 150 PPI downscale of the
  lead photo (1280×960 → 554×416); text untouched (0.0000 outside the
  photo). Identical numbers to ko-ja FIX2's jpeg step.
- Print dedup step (slim1 → slim2): pg-1 0.004918, pg-2 0.004848,
  pg-3 0.005782, pg-4 0.004089, pg-5 0.005145, pg-6 0.005085,
  pg-7 0.004585, pg-8 0.000737. **These exceed the 0.0005 gate, in the
  same range as ko-ja FIX2 (0.0041–0.0058).** Adjudication, with evidence
  (not asserted):
  - No positional shift: ±1px shift tests all score worse (pg-3:
    0.0119–0.0235 vs 0.0058 unshifted; pg-5: 0.0124–0.0234 vs 0.0051).
  - Total ink conserved: pg-3 mean gray 231.5148 (slim1) vs 231.5142
    (slim2) — a 0.0006-gray-level difference; pg-5 233.3903 vs 233.3899
    (0.0004).
  - Diff is edge antialiasing only: 2.3–2.5% of pixels differ by >10,
    max 155, only ~3.3–3.6% of pixels differ at all; text extraction
    identical (multiset + `pdftotext` byte-identical).
  - Eye check at 200 dpi (`dedup-eye-pg5.png`, `dedup-eye-pg5-crop.png`,
    slim1 vs slim2 same region): identical — same text, same SC glyphs
    (译注 box visible at the right edge), no missing/blank glyphs, no
    visible change.
  - The magnitude is consistent with this edition's dense small sans CJK
    (Hangul + SC) text and the merged CFFs losing hinting; pg-8 (serif,
    larger P8 text) is 0.000737, in the prior range.
  - **Open item for the coordinator:** the dedup render diff is above
    the gate, in the same range as ko-ja FIX2; the evidence says
    antialiasing-only, but the coordinator may want an independent eye
    check on more pages before publishing.

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-correction-ko-zh-cn-dec10/`
— `svglib-diff.txt`, `svglib-orig.py`, `svglib-sc.py`,
`svglib-applied-diff.txt`, `published-print.pdf` / `published-web.pdf`
(pre-fix copies), `published-*.pdf.multiset.json`,
`published-svg/` + `published-svg-shas.txt`, `pdffonts-*-pre.txt`,
`pdffonts-*-fat.txt`, `pdffonts-*-post.txt`, `census.py` /
`census.json` / `census.log` / `han_lines.json`,
`source_literal_scan.txt`, `repro_sweep.py` / `repro_sweep.log`,
`probe.log`, `run.log`, `render.log`, `webpdf.log`, `print-fat.pdf`,
`web-fat.pdf`, `print-slim1.pdf`, `print-slim2.pdf`, `web-slim.pdf`,
`jpeg-print.log`, `fontdedup-print.log`, `flate-web.log`,
`p8-extract.json/log`, `p8-compare.json/log`, `freeze-diff.json/log`,
`occlusion.json/log`, `boxtitle.log`, `registry.json`, `dump_reg.py`,
`three_way_check.py` / `three_way.log`, `line_scan.py` /
`line-scan.json`, `pixel_select.py`, `pixel_targets.json`,
`pixel_check_authoritative.py`, `pixel_check.json`, `pixel_check.log`,
`span_census.py`, `render_diff.py` / `render_diff.log`, `rd-jpeg/`,
`rd-dedup/`, `rd-web/`, `eye-pg5-slim1-5.png`,
`eye-pg5-slim2-5.png`, `dedup-eye-pg5.png`,
`dedup-eye-pg5-crop.png`, `build/` (scratch build copy with the SC
svglib, census SVGs, registry dump).

## Unresolved / open items

1. Dedup render diff 0.0041–0.0058 on pages 1–7 exceeds the 0.0005 gate,
   in the same range as ko-ja FIX2; adjudicated antialiasing-only with
   the evidence above, but flagged for the coordinator (see above).
2. No `NotoSerifCJKsc-Bold` face in either PDF (0 bold serif Han glyphs
   in this edition) — same as the ko-ja proof; not a defect.
3. Nothing committed, pushed, staged, or published by this agent. The
   coordinator verifies the 4 SHAs and font evidence, then dispatches the
   proofreader.
