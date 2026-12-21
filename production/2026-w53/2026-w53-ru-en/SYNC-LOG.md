# SYNC-LOG — 2026-w53-ru-en

- 2026-12-21: fan-out built from core-ru FINAL (proofread-round4-
  independent, whole round zero issues). Core four SHA re-verified at
  start and matched core KIT (see WEEKLY-KIT.md §Source).
- Explanation layer translated to English via scratch map.json
  (281 entries, 470 replacements, two-phase count-verified apply).
  Russian core layer unchanged: source diff only explanation-layer
  lines; p8 compare CLEAN keydiff=[]; freeze diff added CJK only
  U+3000 (47).
- TO-FILL ×10 carried over verbatim, none filled, none added.
- Builder defects found and fixed before final render: P1 masthead
  badge overlapping the date line (shortened); bilingual box titles
  `ФАКТ ИЛИ ПЛАН? FACT OR PLAN?` (+46.3 px) and
  `ПИСЬМА ЧИТАТЕЛЕЙ READERS' LETTERS` (ink past page edge) reverted
  to Russian-only; P7 English disclosure shortened so the letters
  box clears the phrases rule; three match-set lefts (P2 26/28,
  P5 76, P8 141) and key #1 mistranslated by non-contextual note
  replacements — map entries made contextual, sources restored from
  core, map re-applied, all gates re-run green.
- Rendered under shared render lock (own lock only, memory gate
  passed, MemAvailable 1,847 MB at final claim); print via
  jpeg_passthrough A4-150PPI + font_dedup (570,760 B, 53 font
  subsets), web via webpdf + flate q80 (596,394 B); pdftotext
  print vs web byte-identical (64,154 B).
- Not published: no insert/commit/push; index.json untouched.
  Ready for independent proofread.
