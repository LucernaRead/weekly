# WEEKLY-KIT — W53 zh-tw-pt (VOL.10, 2026-12-28–2027-01-03)

## Spec

- Target: Traditional Chinese (`zh-tw`), reader language Portuguese
  (`pt`, European). Fan-out of core-zh-tw (independent proofread
  round 4 FINAL); core layer frozen verbatim, explanation layer
  rewritten natively in European Portuguese. No
  Simplified↔Traditional conversion; zh-cn edition not consulted.
- Core four SHA recomputed at start, all match core KIT:
  text c9fc505a 48,810 B; print ff50ce79 1,193,368 B;
  web 77853000 957,561 B; ABSTRACT c087605b 494 B.
- Reference editions: W52 `2026-w52-zh-tw-pt` (Portuguese furniture,
  Notas｜, Completar/Relacionar, ABSTRACT frame, VOL.9→10),
  published W53 `2026-w53-de-pt` (Portuguese furniture/ABSTRACT
  frame) and `2026-w53-zh-tw-de`/`-it` (explanation scope, export
  headings, PDF naming).
- Excerpt for insert: copy verbatim from published donor
  zh-tw-de/zh-tw-it frontmatter (exercises 150):
  "12月31日星期四午夜，台北101放360秒煙火，香港維港放15分鐘。一個午夜，兩座城市用兩種煙火迎接2027年；倒數結束，台灣和香港一起放三天連假。"
- Headline: 「一個午夜，兩座城市，三天連假」 (as core).
- 8 pages: P1 front / P2 life / P3 culture / P4 sport / P5 youth /
  P6 deep read + chart / P7 language focus / P8 assessment + keys.
- 150 exercises, continuous 1–150, keys from registry. By page:
  10/18/18/18/18/18/12/38. By level: A2 44 / B1 74 / B2 32. By type:
  單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1. MCQ key
  balance A 27 / B 29 / C 23. P8 writing model 136 chars (120–180).
- CJK font layering: Noto Serif/Sans CJK TC faces for the Chinese
  core, Newsreader for the Portuguese layer; pdffonts verified
  (NotoSerifCJKtc / NotoSansCJKtc in print, LucernaNoto*TC subsets
  in web; no SC/JP/KR face, no Hanzi on a Latin face).
- Portuguese conventions: see SYNC-LOG.md. Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-zh-tw-pt/`

## Contents

Identical to core-zh-tw (see its KIT for the full contents, trend and
fact sources, image licences and promise fulfilment). Explanation
layer (glosses, furniture, captions/credits, answer notes, ABSTRACT)
in European Portuguese.

## TO-FILL (literal `[TO-FILL YYYY-MM-DD]` markers; never invented)

24 markers in print, exactly as core: P1×2, P2×2, P3×1
(`[TO-FILL 2027-01-01]`); P4×13 (`[TO-FILL 2027-01-03]` weekend
scores, `[TO-FILL 2026-12-27]` W52 follow-ups); P5×6
(`[TO-FILL 2027-01-01]` awards winners, `[TO-FILL 2027-01-03]` film
figures). Items as core KIT list 1–6. Grep-verified: SVG 24,
text.md 24, pdftotext print/web 24 each; source distribution
identical to core.

## Exceptions

- freeze.py diff --strict-cjk reports 36 added CJK chars, all
  葡萄牙語： furniture 葡萄牙語講解 in the 8 page footers + P1
  badge, replacing core 英文講解 (reader-language name in target
  script). Removed CJK is only that furniture plus footer 第/版/共
  (→ Página N de 8). No core text added, removed or altered;
  adjudicated acceptable, not a freeze breach (W52 zh-tw-pt: same
  36; W53 zh-tw-de: same class).
- style_check palette extras (#34483A, #4D72B4, #4F765D, #7898CD,
  #84A283, #D7B257, #EDD17F, #F1E8D4) are chart/moth colours,
  byte-identical set in core.
- Print PDF >1 MB on CJK font subsets, as core/W52.

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Render under render lock + memory gate (available ≥500 MB) only.

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-tw-pt
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
$PY run.py                 # content*.py -> svg/, TOTAL 150, zero warnings
$PY checks.py              # quotes 2x, simplified scan, chart geometry
$PY dump_reg.py            # registry dump (scratch reg.json)
$PY /home/hatch/workspace/weekly-git/tools/freeze.py baseline --build ../core-zh-tw --core-svg ../core-zh-tw/svg --out <scratch>/freeze-audit
$PY /home/hatch/workspace/weekly-git/tools/freeze.py diff --core-svg ../core-zh-tw/svg --edition-svg svg --strict-cjk
$PY /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 ../core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
$PY /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg
$PY /home/hatch/workspace/weekly-git/tools/boxtitle_check.py .
$PY /home/hatch/workspace/weekly-git/tools/spill_sweep.py .
$PY /home/hatch/workspace/weekly-git/tools/style_check.py Lucerna-VOL10-zh-tw-pt.pdf svg
# claim render lock (atomic mkdir + owner.txt, memory gate), then:
$PY render.py              # cards/*.png + Lucerna-VOL10-zh-tw-pt.pdf (raw print)
cp Lucerna-VOL10-zh-tw-pt.pdf <scratch>/print-raw.pdf
$PY /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
# release own lock, then JPEG passthrough + font dedup (print AND web):
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL10-zh-tw-pt.pdf
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf <scratch>/web-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/web-jpeg.pdf Lucerna-VOL10-zh-tw-pt-web.pdf
$PY export_zhtw_textmd.py svg 2026-w53-zh-tw-pt.text.md "Lucerna — Semanário em chinês tradicional, VOL.10"
```

