# SYNC-LOG — 2026-w52-en-zh-cn

- Edition directory was absent at start (no residue); created fresh
  2026-12-14/15 from core-en sources + assets only.
- Core: /home/hatch/workspace/weekly-git/production/2026-w52/core-en/
  FINAL (independent proofread round 3, zero findings). Core four SHA
  recomputed before building, all match core KIT:
  text 0702756b7cf4418dfeab9ecb0c56eaefc08895d8bf378987cf8bc659cd68b92b (55,236 B);
  print cdeebdc794403d52300f8b0656f23dc3b3ef601694216250f323bf26bd1196de (802,322 B);
  web 90f8080cc02392cb4fd13b3d2f36fd5057a5e6d59241170b0b2a6353d803af8c (352,405 B);
  ABSTRACT 73979a9c80d230695a3e69ac2bb3b2b5415763cab523e45122f11e238a434ff3 (439 B).
- Scope precedent: W52 en-de (same core, which strings are explanation
  layer) + W51 en-zh-cn (Simplified Chinese furniture/type names).
  Translation map 163 entries, count-verified two-phase apply
  (scratch-fanout-en-zh-cn/map.json + apply_map.py). Note strings that
  also occur inside frozen English article/stem text were anchored to
  the exact quoted note literal, so no article text was translated
  (freeze removed list checked item by item).
- Eight answer notes lengthened past the 12-character P8 print
  threshold so the printed note set equals the core set exactly
  (75/150, p8 compare CLEAN, keydiff=[]).
- svglib.py: _D5_READER="cjk", SC faces (already in core), -kern CJK
  measurement + Chinese kinsoku ported from W52 fr-zh-cn; core D1/D2
  leading/trailing-space fixes kept.
- TO-FILL: 7 markers verbatim (T2, T1, T1, T2, T3/T4, T5, T6).
- No insert, no commit, no push, index.json untouched,
  weekly-direct untouched.
- Takeover 2026-12-15: predecessor drained before render; this builder re-ran run.py
  (8 SVGs byte-identical, TOTAL 150, zero warnings), claimed render lock 13:34:36Z
  (avail 1,093 MB), rendered cards + print/web PDFs, q80 compression (diffs print
  0.000187 / web 0.000293), viewed 8 cards, wrote WEEKLY-KIT.md with measured values.
  Lock incident 11:33Z recorded in KIT Measurements.
