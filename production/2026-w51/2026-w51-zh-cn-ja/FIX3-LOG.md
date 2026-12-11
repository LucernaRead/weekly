# FIX3-LOG — 2026-w51-zh-cn-ja: Method C per-layer CJK fonts (core SC + reader JP)

Fix agent: zh-cn-ja fix agent (W51 CJK correction campaign, coordinator #2).
Date: 2026-12-11. Method: PROVEN Method C, per
`hidden_files/w51/scratch-methodc-zh-cn-ja-proof-dec10/METHOD.md`.
No proofreader dispatched by this agent; no commit, push, `git add`,
`insert.py`, `index.json` touch, or weekly-direct contact (the sweep
recount below read the published issues PDF read-only).
`append_answers.py` never run. No template or installer modified.
Extra files `render_pdf.py`, `coordinator-adjudication-round2.md` untouched.

## 0. Pre-fix verification (all matched — fix proceeded)

| file | bytes | SHA-256 |
|---|---|---|
| `2026-w51-zh-cn-ja.text.md` | 49,324 | `7a93405efcab93f7677334d62f7328c62c55ab2d088ebe41a883392179a534f0` |
| `Lucerna-VOL8.pdf` (print, FAT) | 28,965,581 | `b8d739aa1e1701ace65c058086d224202418b03c0c4131e745353cc41d2b8662` |
| `Lucerna-VOL8.web.pdf` (web) | 2,128,377 | `954f8c9b479faeb5b4b28d030467998c7d2aa6aa7d3e41be2d1e577f98b415dd` |
| `ABSTRACT.txt` | 367 | `eb75b61b84a9666a66abbe7047d0aba6a9a55cf81a6057ff7829dc2b614c640a` |

- Pre-fix `pdffonts`: SC-only CJK on both PDFs (NotoSans/SerifCJKsc
  Regular + Bold; Newsreader; UnifrakturMaguntia). 0 JP, 0 KR, 0 TC.
  Full listings: scratch `pdffonts-print-pref.txt`, `pdffonts-web-pref.txt`.
- Sweep recount reproduced exactly with the sweep's own
  `final_counts.py` logic (targeted driver `recount_sweep.py`):
  **918 wrong-glyph occurrences / 179 distinct**; top 入 89、欄 81、空 81.
  PDF CJK total 8,898.
- Pre-fix text baselines (PyMuPDF per-page char multisets):
  scratch `baseline-print-pref.json`, `baseline-web-pref.json`
  (per-page raw chars 2350/2122/2045/2335/1828/1981/2305/5780;
  whitespace-stripped 2086/1878/1824/2087/1608/1764/2104/4855).

## 1. Census confirmation (reproduced exactly)

Re-ran the proof's census v4 (`census.py`, repointed to a private copy
in this fix's scratch; `census-run/` files verified byte-identical to
the edition's pre-fix sources first): **CORE 6,989 occ / 746 distinct;
READER 1,909 occ / 361 distinct; overlap 197 chars (core 3,318 /
reader 1,180 occ); 91 overlap chars in the JP–SC differing set;
`JP_FORM'` 130 chars; `SC_TERMS` 48 auto + 9 hand** — every number
equal to the proof `census.json`. Output: scratch `census.json`,
`census.log`.

## 2. The change (direct application of the proof diff)

Port path per METHOD.md §3 (decided, not re-litigated): the installer
only ever patches one `svglib.py` and cannot apply Method C (7 files),
so the proof diff was applied directly to the installed copy.
Procedure: copied the 7 files from proof `build/` over the edition
copies (whose pre-fix originals were first saved to scratch
`prefix/`), then verified each edition file byte-identical to the
proof `build/` file AND that the prefix→edition diff is byte-identical
to the pristine→build proof diff, file by file.

| file | proof diff | call sites |
|---|---|---|
| `svglib.py` | +94 / −7 | `_jp_index`, JP cmap/family/path/idx2 rows, `_char_font(..., layer="core")` reader-Han→JP branch (fail-safe SC), marker consumption in `_runs`, marker merge + post-pass re-stamp in `wrap()`, `Page.text` letter-spacing counts emitted run chars only |
| `bslib4.py` | +321 / −7 | `seg_title` / `seg_gloss` / `seg_note` / `seg_key` / `seg_prose` / `mark_reader`, frozen `JP_FORM'` (130) + `SC_TERMS` (57), `Flow.para` choke point, head/box/ex/match/band/foot wiring |
| `content12.py` | 42 sites | sans→`seg_title`, serif→`seg_prose` |
| `content34.py` | 23 sites | as above |
| `content56.py` | 22 sites | as above |
| `content7.py` | 15 sites | as above |
| `content8.py` | 2 sites | as above |

Total **104 call sites** (69 `seg_title` + 35 `seg_prose`), matching the
proof; the `family=` masthead call excluded, as in the proof. All 7
files parse (`ast.parse`). No other source file changed.
`JP_FORM'` / `SC_TERMS` are this edition's frozen sets, not copied
from any other edition.

Import probe (tools venv, PIL): `_JP` = 0 on all four TTCs,
`_IDX` (SC) = 2; `_char_font` routes core Han → SC classes and reader
Han → `*_jp` classes (serif/sans, regular/bold); kana, Latin and
Hangul routing unchanged in both layers.

## 3. Build

- Render lock: free at claim; claimed 2026-12-11 08:50:28 UTC
  (`owner.txt` = zh-cn-ja fix agent); fr grid never contested;
  released by removing only my own `owner.txt` after `webpdf.py`
  (lock dir left in place).
- Memory gate (available ≥ 500 MB, `free -m`): 782 MB before `run.py`,
  638 MB before `render.py` (602 MB at start), 540 MB before
  `webpdf.py`; windows held at every step start.
- `run.py` (`run.log`): **TOTAL 150, 0 warnings** — A2 60 / B1 64 /
  B2 26; by page 10/18/18/18/18/18/12/38; types 完成句子 69 / 单选 49 /
  词汇配对 20 / 完形单选 11 / 写作 1. Matches the proof exactly.
- `render.py`: 8 cards + FAT print PDF **30,317,052 B,
  SHA-256 `e34e3b3f28fefa7ca3eb32072b555c1424c5df3ac85a22333952ce8c9e78cc9b`
  — byte-identical to the proof print.**
- `tools/webpdf.py svg Lucerna-VOL8.web.pdf` (edition has no local
  `webpdf.py`; `render.py` docstring points at the shared tool):
  FAT web **3,712,964 B,
  SHA-256 `6a29f61463c9ccbb1d000824aafbcdc49262fec89c94353fddd13ec5f3f42395`**
  vs proof web 3,712,961 B / `e81b420d…` — **3 B larger**. First byte
  difference is inside a font-subset stream (same `/Length 2234`);
  text layer byte-identical (see §5). This is fontTools subset
  ordering nondeterminism across runs, same class as ja-zh-cn FIX2's
  26 B and ko-ja FIX2's 4 B web-vs-proof differences; not chased.
  Subset faces built include `LucernaNotoSerifCJKJP-Regular` and
  `LucernaNotoSansCJKJP-*` (JP faces present from the build).

## 4. Slimming

- Print, `tools/jpeg_passthrough.py` (A4 × 150 PPI, q80):
  30,317,052 → **13,360,180 B** (7 source JPEGs swapped, 0 skipped,
  0 already-JPEG). Still far above 1 MB — font-subset overhead
  dominates, as predicted.
- Print, `tools/font_dedup.py` (shared, per precedent): 13,360,180 →
  **1,141,974 B**. Merged 7 families (8 subsets → 1 each):
  SansCJKjp-Bold 82 glyphs, SansCJKjp-Regular 175, SansCJKsc-Bold 224,
  SansCJKsc-Regular 254, SerifCJKjp-Regular 302, SerifCJKsc-Bold 127,
  SerifCJKsc-Regular 851. (SerifCJKjp-Bold: 0 subsets — no bold serif
  JP glyphs are used in this edition.) Pages with CJK remapped 8/8.
- Web, `tools/flate_to_jpeg.py` (q80, same dimensions):
  3,712,964 → **2,398,447 B**; 7/7 images swapped, 0 skipped.
  All 7 images DCTDecode, **0 Flate** (verified with pikepdf;
  FAT web was 7/7 Flate). Dedup print also 7/7 DCTDecode.
- Installed: dedup print → `Lucerna-VOL8.pdf`; slim web →
  `Lucerna-VOL8.web.pdf`. Exactly one `*web*.pdf` in the edition dir.

## 5. Post-fix verification

### Post-fix SHAs + sizes

| file | bytes | SHA-256 |
|---|---|---|
| `2026-w51-zh-cn-ja.text.md` | 49,324 | `7a93405efcab93f7677334d62f7328c62c55ab2d088ebe41a883392179a534f0` (unchanged) |
| `Lucerna-VOL8.pdf` (print, slimmed) | 1,141,974 | `4a69e32aefde251a4141a3f1eeef275a5cf5546b902aa421a5208d3daf0ade85` |
| `Lucerna-VOL8.web.pdf` (web, slimmed) | 2,398,447 | `3446a338b0e80a156c9325e1bb9e86792215770fbc05bf1df15c4ccdaa11bba1` |
| `ABSTRACT.txt` | 367 | `eb75b61b84a9666a66abbe7047d0aba6a9a55cf81a6057ff7829dc2b614c640a` (unchanged) |

### `pdffonts` (installed files)

- Print: `NotoSansCJKjp-Bold`, `NotoSansCJKjp-Regular`,
  `NotoSansCJKsc-Bold`, `NotoSansCJKsc-Regular`,
  `NotoSerifCJKjp-Regular`, `NotoSerifCJKsc-Bold`,
  `NotoSerifCJKsc-Regular` (1 merged subset each) + 23×
  `Newsreader16pt-Regular` + `UnifrakturMaguntia`. **SC + JP, 0 KR, 0 TC.**
- Web: `LucernaNotoSansCJKJP-Bold/Regular`,
  `LucernaNotoSansCJKSC-Bold/Regular`, `LucernaNotoSerifCJKJP-Regular`,
  `LucernaNotoSerifCJKSC-Bold/Regular` (8/8/8/8/8/7/8 occurrences) +
  `LucernaNewsreader-Bold/Regular` + `LucernaUnifrakturMaguntia-Regular`.
  **SC + JP, 0 KR, 0 TC.**
- Both installed font lists are identical to the proof's FAT
  print/web font lists (Serif JP Bold absent in both — no such glyphs
  are used). Full listings: scratch `pdffonts-print-installed.txt`,
  `pdffonts-web-installed.txt`.

### Text identity (PyMuPDF whitespace-stripped char multisets)

Identical on all 8 pages, pre-fix baseline vs: FAT print, dedup print,
FAT web, slim web, installed print, installed web. Per-page chars
2086/1878/1824/2087/1608/1764/2104/4855. **No text change.**
(`pdftotext` raw/layout may differ by reading order from run-splitting;
the multiset is the check, per the brief.)

### Pixel/glyph check (proof `pixel_check.py`, repointed: proof = new FAT print, published = pristine pre-fix print)

10/10 rows decisive (`pixel_check.json`); published reads SC in every
row (the defect); new print reads the correct face per layer:

| char | family | core (n, verdict) | reader (n, verdict) |
|---|---|---|---|
| 第 | serif | 52 SC | 4 JP |
| 入 | serif | 10 SC | 10 JP |
| 数 | serif | 75 SC | 11 JP |
| 空 | sans | 5 SC | 79 JP |
| 第 | sans | 14 SC | 8 JP |

Same codepoint renders in different faces per layer (e.g. 空: SC in
core, JP in reader; 入/数/第 likewise). Face filter uses the
`"cjk"+locale` marker, never a bare substring test.
Eye-check: proof `pixel_contact_sheet.png` method; the p3 side-by-side
crop in this fix's scratch (`renderdiff/p3-crop-compare.png`, FAT top
vs dedup bottom) shows identical glyphs and layout.

