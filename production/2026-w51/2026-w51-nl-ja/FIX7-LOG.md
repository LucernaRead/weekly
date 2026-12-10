# FIX7-LOG — W51 nl-ja, Japanese layer SC → JP fonts (published-edition correction), 2026-12-10

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-nl-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-correction-nl-ja-dec09/`
Basis: build 10 (FIX6 build; R6 proofread in progress). Core: core-nl round-3
FINAL, **not touched** (all core-nl `*.py` mtimes still 2026-12-07; freeze
baseline 8/8 byte-identical, p8 core hash `bf19aa8e…` same as builds 6–10).
No insert, no commit, no push, no index.json change. A fresh full proofread
round follows; the correction publish is a separate agent's job.

## Defect (single, coordinator-verified before this fix)

The published Japanese-reader edition rendered its Japanese explanation
layer in Simplified Chinese fonts. Whole-edition CJK font sweep
(`cjk-font-sweep-report-dec09.md`, pixel-proved): 928 wrong-glyph
occurrences / 128 distinct characters. Pre-fix web PDF (`cd7deaf5…`)
pdffonts: 23 CJK subsets, all CJKSC, 0 CJKJP. Root cause: this edition's
OWN `svglib.py` copy used `_sc_index` (TTC index 2, SC).

## Starting SHAs verified (before any edit — matched the brief exactly)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-nl-ja.text.md` | 57,024 | `faf2666bae46e18557ddc23479113d7552d3baa4634c837963ca559269f0a0a0` |
| `Lucerna-VOL8.pdf` (print) | 26,259,469 | `772fcc66a1d8be9d35c5ba4066016ea6979f4da714845b23d088105ca68a63be` |
| `Lucerna-VOL8.web.pdf` (web, flate-slimmed, shipped) | 897,761 | `cd7deaf56420cb5038b81a78f87b4cfb58220abac5ab99f57163da59bbfce192` |
| `ABSTRACT.txt` | 540 | `23cecac2ed4592a5360ec0b43bffc2e6cf8215ffe40a8f852fdf4d74f276eadb` |

Pre-fix backups (text.md, ABSTRACT.txt, all 8 SVGs) in `scratch-correction-nl-ja-dec09/backup/`.

## Fix — font SC → JP, edition copy only

- `svglib.py:11` `def _sc_index` → `def _jp_index`
- `svglib.py:15` `endswith("SC")` → `endswith("JP")`
- `svglib.py:25` `_IDX` built from `_jp_index`
- `svglib.py:76–77` `_FAMILY`: `Noto Serif CJK JP` / `Noto Sans CJK JP`
- comments at lines 49, 52 updated SC → JP (face in use)
- line 114 still says "SC/TC" (generic statement about the fix2 quote
  advance; JP shares the full-width design) — left as is, same as the
  de-zh-tw precedent for its line 134.
- **D2 fix preserved**: the trailing-space correction (from core-ko,
  `svglib.py:329`) untouched — only the index-picking function changed.
- Nothing under `/home/hatch/workspace/weekly-git/tools/` touched; no
  other edition, no core-nl file opened for editing.
- Verified at import: `_IDX` is **0** for all four TTCs (Serif/Sans,
  Regular/Bold); TTC index 0 confirmed JP by face-name listing
  (JP, KR, SC, TC, HK order).

## Re-render

- Trial run in a scratch build-copy first: `run.py` rc=0, TOTAL **150**
  (A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38; model essay
  98 words) — identical flow numbers to build 10. Trial SVGs vs pre-fix
  SVGs: after normalising only the font-family names (SC→JP), the diff
  is **0 lines on all 8 pages** — geometry byte-identical; only the named
  font family changed (Noto CJK faces share metrics across variants).
- Render lock `tools/render.lock.d/`: the fr-ja fix agent held it
  (claimed 2026-12-10T04:32:53Z as `w51-fix-fr-ja`); waited (poll every
  30 s, never touched its lock). It freed ~04:49Z; claimed
  2026-12-10T04:49:24Z as `w51-fix-nl-ja` (available 2386 MB, gate
  ≥ 500 MB), released after `webpdf.py` by removing only my `owner.txt`.
  Note: the lock directory itself was gone when I claimed (the fr-ja
  release removed the directory, not just `owner.txt`) — recreated it;
  my release left the directory in place.
- Real-dir `run.py` rc=0, TOTAL **150**, same flow numbers; all 8 SVGs
  byte-identical to the trial build.
- `render.py` rc=0 (available 2210 MB before render), 8 cards +
  print PDF merged; renamed `De-Lucerna-VOL8.pdf` →
  `Lucerna-VOL8.pdf`, **25,865,090 B**.
- `webpdf.py` rc=0, web PDF (pre-slim) **2,005,385 B**, 55,810 text
  bytes; its font report lists **only** `NotoSansCJKJP` /
  `NotoSerifCJKJP` (+ Newsreader, UnifrakturMaguntia) — 0 SC.
