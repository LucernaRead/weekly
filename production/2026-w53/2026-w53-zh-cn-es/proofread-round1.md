# proofread-round1 — 2026-w53-zh-cn-es（builder 自校，不自认证 FINAL）

范围：8 版可见文本全量精读（.text.md + 8 卡目检 + P1/P7/P8 裁图）、
150 条答案简析逐条对题面/原文/图表、编号/目录/页码/徽章、事实口径与
日期星期、机械门全套。核心层中文与 core-zh-cn 逐字比对（AST 中文串
差分 + freeze diff），讲解层西班牙语逐项核。

## 发现并修复（3 项，修复后整期重渲、全门复跑）

1. HEAD TOO WIDE ×5：B 节标题「B　词语填空　Completa con la palabra」
   超栏宽（P2–P6）→「B　词语填空　Rellena el hueco」，重跑零警告。
2. boxtitle DEFECT P1：盒题「跨年夜片单　La noche del 31 de
   diciembre」溢出 +58.5px →「跨年夜片单　Cine del 31 dic」。
3. boxtitle DEFECT P4：盒题「看比赛的中文　Palabras del partido」
   溢出 +2.5px →「看比赛的中文　En el partido」。
   修复后 boxtitle 62 titles / 671 body lines，0 DEFECT / 0 OBSERVE。

## 核查结论

- 中文冻结：纯中文串与核心全同；变化串仅家具/词注/教学段讲解部，
  中文部逐字相同。matching/cloze 题干保持中文冻结。拼音 shàitú
  晒图声调全，核心 shàitu 缺调未带入；源/text/PDF 三处旧串零残留。
- 西班牙语讲解：无意大利语/英语残留（词表扫查 + .text.md grep=0，
  含 standalone serif/sans、色值、字体名、构建日志碎片）；重音、
  性数、¿?¡! 齐全；日期短式 dic/ene、千分位点、小数逗号一致。
- 来源限定半句保留：Tongcheng mensual más de +225% / +337%
  (Tongcheng)、Meituan interanual en torno a +10% / +677%
  interanual (Meituan)、CCTV hasta el 17 dic、P6 图注 Tongcheng
  respecto al mes anterior hacia el 17 dic；预订热度≠客流句保留。
- 答案：p8 compare CLEAN 150/150 keydiff=[]；150 条简析逐条与键、
  原文、图表一致；算术 430+487=917、337−325=12、337−316=21、
  Q91 界 100、2+4+3=9 复核无误。金句 6 条中文逐字 + 西语注 +
  pág. 1–6 来源齐；TOC 页码 2–8 与版面一致。
- TO-FILL：7 项原样携带（TO-FILL-1 两处、其余各一处，带到期日），
  未预写任何结果。
- 日期星期 date -d（Asia/Shanghai）11 个日期与版面全一致。
- 几何：occlusion 0 flags；spill 0 SPILL；pdf_edge 0 TOUCH/0 NEAR；
  P8 答案末行 baseline 2539.1px（1904.3pt），未侵入页脚带；
  P8 最小字号 9.98pt。8 卡目检无溢出/重叠/压页脚，CJK SC 面，
  CJK↔Latin 接缝无粘连/豆腐块，图注与图面相符。
- freeze baseline 8/8；freeze diff 新增 CJK 11 字（徽章「西班牙」
  + 每页全角空格）逐项裁定为家具，无新目标语正文。
- pdftotext print=web 逐字节一致（各 52,187 B）；渲染差均值
  0.000406 ≤0.0005。

## 保留项

- 页脚全西语、徽章中西并列：照 W52 zh-cn-es 先例 + tables es 串。
- 「Quiz relámpago」「Test y respuestas」：照 W52 家具用词。
- P8 简析「32.ª」上标式、专名 Zhou Shen / Ruyue / Genshin
  Impact：照核心简析口径。

结论：自校一轮完成，3 项修复后全门绿。未自认证 FINAL，
待独立校对整轮零问题。