### Line-break scan (proof `line_scan.py`, new SVGs vs pristine SVGs)

**1,148 lines, 0 mismatched** — reproduces the proof exactly. No new
violations, no moved lines. New SVG families: Sans JP 555 elements,
Serif JP 500 elements (was 0 JP). Kinsoku edge from ja-zh-cn
METHOD.md §4: no instance found (scan is the check; 0 mismatches).

### P8 gate

`tools/p8.py extract`: **150/150** noted. `compare` vs
`2026-w51/core-zh-cn` P8 SVG: **CLEAN, 0 keydiffs** (missing=[],
extra=0, uncertain=[]). Logs: scratch `p8-extract.json`,
`p8-compare.json`.

### Other gates (proof parity)

- `freeze.py baseline` (core-zh-cn): **8/8 SVGs byte-identical**;
  shipped core SVGs unchanged by the run.
- `occlusion_audit.py --selftest`: OK (planted classes fired, clean
  controls silent).
- `boxtitle_check.py`: 65 titles, 909 body lines, **0 DEFECT**.

### Render diffs (`pdftoppm -r 100`, mean |diff| / 255, per page)

- Print jpeg step (FAT → slim1): p1 0.000904, p2 0.000596,
  p3 0.000302, p4 0.000209, p5 0.000297, p6 0.000000, p7 0.000196,
  p8 0.000277. Worst **0.000904**. Image-only by construction (the
  step only re-encodes images): the zero page (p6) is exactly the
  image-less page; non-zero pages are exactly the image pages — same
  adjudication as ja-zh-cn FIX2 (whose jpeg step ran to 0.002730).
