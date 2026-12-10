# FIX2-LOG — W51 es-ja, Japanese layer SC → JP fonts (published-edition correction), 2026-12-10

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-correction-es-ja-dec09/`
Basis: build 7 (FIX-LOG.md; round 3 independent proofread FINAL). Core: core-es,
**not touched** (all core-es `*.py` mtimes still 2026-12-07; freeze baseline 8/8
byte-identical, p8 core hash `8cedb243…` same as build 7).
No insert, no commit, no push, no index.json change. A fresh full proofread
round follows; the correction publish is a separate agent's job.

## Defect (single, coordinator-verified before this fix)

The published Japanese-reader edition rendered its Japanese explanation
layer in Simplified Chinese fonts. Whole-edition CJK font sweep
(`cjk-font-sweep-report-dec09.md`, pixel-proved): 817 wrong-glyph
occurrences / 152 distinct characters. Pre-fix web PDF (`ff5f9337…`)
pdffonts: 24 CJK subsets, all CJKSC, 0 CJKJP. Root cause: this edition's
OWN `svglib.py` copy used `_sc_index` (TTC index 2, SC).

## Starting SHAs verified (before any edit — matched the brief exactly)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-es-ja.text.md` | 55,737 | `78a5bd4e5a14b485824f04e9cb4020a197bf70ebd56739dc4d21e0d7f0eec7a6` |
| `La-Lucerna-VOL8-es-ja.pdf` (print) | 560,781 | `4259bbb8e44156b8dfbf47c4467239cbe9bf9669a6aacbfc75bc1796ce1a32b3` |
| `La-Lucerna-VOL8-es-ja-web.pdf` (web, flate-slimmed, shipped) | 745,482 | `ff5f93374f16fe5a16b21adcb04796c422500c1707b7a5352dc31c1c4d396eb0` |
| `ABSTRACT.txt` | 281 | `c2e55f3a580ee27f42b7d260a2cb4b90ba4ec651b8b2369f46da59c45bb33b80` |

Pre-fix backups (text.md, ABSTRACT.txt, all 8 SVGs) in
`scratch-correction-es-ja-dec09/backup/`; pre-fix registry in
`registry-prefixed.json`.

## Fix — font SC → JP, edition copy only

- `svglib.py:11` `def _sc_index` → `def _jp_index`
- `svglib.py:15` `endswith("SC")` → `endswith("JP")`
- `svglib.py:25` `_IDX` built from `_jp_index`
- `svglib.py:49,52` comments SC → JP (face in use)
- `svglib.py:76–77` `_FAMILY`: `Noto Serif CJK JP` / `Noto Sans CJK JP`
- line 114 still says "SC/TC" (generic statement about the fix2 quote
  advance; JP shares the full-width design) — left as is, same as the
  nl-ja FIX7 precedent (its line 114) and the de-zh-tw precedent.
- `_D5_READER` left as `"latin"` (es-ja's own value; latin/cjk share
  routing per the file's own comment — the brief's fix is the index
  function + family names only).
- Nothing under `/home/hatch/workspace/weekly-git/tools/` touched; no
  other edition, no core-es file opened for editing.
- Verified at import: `_IDX` is **0** for all four TTCs (Serif/Sans,
  Regular/Bold); TTC index 0 confirmed JP by face-name listing
  (JP, KR, SC, TC, HK order).

## Re-render

- Trial run in a scratch build-copy first: `run.py` rc=0, TOTAL **150**
  (A2 48 / B1 74 / B2 28; per page 10/18/18/18/18/18/12/38; model essay
  99 words) — identical flow numbers to build 7. Trial SVGs vs pre-fix
  SVGs: after normalising only the font-family names (SC→JP), the diff
  is **0 lines on all 8 pages** — geometry byte-identical; only the named
  font family changed (Noto CJK faces share metrics across variants).
- Render lock `tools/render.lock.d/`: free when claimed (no holder);
  claimed 2026-12-10T07:52Z as `w51-fix-es-ja` (available 783 MB, gate
  ≥ 500 MB — an earlier check at 07:45Z showed only 325 MB available,
  so the render waited ~7 minutes for memory to recover to 629 MB
  before claiming). Released after the slimmed PDFs were verified and
  shipped, by removing only my `owner.txt`.
- Real-dir `run.py` rc=0, TOTAL **150**, same flow numbers, 0
  FLOW OVERFLOW / NOSPACE / TOO WIDE lines; all 8 SVGs byte-identical
  to the trial build.
- `render.py` rc=0, 8 cards + print PDF merged; webpdf.py font report
  lists **only** `NotoSansCJKJP` / `NotoSerifCJKJP` (+ Newsreader,
  UnifrakturMaguntia) — 0 SC. Fat print PDF **7,541,283 B**; fat web
  PDF **876,984 B**, 53,204 text bytes.
