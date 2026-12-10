# FIX5-LOG — W51 nl-zh-tw, SC → TC fonts (CJK font correction)

- Agent: `fix-nl-zh-tw-FIX5`
- Time: 2026-12-10 ~15:20–15:37 UTC
- Cause: W51 CJK font sweep
  (`hidden_files/w51/cjk-font-sweep-report-dec09.md:34,124`) — this
  edition ships Simplified-Chinese fonts for a Traditional-Chinese
  reader: **899 wrong glyphs / 171 chars** (reader layer, 23 CJK SC
  faces / 0 TC in both PDFs). Same defect class and same proven fix
  as de-zh-tw / en-zh-tw (already published).
- Scratch / logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-correction-nl-zh-tw-dec09/`
  (`backup/` pre-fix products + svglib.py, `build/` scratch build
  copy, `run.log`, `render.log`, `webpdf.log`, `slim-print.log`,
  `slim-web.log`, `dedup.log`, `differing-chars.json`,
  `differing-chars-web.json`, `tc-proof.png`, `prefix-text.txt`,
  `postfat-text.txt`, `postslim-text.txt`, `postweb-text.txt`,
  `*-layout.txt`).
- Latest proofread before this fix: `proofread-round4-independent.md`
  — **Verdict: FINAL — 0 issues.** Core (`core-nl`) FINAL and frozen,
  untouched. No commit, no push, no `git add`, no `insert.py`, no
  index.json touch. No text rewording of any kind.

## Pre-fix SHA verification (all four matched the brief before any edit)

| File | Size | SHA-256 |
|---|---|---|
| `2026-w51-nl-zh-tw.text.md` | 42,801 B | `08f95cc8882ab39d9f61780745e4ca4a9fdcd73b9aa4575d8ff5b91a3fdc4c59` |
| `Lucerna-VOL8-nl-zh-tw.pdf` (print, FAT) | 21,796,880 B | `f12dc45f7beabbe81f2359682e2fa1d6656c6a9002f8863a0d7a14f4996a0d34` |
| `Lucerna-VOL8-nl-zh-tw.web.pdf` (web, slimmed) | 937,025 B | `728a5793b284e904d61957a176917b1c0cc367ad2c8d617bfd7acef41fdfb8ca` |
| `ABSTRACT.txt` | 381 B | `0d94c8a563e464b5e17f29ac95ab63aa752a26fc7281e691499e9706c76b692a` |

Pre-fix font state (verified, not just taken from the brief):
- Print `pdffonts`: 23 CJK faces, all `NotoSerifCJKsc-*` /
  `NotoSansCJKsc-*`, 0 TC.
- Web `pdffonts`: 23 CJK faces, all `LucernaNotoSerifCJKSC-*` /
  `LucernaNotoSansCJKSC-*`, 0 TC.
- SVG census: 380 `font-family="Noto Sans CJK SC"` + 336
  `font-family="Noto Serif CJK SC"` elements (716 total), 0 TC.
- `registry.json` pre-fix SHA:
  `4c7cab7b556bf3895fbe579286158383d58d219d8694d62754956115de200272`.

## The fix (svglib.py, edition copy only)

Port of the de-zh-tw / en-zh-tw one-line-class change — TTC face
index 3 (TC) instead of index 2 (SC). Diff vs the backed-up pre-fix
`svglib.py` is exactly these lines, nothing else:

- `svglib.py:11` `def _sc_index` → `def _tc_index`
- `svglib.py:15` `endswith("SC")` → `endswith("TC")`
- `svglib.py:25` `_IDX` built from `_tc_index`
- `svglib.py:49,52` comments "Noto Serif CJK SC" → "Noto Serif CJK TC"
- `svglib.py:76–77` `_FAMILY`: `Noto Serif CJK TC` /
  `Noto Sans CJK TC`
- Line 114 already said "SC/TC", left as is. Nothing else in the
  build sources changed (no content file, no core, no registry).

Verified at import: `_IDX` is 3 for all four TTCs
(Serif/Sans, Regular/Bold); face names confirmed
`Noto Serif CJK TC` / `Noto Sans CJK TC`, Regular + Bold.

No re-export of text.md (FIX4 log: `append_answers.py` has a
fullwidth `（` detection bug and re-running it can corrupt item
150). text.md and ABSTRACT.txt were never rewritten by any step
below — verified byte-identical afterwards (same SHAs as above).

## Render lock + memory gate

- Lock: `/home/hatch/workspace/weekly-git/production/.render-lock/`
  (brief path) claimed 15:35 UTC as `fix-nl-zh-tw-FIX5`,
  `owner.txt` removed on release 15:37 UTC (own file only, lock
  dir left in place). `tools/render.lock.d/` was empty throughout.
  No fr agent was waiting; no other agent's lock touched.
- Memory gate (available ≥ 500 MB): 656 MB at claim; run.py ran at
  598 MB; render.py waited for a window (available fell to 427 MB
  while other agents rendered) and ran at 637 MB; webpdf.py at
  794 MB.

## Build + slim

Built in the scratch copy only (`build/`, full copy of the edition
dir with the fixed `svglib.py`); products shipped into the edition
dir afterwards and verified byte-identical to the scratch outputs
(`diff -r` svg/cards, `cmp` both PDFs).

- `run.py` (tools/venv python): rc=0, zero warnings, TOTAL 150
  (A2 47 / B1 71 / B2 32; by page 10/18/18/18/18/18/12/38).
  Registry re-dumped pre/post: byte-identical
  (`4c7cab7b…200272`, 150 entries). SVG text-node multiset diff
  pre → post: 2,914 nodes both sides, 0 added / 0 removed strings
  — the TC faces re-wrap identically; no content change.
- `render.py`: rc=0, 8 cards + print PDF 21,807,222 B (FAT, as
  expected pre-slim).
- `tools/webpdf.py svg Lucerna-VOL8-nl-zh-tw.web.pdf`: rc=0.
  Families reported: `Newsreader`, `Noto Sans CJK TC`,
  `Noto Serif CJK TC`, `UnifrakturMaguntia` — TC only.
  Unslimmed web PDF 2,040,496 B, 52,197 text bytes.
- Print slim (`tools/jpeg_passthrough.py`, A4 × 150 PPI q80):
  21,807,222 → **1,972,954 B** (swapped 8, already JPEG 0,
  skipped 0). NOTE: the brief's named step alone does NOT reach
  < 1 MB — the remaining ~2 MB is per-page CJK font-subset
  overhead, exactly as the en-zh-tw FIX-LOG records
  (passthrough → 1,428,782 B there). So the shared
  `tools/font_dedup.py` was run next, same as the en-zh-tw
  precedent: 4 CJK families merged (Sans Regular 8 subsets →
  329 glyphs; Sans Bold 8 → 85; Serif Regular 6 → 356; Serif
  Bold 1 → 5; 8/8 pages remapped, skipped 0) →
  **808,575 B (< 1 MB)**.
- Web slim (`tools/flate_to_jpeg.py --quality 80`):
  2,040,496 → **913,915 B** (44.8%); swapped 8, already JPEG 0,
  skipped 0.

## Post-fix SHAs + sizes (verified in the edition dir after shipping)

| File | Size | SHA-256 |
|---|---|---|
| `2026-w51-nl-zh-tw.text.md` | 42,801 B | `08f95cc8882ab39d9f61780745e4ca4a9fdcd73b9aa4575d8ff5b91a3fdc4c59` — **byte-identical to pre-fix** |
| `Lucerna-VOL8-nl-zh-tw.pdf` (print, slim) | 808,575 B | `7697dd68f2b99c5db6e650c94700d215bcd65e6ef8109479a92e0ea8582a67de` |
| `Lucerna-VOL8-nl-zh-tw.web.pdf` (web, slim) | 913,915 B | `9672b8ab17f97cffa7c77ecb8c82aca007ea4c47e190887be9a3f9ab0d39e67a` |
| `ABSTRACT.txt` | 381 B | `0d94c8a563e464b5e17f29ac95ab63aa752a26fc7281e691499e9706c76b692a` — **byte-identical to pre-fix** |

## pdffonts evidence (0 SC everywhere)

- Print (slim-dedup): **0 `CJKsc`**, 4 merged CJK faces —
  `CRLECU+NotoSansCJKtc-Regular`, `EBFJIJ+NotoSansCJKtc-Bold`,
  `EXNJFR+NotoSerifCJKtc-Regular`, `RNOWXV+NotoSerifCJKtc-Bold`.
  (Fat pre-slim print: 23 TC subsets, 0 SC.)
- Web (slim): **0 `CJKsc`**; all CJK faces
  `LucernaNotoSansCJKTC-*` / `LucernaNotoSerifCJKTC-*`.
- Shipped SVGs: 380 `font-family="Noto Sans CJK TC"` + 336
  `font-family="Noto Serif CJK TC"` elements (716 total), **0 SC**
  (same counts as pre-fix, locale flipped).

## Text-layer verification

- `pdftotext` (raw): pre-fix print == post-fix fat print ==
  post-fix slim-dedup print, byte-identical (52,198 B, same SHA).
- `pdftotext -layout`: pre-fix print == post-fix slim-dedup ==
  post-fix slim web, byte-identical (113,174 B).
- Web (raw) text is 52,197 B — 1 byte short of print in both the
  pre-fix and post-fix files: the same single blank line (line 10,
  P1 masthead area) is present in print text and absent in web
  text. Pre-existing webpdf.py artifact, identical before and
  after the fix — not a regression.

## Render-diff verification (72 DPI, mean abs diff / 255)

- Unslimmed web vs slim web: worst **0.000210** (p1) ≤ 0.0005 gate
  (p1 0.000210, p2 0.000071, p3 0.000112, p4 0.000092,
  p5 0.000070, p6 0.000104, p7 0.000168, p8 0.000042).
- Fat print vs slim-dedup print: full-page diffs 0.0003–0.0012
  (photo downscaling, as designed); **non-photo diff ≤ 0.000363**
  on every page (photo rects masked from the SVGs), and dark-ink
  pixel counts in non-photo areas match at ratio 0.9996–1.0003
  per page — the font_dedup merge renders CJK identically, no
  blank glyphs.

## Pixel proof (TC glyphs actually render)

- Sweep-count reproduction (sweep method: each distinct CJK char
  in the pre-fix web text rendered with Noto Serif CJK Regular
  TTC index 2 vs 3, any pixel difference): **176 distinct chars /
  908 occurrences** vs the sweep's 171 / 899 (same method; the
  small gap is rasterisation detail). Full list in
  `differing-chars-web.json`.
- SC-vs-TC reference renders (Noto Sans CJK Regular, 60 pt,
  mean abs diff / 255): 週 0.0681, 聖 0.0541, 過 0.0545,
  閣 0.0083.
- Visual spot-check (`tc-proof.png` in scratch): SC vs TC
  references side by side with crops from the rendered FIX5
  cards — 週 (P1 `每週一期`) and 過 (P4 `用過去時補全。`)
  show the Taiwan-standard **two-dot 辶** in the card, matching
  the TC reference, not the one-dot SC reference; 聖 (P1
  `聖誕休會。`) matches the TC form; 閣 (P1 `少數派內閣`)
  is near-identical between locales (diff 0.0083) and matches
  either.
- Decisive evidence, as in de-zh-tw: embedded TC font subsets +
  TC SVG families + the visual two-dot 辶 check above.

## Line-break scan (Traditional Chinese reader layer)

- Method: parse the shipped SVGs, group `<text>` runs by y into
  visual lines using PIL-measured run widths (column gutters
  split on > 30 px gaps), check every CJK-bearing line segment:
  must not START with `。、，．！？：；）」』】}),.:;!?`, must not
  END with `（(［｛〈《「『【`.
- Result: **387 segments scanned, 0 violations** — identical
  pre-fix and post-fix (the font change re-wrapped nothing).
  **No pull-down fix needed; nothing unresolved.**
- Note: a first pass with rough (10 px/char) width estimates
  flagged one false positive — P3 `用現在完成時補全（` at
  y=2308.5. It is not a violation: the full visual line is
  `用現在完成時補全（hebben/zijn）。` (the （ is mid-line,
  followed by the Latin run `hebben/zijn` and `）。`); source is
  `content34.py:88` `e.bridge("用現在完成時補全（hebben/zijn）。")`.
  Re-scanning with PIL-measured widths clears it. The JP
  kinsoku precedent does not apply here (no wrap() change made).

## What was NOT changed

- Only `svglib.py` (font-face lines above), the regenerated
  `svg/` (8) and `cards/` (8), and the two PDFs changed in the
  edition dir. `content*.py`, `bslib4.py`, `registry.json`,
  `2026-w51-nl-zh-tw.text.md`, `ABSTRACT.txt`, `WEEKLY-KIT.md`,
  proofread rounds, FIX/FIX3/FIX4 logs untouched.
- The full gate suite (verify.py / freeze.py / p8.py /
  occlusion_audit.py) was not re-run: this fix changes only
  font faces, and the content is proven unchanged three ways
  (registry SHA identical, SVG text-node multiset identical,
  PDF text layer byte-identical). The coordinator's fresh
  proofread round follows per the brief.
- The pinned `text` SHA/size in the repo md/index.json is
  unchanged (text.md byte-identical); the `pdfBytes`/`pdfSha256`
  pins must be updated via the normal insert/lint flow when the
  edition is (re-)inserted (new: print 808,575 B,
  `7697dd68…a67de`; web 913,915 B, `9672b8ab…e67a`).

## Unresolved items

None.