- Print dedup step (slim1 → dedup): p1 0.006597, p2 0.005839,
  p3 0.007313, p4 0.006589, p5 0.004862, p6 0.005801, p7 0.005119,
  p8 0.003531. Worst **0.007313 — above the 0.0005 gate** (see
  Unresolved #2; same magnitude as ko-ja FIX2 0.0041–0.0058 and
  ja-zh-cn FIX2 0.0042–0.0056).
- Web slim step (FAT web → slim web): worst **0.000153 — PASS**
  (p1 0.000153, p2 0.000089, p3 0.000053, p4 0.000039, p5 0.000060,
  p6 0.000000, p7 0.000032, p8 0.000049).

## 6. Unresolved items

1. **Print size 1,141,974 B vs the < 1 MB target — OPEN.** 141,974 B
   over a 1,000,000-byte reading; 93,398 B over 1 MiB (1,048,576).
   Worse than ja-zh-cn FIX2's installed 1,046,553 B. Composition of
   the installed print (pikepdf stream audit): CJK CFF streams
   825,044 B (Serif SC Regular alone 362,747 B / 851 glyphs; Serif JP
   Regular 173,054 B / 302 glyphs), Latin/other streams 150,352 B,
   images 116,312 B. Every stream is used content — no waste found.
   Getting under 1,000,000 B would need dropping glyphs (impossible)
   or re-encoding CFF outlines (not attempted; font_dedup already
   emits minimal merged subsets). Reported honestly; coordinator to
   decide whether to ship at this size.
