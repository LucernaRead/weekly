# FIX6-LOG — W51 nl-ja, Q48/Q124 key + note correction (home-first score), 2026-12-09

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-nl-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-ja-q48-dec08/`
Basis: build 9 (FIX5 build; R5 FINAL, 0 issues).
Core: core-nl round-3 FINAL, **not touched** (core-nl `content34.py:126` still
reads `Marquês`; all core-nl `*.py` mtimes still 2026-12-07; freeze baseline
8/8 byte-identical).
No commit, no push, no lint, no index.json edits (fix build only). A fresh
proofread round (R6) follows.

## Starting SHAs verified (before any edit)

All four matched the task spec exactly (build 9 = FIX5).

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-nl-ja.text.md` | 57,024 | `9e2c3e73bebc1caee112d0ec274391229a275865a9533499ecee9fed864da86e` |
| `Lucerna-VOL8.pdf` (print) | 26,259,458 | `348705096e7c5130f06dda39b6c3b8c4fea85fe7ac06054f8c51a0d226dbd26e` |
| `Lucerna-VOL8.web.pdf` (web, flate-slimmed, shipped) | 897,750 | `01fe8e72f5367a60b5e345efc8490e741588eaf777b5195870ad0fac873dafe3` |
| `ABSTRACT.txt` | 540 | `23cecac2ed4592a5360ec0b43bffc2e6cf8215ffe40a8f852fdf4d74f276eadb` |

## Pre-fix verification (on disk, before editing)

- Q48 `content34.py:161`: key `"A"`, note
  `フェイエノールトはアウェーでヴィレムIIに0−1で敗北` — to fix.
- Q124 `content8.py:39`: key `"A"`, same `0−1` note — to fix.
- text.md answer lines: `1153: 48. [B1] 選択 — A (…0−1で敗北)`,
  `1305: 124. [B1] 選択 — A (…0−1で敗北)`.
- Article (text.md:469): `Feyenoord verloor verrassend met 1–0 bij
  hekkensluiter Willem II.` — home-first score (Willem II 1, Feyenoord 0),
  so the correct key is B and the correct note uses 1–0. Genuine error in
  the edition's answer keys, not in core-nl (core-nl text is right; the
  edition's keys/notes were wrong).
- Marquês (FIX5) still fixed: `Marquês` 0x everywhere (text.md, all 8 SVGs,
  both PDF text layers); `Marques` 1x in text.md:479, content34.py:126,
  P4 SVG, both PDF text layers. No re-fix needed in this round.
- Q47 stays B (`content34.py:159`, PSV 2−1). Q62 untouched (stem
  `Feyenoord won met 1–0 van Willem II. Waar of niet waar?`, text.md:551 —
  subject-first reading, not wrong).
- R5 FINAL report (`proofread-round5-independent.md`): 0 issues.

## Fix — two lines, in-map, edition only

- `content34.py:161` (Q48): key `"A"` → `"B"`; note
  `フェイエノールトはアウェーでヴィレムIIに0−1で敗北` →
  `フェイエノールトはアウェーでヴィレムIIに1−0で敗北`
  (only the score digits flipped; wording and U+2212 minus style kept).
- `content8.py:39` (Q124): identical change.
- Applied by a Python line-targeted replacement script (refuses unless the
  exact old string is on exactly the stated line). No other source line
  touched.
- Precedent: nl-zh-tw FIX3 did exactly this (key B, note 1–0) and passed
  R3 FINAL.

## Build + gates (build 10)

- Trial run in a scratch build-copy first: `run.py` rc=0, TOTAL **150**;
  SVG diff vs build 9 showed ONLY `p8-toets.svg` differing, and inside it
  exactly the two answer lines (Q48/Q124 key A→B, note 0−1→1−0; 852 text
  nodes both builds, no reflow). P4 is byte-identical — the stem options
  are unchanged; key + note print only on P8. Only then was the real
  edition dir built; its SVGs match the trial byte-for-byte.
- `run.py` (real dir): rc=0, TOTAL **150** (A2 47 / B1 71 / B2 32; per page
  10/18/18/18/18/18/12/38; model essay 98 words); 0 FLOW OVERFLOW /
  HEAD TOO WIDE / BOX TITLE TOO WIDE.
- `.text.md` re-exported (`export_text_fanout10.py`): **57,024 B** (same
  size — A→B and 0−1→1−0 are length-preserving), 150 exercises,
  registry keydiff vs core **[48, 124, 137, 138, 150]** (deliberate
  48/124 + inherited translation keys 137/138 + writing key 150).
  Deviation (1): the export script's guard asserted keydiff ==
  [137, 138, 150]; it was updated to the new expected [48, 124, 137,
  138, 150] (docstring + assert) and re-run clean, rc=0. The first run
  had already written the correct text.md before hitting the assert.
- `freeze.py baseline` (core rebuild): **8/8 SVGs byte-identical**, rc=0
  (core p1 hash `27735b43…`, p8 `bf19aa8e…` — identical to builds 6–9).
