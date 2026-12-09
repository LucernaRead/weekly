# SYNC-LOG — 2026-w51-de-ko

## 2026-12-09 (build, de-ko-build-dec09)

- Fan-out from finalized core-de (round 5, 0 issues) with de-en as donor.
- Translation map: 181 rules (`map_ko.py`); quote-aware apply
  (`apply_map.py`); targeted patches (`patch_build.py`).
- Registry freeze: 150/150 page/level/key identical to core; 113 note diffs
  (all intended Korean translations).
- Gates: freeze baseline 8/8 byte-identical; freeze diff adjudicated PASS;
  p8 compare CLEAN (150/150, keydiff=[]); occlusion audit 0 flags;
  pdftotext print vs web byte-identical (102,855 B).
- Proofread round 1: 1 issue found and fixed (P1 LINEX, word-of-week 2nd
  line vs row-B rule; geometry fix `wy + 10` → `wy + 14`, no text change);
  re-verified 0 flags; final verdict FINAL candidate, zero issues.
- `.text.md` exported from source + Answers appendix (150/150 verified).
- SHAs: text.md 49,841 B `c093d7d29ba7a524cc4f58251d9053d8e4ea5ca532e34f63bcdfc88a226f11e7`;
  print PDF 10,114,986 B `e5c91a05b8ed89631186bbbbd5829642102a62a4c6e15de0580f46258a5a498e`;
  web PDF 1,471,008 B `c1fb71d39a9029a01d1d6a23662ecd03ddf70024a25effa1c5707f397149df2a`;
  ABSTRACT 374 B `663f87b2c30d82c1958108c72109485baecded3f564c13b9e4cdc925b9a75f4d`.
- NOT published: no insert/commit/push, no index.json edits (per brief).
