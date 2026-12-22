# Proofread round 1（构建者自校）— 2026-w53-es-pt

不自认证 FINAL；独立校对由协调员另派。

## 范围与方法
- 核心 core-es FINAL（round6）四 SHA 与 KIT 一致后开工；freeze
  baseline 8/8 byte-identical，核心完整性复核通过。
- 讲解层 281 条 map 全量精读：小字译注、词表、题干说明、答案
  简析、家具逐条对照中文原注与西语正文；注释词均真实出现在
  正文（campanada/brindar/cotizar/convalidar 等）。
- 150 题答案逐题核 registry（reg.tsv）对题面/正文/图表：编号
  1–150 连续，级别 A2 43 / B1 79 / B2 28，页分布与核心同；
  p8 compare CLEAN，keydiff 137/138 为葡语翻译键（预期）。
- note 148 已更正 Puerta del Sol（checks.py 断言）；翻译键 137
  Uma uva por badalada. / 138 Na quinta-feira abre a Porta Santa.
  与题面逐字对应。
- 日期星期 date -d（Europe/Madrid）全核；葡语数字格式（小数
  逗号、千分点、百分比无空格）逐处核；金额/人数口径与核心同
  （42.000 两组总计、40.000 大众组、1.286/5,3%/18.004、28,67）。
- 金句 8 句 .text.md 各出现 2 次；TO-FILL 11 处与核心等值同序；
  .text.md 内部语义 grep = 0，CJK 汉字 = 0。
- 8 卡逐版看图：溢出/重叠/压页脚/图片出处。发现并修复：
  P2/P4 FLOW OVERFLOW（gloss 缩短）、8 处框题过宽（boxtitle）、
  P1 顶部中央行与日期行重叠（缩短重渲）。修复后全部门复跑：
  occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、
  style_check rc=0、pdf_edge_scan 0 TOUCH/NEAR、pdftotext
  print/web 54,262 B 逐字节一致。

## 保留未改
- 图注/出处行西语核心层（同家族惯例）；P7 示例信核心原文；
  框题葡语短题（排版驱动，语义在框内保留）。见 KIT §9。

## 结论
自校一轮零未决问题，可交独立校对。TO-FILL 为设计内待填
（11 处），填数后须残留 0 并按 SOP §8 复校。