- `freeze.py diff --strict-cjk`: rc=1 (EXPECTED, ja-reader pattern); added
  CJK **3,303** (unchanged from build 9); added Latin **65** (was 63 —
  the +2 is exactly the two changed P8 answer segments `48. B — ` /
  `124. B — `; P8 added Latin 34, was 32; all other pages unchanged).
  Adjudication re-run on the build-10 JSON (`freeze_verify10.py`,
  `freeze_words10.py`, both rc=0): (a) added CJK 334 distinct, **0 outside
  the 265-pair map values**; (b) added Latin 60 distinct / 65 total, **0
  with no word in core words ∪ map**; (c) Dutch-word multiset: **17
  changed words** (was 15) — the 2 new ones are exactly this fix (`A`
  23→21, `B` 46→48). The words script's "UNEXPLAINED 2" is still just
  `Marqu`/`Marques` — the FIX5 spelling correction itself, not a defect.
- `p8.py extract`: noted set **150/150**; `p8.py compare`: **CLEAN**
  (missing=[] extra_count=0 keydiff=[48, 124, 137, 138] — the two
  deliberate keys plus the two inherited translation keys, as specified).
- Three-way key check (`three_way10.py`, build-10 run): (a) registry vs
  core printed keys **145/150**, diffs Q48/Q124 (deliberate), Q137/Q138
  (translation answers), Q150 (writing key); (b) registry vs edition
  printed keys **149/150**, only Q150 (registry `（自由課題、モデル文は下記）`
  vs printed `✓` — by design, same as pt-ja/en-ja).