- PDF completeness check (the brief's warning: print was unusually
  small at 560,781 B, web larger than print): **both fat PDFs are 8
  pages, 1462.5×2025 pts, text layers byte-identical plain + layout**
  (53,204 B each); "Todos estaban" 1× / "Todos están" 0× in both
  (build-7 content preserved). The small slim print size is explained:
  the fat print is font-dominated (24 per-page CJK subsets); after
  font_dedup merges them to 4, the file is 560 kB — same as build 7.
- Shipped into the edition dir: `svg/` (8), `cards/` (8), print PDF,
  web PDF (both slimmed, see below). Fat intermediates kept only in
  scratch (`print-fat.pdf`, `web-fat.pdf`).

## Gates re-run (all green, all identical to build 7 unless noted)

- `verify-es-ja.py` (adapted from the de-ja `verify.py` — es-ja had no
  verify.py on disk; adaptations documented in the script header: P7
  sentences checked present ≥1x, not 2x; fullwidth punctuation reported
  informationally only — it is legitimate Japanese punctuation here;
  registry freeze expects exactly diff [137, 138, 150]): rc=0 in the
  edition dir — TOTAL 150, numbering continuous, SVGs byte-identical
  after the run, SOP 1.1 style audit True, `_IDX` all 0, JP families
  only, P7 verbatim 8/8 (2x each), stale/forbidden strings absent
  except TO-FILL (the 19 carried-verbatim TO-FILL spots on p1/p3/p4/p6
  — see WEEKLY-KIT.md; the verify script lists them, they are not
  defects), CJK on all 8 pages, fullwidth punctuation only （） ： ；
  ？ (legitimate Japanese punctuation), P1 headline 40/56 chars,
  footer + page line on all 8 pages, masthead/subtitle/week header
  present, P1 top band no overlap, edition line 1664.65/1774, P6 olive
  bars 422.4/417.6/153.6/300.8, MODEL 99 words, model label (99 語)
  present, P8 min font 10.125 pt (floor 9.75), chart/date arithmetic
  True, registry freeze vs core exactly [137, 138, 150], notes
  translated 140/150.
- `freeze.py baseline` (core-es rebuild): **8/8 SVGs byte-identical**,
  rc=0; core integrity: shipped core SVGs unchanged by the run.
- `freeze.py diff`: rc=0; TOTAL added CJK **3,537** (identical to build
  7), added Latin **112** (identical; per-page CJK
  220/377/289/295/348/125/453/1430 — identical to build 7).
- `p8.py extract`: noted set **150/150**; `p8.py compare`: **CLEAN**
  (missing=[] extra_count=0 keydiff=[137, 138] — the two legitimate
  Japanese translation keys).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real audit **0 flags**; core 0 flags; NEW vs core 0.
- `boxtitle_check.py`: **0 DEFECT, 2 OBSERVE** (P2 title over +134.0 px,
  core +112.0 px; P5 title over +17.7 px, core +17.7 px — both inherited
  from core, unchanged from build 7).
- `spill_sweep.py`: **0 SPILL, 106 OBSERVE** (identical to build 7).
- `style_check.py` (print PDF + svg/): rc=0; 8 pages; min fonts
  11.62/12.75/11.62/12.75/11.62/12.75/11.62/10.12 pt; badges 138 total,
  0 mismatches, Latin-only; paper #fbfaf6 present; VOL.4/5 counts 0.
- `pdf_edge_scan.py`: rc=0; **8 pages, 0 TOUCH, 0 NEAR**.
- `d2_check.py` (the es-ja copy from the preserved build-7 scratch):
  rc=0, **D2 PASS**, 74 junctions, min ink gap **0.486 pt**; 4 junctions
  < 1.0 pt, all p8 '='→CJK (0.49/0.62/0.63/0.77 — identical to build 7,
  same bbox artifact, verified clean on card crops in FIX-LOG.md);
  9 unmatched SVG junctions (8× footer masthead "刊→V" at y=2624,
  1× p8 header "✓ = モデル文" at y=1302 — not defects, same as build 7).
- `p8_baseline_fix2.py`: P8 last baseline **1910.85 pt** (SVG 2547.80
  units), span yMin 1899.20 / yMax 1913.75 pt; deepest ink 1918.17 pt;
  clearances 36.15 pt to footer rule / 57.15 pt to footer text /
  28.83 pt deepest ink to footer rule — **identical to build 7**.
- `.text.md` re-export (`export_text_fanout.py`, the preserved build-7
  exporter): **byte-identical to the pre-fix file** (55,737 B,
  1,383 lines, same SHA); numbering continuous 1–150; item 150 intact
  (`150. [B1] 作文 — 自由回答 — モデル文はこのページの下にあります
  (モデル文はHセクションを参照（99語）)`); registry keydiff vs core
  [137, 138, 150].
