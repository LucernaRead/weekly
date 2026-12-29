# FIX-LOG — 2027-w01-de-en (round2 NOT FINAL 2 处)

- ① P7 导语（content7.py）：「Everything on this page is in German: …」→
  「Lessons, examples, exercises and readers’ letters are in German;
  the explanations are in English, short and simple — they match the
  level of their column.」
- ② P8 答案 141 注释（content8.py）：「nicht arbeiten: b」→
  「not working: b」。
- 核心层未动：core-de text SHA-256
  1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90
  复算一致；ABSTRACT 未改。
- 重建：run.py TOTAL 150、无 FLOW OVERFLOW / HEAD TOO WIDE；
  dump_reg.py 重出 text.md（44,352 B）；verify.py rc=0。
- 机械门：freeze diff added CJK = 6 全角空格；occlusion_audit
  selftest OK、0 flags；boxtitle_check 28 titles/228 body lines、
  0 DEFECT/0 OBSERVE；spill_sweep 32 boxes、0 SPILL；
  p8 compare CLEAN（150=150，missing=[]，extra=0，keydiff=[150]）。
  日志 gates/fix-*.log。
- 重渲：共享渲染锁下（可用内存 1144 MB）render.py + webpdf.py +
  flate_to_jpeg q80；print 640,707 B、web 354,004 B，均 8 页
  1462.5×2025 pt；pdftotext print = web 逐字节一致（45,411 B）；
  pdffonts 全 embedded/subset/unicode；P7/P8 卡目检无溢出/重叠，
  两处新文案可见、旧文案在 text.md/SVG/PDF 中 0 残留。
- 新四 SHA-256：
  - text 410a08c222cc6fdadff27ed60bd52f09e27b59ee83767ca9761a0047d0686044 (44,352 B)
  - print dd7d36baed64ffd9c69b76f5d819f4f801bdb49230bfcc8e10ddf686df86f756 (640,707 B)
  - web 9a4a5cf921ba33e9fd298b9058339a990e0f627ceb95c8bfe1fccd7a1dc4876a (354,004 B)
  - ABSTRACT 71d37cbdcc1fef38f7c1659684925bb272c5520a4309c46fb3bebacead9a3e12 (469 B，未改)
- 状态：待独立整轮重校；未发布、未入仓。
