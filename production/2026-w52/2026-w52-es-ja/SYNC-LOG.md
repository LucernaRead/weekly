# SYNC-LOG — 2026-w52-es-ja
- 2026-12-14 builder: copied core-es (FINAL) to edition dir; core artifacts
  (text/PDFs/ABSTRACT/KIT/proofreads/FIX-LOG) moved to
  scratch-fanout-es-ja/core-artifacts. Core four SHA verified vs dispatch.
- Explanation layer (Chinese in core) rewritten in Japanese via map.json
  (280 entries / 495 replacements, two-phase count check, ja_layer.py);
  svglib.py = W51 es-ja version (JP CJK face index, never SC; kinsoku
  wrap); render.py PDF names es-ja. Spanish core byte-frozen except
  reader-language keys 137/138/150.
- Fixes during build: P1 bridge/box shorten (FLOW OVERFLOW), 3 box-title
  shorten (boxtitle DEFECT), 4 kinsoku rewords. Rebuilt TOTAL 150 zero
  warnings; all gates re-run green (see KIT).
- Render: render.lock.d atomic claim, 0.2 s tight poll, memory gate
  available ≥500 MB; first 6,001-poll attempt timed out touching no lock,
  re-dispatched. Details in KIT Measurements.
- Not published: no insert/commit/push, index.json untouched,
  weekly-direct untouched.
- 2026-12-15 takeover: rebuilt TOTAL 150 zero warnings, gates re-run
  green (freeze baseline 8/8, diff added CJK 3,772; p8 CLEAN
  keydiff 137/138; occlusion 0; boxtitle 0 DEFECT; spill 0).
  Render claimed 07:24:07Z avail 685MB, rc=0, own lock released;
  print q80+font_dedup, web q85 (diff worst 0.000039, text identical).
  8 cards viewed. WEEKLY-KIT.md written (own edition). Not published.
- 2026-12-15 fix takeover: independent round1 NOT FINAL 10 items all
  fixed in Japanese layer only (fix1/fix2 in scratch-fix-es-ja, incl.
  P1 overflow shortenings preserving qualifiers); rebuilt TOTAL 150
  zero warnings; gates re-run green (freeze 8/8 + diff CJK 3,773/Latin
  105; p8 CLEAN keydiff 137/138; occlusion 0; boxtitle 0 DEFECT;
  spill 0; style rc=0; pdftotext print=web 58,942 B; TO-FILL 10).
  Render claimed avail 947MB rc=0 own lock released, 8 cards viewed.
  KIT measurements updated to new four SHA. Not published.
