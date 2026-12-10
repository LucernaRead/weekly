# FIX5-LOG — W51 pt-ja, Japanese layer SC → JP fonts (published-edition correction), 2026-12-10

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-pt-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-correction-pt-ja-dec09/`
Basis: FIX4 build (round 5 FINAL — 0 issues; published). Core: core-pt round-3
FINAL, **not touched** (all core-pt `*.py` mtimes still 2026-12-07; shipped
`core-pt/svg/p8-avaliacao.svg` still `aba91276bff825bb…`; freeze baselines
8/8). No insert, no commit, no push, no index.json change. A fresh full
proofread round follows; the correction publish is a separate agent's job.

## Defect (single, coordinator-verified before this fix)

The published Japanese-reader edition rendered its Japanese explanation
layer in Simplified Chinese fonts. Whole-edition CJK font sweep
(`cjk-font-sweep-report-dec09.md`, pixel-proved): 873 wrong-glyph
occurrences / 137 distinct characters. Pre-fix web PDF (`e55d1396…`)
pdffonts: 18 CJK subsets, all CJKSC, 0 CJKJP. Root cause: this edition's
OWN `svglib.py` copy used `_sc_index` (TTC index 2, SC).

## Starting SHAs verified (before any edit — matched the brief exactly)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-pt-ja.text.md` | 51,956 | `e82f0b32452883db0fe77df43e8bb1376b64062a1fdf898a046bc4154f877caa` |
| `Lucerna-VOL8.pdf` (print) | 12,758,685 | `04d46fc67a40b6ed33989cab8c63c3c7fbc24b839968fe2fb9124d15c61a9bb7` |
| `Lucerna-VOL8.web.pdf` (web, flate-slimmed, shipped) | 789,093 | `e55d1396715fd7f2616caf22e4c6b2d128b0fe436ac869bd5e5f75ffd61d8266` |
| `ABSTRACT.txt` | 493 | `f9c45c0ea598d99c7e5b9bb4cc8d9deed673758c6cd701fcf211350ec1b527ab` |

Pre-fix backups (text.md, ABSTRACT.txt, all 8 SVGs, both PDFs) in
`scratch-correction-pt-ja-dec09/backup/`.

## Fix — font SC → JP, edition copy only

Same change as the nl-ja FIX7 (its `svglib.py` was the reference):

- `svglib.py:11` `def _sc_index` → `def _jp_index`
- `svglib.py:15` `endswith("SC")` → `endswith("JP")`
- `svglib.py:25` `_IDX` built from `_jp_index`
- `svglib.py:76–77` `_FAMILY`: `Noto Serif CJK JP` / `Noto Sans CJK JP`
- comments at lines 49, 52 updated SC → JP (face in use)
- line 114 still says "SC/TC" (generic statement about the fix2 quote
  advance; JP shares the full-width design) — left as is, same as the
  nl-ja FIX7 precedent.
- **D2 fix preserved**: the trailing-space correction (from core-ko,
  `svglib.py:329`) untouched — only the index-picking function changed.
- Nothing under `/home/hatch/workspace/weekly-git/tools/` touched; no
  other edition, no core-pt file opened for editing.
- Verified at import: `_IDX` is **0** for all four TTCs (Serif/Sans,
  Regular/Bold); TTC index 0 confirmed JP by face-name listing
  (JP, KR, SC, TC, HK order).

## Re-render

- Trial run in a scratch build-copy first: `run.py` rc=0, TOTAL **150**
  (A2 48 / B1 71 / B2 31; per page 10/18/18/18/18/18/12/38; model essay
  100 words) — identical flow numbers to FIX4. Trial SVGs vs pre-fix
  SVGs: after normalising only the font-family names (SC→JP), the diff
  is **0 lines on all 8 pages** — geometry byte-identical; only the named
  font family changed (Noto CJK faces share metrics across variants).
- Render lock `tools/render.lock.d/`: free on arrival (directory present,
  no `owner.txt`); claimed 2026-12-10T05:55:20Z as `w51-fix-pt-ja`
  (available 1,151 MB, gate ≥ 500 MB), released after `webpdf.py` by
  removing only my `owner.txt` (directory left in place).
- Real-dir `run.py` rc=0, TOTAL **150**, same flow numbers; 0 FLOW
  OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- `render.py` rc=0, 8 cards + print PDF merged; print PDF
  **12,756,384 B**.
- `webpdf.py` rc=0, web PDF (pre-slim) **1,364,743 B**, 50,806 text
  bytes; its font report lists **only** `NotoSansCJKJP` /
  `NotoSerifCJKJP` (+ Newsreader, UnifrakturMaguntia) — 0 SC.
