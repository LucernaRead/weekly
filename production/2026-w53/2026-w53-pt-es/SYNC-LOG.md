# SYNC-LOG — 2026-w53-pt-es

- 2026-12-22: copied core-pt sources (assets/svg/cards + *.py) into
  `2026-w53-pt-es/`; core read-only, unmodified (four SHA verified
  against core KIT; round-6 independent FINAL).
- Translation map: 195 entries / 421 replacements, counts verified
  two-phase before writing (`scratch-fanout-pt-es/gen_map.py`,
  `apply_map.py`, `map.json`, `es_translations.py`). Replacement by
  token position aligned core↔pt-en; explanation layer only,
  Portuguese core frozen (positional AST check: 0 frozen positions
  changed; p8 keydiff = []). Build 1 overflowed P4-main/P8-keys;
  15 Spanish strings shortened in-map, rebuilt clean. Q109–Q111
  grammar name put in Spanish (`futuro del subjuntivo`).
- Build under shared render lock: claimed at attempt 518 after a
  shared queue, owner.txt verified own, MemAvailable 1,189 MB,
  released by owner only. run.py TOTAL 150 zero warnings; print/web
  PDFs built and q80-compressed; pdftotext print/web byte-identical
  (53,391 B, also -layout 110,916 B).
- Gates: freeze baseline 8/8, freeze diff (added CJK 2×U+3000
  masthead only), p8 extract 150/150 + compare CLEAN, occlusion
  0 flags, boxtitle 0 DEFECT, spill 0 SPILL, text.md
  internal-semantics grep 0.
- TO-FILL 14 markers / 13 items carried verbatim from core; readers'
  letters editor example + disclosure retained (label/disclosure in
  Spanish, example letter in Portuguese).
- Publish handoff: excerpt verbatim from donor 2026-w53-pt-en
  frontmatter; exercises = 150. No insert/commit/push by builder.
