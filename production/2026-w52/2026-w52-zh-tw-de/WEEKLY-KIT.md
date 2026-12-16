# WEEKLY-KIT — W52 zh-tw-de (VOL.9, 2026-12-21–2026-12-27)

## Edition identity

- Pairing: Traditional Chinese text × German explanations
  (`2026-w52-zh-tw-de`). Masthead Lucerna (no article), badge
  `繁體中文正文　德語講解`, footer pairing on all 8 pages +
  `Seite n von 8`.
- 8 pages, 1462.5 x 2025 pts, 150 exercises (A2 44 / B1 74 / B2 32;
  by page 10/18/18/18/18/18/12/38), same registry, layout, images and
  charts as the core. P8 answer font 9.75pt (SOP §1.1 floor); per-page
  minimum font pt: P1 12.0, P2–P5/P7 11.62, P6 12.75, P8 9.75.
- Traditional Chinese is native Taiwan/Hong Kong production; never
  converted from Simplified. Explanation layer rewritten natively in
  German; Chinese examples shown in original form.

## Core (frozen, re-verified 2026-12-14)

`production/2026-w52/core-zh-tw/` FINAL round 4: text
`be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd`
49,446 B; print
`392ed9bb524eb504343fc4d2444dde40cdd8f16d8b808803e1b5ac85123a972e`
1,137,577 B; web
`cbd344583b63339ca6161135b6f9509e621d974ad22d7da819d8043da1959114`
905,689 B; ABSTRACT
`b866c129fa7e759ab4df7d6e1f92310315d0a19b48df18d5ce6d3960632f9c04`
465 B. All four match dispatch. Core not modified.

## Takeover

