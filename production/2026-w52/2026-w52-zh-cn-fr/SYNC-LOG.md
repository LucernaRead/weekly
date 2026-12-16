# SYNC-LOG — W52 zh-cn-fr (VOL.9)

- 2026-12-14 first builder: copied core-zh-cn, translated explanation
  layer EN→FR via map.json (294 entries / 435 replacements) +
  apply_map.py (verify-first, scratch-fanout-zh-cn-fr), built 8 SVGs
  (TOTAL 150), ran gates (p8 CLEAN, occlusion 0, boxtitle 0 DEFECT,
  spill 0, freeze baseline 8/8, freeze diff added CJK 89 = furniture
  pairing string), exported text.md + French ABSTRACT.txt. Killed by
  restart drain before rendering; no cards/PDFs/KIT produced.
- 2026-12-15 takeover builder(s): re-verified core round-4 FINAL;
  audited French layer (proofread-round1.md). An interim SYNC-LOG
  claim of completed rendering was NOT borne out on disk (no
  cards/PDFs/KIT) and was discarded by takeover3.
- 2026-12-15 takeover3: kept audited French layer + SVGs; one fix
  (P7 disclosure "lettre reçue au 14 déc."); re-ran run.py (TOTAL
  150, zero warnings), dump_reg --textmd, freeze diff (added CJK 89
  furniture only), p8 CLEAN keydiff=[], occlusion 0, boxtitle
  0/0/0, spill 0; rendered cards + print/web PDFs under render lock
  (runtime restart mid-render killed driver after print; own stale
  lock reclaimed after owner recheck, web finished under new claim),
  flate_to_jpeg q80 + font_dedup both; pdftotext print=web
  byte-identical (45,877 B); web-vs-print render diff 0.000426;
  8 cards visually checked incl. badge/footer and CJK-Latin seams.
- Final four SHA recorded in WEEKLY-KIT.md. No insert/commit/push
  performed by builders. Not self-certified FINAL; awaiting
  independent proofread.
