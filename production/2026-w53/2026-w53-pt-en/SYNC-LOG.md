# SYNC-LOG — 2026-w53-pt-en

- 2026-12-21: copied core-pt sources (assets/svg/cards + *.py) into
  `2026-w53-pt-en/`; core read-only, unmodified (four SHA verified against
  core KIT; round-6 independent FINAL).
- Translation map: 201 entries / 428 replacements, counts verified
  two-phase before writing (`scratch-fanout-pt-en/gen_map.py`,
  `apply_map.py`, `map.json`). Explanation layer only; Portuguese core
  frozen (freeze diff removed strings = explanation originals only;
  keys/stems AST-identical 150/150).
- Build under shared render lock: claimed 14:52:43Z, owner verified,
  MemAvailable 1,518 MB (1,176 MB before render), released by owner
  14:56:29Z. run.py TOTAL 150 zero warnings; print/web PDFs built and
  q80-compressed; pdftotext print/web byte-identical (53,054 B).
- Gates: freeze baseline 8/8, freeze diff (+421/−412 strings, added CJK
  2×U+3000 masthead only), p8 extract 150/150 + compare CLEAN,
  occlusion 0 flags, boxtitle 0 DEFECT, spill 0 SPILL.
- TO-FILL 14 markers / 13 items carried verbatim from core; readers'
  letters editor example + disclosure retained (label/disclosure in
  English, example letter in Portuguese).
- No git, no insert, no publish. Awaiting independent proofread.