- Shipped into the edition dir: `svg/` (8), `cards/` (8), print PDF,
  web PDF (slimmed, see below). Pre-slim web PDF kept only as
  `scratch-correction-pt-ja-dec09/slim/orig.web.pdf`.

## Gates re-run (all green)

- `verify-pt-ja.py` (new, in scratch; adapted from the de-ja `verify.py`
  per the nl-ja FIX7 precedent — see the script header for the
  adaptations: P7 sentences checked present ≥1x, not 2x; fullwidth
  punctuation reported informationally only — it is legitimate Japanese
  punctuation here; no SIMP probe — the dedicated OpenCC scan covers
  it; registry freeze expects the deliberate Q98 keydiff [98]):
  rc=0, **33 PASS, 0 FAIL** — TOTAL 150, numbering continuous, SVGs
  byte-identical after the run, SOP 1.1 style audit True, P7 verbatim
  3/3 (≥1x each), 12/12 stale/forbidden strings absent, TO-FILL exactly
  1x (inherited P3 item), CJK on all 8 pages, SVG font families
  Newsreader 1879 + Noto Sans CJK JP 294 + Noto Serif CJK JP 367 +
  UnifrakturMaguntia 1 (**0 SC**), P1 headline 30/56 chars, footer +
  page line on all 8 pages, masthead/subtitle/week header present, P1
  top band no overlap (14 elements), P1 kicker span 1168.4/1774, P6
  olive bars 352.8/347.2, MODEL 100 words, model label (100語) present,
  P8 min font 10.125 pt (floor 9.75), Q98 prints plural, Q150 prints ✓,
  registry freeze vs core keydiff **[98]** only (deliberate), notes
  translated 150/150. Two first-run FAILs were script bugs, fixed and
  re-run green: "VOL.7" is a legitimate P7 Readers' Corner reference
  ("VOL.7の優秀作…", identical pre-fix — removed from the forbidden
  list with a note); the kicker check compared a U+3000-containing
  literal against whitespace-stripped text (normalised both sides).
- `freeze.py baseline` (core-pt rebuild): **8/8 SVGs byte-identical**,
  rc=0; core integrity: shipped core SVGs unchanged by the run.
  `freeze.py baseline` (edition, from its own sources): **8/8 SVGs
  byte-identical**, rc=0. (Note: an early `freeze.py diff` run pointed
  at the empty `freeze-baseline-core/svg/` directory instead of the
  rebuilt SVGs in `freeze-baseline-core/build-copy/svg/` and reported
  bogus totals (added CJK 3938 / Latin 1438, core 0); caught by
  comparison with the FIX4 numbers, re-run against the correct dir —
  see below. The wrong run's log files were overwritten by the correct
  re-runs under the same filenames, so only its numbers survive here,
  in this note. No artifact shipped from the wrong run.)
- `freeze.py diff` (true core, rebuilt): rc=0; added CJK **3865**,
  added Latin **286 strings** — identical to FIX4 (per page
  +61/−30, +61/−33, +69/−42, +62/−36, +72/−38, +42/−26, +86/−43,
  +678/−204). `freeze.py diff --strict-cjk`: rc=1 (**EXPECTED**,
  ja-reader pattern — the added CJK is the Japanese explanation layer
  by design, same totals 3865/286).
- `p8.py extract`: noted set **150/150**; `p8.py compare` vs the
  rebuilt core p8: **CLEAN** (missing=[] extra_count=0 keydiff=[98] —
  the deliberate FIX4 key).
- `three_way_check.py` (fanout script, repointed at this scratch;
  core registry re-dumped with `dump_core_reg.py`): (a) registry keys
  vs core **149/150**, diff only Q98 (deliberate); (b) registry vs
  printed keys **149/150**, mismatch only Q150 (registry key
  `Texto modelo abaixo` vs printed `✓` — known artifact); (c)
  key-in-article 64 checked, **0 missing**.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real audit **0 flags**; core 0 flags; NEW vs core 0.
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE, 0 marginal** (20 titles,
  300 body lines).
- `spill_sweep.py`: **0 SPILL, 81 OBSERVE** (31 boxes, 81 candidates).
- `style_check.py` (print PDF + svg/): rc=0; 8 pages; P8 min font
  10.12 pt (floor 9.75); badges 141 total, 0 mismatches, Latin-only;
  paper #fbfaf6 present; VOL.4/5 counts 0. (No badge count was recorded
  in the KIT before FIX5; 141 is the FIX5-measured value, identical on
  the pre-fix print PDF and the core print PDF.)
- `pdf_edge_scan.py`: rc=0; **8 pages, 0 TOUCH, 0 NEAR**.
- P8 (PyMuPDF, both PDFs): min font **10.125 pt** (floor 9.75), true
  last baseline (max span origin y) **1968.0 / 2025 pt** (57 pt spare)
  — unchanged from FIX4.
