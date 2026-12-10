# FIX2-LOG — W51 it-ja, Japanese layer SC → JP fonts (published-edition correction), 2026-12-10

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-it-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-correction-it-ja-dec09/`
Basis: build 7 (FIX-LOG.md; round 2 independent proofread FINAL). Core: core-it,
**not touched** (all core-it `*.py` mtimes still 2026-12-07; freeze baseline 8/8
byte-identical, core SVGs unchanged by the run).
No insert, no commit, no push, no index.json change. A fresh full proofread
round follows; the correction publish is a separate agent's job.

## Defect (single, coordinator-verified before this fix)

The published Japanese-reader edition rendered its Japanese explanation
layer in Simplified Chinese fonts. Whole-edition CJK font sweep
(`cjk-font-sweep-report-dec09.md`, pixel-proved): 692 wrong-glyph
occurrences / 150 distinct characters. Pre-fix web PDF (`c3c44155…`)
pdffonts: 21 CJK subsets, all CJKSC, 0 CJKJP; print PDF (`d972ffd4…`):
4 CJKsc, 0 CJKjp. Root cause: this edition's OWN `svglib.py` copy used
`_sc_index` (TTC index 2, SC).

## Starting SHAs verified (before any edit — matched the brief exactly)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-it-ja.text.md` | 53,088 | `57b739d4f96f81a234248dcb24df200644ff10fb8cebfd4d8164d2e3cb12f43c` |
| `La-Lucerna-VOL8-it-ja.pdf` (print) | 576,653 | `d972ffd4b520068c92df593124d6e998ffdd56ab37b436b68a1a427da0ad7c93` |
| `La-Lucerna-VOL8-it-ja.web.pdf` (web, fat, shipped) | 1,397,167 | `c3c4415547af3098f62dd9273cb7c18cd29918b4d32f9e2ba1b1aaf066656a9d` |
| `ABSTRACT.txt` | 361 | `ac00789117662719a0d45a00410fd9ceec618a8d63e5dcbb1086048fcd05abbb` |

Pre-fix backups (text.md, ABSTRACT.txt, all 8 SVGs, pre-fix `svglib.py`) in
`scratch-correction-it-ja-dec09/backup/`; pre-fix registry check vs the
Answers appendix in the backed-up text.md (see below).

## Fix — font SC → JP, edition copy only

- `svglib.py:11` `def _sc_index` → `def _jp_index`
- `svglib.py:15` `endswith("SC")` → `endswith("JP")`
- `svglib.py:25` `_IDX` built from `_jp_index`
- `svglib.py:52` comment SC → JP (serif family in use)
- `svglib.py:76–77` `_FAMILY`: `Noto Serif CJK JP` / `Noto Sans CJK JP`
- line 114 still says "SC/TC" (generic statement about the fix2 quote
  advance; JP shares the full-width design) — left as is, same as the
  nl-ja FIX7 and es-ja FIX2 precedents.
- `_D5_READER` left as `"cjk"` (it-ja's own value; latin/cjk share
  routing per the file's own comment — the brief's fix is the index
  function + family names only).
- Nothing under `/home/hatch/workspace/weekly-git/tools/` touched; no
  other edition, no core-it file opened for editing.
- Verified at import: `_IDX` is **0** for all four TTCs (Serif/Sans,
  Regular/Bold); TTC index 0 confirmed JP by face-name listing
  (JP, KR, SC, TC order).

## Re-render

- Trial run in a scratch build-copy first: `run.py` rc=0, TOTAL **150**
  (A2 46 / B1 71 / B2 33; per page 10/18/18/18/18/18/12/38; model essay
  87 words) — identical flow numbers to build 7. Trial SVGs vs pre-fix
  SVGs: after normalising only the font-family names (SC→JP), the diff
  is **0 lines on all 8 pages** — geometry byte-identical; only the named
  font family changed (Noto CJK faces share metrics across variants).
- Render lock `tools/render.lock.d/`: the directory itself was **missing**
  when I went to claim it (09:34Z; it had existed, empty, at an earlier
  09:12 check) — no `owner.txt`, no render process running anywhere.
  Memory at that check was only 389 MB available (below the 500 MB
  gate), so the render waited; memory recovered to 1,212 MB, the lock
  was claimed 2026-12-10T09:36Z as `w51-fix-it-ja` (created the missing
  directory + `owner.txt`; `mkdir` succeeding proves no other holder
  claimed it first), and released 09:38:53Z by removing only my
  `owner.txt` (the directory was left in place). The directory's
  disappearance is unexplained — possibly another agent's driver removes
  the whole directory on release instead of just `owner.txt` — flagged
  here so the coordinator can check the lock protocol, but it did not
  block this fix: no holder was displaced and no lock was touched.
