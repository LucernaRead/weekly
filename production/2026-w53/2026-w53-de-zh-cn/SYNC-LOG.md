# SYNC-LOG — 2026-w53-de-zh-cn

- 2026-12-22: built from FINAL core-de (four SHA verified against core KIT §8
  before copying; core untouched, freeze baseline 8/8 + integrity re-hash).
- Explanation layer rewritten in Simplified Chinese via scratch map.json
  (211 rules / 384 replacements, two-phase count-verified apply) following
  W52 de-zh-cn conventions; German core text, keys, numbering frozen
  (registry n/page/level/key 150/150 vs core; p8 compare CLEAN keydiff=[]).
- Fix rounds during build: (1) P8 keys flow ended y=2579 > bottom 2560 —
  answer notes shortened (German fragments trimmed), end y=2548;
  (2) occlusion LINEX on P2 (RECHNEN rule crossed feature text after the
  shorter Chinese etvous pulled the section up 61 units) — etvous
  lengthened one line, re-audit 0 flags.
- Gates: run TOTAL 150 zero warnings; verify rc=0; freeze baseline+diff
  rc=0 (added CJK 1,979 = zh explanation layer); p8 CLEAN 150/150;
  occlusion 0; boxtitle 0/0; spill 0 SPILL; pdftotext print=web
  byte-identical 45,179 B; 10 TO-FILL markers carried verbatim.
- Rendered under render.lock.d (own lock, MemAvailable 686,800 kB);
  print q80+font_dedup 808,985 B, web q80 654,597 B, render diffs
  worst 0.000083 / 0.000370 (≤0.0005). 8 cards viewed.
- Not published: no insert/commit/push, index.json untouched.
  Awaiting independent proofread.
