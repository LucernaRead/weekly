# SYNC-LOG — 2027-w01-ru-it

- 2026-12-28: fan-out built from core-ru FINAL (proofread-round2-
  independent, whole round zero issues). Core four SHA re-verified at
  start and end and matched assignment/KIT (see WEEKLY-KIT.md §Source).
- Explanation layer rewritten natively in Italian via scratch map.json
  (278 entries, 464 replacements, two-phase count-verified apply).
  Russian core layer unchanged; registry keydiff only #150 writing
  label; p8 compare CLEAN keydiff=[]; freeze diff added CJK only
  U+3000 (47).
- TO-FILL ×6 carried over verbatim in core order, none filled.
- Builder defects fixed before final render: P1 word-box note wrapped
  onto rule (occlusion LINEX → shortened), P1 caption shortened.
- Rendered under shared render lock (own lock only, claimed
  2026-12-28T13:45:29Z, MemAvailable 772 MB; released after chain;
  stale fr-de lock cleared at 13:32Z per >30 min + dead pid rule);
  print via jpeg_passthrough A4-150PPI + font_dedup (566,065 B, 53
  font subsets), web via webpdf + flate q80 (591,680 B, 58 subsets);
  pdftotext print vs web byte-identical (61,617 B); style_check rc=0;
  pdf_edge_scan 0 TOUCH / 0 NEAR; occlusion 0 flags.
- Not published: no insert/commit/push; index.json untouched.
  Ready for independent proofread.
