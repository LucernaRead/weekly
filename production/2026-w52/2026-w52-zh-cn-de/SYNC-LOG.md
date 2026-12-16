# SYNC-LOG — W52 zh-cn-de (VOL.9)

- 2026-12-14 first builder: copied core-zh-cn, translated explanation
  layer EN→DE via map.json (293 entries / 434 replacements) +
  apply_map.py (verify-first, scratch-fanout-zh-cn-de), built 8 SVGs
  (TOTAL 150), ran gates (p8 CLEAN, occlusion 0, boxtitle 0 DEFECT,
  spill 0), exported text.md + German ABSTRACT.txt. Killed by restart
  drain before rendering; no cards/PDFs/KIT produced.
- 2026-12-14 takeover builder: re-verified core four SHA (round-4
  FINAL); audited existing edition state (kept); full German-layer
  self-proofread against core text diff; fixed 3 small items
  (P1 Stand period, P7 editor-note "nicht gestrichen", P7 quote gloss
  de-expanded); re-ran run.py (TOTAL 150, zero warnings), dump_reg
  --textmd, freeze baseline 8/8 + diff (added CJK 89 = furniture
  pairing string only, adjudicated), p8 CLEAN keydiff=[], occlusion 0,
  boxtitle 0/0/0, spill 0; rendered cards + print/web PDFs under render
  lock (0.05s tight poll, claimed 23:28 UTC, MemAvailable 865 MB),
  flate_to_jpeg q80 + font_dedup both; pdftotext print=web 45,911 B
  byte-identical; web-vs-print render diff mean 0.000426 ≤0.0005
  (q80 kept, no q85); 8 cards visually checked incl. CJK↔Latin seams.
- Final four SHA recorded in WEEKLY-KIT.md. No insert/commit/push
  performed by builders.
- 2026-12-15 R2 fix agent: PROOFREAD-R2 NOT FINAL 3 German-layer items
  fixed (P2 Wusstest du schon; P7 kein gesetzlicher Feiertag; P7 bis
  einschließlich 14. Dezember) + same-class full-edition scans clean;
  deleted old svg/cards/PDFs, clean full re-render under render lock
  (claimed 05:10 UTC, MemAvailable 596 MB, own lock released),
  q80 + font_dedup; gates re-run: TOTAL 150, p8 CLEAN keydiff=[],
  occlusion 0, boxtitle 0/0/0, spill 0, freeze added CJK 89 furniture
  only; pdftotext print=web 45,940 B byte-identical; render diff mean
  0.000426 ≤0.0005 (q80 kept). New four SHA in WEEKLY-KIT.md.
  No insert/commit/push.