- `.text.md` re-export (`export_text_fanout.py`, the original fanout
  exporter recovered from `cleanup-preserved-dec09/scratch-fanout-pt-ja-dec08/`;
  `core-registry.json` re-dumped with `dump_core_reg.py` since the
  original was cleaned): the fresh export differs from the shipped
  file in **exactly one line** — the known Q150 exporter artifact:
  fresh `150. [B1] 作文 — Texto modelo abaixo (モデル文は下（100語）)`
  vs shipped `150. ✓ モデル文は下（100語）`. The shipped form is
  correct: it matches the printed P8 text layer (`150. ✓ モデル文は下
  （100語）` in both the old and new print PDFs), and the FIX3/FIX4
  exporter already resolved it in favour of the printed ✓ form. The
  shipped file was therefore restored byte-identical (51,956 B,
  SHA `e82f0b32…` unchanged); numbering continuous 1–150; Answers
  appendix 150 entries; item 150 intact. Registry keydiff vs core
  **[98]** (deliberate). The `append_answers.py` fullwidth-`（` bug
  was not touched (Answers were not re-derived from that path).
- Q150 regression (both PDFs): `150. ✓ モデル文は下（100語）` 1×,
  `Texto modelo abaixo` 0× in print text. Q98 in print text:
  `98. internações` 1×. Untouched.
- Web PDF re-slim (`tools/flate_to_jpeg.py --quality 80`):
  1,364,743 → **785,816 B (57.6%)**; 5/5 DCTDecode (pdfimages +
  pikepdf), 0 Flate; `pdftotext` slim vs print byte-identical (plain
  50,806 B, md5 `b41c51d0…`; -layout 107,481 B); print text layer
  byte-identical to the pre-fix print text layer; render diff
  web-vs-slim worst **0.000287 ≤ 0.0005** (P1 0.000252, P2 0.000000,
  P3 0.000287, P4 0.000000, P5 0.000163, P6 0.000000, P7 0.000128,
  P8 0.000067); 8 pages. See `SLIM-LOG.md` (rewritten for FIX5; the
  2026-12-09 slim is recorded there as superseded history).

## JP font verification

- Print PDF `pdffonts`: **18 CJKjp subsets, 0 CJKsc**. (Before: 18 CJKSC, 0 JP.)
- Web PDF `pdffonts` (pre-slim and slimmed): **18 CJKJP subsets, 0 CJKSC**.
- All 8 shipped SVGs: 294 `font-family="Noto Sans CJK JP"` + 367
  `font-family="Noto Serif CJK JP"` elements, **0 SC**.
- SC-vs-JP reference renders (same chars, Noto Serif CJK Regular/Bold,
  TTC index 2 vs 0) differ clearly for all three spot-check chars:
  語 0.05666, 本 0.02308, 曜 0.05026 (mean abs diff / 255).
- Spot-check on the rendered cards (zoomed crops in
  `scratch-correction-pt-ja-dec09/jp-spotcheck-2x.png`): 語 (P1 kicker,
  serif bold 34), 本 (P7 `編集部より：本物の手紙と`, serif 21.5), 曜
  (P5 `日曜はフヴェス`, serif 21.5) all show the JP shapes. Same-rasterizer
  card-vs-reference comparison (CairoSVG refs, best ±3 px alignment):
  語 card-vs-JP 0.11287 vs card-vs-SC 0.12866 (1.14x), 本 0.08459 vs
  0.09334 (1.10x), 曜 0.13388 vs 0.13621 (1.02x) — all three favour JP.
  (Margins are modest: small-size pixel diffs carry rasterizer/
  antialiasing noise, as the nl-ja FIX7 and de-zh-tw FIX-LOG also
  found; the decisive evidence is the embedded JP font subsets + JP
  SVG families + the visual board. One debugging note, kept for the
  next agent: the cards are 1950×2700 renders of 1950×2700-viewBox
  SVGs, so card px = SVG units 1:1 — an early spot-check run used
  scale 1950/1080 and cropped the wrong region; fixed to 1.0.)
- 8-card visual check (`cards-contact.png` + full-res P1-top and
  P8-answers crops): P1–P8 all viewed. Clean: no overflow, overlap,
  truncation, orphaned 。, wrong image, tofu, or footer intrusion
  anywhere. P1 top band / masthead / kicker / dark band / headline all
  correct; P8 answers 1–150 all present, Q98 plural, Q150 ✓, clean gap
  above the footer.

## Whole-edition re-sweeps

