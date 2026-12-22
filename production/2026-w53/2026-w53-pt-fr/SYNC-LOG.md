# SYNC-LOG — 2026-w53-pt-fr

- 2026-12-22: copied core-pt sources (assets/svg/cards + *.py) into
  `2026-w53-pt-fr/`; core read-only, unmodified (four SHA verified against
  core KIT; round-6 independent FINAL).
- Translation scope taken from the core→pt-en token diff (414 string
  tokens / 188 unique pairs, donor 2026-w53-pt-en); French written natively
  (`scratch-fanout-pt-fr/fr_list.py`), applied by two-phase token splice
  (`apply_fr.py`, every old token verified at its position before writing)
  + 4 f-string lines. Explanation layer only; Portuguese core frozen
  (freeze diff removed strings = explanation originals only; keys/stems
  AST-identical).
- Build fixes: shortened P1 bridge / P2+P4 gloss and prompts / P8 bridge
  (flow overflows + P8 image assert), then 15 answer notes (P8-keys
  overflow y=2589 → 2458). Final render under shared lock claimed
  14:54:09Z (owner verified, MemAvailable 2,104,456 kB), released by
  owner 14:57:05Z. run.py TOTAL 150 zero warnings; print/web PDFs built
  and q80-compressed; pdftotext print/web byte-identical (53,840 B).
- Gates: freeze baseline 8/8, freeze diff (+416/−413 strings, added CJK
  3×U+3000 masthead only), p8 extract 150/150 + compare CLEAN,
  occlusion 0 flags, boxtitle 0 DEFECT, spill 0 SPILL.
- TO-FILL 14 markers / 13 items carried verbatim from core; readers'
  letters editor example + disclosure retained (label/disclosure in
  French, example letter in Portuguese).
- Excerpt for publication copied verbatim from donor pt-en frontmatter;
  exercises=150. No git, no insert, no publish. Awaiting independent
  proofread.
