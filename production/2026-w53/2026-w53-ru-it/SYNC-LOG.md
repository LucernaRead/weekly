# SYNC-LOG — 2026-w53-ru-it

- 2026-12-21: fan-out built from core-ru FINAL (proofread-round4-
  independent, whole round zero issues). Core four SHA re-verified at
  start and end and matched core KIT (see WEEKLY-KIT.md §Source).
- Explanation layer rewritten natively in Italian via scratch map.json
  (287 entries, 476 replacements, two-phase count-verified apply;
  map simulated on core reproduces edition sources byte-for-byte).
  Russian core layer unchanged: source diff only explanation-layer
  lines; registry keydiff only #150 writing label; p8 compare CLEAN
  keydiff=[]; freeze diff added CJK only U+3000 (47).
- TO-FILL ×10 carried over verbatim in core order, none filled, none
  added. Excerpt seed recorded in KIT (ru family, exercises=150).
- Builder defects found and fixed before final render: three bilingual
  box titles over width (boxtitle DEFECTs → NOTIZIE / SOMMARIO /
  GLI ERRORI), one note punctuation.
- Rendered under shared render lock (own lock only, claimed
  2026-12-21T18:54:47Z, MemAvailable 1,068 MB; released after chain);
  print via jpeg_passthrough A4-150PPI + font_dedup (569,185 B, 53
  font subsets), web via webpdf + flate q80 (594,829 B, 58 subsets);
  pdftotext print vs web byte-identical (64,849 B); style_check rc=0;
  pdf_edge_scan 0 TOUCH / 0 NEAR; occlusion 0 flags.
- Not published: no insert/commit/push; index.json untouched.
  Ready for independent proofread.