- Shipped into the edition dir: `svg/` (8), `cards/` (8), print PDF,
  web PDF. Pre-slim web PDF kept only as
  `scratch-correction-nl-ja-dec09/web-orig-flate.pdf`.

## Gates re-run (all green)

- `verify-nl-ja.py` (reconstructed in scratch from the de-ja verify.py —
  nl-ja had no verify.py on disk; FIX6's lived in the cleaned scratch.
  Adaptations documented in the script header: P7 sentences checked
  present ≥1x, not 2x; fullwidth punctuation reported informationally
  only — it is legitimate Japanese punctuation here; no SIMP probe —
  the dedicated OpenCC scan covers it): rc=0 in the edition dir —
  TOTAL 150, numbering continuous, SVGs byte-identical after the run,
  SOP 1.1 style audit True, P7 verbatim 12/12, 62/62 stale/forbidden
  strings absent, CJK on all 8 pages, SVG font families Newsreader 2024
  + Noto Sans CJK JP 377 + Noto Serif CJK JP 334 + UnifrakturMaguntia 1
  (**0 SC**), P1 headline 24/56 chars, footer + page line on all 8
  pages, masthead/subtitle/week header present, P1 top band no overlap,
  edition line 986.05/1774, P6 olive bars 164/116/72/48, MODEL 98 words,
  model label (98 語) present, P8 min font 10.125 pt (floor 9.75),
  chart/date arithmetic True, registry freeze vs core
  [48, 124, 137, 138, 150] exactly as expected, notes translated 149/150.
- `freeze.py baseline` (core-nl rebuild): **8/8 SVGs byte-identical**,
  rc=0; core integrity: shipped core SVGs unchanged by the run.
- `freeze.py diff --strict-cjk`: rc=1 (**EXPECTED**, ja-reader pattern);
  added CJK **3,303** (identical to build 10), added Latin **65**
  (identical; P8 added Latin 34, unchanged from build 10).
