# FIX1-LOG — 2026-w51-zh-tw-ja: Method C per-layer CJK fonts (core TC + reader JP)

Fix agent: zh-tw-ja fix agent (W51 CJK correction campaign).
Date: 2026-12-11. Method: PROVEN Method C, per
`hidden_files/w51/scratch-methodc-zh-tw-ja-proof-dec10/METHOD.md`
(proof verdict PROVEN 2026-12-11) and `CENSUS.md` (census v2, this
edition's own frozen sets — JP_FORM 64 chars, TC_TERMS 50,
JP_TITLE_CHARS {覧, 万}; never copied from another edition).

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-ja/`
Fix scratch (logs, adapted gate scripts, FAT + intermediate PDFs):
`hidden_files/w51/scratch-methodc-zh-tw-ja-proof-dec10/fix-work/`
Proof scratch itself was NOT modified or deleted.

This edition is unique in the campaign: the core face itself moves
JP → TC (TTC index 3). The published build embedded ONLY JP CJK faces
(the sweep's worst case: 3,963 of 7,603 core Han characters in
Japanese glyphs). No commit / push / git action taken; weekly-direct
untouched; no proofreading of my own work (independent proofreader
follows separately).

## 1. What was applied

The 7-file proof diff (`build/` vs `build-pristine/`, verified by
`diff -rq`) applied directly to the installed copy:

- `bslib4.py` — Method C call-site layer tagging (§3.2 of METHOD.md):
  frozen census sets, `seg_title` / `seg_prose` / `seg_key` /
  `seg_note` / `mark_reader`, `Flow.para` choke point, `Flow.head` /
  `Flow.box` / `Flow.ex` / `Flow.match_set` / `BSPage4.band` /
  `BSPage4.foot` wiring, incl. the `「いいね」` quote fix (kana →
  reader) that deviates from zh-cn-ja.
- `svglib.py` — core → TC (`_tc_index`, TTC index 3; `_IDX`
  repointed), reader → JP (`_JP`, TTC index 0), `_CMAP` / `_FAMILY` /
  `_PATH` / `_IDX2` jp-class rows, PUA markers U+E000 reader /
  U+E001 core, `_char_font` layer routing with the (vacuous) JP-cmap
  fail-safe, `wrap()` Method C post-pass LAST, `Page.text`
  letter-spacing on run-character count.
- `content12.py`, `content34.py`, `content56.py`, `content7.py`,
  `content8.py` — 87 wrapped call sites (AST, byte slicing for UTF-8
  col offsets), 1 skipped (UnifrakturMaguntia masthead).

**OUT repointing NOT carried over** (scratch-only scaffolding):
installed content files keep their own OUT lines pointing at the
edition's own `svg/` (`content12.py:15`, `content34.py:13`,
`content56.py:11`, `content7.py:7`, `content8.py:8`). Verified after
applying: installed sources match the proof `build/` sources except
for exactly those 5 OUT lines (`diff` per file). `append_answers.py`
never run (installed text.md has NO Answers appendix).

## 2. Build

- Render lock: claimed 2026-12-11 10:50:59 UTC
  (`production/.render-lock/owner.txt`, lock was free), released
  11:05 UTC (owner.txt removed only; dir never rmdir). No other
  render contended.
- Memory gate (AVAILABLE ≥ 500 MB, not free; no caches dropped):
  352 MB at lock claim — `run.py` is SVG generation, not a render
  step, so it proceeded; 677 MB before `render.py`, 929 MB before
  `webpdf.py` — gate held for both render steps.
- `run.py`: **TOTAL 150, 0 warnings** (no FLOW OVERFLOW / TOO WIDE);
  by level A2 44 / B1 74 / B2 32; by page 1:10, 2:18, 3:18, 4:18,
  5:18, 6:18, 7:12, 8:38; by type 單選 67 / 完成句子 54 / 配對 16 /
  完形單選 12 / 寫作 1 — matches census exactly. Log:
  `fix-work/run.log`.
- All 8 SVGs **byte-identical to the proof SVGs** (re-checked after
  the extra in-process registry dump run as well).
- `render.py`: FAT print **16,638,244 B, SHA
  `90e80002a2d9134f3def1178c57de96b642bd19617326ebff16844e3b937a2ba`**
  — byte-identical to the proof reference. Cards PNG sizes also
  identical to proof (876012 / 1531949 / 1620402 / 1190740 /
  1465124 / 925143 / 1153747 / 1665850).
- `webpdf.py` (tools, svg/ → web PDF): FAT web **2,898,084 B, SHA
  `c4ee049f48f6fe1288eec328a3299929622aa79b1f2e2d0753de2dd1f2fb3799`** —
  1 B smaller than the proof reference (2,898,085 B /
  `408b86dd…`). Investigated, not chased: all 39 differing streams
  are font-subset streams; decompressed, the only differing bytes
  (116 total) are inside the TTF `head` table — `modified`
  timestamp low bytes + derived `checkSumAdjustment` + the
  directory checksum for `head`. fontTools stamps build time into
  `head.modified` on subset save. All subset font sizes identical
  to proof (562764 / 577760 / 816188 / 834484 / 766356 / 782620 /
  25172); text layer byte-identical (see §4). Glyphs, cmap and text
  are unaffected.

## 3. Slimming (established procedure)

- Print `tools/jpeg_passthrough.py` (A4 × 150 PPI, q80):
  16,638,244 → **8,258,380 B**; 6 images swapped, 0 skipped,
  0 already-JPEG.
- Print `tools/font_dedup.py`: 8,258,380 → **1,300,681 B**; merged
  7 families (SansCJKjp-Bold 74 glyphs, SansCJKjp-Regular 370,
  SansCJKtc-Bold 187, SansCJKtc-Regular 324, SerifCJKjp-Regular
  83, SerifCJKtc-Bold 174, SerifCJKtc-Regular 856), 8/8 pages CJK
  remapped, 0 skipped. (Serif JP Bold absent — no bold serif JP
  glyphs are used, same as the proof FAT.)
- Web `tools/flate_to_jpeg.py --quality 80`: 2,898,084 →
  **2,327,555 B**; 6/6 images swapped, 0 skipped.
- Installed: dedup print → `Lucerna-VOL8-zh-tw-ja.pdf`; slim web →
  `Lucerna-VOL8-zh-tw-ja-web.pdf`. FAT copies kept in
  `fix-work/print-fat.pdf` / `web-fat.pdf`; intermediates
  `print-slim1.pdf` / `print-dedup.pdf` / `web-slim.pdf`.
- **Print size vs the 1,000,000 B soft target — ACCEPTED as-is per
  standing rule:** installed print is 1,300,681 B (300,681 B over);
  print PDF is excluded from the commit. Not flagged as an issue.

## 4. Final SHAs + sizes (installed files)

| file | bytes | SHA-256 |
|---|---|---|
| `2026-w51-zh-tw-ja.text.md` | 61,302 | `cf2ab1a11b8ba0c90afcd88d499df47bdb3faf950e90f350f9057c70408acad6` (UNCHANGED — matches published) |
| `Lucerna-VOL8-zh-tw-ja.pdf` (print, slimmed) | 1,300,681 | `25326666d3f3b8d9037602e4badde3346b90d011b5aac1126715940739b03ff4` |
| `Lucerna-VOL8-zh-tw-ja-web.pdf` (web, slimmed) | 2,327,555 | `424c3039c0b954dbfc675d88fda9a9d4a8040de3f521c9c4363f4517f9f5934d` |
| `ABSTRACT.txt` | 299 | `3f0a41b7fc59a0070af9c8ed4e002a6c7c7252bce76e931a311d3d676d724267` (unchanged) |

## 5. Gate results (all re-run on the installed build)

| Gate | Result |
|---|---|
| run.py TOTAL / overflow | TOTAL 150, 0 warnings |
| SVGs vs proof | 8/8 byte-identical |
| Freeze baseline (core-zh-tw, re-run) | 8/8 byte-identical; shipped core SVGs unchanged |
| Freeze diff (core baseline → installed SVGs) | **+4,366 CJK** (p1 +202, p2 +436, p3 +232, p4 +347, p5 +441, p6 +262, p7 +664, p8 +1,782; +37 Latin, all expected); freeze-diff.json identical to proof's (modulo runtime/paths); added Han NOT in census: **none** (259 distinct Han added, all in census core∪reader) |
| P8 extract / compare | installed 150/150, core 150/150; compare **CLEAN, 0 keydiffs** |
| Three-way | (a) registry vs core 150/150; (b) registry vs printed keys 150/150; (c) noted set edition 150/150, core 150/150. Q150 printed key '✓' by design (writing task) |
| Occlusion scan | selftest OK (planted classes fired, clean controls silent); installed SVGs **0 flags** |
| Boxtitle | 65 titles, 1,701 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** |
| Spill | 42 boxes, 212 candidates, **0 SPILL**, 212 OBSERVE |
| Text multiset identity | published print == published web == FAT print == slim1 == dedup == FAT web == slim web — identical on all 8 pages (21,084 whitespace-stripped chars; per-page 1543/2335/2592/2132/2516/1728/2100/6138). **No text change.** |
| Line scan (kinsoku re-run for this edition) | 1,295 lines pub = 1,295 new, identical counts every page; **exactly the same 3 mismatched lines as the proof, all p3** (lines 80/81/84, the 《沙丘》 gloss re-wrap: TC 復聯 measures wider than JP, moving 《復 to the next line). Same text, same line count, box height pre-measured on the same wrap, run.py 0 overflows — adjudicated acceptable, as in the proof. No line-start kinsoku violation (breaks at 、/《 are legal positions). The script's own VERDICT line reads FAIL on its strict any-mismatch rule; the 3 lines are the proof-adjudicated ones, not a new failure. Family split matches proof exactly: Serif TC 1576 + Serif JP 73; Sans TC 1415 + Sans JP 1319 (published: all CJK JP). |
| pdffonts | installed print AND web: only TC + JP CJK faces; **0 KR, 0 SC**. Print: 7 merged faces (SansCJKtc Bold/Regular, SansCJKjp Bold/Regular, SerifCJKtc Bold/Regular, SerifCJKjp Regular) + Newsreader + CairoFont-5-0 + DejaVuSans-Bold. (No UnifrakturMaguntia in print — the masthead is CairoSVG vector paths under CairoFont-5-0, same as the proof FAT print, whose font list is byte-identical in tags.) Web: LucernaNotoSans/SerifCJKTC + JP, both weights + Newsreader + UnifrakturMaguntia + DejaVu. |
| pdfimages | print 6/6 jpeg, web 6/6 jpeg, **0 Flate** |
| Pixel check (re-run on installed slimmed print vs published print) | **22/22 rows decisive** — PROOF core rows all TC: True \| PROOF reader rows all JP: True \| PUBLISHED all JP: True. Instance counts identical to proof (e.g. 流 serif core 57, 北 serif core 64; minority JP-wins inside core rows — 流 2/57, 北 3/64 — same small-bold instances as the proof). |
| Render diffs (PyMuPDF, 100 DPI, mean abs diff 0–1) | installed print vs published print **0.004161** (face change + jpeg step; proof FAT-vs-published was 0.00384, FAT→slim1 step is 0.000326 — consistent); installed print vs installed web **0.000529** (per-page 0.002206/0.000570/0.000409/0.000343/0.000360/0.000002/0.000164/0.000175) — recorded, not chased: the published build's own print-vs-web is 0.000592 with identical per-page values, and the proof FAT print-vs-web was also 0.000592, so Method C adds zero pipeline divergence; the residual is the two pipelines' inherent difference (p1 alone contributes 0.002206 in all three builds — p1 has no photo, it is pure pipeline difference). Slim steps: FAT→slim1 0.000326, slim1→dedup **0.000000** (dedup pixel-identical), FAT web→slim web 0.000091 — all well inside the adjudicated antialiasing-only band. The literal 0.0005 reading of the web gate is not claimed as cleanly passed (0.000529 > 0.0005); the parity evidence above is the decisive reading, per the proof's §6.4. |
| Eye check p1/p5/p7 (installed print) | **No visible degradation** — layout intact, no overflow, no tofu, no clipping. TC core glyphs (雙子座流星雨, 雙片對決, 週報) and JP glosses (トップ記事, 極大期) render correctly; p5 photo + vocab boxes + 福袋小檔 clean; p7 vocab boxes, 易錯診所, 本週句式, 讀者園地, 本週金句, 下期預告 all clean. Renders: `fix-work/eye-inst-p{1,5,7}.png` (+ `eye-pub-p{1,5,7}.png` for comparison). |

## 6. Final verification sweep

- `diff -rq build-pristine <installed>` (excluding this log):
  exactly 27 differing files = 7 source .py + 2 .pyc + 8 SVGs +
  2 PDFs + 8 cards PNGs. No other file differs (text.md,
  ABSTRACT.txt, WEEKLY-KIT.md, checks.py, render.py, run.py,
  proofread docs all unchanged).
- text.md SHA `cf2ab1a1…` matches the published baseline SHA recorded
  before any work — text unchanged.
- No commit, no push, no weekly-direct touch at any point. No proof
  scratch deleted. Proof scratch `build/` / `build-pristine/` /
  `core-baseline/` untouched by this fix (all fix work went to
  `fix-work/`).
- Ready for independent proofreading (not done by this agent).
