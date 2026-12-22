# SYNC-LOG — 2026-w53-pt-it

- 2026-12-21: core-pt verified read-only (four SHA match core KIT;
  round-6 independent FINAL, zero findings). Edition built from the
  pt-en sibling build (core-pt + context-scoped explanation layer) with
  the explanation layer rewritten natively in Italian; Portuguese core
  frozen (freeze diff removed strings = explanation originals only;
  p8 compare keydiff=[], keys 150/150).
- Translation map: 191 entries / 417 replacements, counts verified
  two-phase before writing (`scratch-fanout-pt-it/gen_map.py`,
  `apply_map.py`, `map.json`), plus three counted fixes: P2/P4 gloss
  shortening (FLOW OVERFLOW), match instruction shortening (occlusion
  TEXTX P8), Q120 note English residue.
- Build under shared render lock (atomic mkdir, owner.txt verified own
  before render and release, memory gate ≥500 MB): final render
  claimed 18:38:18Z, MemAvailable 1,629 MB (1,482 MB before render),
  released by owner. run.py TOTAL 150 zero warnings; print/web PDFs
  q80-compressed; pdftotext print/web byte-identical (53,391 B).
- Gates: freeze baseline 8/8, freeze diff (added CJK 1×U+3000 masthead
  only), p8 extract 150/150 + compare CLEAN, occlusion 0 flags,
  boxtitle 0 DEFECT, spill 0 SPILL, style_check rc=0, pdf_edge_scan
  0 TOUCH/0 NEAR, 8 cards viewed.
- TO-FILL 14 markers / 13 items carried verbatim from core, same order;
  readers' letters editor example + disclosure retained (label/
  disclosure in Italian, example letter in Portuguese).
- Seed excerpt (pt family, exercises=150) recorded in WEEKLY-KIT.md.
- No git, no insert, no publish. Awaiting independent proofread.