- `p8.py extract`: noted set **150/150**; `p8.py compare`: **CLEAN**
  (missing=[] extra_count=0 keydiff=[48, 124, 137, 138] — the two FIX6
  deliberate keys plus the two inherited translation keys).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real audit **0 flags**; core 0 flags; NEW vs core 0.
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG
  ONBEKEND` +40.5 px — inherited from core, unchanged).
- `spill_sweep.py`: **1 SPILL, 95 OBSERVE** (the inherited P2 SPILL
  `'lijnnummers IC, ICD en S.'` BELOW +7.77 px — identical in core,
  unchanged). Tool rc=1 is the SPILL-present exit, as in builds 5–10.
- `style_check.py` (print PDF + svg/): rc=0; 8 pages; P8 min font
  10.12 pt (floor 9.75); badges 144 total, 0 mismatches, Latin-only;
  paper #fbfaf6 present; VOL.4/5 counts 0.
- `pdf_edge_scan.py`: rc=0; **8 pages, 0 TOUCH, 0 NEAR**. (First run was
  BLOCKED by the leftover `Lucerna-VOL8.web.tmp.pdf` in the edition
  dir — moved to scratch as `web-orig-flate.pdf`, re-ran clean.)
- `.text.md` re-export (`export_text_nlja.py`, stub-bslib4 pattern
  adapted from the en-ja cascade exporter; FIX6's exporter lived in
  the cleaned scratch): **byte-identical to the pre-fix file**
  (57,024 B, 1,357 lines); numbering continuous 1–150; item 150 intact
  (`150. [B1] 作文 — （自由課題、モデル文は下記） (モデル文は本ページ H 欄（98 語）)`);
  Answers appended from the registry (not `append_answers.py`); registry
  keydiff vs core [48, 124, 137, 138, 150] (deliberate 48/124 +
  inherited translation keys 137/138 + writing key 150).
- D2 re-test PASS: no `Lucernaオランダ語` / `minimumleeftijd最低年齢` /
  `CULTUUR文化` in the print text layer; boundary strings
  (`de minimumleeftijd 最低年齢`, `137. ブマは12月17日の期限に間に合わない。`,
  `wij + zullen: zullen horen`) present; `フェイエノールトはアウェーでヴィレムIIに1−0で敗北`
  present 2x, `0−1で敗北` absent; Q48/Q124 print as `48. B — …1−0で敗北` /
  `124. B — …1−0で敗北`; `Marquês` 0, `Marques` 1 (the P4 darts line) —
  same as FIX6.
- Web PDF re-slim (`tools/flate_to_jpeg.py --quality 80`):
  2,005,385 → **878,804 B (43.8%)**; 8/8 DCTDecode (pdfimages +
  pikepdf), 0 Flate; `pdftotext` slim vs print byte-identical (md5
  `118aae204537e2b2619d3ba0ec938da1`, 55,810 B each — same md5 as
  build 10, i.e. the text layer is unchanged by the font fix);
  render diff web-vs-slim worst **0.000337 ≤ 0.0005** (P1 0.000210,
  P2 0.000072, P3 0.000111, P4 0.000092, P5 0.000106, P6 0.000143,
  P7 0.000337, P8 0.000064); 8 pages. See `SLIM-LOG.md` (new).

## JP font verification

- Print PDF `pdffonts`: **23 CJKjp subsets, 0 CJKsc**. (Before: 23 CJKSC, 0 JP.)
- Web PDF `pdffonts`: **23 CJKJP subsets, 0 CJKSC**; webpdf.py font
  report: JP families only.
- All 8 shipped SVGs: 377 `font-family="Noto Sans CJK JP"` + 334
  `font-family="Noto Serif CJK JP"` elements, **0 SC**.
- SC-vs-JP reference renders (same chars, Noto CJK Regular/Bold, TTC
  index 2 vs 0) differ clearly for all three spot-check chars:
  語 0.14549, 補 0.18104, 本 0.08957 (mean abs diff / 255).
- Spot-check on the rendered cards (zoomed crops in
  `scratch-correction-nl-ja-dec09/jp-spotcheck-2x.png`): 語 (P1 edition
  line, serif bold 36), 補 (P2 `空所補充`, sans 19.5), 本 (P1 footer,
  sans 17) all show the JP shapes. Same-rasterizer card-vs-reference
  comparison (CairoSVG refs, best ±3 px alignment): 語 card-vs-JP
  0.15518 vs card-vs-SC 0.19056 (1.23x), 補 0.29535 vs 0.30353 (1.03x),
  本 0.19227 vs 0.21097 (1.10x) — all three favour JP. (Margins are
  modest: small-size pixel diffs carry rasterizer/antialiasing noise,
  as the de-zh-tw FIX-LOG also found; the decisive evidence is the
  embedded JP font subsets + JP SVG families + the visual board.)
- 8-card visual check (`cards-contact.png`): P1–P8 all viewed. Clean:
  no overflow, overlap, truncation, orphaned 。, wrong image, tofu, or
  footer intrusion anywhere. P2 spill into whitespace (adjudicated),
  P4 boxtitle overhang (adjudicated) unchanged.

## Whole-edition re-sweeps

- Kinsoku (`kinsoku_nlja.py`, fr-ja visual-line method + FIX6/R4
  CANNOT_START set): **total visual lines 1,760; raw flags 21; real
  violations 0.** The 21 raw flags are exactly FIX6's 21 adjudicated
  dash-starts: 8 Dutch article continuations (P2 ×3, P3 ×1, P4 ×3,
  P6 ×1), 5 P8 Q145–149 dash-prefixed stems, 8 P8 `— PAGINA N —`
  furniture lines — same pages, same lines, same text as build 10.
  (Line count 1,760 vs FIX6's 1,683 is a grouping-method difference:
  this run groups by rounded-y + x-gap ≤ 12 px; the flag set is
  identical. No new flag of any kind.)
- Simplified residue (`scan_simplified_nlja.py`, OpenCC s2t-changing
  AND not-encodable-in-euc_jp set — the JA-correct refinement from the
  fr-ja scan): rendered text (8 SVGs + `.text.md` + ABSTRACT.txt)
  **0 chars, 0 occurrences**. Build sources: 1 hit — `帯` U+5E26 in
  `svglib.py`'s comment (`不用思源宋体自带的拉丁字形排西文`), a code
  comment, never rendered, pre-existing template text. Not a defect.

## New SHAs (FIX7)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-nl-ja.text.md` | 57,024 | `faf2666bae46e18557ddc23479113d7552d3baa4634c837963ca559269f0a0a0` (unchanged) |
| `Lucerna-VOL8.pdf` (print) | 25,865,090 | `330ee2fe0867af52fed15755df48e8eaa1f0076daeb86b750cbbe94a1a230609` |
| `Lucerna-VOL8.web.pdf` (web, flate-slimmed, shipped) | 878,804 | `3176fd2969541dd88213a7a1ba7dea33d9e9816f7b6a81263d2ac3a4132694c6` |
| `ABSTRACT.txt` | 540 | `23cecac2ed4592a5360ec0b43bffc2e6cf8215ffe40a8f852fdf4d74f276eadb` (unchanged) |

Web PDF intermediate (webpdf.py output, before flate_to_jpeg — not shipped):
2,005,385 B, kept only as `scratch-correction-nl-ja-dec09/web-orig-flate.pdf`.

## Left as-is (inherited from the core, NOT fixed — same as builds 5–10)

P2 SPILL (identical in core); P4 boxtitle OBSERVE +40.5 px; P8 short tails
Q134 `所` / Q136 `的語` / Q98 `＋目的語` / Q140 `の動詞` (same Qs as core);
5 TO-FILL items; Q150 registry-vs-print by design; 21 dash-start lines
(Dutch layer, not kinsoku violations). See FIX-LOG.md /
coordinator-adjudication-round1.md.

## Core untouched

Only one source line-set changed, in the edition dir only:
`svglib.py` (index function + family names + comments). No core-nl file
was opened for editing; core-nl `*.py` mtimes are 2026-12-07, and
freeze baseline reproduced core SVGs 8/8 byte-identical.

## Unresolved items

None.
