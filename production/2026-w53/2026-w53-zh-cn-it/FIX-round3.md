# VOL.10 zh-cn-it 修复 round3（2026-w53-zh-cn-it）

日期：2026-12-21。依据：proofread-round2-independent.md（首行
NOT FINAL，1 项）+ 协调员裁定。只修本版讲解层 1 处，核心与中文
冻结正文不动；不做 git、不 insert、不改 index.json、不发布。
未自认证 FINAL：修复后须从头再做一轮全量独立校对，零问题才 FINAL。

## 动手前四 SHA（与派单逐一一致后才动手）

- text 52,387 B 9083a35a28617d5e2542fd97755f81a89491c8b97d7f343ad3f948233f3f503c
- print 888,769 B 770c860b8003beb812882e476ff59e0d5fb497cdf64084910aab42b281fa12ad
- web 726,369 B 37cdeb20de2e60b9abaa2c00d59da59f9315f57658b86d12236f23a5cbda8c0f
- ABSTRACT.txt 488 B 40d3303cb348bdecdf97a69ebe4e80a933b8a08a49989f885bc40cb5877b5777

## 修复（1 处）

- 源串 → 新串：「shàitu 晒图」→「shàitú 晒图」（图第二声，P5 Nota
  词注；content56.py:23）。exec Python replace 脚本计数断言：
  替换前旧串 1、新串 0；替换后旧串 0、新串 1。
- 全版扫查（构建源 .py + svg/ + .text.md，及 pdftotext 提取文本）：
  旧串 shàitu 为 0，新串 shàitú 恰 1 处（content56.py、p5 SVG、
  text.md 各 1，同一词注）。proofread-round2 报告与本文件/KIT
  修复记录中引用旧串为历史记录，不计。
- 裁定记录：此误继承自核心 core-zh-cn；同家族已发布 zh-cn-de
  更正另行处理，不属本版；后续 zh-cn 版 brief 将注明。本版讲解层
  偏离核心讲解层一字调号（tu→tú），中文冻结正文与核心未动。

## 重建与重渲染

- run.py：TOTAL 150（A2 59 / B1 65 / B2 26；P1 10 / P2–P6 各 18 /
  P7 12 / P8 38），零 FLOW OVERFLOW / HEAD TOO WIDE。
  dump_reg.py --textmd 重出 text.md（52,388 B，ú 比 u 多 1 字节）。
- 整期重渲染 8 页全渲：原子 mkdir 抢 render.lock.d，owner.txt
  确认自有（zh-cn-it-fix-round3 2026-12-21T19:30:17Z），
  MemAvailable 2228MB ≥500MB，管线全程持锁，完后只释放自有锁。
  render.py（8 卡 + print raw 5,623,965 B）→ flate_to_jpeg q80 →
  font_dedup 出 print；webpdf.py → flate_to_jpeg q80 →
  font_dedup 出 web。中间件在 scratch-fix-zh-cn-it。

## 全门复跑（scratch-fix-zh-cn-it 存日志）

- freeze diff --strict-cjk：rc=1，新增 CJK 107 字，与 round2 逐项
  相同（家具配对串「　简体中文正文　意大利语讲解」P1 16、其余
  各 13 + 同文重分段），无新增目标语正文；拼音调号为 Latin，
  不改变 CJK 核算。
- p8 compare（--total 150）：CLEAN，150/150，missing=[] extra=0
  uncertain=[] keydiff=[]。
- occlusion_audit（selftest 通过）：0 flags。
- boxtitle_check：62 titles、670 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal。spill_sweep：39 boxes，0 SPILL（138 OBSERVE 为邻框
  文本）。
- style_check：rc=0，8 页，P8 min font 9.98pt，badge mismatches
  none，paper #fbfaf6 在场。
- pdf_edge_scan：8 页 0 TOUCH / 0 NEAR。
- pdftotext：print = web 逐字节一致，各 51,737 B（>0）；提取文本
  shàitú 1 处、shàitu 0 处。pdfinfo 两版均 8 页、1462.5×2025pt。
- pdffonts：print 为 NotoSerifCJKsc / NotoSansCJKsc + Newsreader +
  UnifrakturMaguntia；web 为 LucernaNotoSerifCJKSC /
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；SC 面，无 TC/JP/KR，全部
  embedded/subset/unicode。
- TO-FILL 不变：序列 1,2,3,4,5,6,1,7（TO-FILL-1 两处、其余各
  一处），与修复前逐项相同。
- 本周金句逐字不变：P7 金句段与修复前快照逐字节相同。
- 8 张卡逐张看图：无溢出/重叠/压页脚；P5 词注卡面为「shàitú
  晒图 — condividere una foto online」，调号可见、无粘连/豆腐块；
  其余各版图注/图表/赛程与 round2 一致。

## 新四 SHA（sha256sum 实测）

- text 2026-w53-zh-cn-it.text.md：52,388 B
  8e8221bbd7845e6fe2f2f8ecde9494d9dae00fb6c6ea75829f9ac09673694d55
- print Lucerna-VOL10-zh-cn-it.pdf：888,815 B
  0da40dc9b48bf96ec197066b90136904566341a0cc9e8f374b733f38165f0a45
- web Lucerna-VOL10-zh-cn-it-web.pdf：726,423 B
  3433f1d6502c8824d0fd6f4600bedd5ce915549852edddda2b84230c1a535f24
- ABSTRACT.txt：488 B（未改）
  40d3303cb348bdecdf97a69ebe4e80a933b8a08a49989f885bc40cb5877b5777

## 改动文件清单

版目录内：content56.py（1 处调号）、svg/ 8 张（重建，仅 P5 内容
变化）、cards/ 8 张（重渲）、2026-w53-zh-cn-it.text.md、
Lucerna-VOL10-zh-cn-it.pdf、Lucerna-VOL10-zh-cn-it-web.pdf、
WEEKLY-KIT.md（状态/实测/四 SHA/修复记录/锁记录）、FIX-round3.md
（本文件，新建）。ABSTRACT.txt 未改。scratch（hidden_files/w53/
scratch-fix-zh-cn-it/）：run/render 与各门日志、print/web 中间件、
pdftotext 提取、修复前 TO-FILL/金句快照、qc/（空，无抽帧需要）。
