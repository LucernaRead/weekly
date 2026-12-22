# FIX-LOG — 2026-w53-zh-cn-de 更正

## 2026-12-22 P5 拼音 shàitu → shàitú

- 错误：P5 Hinweise 词注「shàitu 晒图 — ein Bild online teilen.」
  拼音第二音节缺声调（core-zh-cn 继承）；正确为 shàitú。
- 范围：in-map 修本版讲解层源，core 不动。定位：content56.py:23
  1 处（.text.md / svg/p5-qingnian.svg / print 与 web PDF 文本层
  改前各 1 处旧文）。count 断言 replace 1 处。
- 重渲：整期 run.py（TOTAL 150，A2 59/B1 65/B2 26，零 FLOW
  OVERFLOW / HEAD TOO WIDE）→ dump_reg.py --textmd → render.py →
  flate_to_jpeg q80 + font_dedup（print）；webpdf.py → flate_to_jpeg
  q80 + font_dedup（web）。渲染锁 atomic mkdir claim
  2026-12-22T19:46:51Z，available 1074MB ≥500MB，只释自有锁。
- 新四 SHA（sha256sum 实测）：
  - text 2026-w53-zh-cn-de.text.md：4e217fc84af66e4c3a650884ce5944078e960ebbfa5a0eb5c77316cf0c7cfa25（52,812 B；旧 52,811 B）
  - print Lucerna-VOL10-zh-cn-de.pdf：d4bdcd1e44fea306ad9b2faaf50629412f7a2f9327ecf6609a6e8faece31c46a（898,413 B；旧 898,393 B）
  - web Lucerna-VOL10-zh-cn-de-web.pdf：159bd51247f800554a130a47c4bb767d270a563b8da667ac1534132823ab09e4（735,981 B；旧 735,968 B）
  - ABSTRACT.txt：9f5ed5af191194da03cc788b15a68cbe0593e98928bd12f1f97fc46a63e4e0c7（505 B，未变）
- 自校门：
  - freeze 改前→改后：P5 +1/−1 串，其余 7 页 +0/−0，added CJK 0；
    .text.md diff 仅该行一字。freeze core→本版 --strict-cjk
    added CJK 89，与原 KIT 家具配对串裁定相同，无新增。
  - p8 compare（core vs 本版）：CLEAN，150/150，missing=[]
    extra=0 uncertain=[] keydiff=[]。
  - occlusion_audit（selftest 通过）：0 flags。
  - boxtitle_check：62 titles、684 body lines，0 DEFECT / 0 OBSERVE
    / 0 marginal。spill_sweep：39 boxes，0 SPILL（140 OBSERVE）。
  - pdftotext：print = web 逐字节一致，各 52,150 B；pdfinfo 两版
    均 8 页 1462.5×2025pt。
  - 旧文 shàitu（无调）在源/.text.md/SVG/print/web 文本层零残留；
    新文 shàitú 各 1 处在位。.text.md 内部语义 grep
    （SOP/proofread/geometry/occlusion/insert.py/lint/weekly-git/
    scratch/内部/校对记录）0 命中。
  - P5 整页 + 词注裁图目检（qc/p5-gloss-crop.png）：shàitú 声调
    在位，词注框行数不变，无溢出/重叠/压页脚。
- 状态：fix + 自校完成，待独立复校；未发布、未动 index.json，
  更正 commit 由后续 publisher 做。