- `dump_reg.py` post-fix vs pre-fix registry: **0 differing entries**;
  all 150 answer keys identical — the font switch changed no text
  and no answer key.
- `three_way_check.py`: rc=0. (a) registry keys vs core 147/150,
  diff=[137, 138, 150] (adjudicated); (b) printed keys from P8 SVG
  150/150, registry vs printed 150/150, missing=[]; Q150 prints
  "✓ モデル文はHセクションを参照（99語）"; (c) key-in-article 150
  checked, missing=[].
- Web PDF re-slim (`tools/flate_to_jpeg.py --quality 80`):
  876,984 → **740,310 B (84.4%)**; 3 images re-encoded, 0 skipped;
  3/3 DCTDecode (pdfimages + pikepdf), 0 Flate; `pdftotext` slim vs
  fat byte-identical (plain + layout); print slim vs web slim
  byte-identical; render diff web-vs-slim worst **0.000148 ≤ 0.0005**
  (P1 0.000148, P7 0.000105, P8 0.000047, P2–P6 0.000000); 8 pages.
  See `SLIM-LOG.md` (new).
- Print PDF slim (`jpeg_passthrough.py` + `font_dedup.py`, build-7
  precedent): 7,541,283 → 6,282,457 → **560,437 B**; text layer
  byte-identical at each step (plain + layout); print slim vs web slim
  byte-identical.

## JP font verification

- Print PDF `pdffonts` (fat): **24 CJKjp subsets, 0 CJKsc**. After
  font_dedup (slim): **4 merged CJKjp subsets** (one per family:
  NotoSansCJKjp Regular/Bold, NotoSerifCJKjp Regular/Bold), **0 SC**.
- Web PDF `pdffonts` (fat and slim): **24 CJKJP subsets, 0 CJKSC**.
  (Before: 24 CJKSC, 0 JP.)
- All 8 shipped SVGs: 418 `font-family="Noto Serif CJK JP"` + 385
  `font-family="Noto Sans CJK JP"` elements, **0 SC** (Newsreader 1980,
  UnifrakturMaguntia 1).
- SC-vs-JP reference renders (same chars, CairoSVG refs, tight-cropped)
  differ clearly for all three spot-check chars: 語 0.11392,
  本 0.05368, 週 0.16989 (mean abs diff / 255).
- Spot-check on the rendered cards (zoomed crops in
  `scratch-correction-es-ja-dec09/jp-spotcheck-2x.png`): 語 (P1 edition
  line, serif bold 36), 本 (P1 footer, sans 17), 週 (P1 edition line,
  serif bold 36) all show the JP shapes. Same-rasterizer card-vs-reference
  comparison (CairoSVG refs, best ±3 px alignment): 語 card-vs-JP
  0.20771 vs card-vs-SC 0.25154 (1.21x), 本 0.08162 vs 0.09159 (1.12x),
  週 0.22734 vs 0.24951 (1.10x) — all three favour JP. (Margins are
  modest: small-size pixel diffs carry rasterizer/antialiasing noise,
  as the nl-ja FIX7-LOG also found; the decisive evidence is the
  embedded JP font subsets + JP SVG families + the visual board.)
  Note: 補 (P2/P5, serif 21) was tried first as the third char, but its
  card-vs-ref comparison flips direction across ±2 px shifts (JP 0.236
  vs SC 0.213 at dx=0; JP-favoured 1.05x at dx=2, 1.03x at dx=6) — the
  21 px glyph is too small for a stable pixel verdict, so it was
  replaced by 週 (36 pt) and is reported here as inconclusive, not as
  evidence against JP. (An early run of the same script also had a
  transparency bug — CairoSVG refs composited on black instead of
  white — which produced a spurious 0.00000 SC-vs-JP diff; fixed by
  compositing refs onto white before comparing.)
- 8-card visual check (`cards-contact.png`): P1–P8 all viewed. Clean:
  no overflow, overlap, truncation, orphaned 。, wrong image, tofu, or
  footer intrusion anywhere. P2 spill into whitespace (adjudicated)
  and P4/P5 boxtitle overhangs (adjudicated) unchanged from build 7.

## Whole-edition re-sweeps

