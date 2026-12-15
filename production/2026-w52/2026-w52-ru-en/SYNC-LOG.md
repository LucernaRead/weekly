# SYNC-LOG — 2026-w52-ru-en

- 2026-12-14: fan-out built from core-ru FINAL (proofread-round4-
  independent, whole round zero issues). Core four SHA re-verified at
  start and matched dispatch (see WEEKLY-KIT.md §Source).
- Explanation layer translated to English via scratch map.json
  (286 entries, 471 replacements, two-phase count-verified apply).
  Russian core layer unchanged: source diff symmetric per file, only
  explanation-layer lines changed; p8 compare CLEAN keydiff=[];
  freeze diff added CJK only U+3000 (50).
- TO-FILL ×19 carried over verbatim, none filled, none added.
- One builder defect found and fixed before final render: bilingual
  P4 box title `СЛОВА СПОРТА　SPORTS WORDS` boxtitle over +16.9 px;
  title reverted to Russian-only, sources restored from core, map
  regenerated and re-applied, all gates re-run green.
- Rendered under shared render lock (own lock only, memory gate
  passed); print/web PDFs flate-q80 compressed, text layer
  byte-identical print vs web (63,641 B).
- Not published: no insert/commit/push; index.json untouched.
  Ready for independent proofread.
