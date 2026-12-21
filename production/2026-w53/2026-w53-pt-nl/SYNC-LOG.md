# SYNC-LOG — 2026-w53-pt-nl

- 2026-12-21: core-pt verified read-only (four SHA match core KIT;
  round-6 independent FINAL, zero findings). Edition built from the
  pt-en sibling build (core-pt + context-scoped explanation layer) with
  the explanation layer rewritten natively in Dutch; Portuguese core
  frozen (freeze diff removed strings = explanation originals only;
  p8 compare keydiff=[], keys 150/150, no translation-question key).
- Translation map: 191 entries / 417 replacements, counts verified
  two-phase before writing (`scratch-fanout-pt-nl/gen_map.py`,
  `apply_map.py`, `map.json`), plus counted fixes: P1 bridge + P4
  gloss + P1 caption shortening and 26 answer-note shortenings (FLOW
  OVERFLOW P1/P4/P8), Q120 note English residue found on the P8 card.
  Furniture verbatim from `tables.py furniture nl --target pt`;
  open-question bridge uses `geen eenduidig antwoord`.
- Build under shared render lock (atomic mkdir, owner.txt verified own
  before render and release, memory gate ≥500 MB): first render
  claimed 21:38:30Z (1,156/1,142 MB), final render after Q120 fix
  claimed 21:52:26Z after 62 waits (1,048/1,062 MB), both released by
  owner. run.py TOTAL 150 zero warnings; print/web PDFs
  q80-compressed; pdftotext print/web byte-identical (53,231 B).
- Gates: freeze baseline 8/8, freeze diff (added CJK 1×U+3000 masthead
  only, visible CJK 0), p8 extract 150/150 + compare CLEAN, occlusion
  0 flags, boxtitle 0 DEFECT, spill 0 SPILL (63 OBSERVE), style_check
  rc=0, pdf_edge_scan 0 TOUCH/0 NEAR, 8 cards viewed (P8 twice).
- TO-FILL 14 markers / 13 items carried verbatim from core, same order;
  readers' letters editor example + disclosure retained (label/
  disclosure in Dutch, example letter in Portuguese).
- Seed excerpt (pt family, exercises=150) recorded in WEEKLY-KIT.md.
- No git, no insert, no publish. Awaiting independent proofread.