2. **Dedup render diff above the 0.0005 gate — adjudicated
   antialiasing-only, independent eye check outstanding.** Evidence:
   (a) resolution scaling: p3 (worst) mean diff 0.007313 @100 dpi →
   0.001499 @200 dpi; ink-mask XOR/ink 12.65% → 2.21% — the
   discrepancy shrinks with pixel size, the signature of edge
   rasterization, not wrong/missing glyphs (a content error would
   persist at higher resolution); (b) eye check of the p3 200-dpi
   crop, FAT vs dedup stacked: identical characters, identical layout
   and line breaks, no missing/shifted/wrong glyph; the dedup side
   reads very slightly heavier in places (hinting), nothing more;
   (c) ×4-amplified diff view of the same crop is edge-only signal;
   (d) text layer byte-identical (see §5) and the line scan is
   0-mismatch, so no reflow occurred. Same adjudication pattern as
   ko-ja FIX2 and ja-zh-cn FIX2; the coordinator/proofreader's
   independent eye check is the remaining confirmation.
3. FAT web differs from the proof web by 3 B (font-subset stream
   bytes; text byte-identical). Explained in §3; not a defect.

## 7. Scratch

All working files under
`hidden_files/w51/scratch-correction-zh-cn-ja-dec10/`:
`prefix/` (pre-fix copies of the 7 changed files), `diff-*.txt`
(prefix→edition == proof diffs), `recount_sweep.py`,
`baseline.py` + `baseline-*.json`, `census.py`/`census-run/` +
`census.json`/`census.log`, `line_scan.py`, `pixel_check.py` +
`pixel_check.json`, `renderdiff.py` + `renderdiff/` crops,
`dedup_forensics.py`, `run.log`, `p8-extract.json`,
`p8-compare.json`, `freeze-baseline/`, `pdffonts-*.txt`,
`Lucerna-VOL8.web.pdf` (FAT web, pre-slim),
`Lucerna-VOL8.slim.pdf` (print after passthrough),
`Lucerna-VOL8.dedup.pdf` (installed print source),
`Lucerna-VOL8.web.slim.pdf` (installed web source).
