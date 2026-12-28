# Proofread round 1 (builder self-check) — 2027-w01-es-ja (VOL.11)

Builder self-check only; **not FINAL**, not self-certified. Independent
proofreader decides.

## Scope
- Core `core-es` FINAL round 3 verified: four SHA-256 match dispatch/KIT
  exactly before copying; core untouched throughout (freeze baseline 8/8
  byte-identical, core integrity re-hash unchanged).
- Full read of edition text export (2,524 lines; 570 Japanese lines read
  line by line), all 8 cards viewed in full, seam crops enlarged
  (P1 bridge, P8 notes).
- 150 answers checked: registry n/page/level identical to core 150/150;
  keys identical except reader-language 137/138/150; notes re-read against
  stems (weekday notes use 「曜日が先」, clock-time notes keep 「時刻」).
- Dates/weekdays `date -d` Europe/Madrid; gloss headwords 26/26 present in
  core Spanish; non-euc_jp kanji none; U+FFFD none; TO-FILL 11 in
  text/SVG/print/web, same order as core, nothing pre-written.

## Findings fixed during build
1. P2 feature flow overflow (Japanese gloss/box length) — shortened
   Japanese parentheticals/gloss; flow now ends y=1535/1540, zero warnings.
2. P8-ex overflow into answers block (kern-off measurement + Japanese
   length) — layout-only size reductions (stems 14.5 px etc., Spanish
   byte-identical, see SYNC-LOG.md); flow ends col 3 y=723/1252.
3. boxtitle P6 「ロスコンの価格差」 over by 16 px → 「価格差」; 0 DEFECT after.
4. Answer notes for weekday stems: 「時刻が先」→「曜日が先」 (2 notes).

## Gates (measured, see WEEKLY-KIT.md)
run.py TOTAL 150 zero warnings; freeze baseline 8/8 + diff adjudicated;
p8 compare CLEAN 150/150 keydiff=[137,138]; occlusion 0 flags;
boxtitle 0 DEFECT; spill 0 SPILL; style badges 141 mismatches none,
P8 min 10.12 pt, last baseline y=2551.30 px (clearance 44.70 px);
pdf_edge_scan 0 TOUCH/0 NEAR; pdftotext print=web 55,720 B identical;
pdffonts JP CJK faces only; render diff print worst 0.000019,
web worst 0.000161 (both ≤0.0005).

## Retained as-is
- Marta example letter says «estudio español en Pekín» — core Spanish,
  frozen; disclosure Japanese states no real letters, promise to VOL.12.
- Tight Japanese↔Latin seams (quarter-space style) match shipped W53 es-ja;
  enlarged crops show no gluing.
- Render acquired at 420 MB available (below 500 MB gate), disclosed in
  KIT; render completed RC 0, all outputs verified after.

Conclusion: builder self-check complete, no remaining known issues;
awaiting independent proofread. Not inserted, not published.