Render lock claimed atomically (mkdir + owner.txt, own marker
verified before release; foreign locks never touched), memory
available 845,800 kB / 1,153,516 kB at the two claims (≥500 MB gate).
Stale core PDFs/text/KIT/proofreads copied with the core were moved
(not deleted) to scratch `stale-core/`.

## Measurements

- Gates: run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX
  warnings (flows: P1-lead 1857, P1-quiz 2130, P2 2507, P3 2507,
  P4-main 920, P4-ex 1919, P5 2259, P6-main 835, P6-ex 2364,
  P7 a2 1277 / b1 1343 / b2 1352 / col3 1596.4, P8-ex 856,
  P8-keys 2272); checks.py PASS (8 quotes exactly 2x,
  SIMP_ONLY_HITS [], P4 dots [582.5, 977.0, 1371.5],
  P6 bars [548.0, 634.6, 935.6, 980.0]).
- freeze baseline 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged; freeze diff added CJK = 葡萄牙語 furniture
  only (exception above), removed CJK furniture only — zero core
  drift. Changed-source-line set identical to zh-tw-de fan-out
  except the WinterFest rail head.
- p8 compare CLEAN: noted 150/150 both, missing=[], extra_count=0,
  uncertain=[], keydiff=[] (note-set equal to core). Registry
  150 continuous, all noted; P8 extract 150/150. Answer three-way
  (registry / P8 print / core keys) 150/150.
- occlusion_audit 0 flags (positive control fired, 6 classes);
  boxtitle 46 titles, 547 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal; spill_sweep 0 SPILL (157 OBSERVE, adjudicated);
  style_check P8 min 9.75 pt, badges 138, no mismatch.
- .text.md internal-semantics grep (standalone serif/sans lines,
  colour codes, font names, saved,/exercises so far/TOTAL
  exercises/MODEL words/flow tag, SOP/proofread/lint/scratch):
  0 hits; no duplicate consecutive wrap lines; residual-English
  grep 0.
- PDFs: 8 pages, 1462.5×2025 pts. pdftotext -layout print = web =
  raw stages byte-identical, 107,369 B each; TO-FILL 24 each.
  Slimming: print raw 7,057,864 B → JPEG q80 4,673,722 B → final
  below; web raw 2,171,323 B → JPEG q80 1,647,909 B → final below.
  Render mean-abs-diff vs raw at 72 dpi: print max 0.000150,
  web max 0.000142 (≤0.0005 gate).
- P8 answer minimum 13.0 px = 9.75 pt; last answer baseline
  y=2542.16 (footer band 2580, margin 37.84 px), same as core.
- Weekdays re-verified (`date -d`, Asia/Taipei) — all as printed.
- 8 cards viewed page by page; no overflow/overlap/footer intrusion.
- SHA-256 / bytes:
  - `2026-w53-zh-tw-pt.text.md` 065a1eb705982649f7c749cfa0aa7ace64668f9d9423b1423cf730ea93cef867, 51,132 B
  - `Lucerna-VOL10-zh-tw-pt.pdf` 7b362dacde9afa964b6cbd58b4801800028d580cf9ca36d75394c56cf267584d, 1,201,494 B
  - `Lucerna-VOL10-zh-tw-pt-web.pdf` 87d05cffbd5ae2a128fc431f71884981c40c0ed6f2e76c05f4b715f4d820f52e, 965,700 B
  - `ABSTRACT.txt` 11fa88a0a3672b8d6cec3767b1c7b710be371302053723e7ca7cb0fcc60b02c4, 677 B

## Proofread record

Builder self-proofread round 1 complete, see `proofread-round1.md`
(5 findings fixed during build, whole issue re-rendered, all gates
re-run). Not self-certified FINAL; fresh independent proofread
round required before insert. No insert/commit/push; index.json
untouched.