- Kinsoku (`kinsoku_sweep_fix5.py`, ko-ja v2 visual-line method,
  adapted: edition paths repointed; grouping by baseline y ±4 px,
  x-gap splits): **total visual lines 1,390; raw flags 0 violations;
  2 strict-notes** (small kana / chouonpu at line start — reported
  separately by the method, NOT counted as violations):
  1. P3 y=692.95 `ーが公演する。` — continuation of
     `…ライオネル・リッチーが公演する。` (previous line y=667.3 ends
     `…リッチ`); the chouonpu ー starts the line.
  2. P6 y=2087.22 `ょう。` — continuation of
     `上の二つの表を見て、正しい答えを選びまし…` (previous line
     y=2057.5 ends `…選びまし`); the small ょ starts the line.
  Adjudication: both are pre-existing mid-word wraps, byte-identical
  in the pre-fix SVGs (same sweep on `backup/svg/` gives the identical
  1,390 lines / 0 violations / same 2 notes; the all-lines dumps are
  byte-identical pre/post fix). They fall outside the sweep's stated
  violation class (line-start closing punctuation / line-end opening
  bracket — the FIX3 class, under which this edition is 0 violations),
  the same treatment as the nl-ja FIX7 dash-start raw flags and the
  FIX3 note on a line starting with （. Fixing them would require
  rewording source strings (content34.py / content56.py) — a content
  change outside this font-fix brief — so they are recorded here for a
  future content round, not fixed now. **True violations: 0.**
- Simplified residue (`scan_simplified_fix5.py`, OpenCC s2t-changing
  AND not-encodable-in-euc_jp set — the JA-correct refinement from
  the fr-ja scan): rendered text (8 SVGs + `.text.md` + ABSTRACT.txt,
  280 distinct CJK chars, 3,210 occurrences) **0 chars, 0 occurrences**.
  Build sources (s2t-changing only, adjudicated individually): 21
  chars — 20 are legitimate Japanese kanji (in EUC-JP: 与 会 体 区
  占 台 号 学 届 干 当 数 来 残 灯 点 画 税 陽); 2 are not in EUC-JP
  and are both non-rendered code text: `帯` U+5E26 in `svglib.py:96`'s
  comment (`不用思源宋体自带的拉丁字形排西文`, pre-existing template
  text, same as nl-ja's 1 hit) and `語` U+8BED in `gates_core.py:100`'s
  check string (`'葡萄牙语' in e['s']`; `gates_core.py` is not imported
  by the build; 0 occurrences in all SVGs + text.md). Not defects.

## New SHAs (FIX5)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-pt-ja.text.md` | 51,956 | `e82f0b32452883db0fe77df43e8bb1376b64062a1fdf898a046bc4154f877caa` (unchanged) |
| `Lucerna-VOL8.pdf` (print) | 12,756,384 | `979e13277cf899dd0f2631b7f98b787f2ce465c788efa08daeb7cbb99f8f0b24` |
| `Lucerna-VOL8.web.pdf` (web, flate-slimmed, shipped) | 785,816 | `49a19cb0012fee617dbc5d87d2fe5e37093d33f7cd674eab06478000a07a818a` |
| `ABSTRACT.txt` | 493 | `f9c45c0ea598d99c7e5b9bb4cc8d9deed673758c6cd701fcf211350ec1b527ab` (unchanged) |

Web PDF intermediate (webpdf.py output, before flate_to_jpeg — not shipped):
1,364,743 B, sha256 `566b12fd456f76a58b7bcf67fbfc8ea44f77c0855b7a48b11fa415aba8821d38`,
kept only as `scratch-correction-pt-ja-dec09/slim/orig.web.pdf`.

## Left as-is (inherited from the core / pre-existing, NOT fixed — same as FIX4)

P2 SPILL-free / P4 boxtitle OBSERVE-free state unchanged (boxtitle 0/0/0,
spill 0 SPILL — same as FIX4); P8 short tails Q134 `所` / Q136 `的語` /
Q98 `＋目的語` / Q140 `の動詞` (same Qs as core); 5 TO-FILL items;
Q150 registry-vs-print by design; the 2 kinsoku strict-notes above
(pre-existing wraps, recorded for a future content round); the 2
non-rendered Simplified code-text chars (`帯` comment, `語` check
string). See FIX-LOG.md / FIX4-LOG.md for the inherited items.

## Next step

After this fix, a NEW full independent proofreading round (round 6,
SOP §8.4) is required on the new render — this log is not a FINAL.
The correction publish (swap the published web PDF) is a separate
agent's job.

Scratch for this fix:
`hidden_files/w51/scratch-correction-pt-ja-dec09/` (backup of pre-fix
files, trial build, render driver + logs, verify/kinsoku/simplified
scripts + logs, gate logs, SHA snapshots, slim work, QC crops, JP
spot-check board). Regenerable bulk (trial build-copy, freeze
build-copies, renderdiff PNGs) cleared at the end of this fix to save
disk; logs and small evidence files kept.