- Real-dir `run.py` rc=0, TOTAL **150**, same flow numbers, 0
  FLOW OVERFLOW / NOSPACE / TOO WIDE lines; all 8 SVGs byte-identical
  to the trial build.
- `render.py` rc=0, 8 cards + print PDF merged; `webpdf.py` rc=0, font
  report lists **only** `NotoSansCJKJP` / `NotoSerifCJKJP` (+ Newsreader,
  UnifrakturMaguntia) — 0 SC. Fat print PDF **18,430,208 B**; fat web
  PDF **1,393,091 B**, 50,129 text bytes.
- PDF completeness check: **both fat PDFs are 8 pages, 1462.5×2025 pts,
  text layers byte-identical plain + layout** (50,129 B each — the same
  50,129 B as build 7). The small slim print size is explained the same
  way as build 7 / es-ja FIX2: the fat print is font-dominated (21
  per-page CJK subsets); after font_dedup merges them to 4, the file is
  ~576 kB.
- Shipped into the edition dir: `svg/` (8), `cards/` (8), print PDF,
  web PDF (both slimmed, see below). Fat intermediates kept only in
  scratch (`print-fat.pdf`, `web-fat.pdf`, `print-passthrough.pdf`).

## Gates re-run (all green, all identical to build 7 unless noted)

- `verify-it-ja.py` (adapted from the es-ja `verify-es-ja.py` — it-ja had
  no verify.py on disk; adaptations documented in the script header: P7
  quotes are the 8 it-ja FRASI DELLA SETTIMANA quotes, checked present
  ≥1x; fullwidth punctuation reported informationally only — it is
  legitimate Japanese punctuation here; footer/page-line format is
  it-ja's; P6 has no olive-bar chart, so section-head presence is
  checked instead; MODEL is «Una sera al cinema», 87 words; registry
  freeze vs core expects diff [] on (page,level,key)): rc=0 in the
  edition dir — TOTAL 150, numbering continuous, SVGs byte-identical
  after the run, SOP 1.1 style audit True, `_IDX` all 0, JP families
  only, P7 verbatim 8/8 (≥1x each), stale/forbidden strings absent,
  TO-FILL only on P3/P4/P6 (the 8 carried-verbatim nodes — see
  WEEKLY-KIT.md), CJK on all 8 pages, fullwidth punctuation only （） ：
  ？ (legitimate Japanese punctuation), P1 headline 45/56 chars,
  footer + page line on all 8 pages, masthead/subtitle/week header
  present, P1 top band no overlap, edition line 1427.22/1774, P6 heads
  present, MODEL 87 words, model label (87 語) present, P8 min font
  9.75 pt (floor 9.75, exactly at the floor as in build 7), chart/date
  arithmetic True, registry freeze vs core exactly [], types translated
  into Japanese on all 150 items (by design — see WEEKLY-KIT.md), notes
  translated 146/150.
- `freeze.py baseline` (core-it rebuild): **8/8 SVGs byte-identical**,
  rc=0; core integrity: shipped core SVGs unchanged by the run.
- `freeze.py diff`: rc=0; TOTAL added CJK **3,639** (identical to build
  7), added Latin **256** (identical; per-page CJK
  208/265/234/181/208/191/482/1870 — identical to build 7).
- `p8.py extract`: noted set **150/150**; `p8.py compare`: **CLEAN**
  (missing=[] extra_count=0 keydiff=[150] — Q150, the translated
  type/note, same as build 7).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real audit **0 flags**; core 0 flags; NEW vs core 0.
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (24 titles, 258 body lines).
- `spill_sweep.py`: **0 SPILL, 112 OBSERVE** (identical to build 7).
- `style_check.py` (print PDF + svg/): rc=0; 8 pages; min fonts
  11.62/11.62/11.62/11.62/11.62/12.75/11.62/9.75 pt; badges 141 total,
  0 mismatches, Latin-only; paper #fbfaf6 present; VOL.4/5 counts 0.