- Key-in-article (`key_in_article10.py`, re-run on build-10 text.md):
  **0 unexplained**.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired); real run
  **0 flags, 0 NEW vs core**.
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG ONBEKEND`
  +40.5 px — inherited from core, unchanged, non-blocking per adjudication).
- `spill_sweep.py`: **1 SPILL, 95 OBSERVE** (the inherited P2 SPILL
  `'lijnnummers IC, ICD en S.'` BELOW +7.77 px — identical in core, unchanged,
  non-blocking per adjudication). Tool rc=1 is the SPILL-present exit, as in
  builds 5–9.
- `style_check.py` (print PDF + svg/): rc=0; 8 pages; P8 min font 10.12 pt
  (floor 9.75); badges 144 total, 0 mismatches, Latin-only; paper #fbfaf6
  present; VOL.4/5 counts 0.
- `pdf_edge_scan.py`: rc=0; **8 pages, 0 TOUCH, 0 NEAR**.
- Render (build 10): lock claimed 06:31:08Z (attempt 58; memory available
  2582 MB, gate ≥ 500 MB; holders before me in the queue: fix-nl-es-q48,
  fix-nl-ru-q48, fix-nl-fr-q48, fix-nl-de-q48),
  `render.py` rc=0, print PDF renamed to `Lucerna-VOL8.pdf` 26,259,469 B,
  `webpdf.py` rc=0, web PDF (pre-slim) 2,024,342 B, lock released 06:33:58Z
  (owner.txt only — directory intact), driver exit 1 (see Deviation 2).
- Web-PDF slim — **Deviation (2): the render driver aborted the install
  step on its own grep bug.** `render_driver10.sh` tested the slim log
  with `grep -q "swapped 8"` but `flate_to_jpeg.py` prints `swapped: 8`
  (with a colon), so the driver took its ABORT branch, deleted its own
  `web10-flate.pdf`, and exited 1 — even though the slim itself had
  succeeded (swapped 8, skipped 0, output 897,761 B). The driver bug is
  in the scratch script only; nothing else was affected. Recovery: re-ran
  `flate_to_jpeg.py --quality 80` by hand on the shipped webpdf.py output
  (no render lock needed — pure file post-processing on this edition's
  own files; the lock was by then held by fix-nl-zh-cn-q48, rendering a
  different edition): **swapped 8/8, skipped 0**, same pixel dimensions,
  output **897,761 B (44.3% of the 2,024,342 B webpdf.py output)**,
  installed as the shipped `Lucerna-VOL8.web.pdf`. The driver script in
  scratch still carries the bad grep — fix it before reusing it.
  Per-image inspection of the shipped web PDF (PyMuPDF, each image
  XObject's /Filter): all **8/8 images are DCTDecode** (0 FlateDecode).
- Slim verification (`slim_verify10.py`, rc=0): preslim vs slimmed text
  byte-identical (md5 `118aae204537e2b2619d3ba0ec938da1` both); numeric
  render diff at 100 dpi, worst page **0.000284 ≤ 0.0005 PASS**
  (per page: P1 0.000210, P2 0.000072, P3 0.000111, P4 0.000092,
  P5 0.000097, P6 0.000134, P7 0.000284, P8 0.000059).
- `pdftotext` print vs web (final slimmed web PDF): **55,810 B each,
  byte-identical** (text md5 `118aae204537e2b2619d3ba0ec938da1` both).
  Sorted-line diff build-9→build-10 print text shows exactly the two
  intended changes (the Q48 and Q124 answer lines, A→B and 0−1→1−0)
  and nothing else. Note: the `pdf_checks10.py` probe strings
  `48. [B1] 選択 — B` / `124. [B1] 選択 — B` report ABSENT in the print
  text layer — expected, not a defect: that is the text.md registry
  format; the print format is `48. B — フェイエノールト…`, which the
  sorted-line diff shows present in build 10 and absent in build 9.
- P8 print-PDF last line: SVG max numbered-answer y 2551.30 (unchanged);
  print-PDF page 8 last answer span `38. stembus — stembus =` yMax 1916.16 pt,
  footer top 1953.2 pt — **37.1 pt clear** (same as builds 8–9); P8 min font
  13.5 pt SVG = 10.12 pt print (floor 9.75).
- D2 re-test PASS: no `Lucernaオランダ語` / `minimumleeftijd最低年齢` /
  `CULTUUR文化` in the print text layer; boundary strings
  (`de minimumleeftijd 最低年齢`,
  `137. ブマは12月17日の期限に間に合わない。`,
  `wij + zullen: zullen horen`) present; the fixed notes
  `フェイエノールトはアウェーでヴィレムIIに1−0で敗北` present (2x in
  print text layer), `0−1で敗北` absent; `José Marques` present,
  `Marquês` absent.
- `Marquês` count after re-render: text.md **0**, all 8 SVGs **0** (P4
  carries `Marques` 1x, others 0), print text layer **0**, web text layer
  **0**. `Marques` appears exactly once in each: text.md:479, P4 SVG,
  both PDF text layers (the darts line).
- 2× crops `crop-p8-q48-fix10-2x.png` / `crop-p8-q124-fix10-2x.png`
  confirm visually: `48. B — フェイエノールトはアウェーでヴィレムIIに1−0で敗北`
  and `124. B — フェイエノールトはアウェーでヴィレムIIに1−0で敗北`;
  neighbours intact (47 B, 49 B, 50 A; 125 B, 126 B).
- 8-card visual check: P1–P8 all viewed at full resolution. Clean: no
  overflow, overlap, truncation, orphaned 。, wrong image, or footer
  intrusion anywhere. P2 spill into whitespace (adjudicated), P4 boxtitle
  overhang (adjudicated), P4 article line `Feyenoord verloor verrassend
  met 1–0 bij hekkensluiter Willem II` (the fix's premise, visible),
  P4 darts line reading `José Marques` (FIX5), Q48 stem unchanged
  (`A. 0–1 · B. 1–0 · C. 1–1`), Q62 stem untouched. Web PDF P1 + P4
  renders (100 dpi, in the slim render-diff set) show all photos intact.

## Kinsoku sweep (own run, R4's corrected-set script verbatim)

- Script: `kinsoku10.py` (copy of `kinsoku_r4.py`, unmodified). CANNOT_START
  includes small kana, ー, 》/〉, dashes, ellipsis, closing punctuation.
- Result: **total visual lines 1,683; raw flags 21; real violations 0.**
  Log byte-identical to build 9's sweep: the 21 raw flags are exactly
  R4's/FIX4's 21 adjudicated dash-starts (Dutch article continuations,
  P8 `— PAGINA N —` furniture, Q145–149 dash-prefixed stems) — same pages,
  same lines, same text. No new flag of any kind. The fix touches no
  Japanese text beyond the two digits in the two notes, and the notes
  start with normal characters.

## Left as-is (inherited from the core, NOT fixed — same as builds 5–9)

P2 SPILL (identical in core); P4 boxtitle OBSERVE +40.5 px; P8 short tails
Q134 `所` / Q136 `的語` / Q98 `＋目的語` / Q140 `の動詞` (same Qs as core);
5 TO-FILL items; Q150 registry-vs-print by design; 21 dash-start lines
(Dutch layer, not kinsoku violations). See FIX-LOG.md /
coordinator-adjudication-round1.md.

## New SHAs (build 10)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-nl-ja.text.md` | 57,024 | `faf2666bae46e18557ddc23479113d7552d3baa4634c837963ca559269f0a0a0` |
| `Lucerna-VOL8.pdf` (print) | 26,259,469 | `772fcc66a1d8be9d35c5ba4066016ea6979f4da714845b23d088105ca68a63be` |
| `Lucerna-VOL8.web.pdf` (web, flate-slimmed, shipped) | 897,761 | `cd7deaf56420cb5038b81a78f87b4cfb58220abac5ab99f57163da59bbfce192` |
| `ABSTRACT.txt` | 540 | `23cecac2ed4592a5360ec0b43bffc2e6cf8215ffe40a8f852fdf4d74f276eadb` (unchanged) |

Web PDF intermediate (webpdf.py output, before flate_to_jpeg — not shipped):
2,024,342 B, sha256 `d7d7918cdffb64674c41f8495b8b7ee05349a502142c814344da8a3292415165`.

## Core untouched

Only two source lines changed, in the edition dir only:
`content34.py:161` (Q48) and `content8.py:39` (Q124). No core-nl file was
opened for editing; core-nl `*.py` mtimes are 2026-12-07, and core-nl
still reads `Marquês` at `content34.py:126`.
