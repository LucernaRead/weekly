# SYNC-LOG — 2026-w53-de-zh-tw

- 2026-12-22: built from FINAL core-de (four SHA verified against core KIT §8
  before copying; core untouched, freeze baseline 8/8 + integrity re-hash).
  First Traditional-Chinese-column edition of W53.
- Explanation layer authored natively in Traditional Chinese (Taiwan usage)
  from the German core via scratch map.json (215 rules / 389 replacements,
  two-phase count-verified apply), following W52 de-zh-tw furniture and the
  W53 de-zh-cn slot inventory; never converted from Simplified.
  German core text, keys, numbering frozen (registry n/page/level/key
  150/150 vs core; p8 compare CLEAN keydiff=[]).
- TC font faces only (`_tc_index` = index 3, `_D5_READER="cjk"`);
  pdffonts print/web show Noto CJK TC only, no SC/JP/KR.
- Fix round during build: P8 keys flow ended y=2564 > bottom 2560 —
  answer notes shortened (German fragments trimmed, 動詞第二位 / 主—謂—賓 /
  時間在前）, end y=2548, occlusion 0 flags.
- Gates: run TOTAL 150 zero warnings; verify rc=0; freeze baseline+diff
  rc=0 (added CJK 1,995 = zh-tw explanation layer); p8 CLEAN 150/150;
  occlusion 0; boxtitle 0/0; spill 0 SPILL; kinsoku visual-line scan
  1,460 lines 0 violations; simplified probe {}; pdftotext print=web
  byte-identical 45,223 B; 10 TO-FILL markers carried verbatim.
- Rendered under render.lock.d (own lock, MemAvailable 2,348,868 kB);
  print q80+font_dedup 906,724 B, web q80+font_dedup 628,576 B, render
  diffs worst 0.000164 / 0.000217 (≤0.0005). 8 cards viewed.
- Not published: no insert/commit/push, index.json untouched.
  Awaiting independent proofread.