- `pdf_edge_scan.py`: rc=0; **8 pages, 0 TOUCH, 0 NEAR**.
- `d2_check.py` (the es-ja FIX2 script, core-it import): rc=0,
  **D2 PASS**, 73 junctions, min ink gap **0.604 pt**; 4 junctions
  < 1.0 pt, all p8 '='→CJK (0.60/0.62/0.65/0.88 — identical to build 7,
  same bbox artifact); 9 unmatched SVG junctions (8× footer masthead
  "刊→V" at y=2624, 1× p7 "LA PROSSIMA SETTIMANA　来週の予告 (VOL.9)"
  at y=2448 — not defects, same as build 7's 9 hand-verified).
- `p8_baseline_itja.py`: P8 last baseline **1851.63 pt** (SVG 2468.84
  units — matches the KIT's 2468.8); deepest ink 1905.09 pt;
  clearances 95.37 pt to footer rule / 116.37 pt to footer text /
  41.91 pt deepest ink to footer rule.
- `.text.md` re-export (`export_text_fanout_itja.py`, adapted from the
  es-ja FIX2 exporter; stub additions documented in its header: PAPER
  + LINE consts, `Flow.keep_next` no-op, `Flow.ci` — it-ja content
  needs all three): **byte-identical to the pre-fix file** (53,088 B,
  same SHA); numbering continuous 1–150; item 150 intact
  (`150. [B1] 作文 — (tema aperto, testo modello sotto) (Hの枠内のモデル文（87 語）)`);
  registry keydiff vs core [].
- `dump_reg_itja.py` post-fix registry vs the pre-fix Answers appendix
  (parsed from the backed-up pre-fix text.md): **0 differing entries**;
  all 150 answer keys identical — the font switch changed no text
  and no answer key.
- `three_way_itja.py`: rc=0. (a) registry keys vs core 150/150,
  diff=[]; (b) printed keys from P8 SVG 150/150, registry vs printed
  150/150, missing=[]; Q150 prints
  "(tema aperto, testo modello sotto)"; (c) key-in-article 150
  checked, missing=[]. Adaptation note: it-ja's "— N ページ —"
  separator is split across font runs (CJK "ページ" vs Latin runs), so
  the raw-run separator skip in the es-ja script cannot see it — the
  joined-line separator skip was added in the printed-keys loop; the
  first run without it reported 143/150 with the 7 last-exercise-of-page
  entries (10/28/46/64/82/100/112) carrying the separator as a
  continuation. Fixed and re-run to 150/150.
- Web PDF re-slim (`tools/flate_to_jpeg.py --quality 80`):
  1,393,091 → **747,216 B (53.6%)**; 7 images re-encoded, 0 skipped;
  7/7 DCTDecode (pdfimages + pikepdf), 0 Flate; `pdftotext` slim vs
  fat byte-identical (plain + layout); print slim vs web slim
  byte-identical; render diff web-vs-slim worst **0.000153 ≤ 0.0005**
  (P1 0.000104, P2 0.000153, P3 0.000089, P4 0.000047, P5 0.000087,
  P6 0.000000, P7 0.000059, P8 0.000077); 8 pages.
  See `SLIM-LOG.md` (new).
- Print PDF slim (`jpeg_passthrough.py` + `font_dedup.py`, build-7
  precedent): 18,430,208 → 7,784,173 → **576,324 B**; text layer
  byte-identical at each step (plain + layout); print slim vs web slim
  byte-identical.

## JP font verification

- Print PDF `pdffonts` (fat): **21 CJKjp subsets, 0 CJKsc**. After
  font_dedup (slim): **4 merged CJKjp subsets** (one per family:
  NotoSansCJKjp Regular/Bold, NotoSerifCJKjp Regular/Bold), **0 SC**.
  (Before: 4 CJKsc, 0 JP.)
- Web PDF `pdffonts` (fat and slim): **21 CJKJP subsets, 0 CJKSC**.
  (Before: 21 CJKSC, 0 JP.)
- All 8 shipped SVGs: 319 `font-family="Noto Serif CJK JP"` + 350
  `font-family="Noto Sans CJK JP"` elements, **0 SC** (Newsreader 1930,
  UnifrakturMaguntia 1).
- SC-vs-JP reference renders (same chars, CairoSVG refs, tight-cropped)
  differ clearly for all three spot-check chars: 語 0.11392,
  本 0.05368, 週 0.16989 (mean abs diff / 255).
- Spot-check on the rendered cards (zoomed crops in
  `scratch-correction-it-ja-dec09/jp-spotcheck-2x.png`): 語 (P1 edition
  line, serif bold 36), 本 (P1 footer, sans 17), 週 (P1 edition line,
  serif bold 36) all show the JP shapes. Same-rasterizer card-vs-reference
  comparison (CairoSVG refs, best ±3 px alignment): 語 card-vs-JP
  0.20890 vs card-vs-SC 0.24947 (1.19x), 本 0.09944 vs 0.10679 (1.07x),
  週 0.22798 vs 0.24192 (1.06x) — all three favour JP. (Margins are
  modest: small-size pixel diffs carry rasterizer/antialiasing noise,
  as the nl-ja FIX7-LOG and es-ja FIX2-LOG also found; the decisive
  evidence is the embedded JP font subsets + JP SVG families + the
  visual board.)
- 8-card visual check (`cards-contact.png`): P1–P8 all viewed. Clean:
  no overflow, overlap, truncation, orphaned 。, wrong image, tofu, or
  footer intrusion anywhere. P8 keys bottom confirmed with a clean gap
  above the footer rule.

## Whole-edition re-sweeps

- Kinsoku (`kinsoku_itja.py`, ko-ja visual-line method: baseline-y
  clustering + column-start-zone grouping, 4 px tolerance):
  **total visual lines 1,361; raw flags 3; real violations 3 (see
  Unresolved items below); strict-note 1.** The 3 flags are NOT
  grouping artifacts: each was verified against the SVG runs and
  against a zoomed crop of the rendered card
  (`kinsoku-flags-board.png`), and the identical 3 flags + 1
  strict-note reproduce on the PRE-FIX backup SVGs (same 1,361 lines)
  — they are build-7 geometry, not introduced by this font fix
  (geometry is byte-identical apart from font names).
  The 3, all in the Japanese gloss layer:
  1. P1 "。" at a line start (il Dunesday box gloss, y=1841.8) — the
     first sentence's closing 。 stranded at the start of the next
     visual line ("。イタリアは12月16日、アメリカは12月18日。").
  2. P7 "」" at a line start (B1 periodo ipotetico gloss, y=690.0) —
     the quote opened with 「se at the end of the previous line and
     closes with 」 at the start of this one
     ("」の後では条件法は決して使わない。").
  3. P7 "。" alone on a line (LETTERE DEI LETTORI gloss, y=1574.8) —
     the final 。 of the letter-box gloss wrapped onto its own line.
  Strict-note (disclosed, not counted, es-ja precedent): P7 line
  starts with "っ" ("っていない。6ページを見なさい。", y=1217.4) —
  the tredicesima gloss split "入っ" across the wrap ("入" ends the
  previous line, "っていない" starts this one).
  Root cause: like es-ja, this edition's `wrap()` has no kinsoku
  pull-down logic, so wraps can strand closing punctuation and
  opening brackets. See Unresolved items.
- Simplified residue (`scan_simplified_itja.py`, OpenCC s2t-changing
  AND not-encodable-in-euc_jp set — the JA-correct refinement from
  the nl-ja FIX7 scan): rendered text (8 SVGs + `.text.md` +
  ABSTRACT.txt) **0 chars, 0 occurrences**. Build sources: 1 hit —
  `帯` U+5E26 in `svglib.py:96`'s comment (`不用思源宋体自带的拉丁字形排西文`),
  a code comment, never rendered, pre-existing template text (same
  disclosure as nl-ja FIX7 / es-ja FIX2). Not a defect.

## New SHAs (FIX2)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-it-ja.text.md` | 53,088 | `57b739d4f96f81a234248dcb24df200644ff10fb8cebfd4d8164d2e3cb12f43c` (unchanged) |
| `La-Lucerna-VOL8-it-ja.pdf` (print) | 576,324 | `dc5668f7d005468996734f9e36db0cac48d4fbfcf4c7db755a75ae9c0f7bf110` |
| `La-Lucerna-VOL8-it-ja.web.pdf` (web, flate-slimmed, shipped) | 747,216 | `a6ec5708ef2a194679bb85fc3813306a4903413a9f7847f86060f0d6acc4493e` |
| `ABSTRACT.txt` | 361 | `ac00789117662719a0d45a00410fd9ceec618a8d63e5dcbb1086048fcd05abbb` (unchanged) |

Web PDF intermediate (webpdf.py output, before flate_to_jpeg — not shipped):
1,393,091 B, kept only as `scratch-correction-it-ja-dec09/web-fat.pdf`.
Print PDF intermediates (not shipped): fat 18,430,208 B
(`print-fat.pdf`), passthrough 7,784,173 B (`print-passthrough.pdf`).

## Left as-is (inherited from the core / build 7, NOT fixed — same as build 7)

8 TO-FILL nodes (carried verbatim); P2 SPILL OBSERVE (adjudicated in
build 7); 4 sub-1.0 pt D2 junctions (bbox artifact, verified clean in
build 7); 9 unmatched D2 junctions (footer/header U+3000 lines); P8 min
font 9.75 pt (at the floor, as in build 7).

## Core untouched

Only one source change, in the edition dir only: `svglib.py` (index
function + family names + comments). No core-it file was opened for
editing; core-it `*.py` mtimes are 2026-12-07, and freeze baseline
reproduced core SVGs 8/8 byte-identical.

## Unresolved items

**3 pre-existing true kinsoku violations + 1 strict-note (listed above),
inherited from build 7.** They are NOT fixed in this FIX2 because the
brief's fix is the font defect only ("唯一修复") and its red line forbids
any other change ("只改上述缺陷及其直接后果…不改任何其他内容").
Fixing them requires porting the nl-ja FIX4 `_NO_START` pull-down into
this edition's `wrap()` (a layout-logic change that reflows the affected
lines and changes SVG geometry), re-running all gates, and re-checking
the reflowed lines — a separate fix, for the coordinator to dispatch.
The fresh proofread round should be told about them; they are visible
on the rendered cards (crops in `kinsoku-flags-board.png`) and do not
affect the font correction itself. Nothing else is unresolved.
