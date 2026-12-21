# Proofread round 1（构建者自校）— La Lucerna VOL.10 es-fr（W53）

范围：SOP 全文、fan-out brief、core-es KIT + round6 FINAL、W52 es-fr
KIT；全部可见文本逐版精读（.text.md 与核心逐行 diff，457 行变更逐行
核法语层）；150 题答案逐题对照题面/正文/图表复算（登记表 dump_reg
与 P8 印刷键一致）；日期星期 `date -d`（Europe/Madrid）复核；机械门
自跑（freeze baseline+diff / p8 compare / occlusion / boxtitle / spill /
style_check / pdf_edge_scan / pdftotext print-web / pdffonts）；8 版
cards 逐版看图。不自认证 FINAL，独立校对由协调员另派。

## 自校中发现并已修复

1. P2-feature、P4-main FLOW OVERFLOW（法语 gloss 框比中文高）：缩短
   P2/P4 gloss 与框内法语括注，重跑零警告（P2 1519/1540、P4 1043/1080）。
2. P1 顶栏中央行与右侧日期行 TEXTX 重叠 14px：中央行缩为
   L’ESPAGNOL RÉEL，occlusion 复跑 0 flags。
3. boxtitle DEFECT 6（P3/P5×2/P6/P7×2 框题法语过宽）：缩短框题，
   复跑 0 DEFECT。
4. 法语括注与西语词粘连（如 medianoche(la boule…)）：28 处括注前
   补空格，整期重渲。

## 已核无误（摘要）

- 西语核心层冻结：freeze baseline 8/8 byte-identical；freeze diff 新增
  CJK 仅 U+3000×8（家具分隔），无汉字；源级 diff 仅讲解层字符串，
  例外仅翻译题 137/138 法语参考答案、139/140 法语题干、150 登记键。
- p8 compare CLEAN，150/150，keydiff=[137,138]（预期）；occlusion
  0 flags；boxtitle 0 DEFECT；spill 0 SPILL（151 OBSERVE）；style_check
  8 页、徽章 141 错配 0、CJK 可见 0、P8 最小 10.12pt；edge scan
  0 TOUCH 0 NEAR；pdftotext print/web 均 53,419 B 逐字节一致。
- 150 答案逐题与题面/正文/图表一致（含 48 A 大众组 40.000、49 C
  精英女子 19:55、83–88 图表读数、137/138 法语译文）；编号 1–150
  连续；目录页码/级别与各版一致；P7 金句 8 句西语逐字、法语译文各一行。
- 法语层：全法语讲解，无中文残留（checks.py CJK 汉字 0）；数字格式
  千分空格/小数逗号；状态语义不弱化（待追认、往年惯例、农户说法
  均在法语注中保留限定）；注释词均可在正文找到。
- 8 版看图：无溢出、重叠、压页脚；图注与图相符（P1 Paret 1773 PD、
  P3 圣门关闭 CC0、P5 线描标注非照片、P7/P8 PD）；P6 两图条形与
  数值相符（1.221/1.286；1,50/2,95/3,99/28,67）。
- TO-FILL 11 处与核心同槽位逐字保留，未预写结果。
- ABSTRACT 法语单行、无 ASCII 双引号，含刊名/目标语/150 题/A2–B2
  与本期真实主题。

## 结论

构建者自校一轮，修复后零新问题。不自认证 FINAL，待独立校对。