- Kinsoku (`kinsoku_esja.py`, ko-ja visual-line method: baseline-y
  clustering + column-start-zone grouping, 4 px tolerance):
  **total visual lines 1,416; raw flags 9; real violations 9 (see
  Unresolved items below); strict-note 1.** The 9 flags are NOT
  grouping artifacts: each was verified against the SVG runs and
  against a zoomed crop of the rendered card
  (`kinsoku-flags-board.png`), and the identical 9 flags + 1
  strict-note reproduce on the PRE-FIX backup SVGs (same 1,416 lines)
  — they are build-7 geometry, not introduced by this font fix
  (geometry is byte-identical apart from font names).
  The 9, all in the Japanese gloss layer:
  1. P1 "）" alone on a line (EL SORTEO EN CIFRAS box gloss,
     y=940.7) — line starts with a closing bracket.
  2. P1 line ends with "（" ("400.000 — euros por décimo, El Gordo（",
     y=1372.7).
  3. P2 line starts with "：" ("：11月27日〜12月23日、1786年から）",
     y=440.8).
  4. P2 "）" alone on a line (Belén fair gloss, y=552.5).
  5. P3 "。" alone on a line (bridge gloss, y=797.0).
  6. P5 line ends with "（" ("896 — canciones recibidas por RTVE（",
     y=746.0).
  7. P6 "。" alone on a line (exercise instruction, y=2096.2).
  8. P7 line ends with "「" ("-é/-ás/-á/-emos/-éis/-án。「tener」→「",
     y=690.0).
  9. P7 line ends with "「" ("伝 · 「human」は人間 · 「mogging」「",
     y=853.4).
  Strict-note (disclosed, not counted, ko-ja precedent): P3 line
  starts with "ー" ("ーン：パートスリー」のどちらですか。ゴ",
  y=1494.2) — a chouonpu stranded at a line start by the wrap.
  Root cause: unlike nl-ja (FIX4), this edition's `wrap()` has no
  kinsoku pull-down logic, so wraps can strand closing punctuation
  and opening brackets. See Unresolved items.
- Simplified residue (`scan_simplified_esja.py`, OpenCC s2t-changing
  AND not-encodable-in-euc_jp set — the JA-correct refinement from
  the nl-ja FIX7 scan): rendered text (8 SVGs + `.text.md` +
  ABSTRACT.txt) **0 chars, 0 occurrences**. Build sources: 1 hit —
  `帯` U+5E26 in `svglib.py:96`'s comment (`不用思源宋体自带的拉丁字形排西文`),
  a code comment, never rendered, pre-existing template text (same
  disclosure as nl-ja FIX7). Not a defect.

## New SHAs (FIX2)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-es-ja.text.md` | 55,737 | `78a5bd4e5a14b485824f04e9cb4020a197bf70ebd56739dc4d21e0d7f0eec7a6` (unchanged) |
| `La-Lucerna-VOL8-es-ja.pdf` (print) | 560,437 | `242769f349b0dd4c0a269b41a4dc05859e255356925dd3651d792431634ba74a` |
| `La-Lucerna-VOL8-es-ja-web.pdf` (web, flate-slimmed, shipped) | 740,310 | `891c9a0ba1025e83e7cbdc3578ece0e3afb16528f84ad51e592c8eb9eb7f17bf` |
| `ABSTRACT.txt` | 281 | `c2e55f3a580ee27f42b7d260a2cb4b90ba4ec651b8b2369f46da59c45bb33b80` (unchanged) |

Web PDF intermediate (webpdf.py output, before flate_to_jpeg — not shipped):
876,984 B, kept only as `scratch-correction-es-ja-dec09/web-fat.pdf`.
Print PDF intermediates (not shipped): fat 7,541,283 B
(`print-fat.pdf`), passthrough 6,282,457 B (`print-passthrough.pdf`).

## Left as-is (inherited from the core / build 7, NOT fixed — same as build 7)

P2 SPILL (identical in core); P2/P5 boxtitle OBSERVE (+134.0/+17.7 px);
19 TO-FILL items (carried verbatim); 4 sub-1.0 pt D2 junctions (bbox
artifact, verified clean on crops in FIX-LOG.md); 9 unmatched D2
junctions (footer/header U+3000 lines).

## Core untouched

Only one source change, in the edition dir only: `svglib.py` (index
function + family names + comments). No core-es file was opened for
editing; core-es `*.py` mtimes are 2026-12-07, and freeze baseline
reproduced core SVGs 8/8 byte-identical.

## Unresolved items

**9 pre-existing true kinsoku violations (listed above), inherited from
build 7.** They are NOT fixed in this FIX2 because the brief's fix is
the font defect only ("唯一修复") and its red line forbids any other
change ("只改上述缺陷及其直接后果…不改任何其他内容"). Fixing them
requires porting the nl-ja FIX4 `_NO_START` pull-down into this
edition's `wrap()` (a layout-logic change that reflows the 9 affected
lines and changes SVG geometry), re-running all gates, and re-checking
the reflowed lines — a separate fix, for the coordinator to dispatch.
The fresh proofread round should be told about them; they are visible
on the rendered cards (crops in `kinsoku-flags-board.png`) and do not
affect the font correction itself. Nothing else is unresolved.