Previous builder interrupted by runtime restart after translation +
SVG + text/ABSTRACT + SVG gates, before PDF render. Progress verified
(core SHA, TO-FILL parity, gate logs, full text diff vs core) and
kept; 2 German gloss fixes applied (proofread-round1.md), then full
rebuild + fresh gates + fresh render (cards at takeover were core
copies).

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Render under render lock + memory gate (available ≥500 MB) only.

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-tw-de
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
T=/home/hatch/workspace/weekly-git/tools
S=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-zh-tw-de
$PY run.py                 # TOTAL 150, zero warnings
$PY checks.py              # CHECKS PASS
$PY export_zhtw_textmd.py svg 2026-w52-zh-tw-de.text.md "VOL.9 · Traditional Chinese text · German explanations"
$PY $T/occlusion_audit.py svg
$PY $T/boxtitle_check.py .
$PY $T/spill_sweep.py .
$PY $T/freeze.py diff --core-svg /home/hatch/workspace/weekly-git/production/2026-w52/core-zh-tw/svg --edition-svg svg --strict-cjk
$PY $T/p8.py compare --core-p8 /home/hatch/workspace/weekly-git/production/2026-w52/core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
# claim render lock (atomic mkdir + owner.txt), then:
$PY render.py              # cards/*.png + Lucerna-VOL9-zh-tw-de.pdf (raw print)
cp Lucerna-VOL9-zh-tw-de.pdf $S/print-raw.pdf
$PY $T/webpdf.py svg $S/web-raw.pdf
# release own lock, then JPEG passthrough q80 + font dedup (print AND web):
$PY $T/flate_to_jpeg.py --quality 80 $S/print-raw.pdf $S/print-jpeg.pdf
$PY $T/font_dedup.py $S/print-jpeg.pdf Lucerna-VOL9-zh-tw-de.pdf
$PY $T/flate_to_jpeg.py --quality 80 $S/web-raw.pdf $S/web-jpeg.pdf
$PY $T/font_dedup.py $S/web-jpeg.pdf Lucerna-VOL9-zh-tw-de-web.pdf
```

## Measurements / gates (fresh run, 2026-12-14; logs in scratch)

- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE warnings.
- checks.py PASS (8 golden quotes exactly 2x, SIMP_ONLY_HITS [],
  P4 dots [188.0, 864.29, 1371.5], P6 bars [578.1, 782.6, 521.7, 980.0]).
- occlusion_audit 0 flags (positive control fired).
- boxtitle_check 46 titles, 608 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep 0 SPILL (159 OBSERVE).
- freeze diff --strict-cjk rc=1 ADJUDICATED PASS: added CJK only
  德/語 (badge + footer, 18 multiset), edition CJK charset − core
  CJK charset = empty; added Latin 459 = German explanation layer.
  Freeze baseline (previous builder, core untouched since): 8/8 SVGs
  byte-identical.
- p8 compare CLEAN: core 150 noted = edition 150 noted, missing=[]
  extra=0 keydiff=[].
- TO-FILL 19 markers, same pages as core (P2 x2, P3 x1, P4 x13,
  P5 x3), literal preserved.
- Render lock claimed 15:10:28Z (available 1,648 MB), released after
  render+webpdf. Slimming: print raw 7,974,487 -> JPEG q80 5,745,195
  -> font_dedup 1,144,996 B; web raw 2,148,465 -> JPEG q80 1,667,871
  -> font_dedup 913,132 B. Render diff raw vs final max 0.00014
  (print) / 0.000204 (web), within 0.0005 at q80 (no q85 needed).
- pdftotext -layout print vs web byte-identical, 107,133 B each;
  raw vs final text identical for both. 8 pages each.
- pdffonts: only TC faces (NotoSerifCJKtc / NotoSansCJKtc print;
  LucernaNoto*TC web) + Newsreader/DejaVu/UnifrakturMaguntia; no
  SC/JP face.
- P8 last body span origin y 1906.62 pt, bbox bottom 1909.20 pt;
  footer baseline 1968.0 pt, clear.
- 8 cards viewed page by page: no overflow, overlap, cut-off or
  footer intrusion; both fix regions (P3 Nutcracker gloss, P4 WTT
  gloss) fit their boxes.

## SHA-256 / bytes

- `2026-w52-zh-tw-de.text.md` e09a9c07b3028075cd807b2409c97a60f4cc694cd7cd0bf8afad002ab7f818ab, 50,821 B
- `Lucerna-VOL9-zh-tw-de.pdf` ad5f335e28e5638a65c2611b3fbb98dda6a5e67e52dc6356bac4be118cf9b4fc, 1,145,258 B
- `Lucerna-VOL9-zh-tw-de-web.pdf` 7476c0cad6f3c206426c39a1fe965cdfc800f1f44f36d2a521a23459fba5b903, 913,384 B
- `ABSTRACT.txt` dfbb8f2e5651e775e25d1c3cddd310b534dc844113b7699728db6514ba123216, 536 B

## TO-FILL (19, carried over byte-for-byte; fill after dates)

P2 x2 `[TO-FILL 2026-12-21]` daily weather; P3 x1
`[TO-FILL 2026-12-27]` Christmasland final attendance; P4 x13
(8x `[TO-FILL 2026-12-20]` marathon champions/finishers + HBL boys
last eight; 5x `[TO-FILL 2026-12-27]` HBL girls progress +
Christmasland attendance); P5 x3 `[TO-FILL 2026-12-26]` twin-dome
first-night setlists. Detail per core KIT.

## Proofread record

Builder self-proofread round 1 complete (`proofread-round1.md`).
Independent round 2 (`PROOFREAD-round2.md`): 7 German-layer groups,
all fixed + same-class scan, full re-gate + re-render 2026-12-14
(`FIX-LOG.md`; q80 render diff max print 0.00014 / web 0.000204,
no q85). NOT FINAL — fresh full independent proofread required
(SOP 8.4). Not inserted/committed/pushed.

Independent round 3 (`proofread-round3-independent.md`): 5 German-layer
groups, all fixed + same-class/family sweep, full re-gate + re-render
2026-12-14 (FIX-LOG round3 section; q80 render diff max print
0.000140 / web 0.000204, no q85; occlusion 0, boxtitle 0 DEFECT,
spill 0, p8 keydiff=[], pdffonts TC only, TO-FILL 19 preserved).
NOT FINAL — fresh full independent proofread required (SOP 8.4).
