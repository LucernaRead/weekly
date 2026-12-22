# SYNC-LOG — 2026-w53-pt-ja

- 2026-12-22: copied core-pt sources (assets/svg/cards + *.py) into
  `2026-w53-pt-ja/`; core read-only, unmodified (four SHA verified
  against core KIT; round-6 independent FINAL). svglib.py taken from
  2026-w53-en-ja (JP face layer, kinsoku, junction pad).
- Translation map: 194 entries / 424 replacements, counts verified
  two-phase before writing (`scratch-fanout-pt-ja/gen_map.py`,
  `apply_map.py`, `map.json`). Explanation layer only; Portuguese core
  frozen (keys/stems identical, changed lines match pt-en scope).
- QC fixes: Q134 key restored (same string as Q146 note); P5 sidebar
  fact lines restored to Portuguese (same strings as Q67/Q68 notes).
- Build under shared render lock: first instance killed by a service
  restart during webpdf (own stale lock removed after owner/pid check);
  re-run claimed 03:13:46Z, final render claimed 03:18:04Z (951 MB
  available), owner verified, released by owner. run.py TOTAL 150 zero
  warnings; print/web PDFs built, q80-compressed (print also
  font_dedup); pdftotext print/web byte-identical (55,406 B).
- Gates: freeze baseline 8/8, freeze diff rc 0 (added CJK 4,029 =
  Japanese explanation layer), p8 extract 150/150 + compare CLEAN,
  occlusion 0 flags, boxtitle 0 DEFECT, spill 0 SPILL, junction scan
  no negative gaps, kinsoku 0.
- TO-FILL 14 markers / 13 items carried verbatim from core, same order;
  readers' letters editor example + disclosure retained (label/disclosure
  in Japanese, example letter in Portuguese).
- No git, no insert, no publish. Awaiting independent proofread.
