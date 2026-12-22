# SYNC-LOG — 2026-w53-ru-ko

- 2026-12-22: fan-out built from core-ru FINAL (proofread-round4-
  independent, whole round zero issues). Core four SHA re-verified at
  start and matched core KIT (see WEEKLY-KIT.md §Source).
- Explanation layer translated to Korean (해요체) via scratch map
  (285 entries, 469 replacements, two-phase count-verified apply;
  sources edited only via exec Python replace with count assertions).
  Russian core layer unchanged: source diff only explanation-layer
  lines; p8 compare CLEAN keydiff=[]; freeze diff added CJK 2,734
  (Korean layer), added Latin 70 all run-split fragments.
- svglib: minimal SC→KR face change only (W52 ru-ko precedent);
  Cyrillic keeps core Noto Serif/Sans routing.
- TO-FILL ×10 carried over verbatim, none filled, none added.
- Builder defects found and fixed before final render:
  `Перефразируйте` type/instr replaced 4/8 (fixed to 8); P7 letters
  disclosure shortened after occlusion LINEX flag (now 0 flags);
  four Korean wording fixes (see proofread-round1.md).
- Rendered under shared render lock (atomic mkdir, own lock only,
  released after; MemAvailable 3,106,012 kB at claim); print via
  jpeg_passthrough A4-150PPI + font_dedup (629,477 B), web via
  webpdf + flate q80 (915,186 B; q80 render diff max 0.000356);
  pdftotext print vs web byte-identical (65,786 B).
- Not published: no insert/commit/push; index.json untouched.
  Ready for independent proofread.
